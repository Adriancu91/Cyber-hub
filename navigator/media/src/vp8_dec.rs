//! VP8 decoder (IETF RFC 6386), written from the text of the RFC: the boolean decoder (7), the frame header (9, 19.2),
//! segmentation (9.3, 10), the modes of key frames (11), intra prediction (12), the coefficient tokens (13), the
//! dequantization and inverse transforms (14) and the loop filter (15). For now only **key frames**: a frame that
//! predicts from earlier frames gives [`Error::InterFrame`] (it is for the host).
//!
//! Never panics: sizes are checked against [`crate::vp8::MAX_PIXELS`], every read past the end of a partition reads
//! zeros (as the RFC's decoder does), and every index is bounded.

use crate::vp8::{BANDS, CAT_BASE, CAT_PROBS, Factors, MAX_PIXELS, ZIGZAG, idct, iwht};
use crate::vp8_tables::{COEFF_PROBS, COEFF_UPDATE_PROBS, KF_BMODE_PROBS};
use alloc::vec;
use alloc::vec::Vec;

/// One decoded picture: Y at full size, U and V at half size (rounded up), each row right after the other.
#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Frame {
    pub width: usize,
    pub height: usize,
    pub y: Vec<u8>,
    pub u: Vec<u8>,
    pub v: Vec<u8>,
    /// Is the frame meant to be shown (`show_frame`)?
    pub show: bool,
    /// How it was made (for tests): the simple loop filter, its level and sharpness, the token partitions, segments.
    pub simple_filter: bool,
    pub filter_level: u8,
    pub sharpness: u8,
    pub partitions: u8,
    pub segmented: bool,
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Error {
    /// Not a VP8 frame, or cut short where nothing can be read.
    Broken,
    /// A frame that predicts from earlier frames: not decoded here yet.
    InterFrame,
    /// More pixels than [`MAX_PIXELS`].
    TooBig,
}

/// The boolean decoder of RFC 6386, 7.3. Past the end it reads zeros.
struct Bools<'a> {
    data: &'a [u8],
    at: usize,
    value: u32,
    range: u32,
    bits: u32,
}

