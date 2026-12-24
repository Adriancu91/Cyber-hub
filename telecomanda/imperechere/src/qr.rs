//! The square to scan: ISO/IEC 18004 ("QR Code"), written from the standard. Only what is needed here: bytes, sizes
//! 1 to 9 (21 to 53 little squares on a side), error correction level M (about 15 % may be unreadable), at most 180 bytes.

use alloc::vec;
use alloc::vec::Vec;

/// The most bytes that fit.
pub const MAX: usize = 180;
/// The white frame that the standard asks for around it, in little squares.
pub const QUIET: usize = 4;

/// For sizes 1 to 9 at level M (tables 1, 7 and 9 of the standard): all the bytes, the correction bytes of a block, blocks.
const SIZES: [(usize, usize, usize); 9] =
    [(26, 10, 1), (44, 16, 1), (70, 26, 1), (100, 18, 2), (134, 24, 2), (172, 16, 4), (196, 18, 4), (242, 22, 4), (292, 22, 5)];

pub struct Qr {
    side: usize,
    dark: Vec<bool>,
    /// Belongs to the pattern, not to the data.
    fixed: Vec<bool>,
}

impl Qr {
    /// `None` = too long.
    pub fn new(text: &[u8]) -> Option<Qr> {
        // 4 bits "bytes follow", 8 bits how many, the bytes.
        let (i, &(all, ec, blocks)) = SIZES.iter().enumerate().find(|(_, (all, ec, blocks))| text.len() + 2 <= all - ec * blocks)?;
        let version = i + 1;
        let mut data = Vec::with_capacity(all);
        let len = text.len() as u8;
        data.push(0x40 | len >> 4);
        let mut half = len << 4;
        for &b in text {
            data.push(half | b >> 4);
            half = b << 4;
        }
        data.push(half); // the last 4 bits, and the 4 zeros that end the text
        for pad in [0xEC, 0x11].into_iter().cycle().take(all - ec * blocks - data.len()) {
            data.push(pad);
        }

        let mut q = Qr { side: 17 + 4 * version, dark: vec![], fixed: vec![] };
        q.dark = vec![false; q.side * q.side];
        q.fixed = q.dark.clone();
        q.patterns(version);
        q.data(&interleave(&data, ec, blocks));
        // The mask with the fewest places that could mislead a reader.
        let mask = (0..8).min_by_key(|&m| {
            q.mask(m);
            q.format(m);
            let p = q.penalty();
            q.mask(m);
            p
        })?;
        q.mask(mask);
        q.format(mask);
        Some(q)
    }

    /// Little squares on a side, without the white frame.
    pub fn side(&self) -> usize {
        self.side
    }

    /// Is the little square at column `x`, row `y` dark? Outside = the white frame.
    pub fn dark(&self, x: usize, y: usize) -> bool {
        x < self.side && y < self.side && self.dark[y * self.side + x]
    }

    fn set(&mut self, x: usize, y: usize, dark: bool) {
        self.dark[y * self.side + x] = dark;
        self.fixed[y * self.side + x] = true;
    }

    fn patterns(&mut self, version: usize) {
        let n = self.side;
        // The three large eyes with their white border.
        for (cx, cy) in [(3, 3), (n - 4, 3), (3, n - 4)] {
            for y in 0..n {
                for x in 0..n {
                    let d = x.abs_diff(cx).max(y.abs_diff(cy));
                    if d <= 4 {
                        self.set(x, y, d != 2 && d != 4);
                    }
                }
            }
        }
        // The dotted lines between them.
        for i in 8..n - 8 {
            self.set(i, 6, i % 2 == 0);
            self.set(6, i, i % 2 == 0);
        }
        // The small eyes: centres at 6, at the far edge, and for sizes 7 to 9 one between them.
        if version > 1 {
            let last = n - 7;
            let mut at = vec![6, last];
            if version >= 7 {
                at.insert(1, (6 + last) / 2);
            }
            for &cy in &at {
                for &cx in &at {
                    if (cx, cy) == (6, 6) || (cx, cy) == (6, last) || (cx, cy) == (last, 6) {
                        continue; // a large eye is there
                    }
                    for y in cy - 2..=cy + 2 {
                        for x in cx - 2..=cx + 2 {
                            self.set(x, y, x.abs_diff(cx).max(y.abs_diff(cy)) != 1);
                        }
                    }
                }
            }
        }
        if version >= 7 {
            let bits = (version as u32) << 12 | rest(version as u32, 0x1F25, 12);
            for i in 0..18 {
                let (a, b, on) = (i / 3, n - 11 + i % 3, bits >> i & 1 == 1);
                self.set(a, b, on);
                self.set(b, a, on);
            }
        }
        self.format(0); // takes the place; the true one comes with the mask
    }

    /// Level M and the mask, twice, and the one square that is always dark.
    fn format(&mut self, mask: u32) {
        let n = self.side;
        let bits = (mask << 10 | rest(mask, 0x537, 10)) ^ 0x5412;
        for i in 0..15 {
            let on = bits >> i & 1 == 1;
            let (x, y) = match i {
                0..=5 => (8, i),
                6 | 7 => (8, i + 1),
                8 => (7, 8),
                _ => (14 - i, 8),
            };
            self.set(x, y, on);
            let (x, y) = if i < 8 { (n - 1 - i, 8) } else { (8, n - 15 + i) };
            self.set(x, y, on);
        }
        self.set(8, n - 8, true);
    }

