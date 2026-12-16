//! Films and sounds: what a file says about itself (how long, how wide), without decoding any picture or sound. MP4
//! (ISO 14496-12), WebM (Matroska, RFC 9559), Ogg (RFC 3533), MP3 (ISO 11172-3), AAC in ADTS, FLAC (RFC 9639), WAV.
//! Also which types of files a page engine may say it plays. The playing itself is the page engine's ([`Pagina::media_state`]).
//!
//! [`Pagina::media_state`]: crate::Pagina::media_state

use alloc::string::String;
use alloc::vec::Vec;

/// A film or a sound that can be played.
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Media {
    /// Seconds.
    pub duration: f64,
    /// In CSS pixels; 0 = only sound.
    pub width: u32,
    pub height: u32,
    pub audio: bool,
    pub video: bool,
}

/// Where a film is: told to the page engine each time it changes ([`crate::Pagina::media_state`]).
#[derive(Clone, Debug, Default, PartialEq)]
pub struct Playing {
    pub playing: bool,
    /// Seconds from the beginning.
    pub at: f64,
    /// 1 = as fast as it was made.
    pub rate: f64,
    /// 0 to 1; 0 also when the page has silenced it.
    pub volume: f64,
}

fn be(b: &[u8], at: usize, n: usize) -> Option<u64> {
    Some(b.get(at..at.checked_add(n)?)?.iter().fold(0, |a, &x| a << 8 | x as u64))
}
fn le(b: &[u8], at: usize, n: usize) -> Option<u64> {
    Some(b.get(at..at.checked_add(n)?)?.iter().rev().fold(0, |a, &x| a << 8 | x as u64))
}

/// What the file is, or `None` if it is none of those we know (or it is broken).
pub fn read(file: &[u8]) -> Option<Media> {
    let m = match file {
        [_, _, _, _, b'f', b't', b'y', b'p', ..] | [_, _, _, _, b's', b't', b'y', b'p', ..] | [_, _, _, _, b'm', b'o', b'o', b'v', ..] => mp4(file),
        [0x1A, 0x45, 0xDF, 0xA3, ..] => webm(file),
        [b'O', b'g', b'g', b'S', ..] => ogg(file),
        [b'f', b'L', b'a', b'C', ..] => flac(file),
        [b'R', b'I', b'F', b'F', _, _, _, _, b'W', b'A', b'V', b'E', ..] => wav(file),
        _ => frames(file),
    }?;
    (m.duration.is_finite() && m.duration >= 0.0 && (m.audio || m.video)).then_some(m)
}