impl<'a> Bools<'a> {
    fn new(data: &'a [u8]) -> Bools<'a> {
        let mut b = Bools { data, at: 0, value: 0, range: 255, bits: 0 };
        b.value = (b.byte() << 8) | b.byte();
        b
    }
    fn byte(&mut self) -> u32 {
        let v = self.data.get(self.at).copied().unwrap_or(0) as u32;
        self.at += 1;
        v
    }
    fn bool(&mut self, prob: u8) -> bool {
        let split = 1 + (((self.range - 1) * prob as u32) >> 8);
        let big = split << 8;
        let bit = if self.value >= big {
            self.range -= split;
            self.value -= big;
            true
        } else {
            self.range = split;
            false
        };
        while self.range < 128 {
            self.value <<= 1;
            self.range <<= 1;
            self.bits += 1;
            if self.bits == 8 {
                self.bits = 0;
                self.value |= self.byte();
            }
        }
        bit
    }
    fn flag(&mut self) -> bool {
        self.bool(128)
    }
    fn literal(&mut self, n: u32) -> u32 {
        (0..n).fold(0, |v, _| (v << 1) | self.flag() as u32)
    }
    /// A value of `n` bits followed by its sign (1 = negative).
    fn signed(&mut self, n: u32) -> i32 {
        let v = self.literal(n) as i32;
        if self.flag() { -v } else { v }
    }
    /// A value that is there only if a flag says so.
    fn maybe(&mut self, n: u32) -> i32 {
        if self.flag() { self.signed(n) } else { 0 }
    }
    /// Reads a value with a tree (8.1): `tree[i]` > 0 is the next pair, else `-value`.
    fn tree(&mut self, tree: &[i8], probs: &[u8]) -> usize {
        self.tree_from(tree, probs, 0)
    }
    /// The same, from the node at `start`.
    fn tree_from(&mut self, tree: &[i8], probs: &[u8], start: usize) -> usize {
        let mut i = start;
        loop {
            let p = probs.get(i >> 1).copied().unwrap_or(128);
            let next = tree.get(i + self.bool(p) as usize).copied().unwrap_or(0);
            if next <= 0 {
                return (-next) as usize;
            }
            i = next as usize;
        }
    }
}

// The trees of RFC 6386 (11.2, 11.4, 10).
const KF_YMODE_TREE: [i8; 8] = [-B_PRED, 2, 4, 6, -DC, -V, -H, -TM];
const KF_YMODE_PROBS: [u8; 4] = [145, 156, 163, 128];
const UV_MODE_TREE: [i8; 6] = [-DC, 2, -V, 4, -H, -TM];
const KF_UV_MODE_PROBS: [u8; 3] = [142, 114, 183];
const SEGMENT_TREE: [i8; 6] = [2, 4, 0, -1, -2, -3];
const BMODE_TREE: [i8; 18] = [-B_DC, 2, -B_TM, 4, -B_VE, 6, 8, 12, -B_HE, 10, -B_RD, -B_VR, -B_LD, 14, -B_VL, 16, -B_HD, -B_HU];

const DC: i8 = 0;
const V: i8 = 1;
const H: i8 = 2;
const TM: i8 = 3;
const B_PRED: i8 = 4;
const B_DC: i8 = 0;
const B_TM: i8 = 1;
const B_VE: i8 = 2;
const B_HE: i8 = 3;
const B_LD: i8 = 4;
const B_RD: i8 = 5;
const B_VR: i8 = 6;
const B_VL: i8 = 7;
const B_HD: i8 = 8;
const B_HU: i8 = 9;

/// The tokens' tree (13.2): 0..=10 values and categories, 11 = end of block.
const EOB: usize = 11;
const COEFF_TREE: [i8; 22] = [-(EOB as i8), 2, 0, 4, -1, 6, 8, 12, -2, 10, -3, -4, 14, 16, -5, -6, 18, 20, -7, -8, -9, -10];

/// What lasts from frame to frame.
pub struct Decoder {
    probs: [u8; 1056],
    segments: Vec<u8>,
    segment_quant: [i32; 4],
    segment_filter: [i32; 4],
    segment_absolute: bool,
    ref_deltas: [i32; 4],
    mode_deltas: [i32; 4],
    size: (usize, usize),
}

impl Default for Decoder {
    fn default() -> Self {
        Decoder::new()
    }
}

/// A plane with its edges as the RFC wants them: 127 above the frame, 129 left of it (12).
struct Plane {
    w: usize,
    px: Vec<u8>,
}

impl Plane {
    fn new(w: usize, h: usize) -> Plane {
        Plane { w, px: vec![0; w * h] }
    }
    fn at(&self, x: isize, y: isize) -> u8 {
        if y < 0 {
            127
        } else if x < 0 {
            129
        } else {
            self.px.get(y as usize * self.w + (x as usize).min(self.w - 1)).copied().unwrap_or(0)
        }
    }
    fn set(&mut self, x: usize, y: usize, v: u8) {
        if let Some(p) = self.px.get_mut(y * self.w + x) {
            *p = v;
        }
    }
    fn crop(&self, w: usize, h: usize) -> Vec<u8> {
        (0..h).flat_map(|y| self.px[y * self.w..y * self.w + w].iter().copied()).collect()
    }
}

/// How one macroblock is filtered (15).
#[derive(Clone, Copy, Default)]
struct Filtered {
    level: u8,
    inner: bool,
}

fn clamp255(v: i32) -> u8 {
    v.clamp(0, 255) as u8
}

/// The 16x16 and 8x8 predictions (12.2, 12.3): `n` = 16 or 8, at the block whose corner is (x, y).
fn predict_block(p: &mut Plane, x: usize, y: usize, n: usize, mode: i8) {
    let (xi, yi) = (x as isize, y as isize);
    let above: Vec<u8> = (0..n).map(|i| p.at(xi + i as isize, yi - 1)).collect();
    let left: Vec<u8> = (0..n).map(|i| p.at(xi - 1, yi + i as isize)).collect();
    let corner = p.at(xi - 1, yi - 1);
    for r in 0..n {
        for c in 0..n {
            let v = match mode {
                V => above[c],
                H => left[r],
                TM => clamp255(left[r] as i32 + above[c] as i32 - corner as i32),
                _ => {
                    let shift = if n == 16 { 4 } else { 3 };
                    match (x > 0, y > 0) {
                        (true, true) => ((above.iter().chain(&left).map(|&v| v as u32).sum::<u32>() + (1 << shift)) >> (shift + 1)) as u8,
                        (false, true) => ((above.iter().map(|&v| v as u32).sum::<u32>() + (1 << (shift - 1))) >> shift) as u8,
                        (true, false) => ((left.iter().map(|&v| v as u32).sum::<u32>() + (1 << (shift - 1))) >> shift) as u8,
                        (false, false) => 128,
                    }
                }
            };
            p.set(x + c, y + r, v);
        }
    }
}

fn avg3(x: u8, y: u8, z: u8) -> u8 {
    ((x as u32 + 2 * y as u32 + z as u32 + 2) >> 2) as u8
}

fn avg2(x: u8, y: u8) -> u8 {
    ((x as u32 + y as u32 + 1) >> 1) as u8
}

/// The 4x4 prediction of a luma subblock (12.3). `a[0]` = P, `a[1..9]` = the row above and above-right; `l` = the
/// column at its left.
fn predict_sub(a: &[u8; 9], l: &[u8; 4], mode: i8) -> [[u8; 4]; 4] {
    let p = a[0];
    let at = |i: usize| a[i + 1];
    let e = [l[3], l[2], l[1], l[0], p, at(0), at(1), at(2), at(3)];
    let mut b = [[0u8; 4]; 4];
    match mode {
        B_TM => {
            for (r, row) in b.iter_mut().enumerate() {
                for (c, v) in row.iter_mut().enumerate() {
                    *v = clamp255(l[r] as i32 + at(c) as i32 - p as i32);
                }
            }
        }
        B_VE => {
            for c in 0..4 {
                let v = avg3(a[c], a[c + 1], a[c + 2]);
                for row in b.iter_mut() {
                    row[c] = v;
                }
            }
        }
        B_HE => {
            let rows = [avg3(p, l[0], l[1]), avg3(l[0], l[1], l[2]), avg3(l[1], l[2], l[3]), avg3(l[2], l[3], l[3])];
            for (r, row) in b.iter_mut().enumerate() {
                *row = [rows[r]; 4];
            }
        }
        B_LD => {
            for r in 0..4 {
                for c in 0..4 {
                    let i = r + c;
                    b[r][c] = if i == 6 { avg3(at(6), at(7), at(7)) } else { avg3(at(i), at(i + 1), at(i + 2)) };
                }
            }
        }
        B_RD => {
            // Along the diagonals: the edge from the bottom of the left column to the end of the row above.
            for r in 0..4 {
                for c in 0..4 {
                    let i = 4 + c - r;
                    b[r][c] = avg3(e[i - 1], e[i], e[i + 1]);
                }
            }
        }
        B_VR => {
            b[3][0] = avg3(e[1], e[2], e[3]);
            b[2][0] = avg3(e[2], e[3], e[4]);
            b[3][1] = avg3(e[3], e[4], e[5]);
            b[1][0] = b[3][1];
            b[2][1] = avg2(e[4], e[5]);
            b[0][0] = b[2][1];
            b[3][2] = avg3(e[4], e[5], e[6]);
            b[1][1] = b[3][2];
            b[2][2] = avg2(e[5], e[6]);
            b[0][1] = b[2][2];
            b[3][3] = avg3(e[5], e[6], e[7]);
            b[1][2] = b[3][3];
            b[2][3] = avg2(e[6], e[7]);
            b[0][2] = b[2][3];
            b[1][3] = avg3(e[6], e[7], e[8]);
            b[0][3] = avg2(e[7], e[8]);
        }
        B_VL => {
            b[0][0] = avg2(at(0), at(1));
            b[1][0] = avg3(at(0), at(1), at(2));
            b[2][0] = avg2(at(1), at(2));
            b[0][1] = b[2][0];
            b[1][1] = avg3(at(1), at(2), at(3));
            b[3][0] = b[1][1];
            b[2][1] = avg2(at(2), at(3));
            b[0][2] = b[2][1];
            b[3][1] = avg3(at(2), at(3), at(4));
            b[1][2] = b[3][1];
            b[2][2] = avg2(at(3), at(4));
            b[0][3] = b[2][2];
            b[3][2] = avg3(at(3), at(4), at(5));
            b[1][3] = b[3][2];
            b[2][3] = avg3(at(4), at(5), at(6));
            b[3][3] = avg3(at(5), at(6), at(7));
        }
        B_HD => {
            b[3][0] = avg2(e[0], e[1]);
            b[3][1] = avg3(e[0], e[1], e[2]);
            b[2][0] = avg2(e[1], e[2]);
            b[3][2] = b[2][0];
            b[2][1] = avg3(e[1], e[2], e[3]);
            b[3][3] = b[2][1];
            b[2][2] = avg2(e[2], e[3]);
            b[1][0] = b[2][2];
            b[2][3] = avg3(e[2], e[3], e[4]);
            b[1][1] = b[2][3];
            b[1][2] = avg2(e[3], e[4]);
            b[0][0] = b[1][2];
            b[1][3] = avg3(e[3], e[4], e[5]);
            b[0][1] = b[1][3];
            b[0][2] = avg3(e[4], e[5], e[6]);
            b[0][3] = avg3(e[5], e[6], e[7]);
        }
        B_HU => {
            b[0][0] = avg2(l[0], l[1]);
            b[0][1] = avg3(l[0], l[1], l[2]);
            b[0][2] = avg2(l[1], l[2]);
            b[1][0] = b[0][2];
            b[0][3] = avg3(l[1], l[2], l[3]);
            b[1][1] = b[0][3];
            b[1][2] = avg2(l[2], l[3]);
            b[2][0] = b[1][2];
            b[1][3] = avg3(l[2], l[3], l[3]);
            b[2][1] = b[1][3];
            b[2][2] = l[3];
            b[2][3] = l[3];
            b[3] = [l[3]; 4];
        }
        _ => {
            let v = ((at(0) as u32 + at(1) as u32 + at(2) as u32 + at(3) as u32 + l.iter().map(|&x| x as u32).sum::<u32>() + 4) >> 3) as u8;
            b = [[v; 4]; 4];
        }
    }
    b
}

/// Adds a residue to the 4x4 block at (x, y).
fn add_residue(p: &mut Plane, x: usize, y: usize, res: &[i32; 16]) {
    for r in 0..4 {
        for c in 0..4 {
            let v = p.at((x + c) as isize, (y + r) as isize) as i32 + res[r * 4 + c];
            p.set(x + c, y + r, clamp255(v));
        }
    }
}

// ---- the loop filter (15)

fn c8(v: i32) -> i32 {
    v.clamp(-128, 127)
}

fn u2s(v: u8) -> i32 {
    v as i32 - 128
}

fn s2u(v: i32) -> u8 {
    (c8(v) + 128) as u8
}

/// The thresholds of one level (15.4).
#[derive(Clone, Copy)]
struct Limits {
    interior: i32,
    hev: i32,
    mb_edge: i32,
    sub_edge: i32,
}

fn limits(level: i32, sharpness: i32) -> Limits {
    let mut interior = level;
    if sharpness > 0 {
        interior >>= if sharpness > 4 { 2 } else { 1 };
        interior = interior.min(9 - sharpness);
    }
    let interior = interior.max(1);
    // (Key frames only, for now.)
    let hev = if level >= 40 { 2 } else if level >= 15 { 1 } else { 0 };
    Limits { interior, hev, mb_edge: (level + 2) * 2 + interior, sub_edge: level * 2 + interior }
}

/// Eight pixels across an edge, as places in a plane: p3 p2 p1 p0 | q0 q1 q2 q3.
fn segment(p: &Plane, at: &[usize; 8]) -> [i32; 8] {
    at.map(|i| u2s(p.px.get(i).copied().unwrap_or(0)))
}

fn put(p: &mut Plane, i: usize, v: i32) {
    if let Some(x) = p.px.get_mut(i) {
        *x = s2u(v);
    }
}

fn common_adjust(p: &mut Plane, at: &[usize; 8], s: &[i32; 8], outer: bool) -> i32 {
    let (p1, p0, q0, q1) = (s[2], s[3], s[4], s[5]);
    let a = c8(if outer { c8(p1 - q1) } else { 0 } + 3 * (q0 - p0));
    let b = c8(a + 3) >> 3;
    let a = c8(a + 4) >> 3;
    put(p, at[4], q0 - a);
    put(p, at[3], p0 + b);
    a
}

fn filter_yes(s: &[i32; 8], interior: i32, edge: i32) -> bool {
    let [p3, p2, p1, p0, q0, q1, q2, q3] = *s;
    (p0 - q0).abs() * 2 + (p1 - q1).abs() / 2 <= edge
        && (p3 - p2).abs() <= interior
        && (p2 - p1).abs() <= interior
        && (p1 - p0).abs() <= interior
        && (q3 - q2).abs() <= interior
        && (q2 - q1).abs() <= interior
        && (q1 - q0).abs() <= interior
}

fn hev(s: &[i32; 8], threshold: i32) -> bool {
    (s[2] - s[3]).abs() > threshold || (s[5] - s[4]).abs() > threshold
}

#[derive(Clone, Copy, PartialEq)]
enum Edge {
    Simple,
    Macroblock,
    Subblock,
}

/// Filters `len` segments across an edge: the first at `start`, the next ones `along` further, the pixels of one
/// segment `across` apart (the edge lies between the 4th and the 5th).
fn filter_edge(p: &mut Plane, start: usize, along: usize, across: usize, len: usize, kind: Edge, l: &Limits) {
    for i in 0..len {
        let base = start + i * along;
        let Some(first) = base.checked_sub(4 * across) else { continue };
        let at: [usize; 8] = core::array::from_fn(|k| first + k * across);
        let s = segment(p, &at);
        match kind {
            Edge::Simple => {
                if (s[3] - s[4]).abs() * 2 + (s[2] - s[5]).abs() / 2 <= l.mb_edge {
                    common_adjust(p, &at, &s, true);
                }
            }
            Edge::Macroblock => {
                if !filter_yes(&s, l.interior, l.mb_edge) {
                    continue;
                }
                if hev(&s, l.hev) {
                    common_adjust(p, &at, &s, true);
                } else {
                    let [_, p2, p1, p0, q0, q1, q2, _] = s;
                    let w = c8(c8(p1 - q1) + 3 * (q0 - p0));
                    let a = c8((27 * w + 63) >> 7);
                    put(p, at[4], q0 - a);
                    put(p, at[3], p0 + a);
                    let a = c8((18 * w + 63) >> 7);
                    put(p, at[5], q1 - a);
                    put(p, at[2], p1 + a);
                    let a = c8((9 * w + 63) >> 7);
                    put(p, at[6], q2 - a);
                    put(p, at[1], p2 + a);
                }
            }
            Edge::Subblock => {
                if !filter_yes(&s, l.interior, l.sub_edge) {
                    continue;
                }
                let hv = hev(&s, l.hev);
                let a = (common_adjust(p, &at, &s, hv) + 1) >> 1;
                if !hv {
                    put(p, at[5], s[5] - a);
                    put(p, at[2], s[2] + a);
                }
            }
        }
    }
}

/// The loop filter of one macroblock of one plane (15.1): `n` = 16 for luma, 8 for chroma.
fn filter_macroblock(p: &mut Plane, mx: usize, my: usize, n: usize, f: Filtered, simple: bool, l: &Limits) {
    let (x0, y0, w) = (mx * n, my * n, p.w);
    let corner = y0 * w + x0;
    let (mb, sub) = if simple { (Edge::Simple, Edge::Simple) } else { (Edge::Macroblock, Edge::Subblock) };
    let sub_limits = Limits { mb_edge: l.sub_edge, ..*l };
    let inner = (4..n).step_by(4);
    if mx > 0 {
        filter_edge(p, corner, w, 1, n, mb, l);
    }
    if f.inner {
        for x in inner.clone() {
            filter_edge(p, corner + x, w, 1, n, sub, if simple { &sub_limits } else { l });
        }
    }
    if my > 0 {
        filter_edge(p, corner, 1, w, n, mb, l);
    }
    if f.inner {
        for y in inner {
            filter_edge(p, corner + y * w, 1, w, n, sub, if simple { &sub_limits } else { l });
        }
    }
}

/// The frame header fields that the macroblocks need.
struct Header {
    segmentation: bool,
    update_map: bool,
    segment_probs: [u8; 3],
    simple: bool,
    level: i32,
    sharpness: i32,
    lf_deltas: bool,
    q: [i32; 6],
    skip_prob: Option<u8>,
}

impl Decoder {
    pub fn new() -> Decoder {
        Decoder { probs: COEFF_PROBS, segments: Vec::new(), segment_quant: [0; 4], segment_filter: [0; 4], segment_absolute: false, ref_deltas: [0; 4], mode_deltas: [0; 4], size: (0, 0) }
    }