    /// In columns two wide, from the right, up and down in turn; the column of the dotted line is jumped over.
    fn data(&mut self, bytes: &[u8]) {
        let n = self.side;
        let mut bits = bytes.iter().flat_map(|b| (0..8).rev().map(move |i| b >> i & 1 == 1));
        let mut up = true;
        let mut right = n - 1;
        while right > 0 {
            if right == 6 {
                right -= 1;
            }
            for i in 0..n {
                let y = if up { n - 1 - i } else { i };
                for x in [right, right - 1] {
                    if !self.fixed[y * n + x] {
                        self.dark[y * n + x] = bits.next().unwrap_or(false); // a few places stay over
                    }
                }
            }
            up = !up;
            right = right.saturating_sub(2);
        }
    }

    fn mask(&mut self, mask: u32) {
        for y in 0..self.side {
            for x in 0..self.side {
                let turn = match mask {
                    0 => (x + y) % 2 == 0,
                    1 => y % 2 == 0,
                    2 => x % 3 == 0,
                    3 => (x + y) % 3 == 0,
                    4 => (y / 2 + x / 3) % 2 == 0,
                    5 => x * y % 2 + x * y % 3 == 0,
                    6 => (x * y % 2 + x * y % 3) % 2 == 0,
                    _ => ((x + y) % 2 + x * y % 3) % 2 == 0,
                };
                let at = y * self.side + x;
                self.dark[at] ^= turn && !self.fixed[at];
            }
        }
    }

    fn penalty(&self) -> usize {
        let n = self.side;
        let mut sum = 0;
        for turned in [false, true] {
            let at = |i: usize, j: usize| if turned { self.dark(i, j) } else { self.dark(j, i) };
            for i in 0..n {
                // Five or more of one colour in a row.
                let mut run = 1;
                for j in 1..=n {
                    if j < n && at(i, j) == at(i, j - 1) {
                        run += 1;
                    } else {
                        sum += if run >= 5 { run - 2 } else { 0 };
                        run = 1;
                    }
                }
                // What looks like a large eye, with white beside it.
                for j in 0..=n - 7 {
                    let eye = [true, false, true, true, true, false, true].iter().enumerate().all(|(k, &d)| at(i, j + k) == d);
                    if eye && ((1..=4).all(|k| j < k || !at(i, j - k)) || (7..11).all(|k| j + k >= n || !at(i, j + k))) {
                        sum += 40;
                    }
                }
            }
        }
        // Squares of 2 x 2 of one colour.
        for y in 1..n {
            for x in 1..n {
                let c = self.dark(x, y);
                sum += if c == self.dark(x - 1, y) && c == self.dark(x, y - 1) && c == self.dark(x - 1, y - 1) { 3 } else { 0 };
            }
        }
        // How far from half dark, in steps of 5 %.
        let dark = self.dark.iter().filter(|&&d| d).count();
        sum + (dark * 20).abs_diff(n * n * 10) / (n * n) * 10
    }
}

/// The rest of `v * x^degree` divided by `by`, all of them polynomials over two elements (the BCH codes of the standard).
fn rest(v: u32, by: u32, degree: u32) -> u32 {
    let mut r = v << degree;
    for i in (degree..degree + 6).rev() {
        if r >> i & 1 == 1 {
            r ^= by << (i - degree);
        }
    }
    r
}

/// In the field of 256 elements with x^8 + x^4 + x^3 + x^2 + 1.
fn times(a: u8, b: u8) -> u8 {
    let (mut a, mut out) = (u32::from(a), 0);
    for i in 0..8 {
        if b >> i & 1 == 1 {
            out ^= a;
        }
        a <<= 1;
        if a & 0x100 != 0 {
            a ^= 0x11D;
        }
    }
    out as u8
}

/// The Reed-Solomon bytes of one block: the rest of its division by (x - 1)(x - 2)(x - 4)…
fn correction(data: &[u8], n: usize) -> Vec<u8> {
    let mut by = vec![0u8; n]; // without the first 1; the highest power first
    by[n - 1] = 1;
    let mut root = 1;
    for _ in 0..n {
        for i in 0..n {
            by[i] = times(by[i], root) ^ by.get(i + 1).copied().unwrap_or(0);
        }
        root = times(root, 2);
    }
    let mut r = vec![0u8; n];
    for &b in data {
        let lead = b ^ r[0];
        r.rotate_left(1);
        r[n - 1] = 0;
        r.iter_mut().zip(&by).for_each(|(r, &g)| *r ^= times(g, lead));
    }
    r
}

/// Cuts the data into blocks (the longer ones last), then writes a byte of each in turn, the correction after the data.
fn interleave(data: &[u8], ec: usize, blocks: usize) -> Vec<u8> {
    let (short, longer) = (data.len() / blocks, data.len() % blocks);
    let mut parts = Vec::new();
    let mut at = 0;
    for b in 0..blocks {
        let len = short + usize::from(b >= blocks - longer);
        parts.push(&data[at..at + len]);
        at += len;
    }
    let fixes: Vec<Vec<u8>> = parts.iter().map(|p| correction(p, ec)).collect();
    let mut out = Vec::new();
    for i in 0..=short {
        out.extend(parts.iter().filter_map(|p| p.get(i)));
    }
    for i in 0..ec {
        out.extend(fixes.iter().map(|f| f[i]));
    }
    out
}