/// The boxes of an MP4 file inside `b`: (name, content).
fn boxes(b: &[u8]) -> impl Iterator<Item = (&[u8], &[u8])> {
    let mut at = 0usize;
    core::iter::from_fn(move || {
        let (size, name) = (be(b, at, 4)?, b.get(at + 4..at + 8)?);
        let (head, size) = match size {
            0 => (8, b.len() - at),
            1 => (16, usize::try_from(be(b, at + 8, 8)?).ok()?),
            n => (8, n as usize),
        };
        if size < head {
            return None;
        }
        let end = at.checked_add(size)?.min(b.len());
        let inside = b.get(at + head..end)?;
        at = end;
        Some((name, inside))
    })
}
fn mp4(b: &[u8]) -> Option<Media> {
    let mut m = Media::default();
    let (mut whole, mut scale) = (0.0f64, 0.0f64);
    // For films cut in pieces: each track's scale and usual sample length.
    let mut tracks: Vec<(u64, f64, u64)> = Vec::new();
    let mut usual: Vec<(u64, u64)> = Vec::new();
    let mut pieces = 0.0f64;
    let wide = |b: &[u8], short: usize, long: usize| if b.first() == Some(&1) { be(b, long, 8) } else { be(b, short, 4) };
    for (name, x) in boxes(b) {
        match name {
            b"moov" => {
                for (name, x) in boxes(x) {
                    match name {
                        b"mvhd" => {
                            scale = be(x, if x.first() == Some(&1) { 20 } else { 12 }, 4)? as f64;
                            let d = wide(x, 16, 24)?;
                            whole = if d == u32::MAX as u64 || d == u64::MAX { 0.0 } else { d as f64 };
                        }
                        b"trak" => {
                            let (mut id, mut w, mut h, mut kind, mut ticks) = (0, 0, 0, [0u8; 4], 0.0);
                            for (name, x) in boxes(x) {
                                match name {
                                    b"tkhd" => {
                                        let long = x.first() == Some(&1);
                                        id = be(x, if long { 20 } else { 12 }, 4).unwrap_or(0);
                                        let at = if long { 88 } else { 76 };
                                        // A film made standing up: its matrix turns it by a quarter.
                                        let turned = be(x, at - 36, 4) == Some(0) && be(x, at - 32, 4) != Some(0);
                                        (w, h) = (be(x, at, 4).unwrap_or(0) >> 16, be(x, at + 4, 4).unwrap_or(0) >> 16);
                                        if turned {
                                            (w, h) = (h, w);
                                        }
                                    }
                                    b"mdia" => {
                                        for (name, x) in boxes(x) {
                                            match name {
                                                b"hdlr" => kind.copy_from_slice(x.get(8..12)?),
                                                b"mdhd" => ticks = be(x, if x.first() == Some(&1) { 20 } else { 12 }, 4).unwrap_or(0) as f64,
                                                _ => {}
                                            }
                                        }
                                    }
                                    _ => {}
                                }
                            }
                            match &kind {
                                b"vide" => {
                                    m.video = true;
                                    (m.width, m.height) = (w as u32, h as u32);
                                }
                                b"soun" => m.audio = true,
                                _ => {}
                            }
                            tracks.push((id, ticks, 0));
                        }
                        b"mvex" => {
                            for (name, x) in boxes(x) {
                                match name {
                                    b"mehd" => whole = wide(x, 4, 4).unwrap_or(0) as f64,
                                    b"trex" => usual.push((be(x, 4, 4).unwrap_or(0), be(x, 12, 4).unwrap_or(0))),
                                    _ => {}
                                }
                            }
                        }
                        _ => {}
                    }
                }
            }
            b"moof" => {
                for (_, x) in boxes(x).filter(|x| x.0 == b"traf") {
                    let (mut id, mut each, mut at) = (0, 0, None);
                    for (name, x) in boxes(x) {
                        let flags = be(x, 1, 3).unwrap_or(0);
                        match name {
                            b"tfhd" => {
                                id = be(x, 4, 4).unwrap_or(0);
                                each = usual.iter().find(|u| u.0 == id).map_or(0, |u| u.1);
                                let skip = 8 + if flags & 1 != 0 { 8 } else { 0 } + if flags & 2 != 0 { 4 } else { 0 };
                                if flags & 8 != 0 {
                                    each = be(x, skip, 4).unwrap_or(0);
                                }
                            }
                            b"tfdt" => at = wide(x, 4, 4),
                            b"trun" => {
                                let n = be(x, 4, 4).unwrap_or(0);
                                let step: usize = [0x100, 0x200, 0x400, 0x800].iter().filter(|&&f| flags & f != 0).count() * 4;
                                let first = 8 + if flags & 1 != 0 { 4 } else { 0 } + if flags & 4 != 0 { 4 } else { 0 };
                                let mut long = 0u64;
                                if flags & 0x100 != 0 {
                                    for i in 0..n as usize {
                                        let Some(d) = i.checked_mul(step).and_then(|i| be(x, first + i, 4)) else { break };
                                        long = long.saturating_add(d);
                                    }
                                } else {
                                    long = n.saturating_mul(each);
                                }
                                if let Some(t) = tracks.iter_mut().find(|t| t.0 == id) {
                                    t.2 = at.unwrap_or(t.2).saturating_add(long);
                                    at = Some(t.2);
                                    if t.1 > 0.0 {
                                        pieces = pieces.max(t.2 as f64 / t.1);
                                    }
                                }
                            }
                            _ => {}
                        }
                    }
                }
            }
            _ => {}
        }
    }
    m.duration = if whole > 0.0 && scale > 0.0 { whole / scale } else { pieces };
    Some(m)
}