    /// Decodes one frame (the bytes of one WebM / IVF frame).
    pub fn decode(&mut self, data: &[u8]) -> Result<Frame, Error> {
        let tag = data.get(..3).ok_or(Error::Broken)?;
        let key = tag[0] & 1 == 0;
        if key && data.len() < 10 {
            return Err(Error::Broken);
        }
        let tag = tag[0] as u32 | (tag[1] as u32) << 8 | (tag[2] as u32) << 16;
        if !key {
            return Err(Error::InterFrame);
        }
        let show = tag >> 4 & 1 == 1;
        let first_size = (tag >> 5) as usize;
        if data.get(3..6) != Some(&[0x9d, 0x01, 0x2a]) {
            return Err(Error::Broken);
        }
        let dim = |i: usize| (data[i] as usize | (data[i + 1] as usize) << 8) & 0x3fff;
        let (width, height) = (dim(6), dim(8));
        if width == 0 || height == 0 {
            return Err(Error::Broken);
        }
        if (width as u64) * (height as u64) > MAX_PIXELS {
            return Err(Error::TooBig);
        }
        let first = data.get(10..10usize.saturating_add(first_size).min(data.len())).ok_or(Error::Broken)?;
        let rest = data.get(10 + first.len()..).unwrap_or(&[]);
        let (mbw, mbh) = (width.div_ceil(16), height.div_ceil(16));
        if self.size != (width, height) {
            self.segments = vec![0; mbw * mbh];
            self.size = (width, height);
        }
        // A key frame starts again from the defaults (13.4, 9.3, 9.4).
        self.probs = COEFF_PROBS;
        self.segment_quant = [0; 4];
        self.segment_filter = [0; 4];
        self.segment_absolute = false;
        self.ref_deltas = [0; 4];
        self.mode_deltas = [0; 4];

        let mut d = Bools::new(first);
        let _colour_space = d.flag();
        let _clamping = d.flag();
        let segmentation = d.flag();
        let (mut update_map, mut segment_probs) = (false, [255u8; 3]);
        if segmentation {
            update_map = d.flag();
            if d.flag() {
                self.segment_absolute = d.flag();
                for q in self.segment_quant.iter_mut() {
                    *q = d.maybe(7);
                }
                for f in self.segment_filter.iter_mut() {
                    *f = d.maybe(6);
                }
            }
            if update_map {
                for p in segment_probs.iter_mut() {
                    *p = if d.flag() { d.literal(8) as u8 } else { 255 };
                }
            }
        }
        let simple = d.flag();
        let level = d.literal(6) as i32;
        let sharpness = d.literal(3) as i32;
        let lf_deltas = d.flag();
        if lf_deltas && d.flag() {
            for r in self.ref_deltas.iter_mut() {
                if d.flag() {
                    *r = d.signed(6);
                }
            }
            for m in self.mode_deltas.iter_mut() {
                if d.flag() {
                    *m = d.signed(6);
                }
            }
        }
        let partitions = 1usize << d.literal(2);
        let base = d.literal(7) as i32;
        let deltas = [d.maybe(4), d.maybe(4), d.maybe(4), d.maybe(4), d.maybe(4)];
        let q = [base, deltas[0], deltas[1], deltas[2], deltas[3], deltas[4]];
        let _refresh_entropy = d.flag();
        for i in 0..1056 {
            if d.bool(COEFF_UPDATE_PROBS[i]) {
                self.probs[i] = d.literal(8) as u8;
            }
        }
        let skip_prob = if d.flag() { Some(d.literal(8) as u8) } else { None };
        let header = Header { segmentation, update_map, segment_probs, simple, level, sharpness, lf_deltas, q, skip_prob };

        // The token partitions (9.5): their sizes, 3 bytes each, then the partitions themselves.
        let sizes_len = 3 * (partitions - 1);
        let mut parts = Vec::with_capacity(partitions);
        let mut at = sizes_len.min(rest.len());
        for i in 0..partitions {
            let len = if i + 1 < partitions {
                rest.get(3 * i..3 * i + 3).map_or(0, |s| s[0] as usize | (s[1] as usize) << 8 | (s[2] as usize) << 16)
            } else {
                rest.len().saturating_sub(at)
            };
            let end = at.saturating_add(len).min(rest.len());
            parts.push(Bools::new(&rest[at.min(end)..end]));
            at = end;
        }
        self.frame(&header, &mut d, &mut parts, width, height, show)
    }

    fn frame(&mut self, h: &Header, d: &mut Bools, parts: &mut [Bools], width: usize, height: usize, show: bool) -> Result<Frame, Error> {
        let (mbw, mbh) = (width.div_ceil(16), height.div_ceil(16));
        let mut y = Plane::new(mbw * 16, mbh * 16);
        let mut u = Plane::new(mbw * 8, mbh * 8);
        let mut v = Plane::new(mbw * 8, mbh * 8);
        let mut filtered = vec![Filtered::default(); mbw * mbh];
        // Which neighbours had coefficients (13.3): Y ×4, U ×2, V ×2, Y2, above (per column) and left.
        let mut above_nz = vec![[false; 9]; mbw];
        // The subblock modes above (per column ×4) and to the left, for the contexts of B_PRED (11.3).
        let mut above_modes = vec![B_DC; mbw * 4];
        let factors: Vec<[Factors; 3]> = (0..4).map(|s| self.factors(h, s)).collect();
        for my in 0..mbh {
            let mut left_nz = [false; 9];
            let mut left_modes = [B_DC; 4];
            let tokens = &mut parts[my % parts.len()];
            for mx in 0..mbw {
                let n = my * mbw + mx;
                if h.update_map {
                    if let Some(s) = self.segments.get_mut(n) {
                        *s = d.tree(&SEGMENT_TREE, &h.segment_probs) as u8;
                    }
                }
                let segment = if h.segmentation { self.segments.get(n).copied().unwrap_or(0) as usize & 3 } else { 0 };
                let skip = h.skip_prob.is_some_and(|p| d.bool(p));
                let ymode = d.tree(&KF_YMODE_TREE, &KF_YMODE_PROBS) as i8;
                let mut bmodes = [B_DC; 16];
                if ymode == B_PRED {
                    for i in 0..16 {
                        let a = if i < 4 { above_modes[mx * 4 + i] } else { bmodes[i - 4] };
                        let l = if i % 4 == 0 { left_modes[i / 4] } else { bmodes[i - 1] };
                        let at = (a as usize * 10 + l as usize) * 9;
                        bmodes[i] = d.tree(&BMODE_TREE, &KF_BMODE_PROBS[at..at + 9]) as i8;
                    }
                } else {
                    bmodes = [[B_DC, B_VE, B_HE, B_TM][ymode as usize & 3]; 16];
                }
                for i in 0..4 {
                    above_modes[mx * 4 + i] = bmodes[12 + i];
                    left_modes[i] = bmodes[i * 4 + 3];
                }
                let uvmode = d.tree(&UV_MODE_TREE, &KF_UV_MODE_PROBS) as i8;

                // The coefficients (13), dequantized (14.1).
                let has_y2 = ymode != B_PRED;
                let f = &factors[segment];
                let mut coeffs = [[0i32; 16]; 25];
                let mut any = false;
                let above = &mut above_nz[mx];
                if skip {
                    for k in 0..8 {
                        above[k] = false;
                        left_nz[k] = false;
                    }
                    if has_y2 {
                        above[8] = false;
                        left_nz[8] = false;
                    }
                } else {
                    if has_y2 {
                        let ctx = above[8] as usize + left_nz[8] as usize;
                        let nz = read_block(tokens, &self.probs, 1, ctx, 0, &mut coeffs[24], f[1]);
                        above[8] = nz;
                        left_nz[8] = nz;
                        any |= nz;
                    }
                    let (typ, first) = if has_y2 { (0, 1) } else { (3, 0) };
                    for b in 0..16 {
                        let (ax, ly) = (b % 4, b / 4);
                        let ctx = above[ax] as usize + left_nz[ly] as usize;
                        let nz = read_block(tokens, &self.probs, typ, ctx, first, &mut coeffs[b], f[0]);
                        above[ax] = nz;
                        left_nz[ly] = nz;
                        any |= nz;
                    }
                    for b in 16..24 {
                        let (ax, ly) = if b < 20 { (4 + (b - 16) % 2, 4 + (b - 16) / 2) } else { (6 + (b - 20) % 2, 6 + (b - 20) / 2) };
                        let ctx = above[ax] as usize + left_nz[ly] as usize;
                        let nz = read_block(tokens, &self.probs, 2, ctx, 0, &mut coeffs[b], f[2]);
                        above[ax] = nz;
                        left_nz[ly] = nz;
                        any |= nz;
                    }
                }
                if has_y2 && any {
                    let dc = iwht(&coeffs[24]);
                    for b in 0..16 {
                        coeffs[b][0] = dc[b];
                    }
                }

                // Prediction and residue (12, 14).
                let (x0, y0) = (mx * 16, my * 16);
                if ymode == B_PRED {
                    for b in 0..16 {
                        let (bx, by) = (x0 + (b % 4) * 4, y0 + (b / 4) * 4);
                        let (xi, yi) = (bx as isize, by as isize);
                        let mut a = [0u8; 9];
                        a[0] = y.at(xi - 1, yi - 1);
                        for i in 0..4 {
                            a[1 + i] = y.at(xi + i as isize, yi - 1);
                        }
                        // Above and to the right: for the right column of the macroblock, those above its corner (12.3).
                        let right_x = if b % 4 == 3 { (x0 + 16) as isize } else { xi + 4 };
                        let right_y = if b % 4 == 3 { y0 as isize - 1 } else { yi - 1 };
                        for i in 0..4 {
                            a[5 + i] = if right_y < 0 {
                                127
                            } else if b % 4 == 3 && mx + 1 == mbw {
                                y.at(x0 as isize + 15, right_y)
                            } else {
                                y.at(right_x + i as isize, right_y)
                            };
                        }
                        let l: [u8; 4] = core::array::from_fn(|i| y.at(xi - 1, yi + i as isize));
                        let pred = predict_sub(&a, &l, bmodes[b]);
                        for r in 0..4 {
                            for c in 0..4 {
                                y.set(bx + c, by + r, pred[r][c]);
                            }
                        }
                        if any {
                            add_residue(&mut y, bx, by, &idct(&coeffs[b]));
                        }
                    }
                } else {
                    predict_block(&mut y, x0, y0, 16, ymode);
                    if any {
                        for b in 0..16 {
                            add_residue(&mut y, x0 + (b % 4) * 4, y0 + (b / 4) * 4, &idct(&coeffs[b]));
                        }
                    }
                }
                for (plane, first) in [(&mut u, 16), (&mut v, 20)] {
                    predict_block(plane, mx * 8, my * 8, 8, uvmode);
                    if any {
                        for b in 0..4 {
                            add_residue(plane, mx * 8 + (b % 2) * 4, my * 8 + (b / 2) * 4, &idct(&coeffs[first + b]));
                        }
                    }
                }
                filtered[n] = Filtered { level: self.filter_level(h, segment, ymode == B_PRED) as u8, inner: ymode == B_PRED || any };
            }
        }
        if h.level > 0 {
            for my in 0..mbh {
                for mx in 0..mbw {
                    let f = filtered[my * mbw + mx];
                    if f.level == 0 {
                        continue;
                    }
                    let l = limits(f.level as i32, h.sharpness);
                    filter_macroblock(&mut y, mx, my, 16, f, h.simple, &l);
                    if !h.simple {
                        filter_macroblock(&mut u, mx, my, 8, f, false, &l);
                        filter_macroblock(&mut v, mx, my, 8, f, false, &l);
                    }
                }
            }
        }
        let (cw, ch) = (width.div_ceil(2), height.div_ceil(2));
        Ok(Frame {
            width,
            height,
            y: y.crop(width, height),
            u: u.crop(cw, ch),
            v: v.crop(cw, ch),
            show,
            simple_filter: h.simple,
            filter_level: h.level as u8,
            sharpness: h.sharpness as u8,
            partitions: parts.len() as u8,
            segmented: h.segmentation,
        })
    }