/// The elements of a Matroska file inside `b`: (number, content). A size "not known" reaches to the end.
fn elements(b: &[u8]) -> impl Iterator<Item = (u32, &[u8])> {
    let mut at = 0usize;
    core::iter::from_fn(move || {
        let first = *b.get(at)?;
        let n = first.leading_zeros() as usize + 1;
        if n > 4 {
            return None;
        }
        let id = be(b, at, n)? as u32;
        at += n;
        let first = *b.get(at)?;
        let n = first.leading_zeros() as usize + 1;
        if n > 8 {
            return None;
        }
        let mask = (1u64 << (7 * n)) - 1;
        let size = be(b, at, n)? & mask;
        at += n;
        let end = if size == mask { b.len() } else { at.saturating_add(usize::try_from(size).unwrap_or(usize::MAX)).min(b.len()) };
        let inside = &b[at..end];
        at = end;
        Some((id, inside))
    })
}
fn webm(b: &[u8]) -> Option<Media> {
    let (mut m, mut scale, mut whole, mut last) = (Media::default(), 1e6, None, 0.0f64);
    let number = |x: &[u8]| be(x, 0, x.len().min(8)).unwrap_or(0);
    for (_, segment) in elements(b).filter(|e| e.0 == 0x1853_8067) {
        for (id, x) in elements(segment) {
            match id {
                0x1549_A966 => {
                    for (id, x) in elements(x) {
                        match id {
                            0x2A_D7B1 => scale = number(x) as f64,
                            0x4489 => {
                                whole = match x.len() {
                                    4 => Some(f32::from_bits(number(x) as u32) as f64),
                                    8 => Some(f64::from_bits(number(x))),
                                    _ => None,
                                }
                            }
                            _ => {}
                        }
                    }
                }
                0x1654_AE6B => {
                    for (_, track) in elements(x).filter(|e| e.0 == 0xAE) {
                        for (id, x) in elements(track) {
                            match id {
                                0x83 => {
                                    m.video |= number(x) == 1;
                                    m.audio |= number(x) == 2;
                                }
                                0xE0 => {
                                    let (mut pixels, mut shown) = ((0, 0), (0, 0));
                                    for (id, x) in elements(x) {
                                        match id {
                                            0xB0 => pixels.0 = number(x),
                                            0xBA => pixels.1 = number(x),
                                            0x54B0 => shown.0 = number(x),
                                            0x54BA => shown.1 = number(x),
                                            _ => {}
                                        }
                                    }
                                    (m.width, m.height) = (if shown.0 > 0 { shown.0 } else { pixels.0 } as u32, if shown.1 > 0 { shown.1 } else { pixels.1 } as u32);
                                }
                                _ => {}
                            }
                        }
                    }
                }
                // A film that does not say how long it is: the moment of its last picture.
                0x1F43_B675 if whole.is_none() => {
                    let mut t = 0.0;
                    for (id, x) in elements(x) {
                        match id {
                            0xE7 => t = number(x) as f64,
                            0xA3 => last = last.max(t + be(x, 1, 2).unwrap_or(0) as u16 as i16 as f64),
                            // A cluster without a size: the next one is inside.
                            0x1F43_B675 => {
                                if let Some((0xE7, x)) = elements(x).next() {
                                    t = number(x) as f64;
                                    last = last.max(t);
                                }
                            }
                            _ => {}
                        }
                    }
                }
                _ => {}
            }
        }
    }
    m.duration = whole.unwrap_or(last) * scale / 1e9;
    Some(m)
}

fn ogg(b: &[u8]) -> Option<Media> {
    let (mut at, mut rate, mut skip, mut end) = (0usize, 0.0, 0.0, 0u64);
    let mut serial = None;
    while b.get(at..at + 4) == Some(b"OggS") {
        let n = *b.get(at + 26)? as usize;
        let size: usize = b.get(at + 27..at + 27 + n)?.iter().map(|&x| x as usize).sum();
        let inside = b.get(at + 27 + n..).unwrap_or(&[]);
        let (who, moment) = (le(b, at + 14, 4)?, le(b, at + 6, 8)?);
        if serial.is_none() {
            if inside.starts_with(b"\x01vorbis") {
                (serial, rate) = (Some(who), le(inside, 12, 4)? as f64);
            } else if inside.starts_with(b"OpusHead") {
                (serial, rate, skip) = (Some(who), 48000.0, le(inside, 10, 2)? as f64);
            } else if inside.starts_with(b"\x7FFLAC") {
                (serial, rate) = (Some(who), (be(inside, 13 + 4 + 10, 3)? >> 4) as f64);
            }
        }
        if serial == Some(who) && moment != u64::MAX {
            end = end.max(moment);
        }
        at = at + 27 + n + size;
    }
    (rate > 0.0).then(|| Media { duration: (end as f64 - skip).max(0.0) / rate, audio: true, ..Media::default() })
}

fn flac(b: &[u8]) -> Option<Media> {
    // The first block (after "fLaC" and its 4-byte head) is STREAMINFO: 20 bits of rate, …, 36 bits of samples.
    let x = be(b, 18, 8)?;
    let (rate, samples) = (x >> 44, x & 0xF_FFFF_FFFF);
    (rate > 0).then(|| Media { duration: samples as f64 / rate as f64, audio: true, ..Media::default() })
}

fn wav(b: &[u8]) -> Option<Media> {
    let (mut at, mut each) = (12usize, 0u64);
    while let (Some(name), Some(size)) = (b.get(at..at + 4), le(b, at + 4, 4)) {
        if name == b"fmt " {
            each = le(b, at + 16, 4)?;
        } else if name == b"data" && each > 0 {
            let size = size.min((b.len() - at - 8) as u64);
            return Some(Media { duration: size as f64 / each as f64, audio: true, ..Media::default() });
        }
        at = at.checked_add(8 + size as usize + (size as usize & 1))?;
    }
    None
}