    /// The dequantization factors of a segment: Y, Y2, chroma (9.6, 14.1).
    fn factors(&self, h: &Header, segment: usize) -> [Factors; 3] {
        let mut q = h.q[0];
        if h.segmentation {
            q = if self.segment_absolute { self.segment_quant[segment] } else { q + self.segment_quant[segment] };
        }
        let q = q.clamp(0, 127);
        let at = |delta: i32| (q + delta).clamp(0, 127) as usize;
        // [y dc, y ac], [y2 dc, y2 ac], [uv dc, uv ac], each from its own index.
        let y = [Factors::of(at(h.q[1])).y1[0], Factors::of(at(0)).y1[1]];
        let y2 = [Factors::of(at(h.q[2])).y2[0], Factors::of(at(h.q[3])).y2[1]];
        let uv = [Factors::of(at(h.q[4])).uv[0], Factors::of(at(h.q[5])).uv[1]];
        [Factors { y1: y, y2: y, uv: y }, Factors { y1: y2, y2, uv: y2 }, Factors { y1: uv, y2: uv, uv }]
    }

    /// The loop filter level of a macroblock (9.3, 9.4, 15): the frame's, the segment's, then the deltas of the
    /// reference (intra) and of the mode (B_PRED).
    fn filter_level(&self, h: &Header, segment: usize, bpred: bool) -> i32 {
        let mut level = h.level;
        if h.segmentation {
            level = if self.segment_absolute { self.segment_filter[segment] } else { level + self.segment_filter[segment] };
            level = level.clamp(0, 63);
        }
        if h.lf_deltas {
            level += self.ref_deltas[0];
            if bpred {
                level += self.mode_deltas[0];
            }
            level = level.clamp(0, 63);
        }
        level
    }
}

/// Reads the tokens of one block (13.2, 13.3) into `out` (raster order), dequantized with `q` = [DC, AC]. `true` = it
/// had something besides the end of the block.
fn read_block(d: &mut Bools, probs: &[u8; 1056], typ: usize, ctx: usize, first: usize, out: &mut [i32; 16], f: Factors) -> bool {
    let q = f.y1;
    let mut ctx = ctx;
    let mut i = first;
    let mut after_zero = false;
    let mut any = false;
    while i < 16 {
        let at = ((typ * 8 + BANDS[i]) * 3 + ctx) * 11;
        let p = &probs[at..at + 11];
        // (After a zero the end of the block cannot come: the tree is read from its second node.)
        let token = d.tree_from(&COEFF_TREE, p, if after_zero { 2 } else { 0 });
        if token == EOB {
            break;
        }
        any = true;
        let value = match token {
            0 => 0,
            1..=4 => token as i32,
            _ => {
                let cat = token - 5;
                let extra = CAT_PROBS[cat].iter().fold(0i32, |v, &p| (v << 1) | d.bool(p) as i32);
                CAT_BASE[cat] + extra
            }
        };
        let value = if value != 0 && d.flag() { -value } else { value };
        let factor = if i == 0 { q[0] } else { q[1] };
        out[ZIGZAG[i]] = (value * factor) as i16 as i32;
        ctx = match value.abs() {
            0 => 0,
            1 => 1,
            _ => 2,
        };
        after_zero = value == 0;
        i += 1;
    }
    any
}