/// MP3 and AAC: frames one after another, each saying how long it is.
fn frames(b: &[u8]) -> Option<Media> {
    let mut at = 0usize;
    if b.starts_with(b"ID3") {
        at = 10 + b.get(6..10)?.iter().fold(0usize, |a, &x| a << 7 | (x & 127) as usize);
    }
    let (mut seconds, mut n) = (0.0f64, 0u32);
    while let Some(&[h0, h1, h2, h3, h4, h5]) = b.get(at..at + 6).and_then(|x| <&[u8; 6]>::try_from(x).ok()) {
        if h0 != 0xFF || h1 & 0xE0 != 0xE0 {
            break;
        }
        let size = if h1 & 0xF6 == 0xF0 {
            let rate = *[96000u32, 88200, 64000, 48000, 44100, 32000, 24000, 22050, 16000, 12000, 11025, 8000, 7350].get((h2 >> 2 & 15) as usize)?;
            seconds += 1024.0 / rate as f64;
            ((h3 & 3) as usize) << 11 | (h4 as usize) << 3 | (h5 as usize) >> 5
        } else {
            let (version, layer, bits) = (h1 >> 3 & 3, h1 >> 1 & 3, (h2 >> 4) as usize);
            let rate = *[44100u32, 48000, 32000].get((h2 >> 2 & 3) as usize)? >> match version { 3 => 0, 2 => 1, 0 => 2, _ => return None };
            let first = version == 3;
            let table: &[u32; 15] = match (first, layer) {
                (true, 3) => &[0, 32, 64, 96, 128, 160, 192, 224, 256, 288, 320, 352, 384, 416, 448],
                (true, 2) => &[0, 32, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320, 384],
                (true, 1) => &[0, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160, 192, 224, 256, 320],
                (false, 3) => &[0, 32, 48, 56, 64, 80, 96, 112, 128, 144, 160, 176, 192, 224, 256],
                (false, _) => &[0, 8, 16, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 144, 160],
                _ => return None,
            };
            let (speed, pad) = (*table.get(bits)? * 1000, (h2 >> 1 & 1) as u32);
            let samples = match (first, layer) { (_, 3) => 384, (_, 2) | (true, _) => 1152, _ => 576 };
            seconds += samples as f64 / rate as f64;
            if layer == 3 { ((12 * speed / rate + pad) * 4) as usize } else { (samples / 8 * speed / rate + pad) as usize }
        };
        if size < 7 {
            return None;
        }
        at += size;
        n += 1;
    }
    (n >= 2).then(|| Media { duration: seconds, audio: true, ..Media::default() })
}

/// "canPlayType" for the files that [`read`] knows: 0 = no, 1 = "maybe" (the type, without its codecs), 2 = "probably".
pub fn known(mime: &str) -> u8 {
    let mut parts = mime.split(';');
    let kind = parts.next().unwrap_or("").trim().to_ascii_lowercase();
    let rest: String = parts.collect::<Vec<_>>().join(";");
    let codecs = rest.to_ascii_lowercase().find("codecs=").map(|i| rest[i + 7..].trim().trim_start_matches('"').split('"').next().unwrap_or("").trim()).filter(|x| !x.is_empty());
    let fits: &[&str] = match kind.as_str() {
        "video/mp4" | "audio/mp4" | "audio/x-m4a" | "video/x-m4v" => &["avc1.", "avc3.", "mp4a.40.", "mp4a.67", "mp4a.69", "mp4a.6b", "hvc1.", "hev1.", "vp09.", "av01.", "opus", "flac", "vp9"],
        "video/webm" | "audio/webm" => &["vp8", "vp8.0", "vp9", "vp9.0", "vp09.", "av01.", "vorbis", "opus"],
        "audio/ogg" | "application/ogg" => &["vorbis", "opus", "flac"],
        "audio/mpeg" | "audio/mp3" => &["mp3", "mp4a.69", "mp4a.6b"],
        "audio/wav" | "audio/x-wav" | "audio/wave" | "audio/vnd.wave" => &["1"],
        "audio/aac" | "audio/aacp" | "audio/flac" | "audio/x-flac" => &[],
        _ => return 0,
    };
    match codecs {
        None => 1,
        Some(c) => {
            let ok = c.split(',').all(|c| {
                let c = c.trim();
                fits.iter().any(|f| if f.ends_with('.') { c.len() > f.len() && c.starts_with(f) } else { c.eq_ignore_ascii_case(f) })
            });
            if ok { 2 } else { 0 }
        }
    }
}
