//! The sound decoders of WebCodecs (`AudioDecoder`, 87-decodor-sunet.js), on those of `cyber_media`: Opus (the CELT
//! layer; one stream or several, RFC 7845 5.1.1), Vorbis, FLAC, and linear / G.711 PCM. Each packet gives its samples, one
//! list per channel.

use alloc::vec::Vec;

enum Kind {
    /// The streams: (decoder, channels it gives) and for each output channel (stream, channel in it), or none (silent).
    Opus { streams: Vec<cyber_media::opus_dec::Decoder>, map: Vec<Option<(usize, usize)>>, coupled: usize, pre: usize },
    /// The decoder, its channels, and its two headers (to begin again).
    Vorbis(cyber_media::vorbis::Decoder, usize, Vec<u8>, Vec<u8>),
    Flac(Vec<u8>),
    Pcm(&'static str),
}

pub struct Decoder {
    kind: Kind,
    pub channels: usize,
    pub rate: f64,
    /// Samples at the start still to be left out (Opus pre-skip, asked for).
    skip: usize,
    /// Vorbis: half the short block, which the first packet never gives out (seconds).
    half: f64,
}

/// Can we decode this codec (and so many channels)?
pub fn supported(codec: &str, channels: u32) -> bool {
    match codec {
        "opus" => (1..=255).contains(&channels),
        "vorbis" | "flac" => (1..=8).contains(&channels),
        "pcm-u8" | "pcm-s16" | "pcm-s24" | "pcm-s32" | "pcm-f32" | "ulaw" | "alaw" => (1..=32).contains(&channels),
        _ => false,
    }
}

/// The length of a frame in a self-delimited or code 2 / 3 packet (RFC 6716 3.2.1): (length, bytes it took).
fn length(b: &[u8], at: usize) -> Option<(usize, usize)> {
    let x = *b.get(at)? as usize;
    if x < 252 { Some((x, 1)) } else { Some((x + 4 * *b.get(at + 1)? as usize, 2)) }
}

/// One self-delimited Opus packet at the start of `b` (RFC 6716 appendix B) made a plain one: (the packet, bytes used).
fn undelimit(b: &[u8]) -> Option<(Vec<u8>, usize)> {
    let toc = *b.first()?;
    let mut out = alloc::vec![toc];
    match toc & 3 {
        0 | 1 => {
            let (n, l) = length(b, 1)?;
            let total = if toc & 3 == 0 { n } else { 2 * n };
            out.extend_from_slice(b.get(1 + l..1 + l + total)?);
            Some((out, 1 + l + total))
        }
        2 => {
            let (n1, l1) = length(b, 1)?;
            let (n2, l2) = length(b, 1 + l1)?;
            out.extend_from_slice(b.get(1..1 + l1)?);
            let at = 1 + l1 + l2;
            out.extend_from_slice(b.get(at..at + n1 + n2)?);
            Some((out, at + n1 + n2))
        }
        _ => {
            let c = *b.get(1)?;
            let (count, vbr, padded) = ((c & 63) as usize, c & 128 != 0, c & 64 != 0);
            if count == 0 {
                return None;
            }
            out.push(c & !64);
            let mut at = 2;
            let mut pad = 0usize;
            if padded {
                loop {
                    let x = *b.get(at)? as usize;
                    at += 1;
                    pad += if x == 255 { 254 } else { x };
                    if x != 255 {
                        break;
                    }
                }
            }
            let mut sizes = Vec::new();
            if vbr {
                for _ in 0..count - 1 {
                    let (n, l) = length(b, at)?;
                    out.extend_from_slice(b.get(at..at + l)?);
                    sizes.push(n);
                    at += l;
                }
                let (n, l) = length(b, at)?;
                sizes.push(n);
                at += l;
            } else {
                let (n, l) = length(b, at)?;
                at += l;
                sizes.resize(count, n);
            }
            let total: usize = sizes.iter().sum();
            out.extend_from_slice(b.get(at..at + total)?);
            Some((out, at + total + pad))
        }
    }
}

impl Decoder {
    /// A decoder for this configuration; `None` = the description does not fit (or is missing where it is needed).
    pub fn new(codec: &str, rate: f64, channels: u32, description: Option<&[u8]>) -> Option<Decoder> {
        let ch = channels as usize;
        let mut half = 0.0;
        let (kind, rate, channels) = match codec {
            "opus" => {
                // An OpusHead (RFC 7845 5.1); without one, mono or stereo in one stream.
                let (ch, pre, streams, coupled, map) = match description {
                    Some(d) if !d.is_empty() => {
                        if d.len() < 19 || !d.starts_with(b"OpusHead") {
                            return None;
                        }
                        let ch = d[9] as usize;
                        let pre = u16::from_le_bytes([d[10], d[11]]) as usize;
                        match d[18] {
                            0 if (1..=2).contains(&ch) => (ch, pre, 1, ch - 1, (0..ch).map(|c| Some((0, c))).collect::<Vec<_>>()),
                            1 | 255 if d.len() >= 21 + ch => {
                                let (n, m) = (d[19] as usize, d[20] as usize);
                                if n == 0 || m > n || n + m > 255 {
                                    return None;
                                }
                                let map: Vec<Option<(usize, usize)>> = d[21..21 + ch]
                                    .iter()
                                    .map(|&k| {
                                        let k = k as usize;
                                        if k == 255 {
                                            None
                                        } else if k < 2 * m {
                                            Some((k / 2, k % 2))
                                        } else {
                                            (k - m < n).then_some((k - m, 0))
                                        }
                                    })
                                    .collect();
                                (ch, pre, n, m, map)
                            }
                            _ => return None,
                        }
                    }
                    _ if (1..=2).contains(&ch) => (ch, 0, 1, ch - 1, (0..ch).map(|c| Some((0, c))).collect()),
                    _ => return None,
                };
                let decoders = (0..streams).map(|s| cyber_media::opus_dec::Decoder::new(if s < coupled { 2 } else { 1 })).collect();
                (Kind::Opus { streams: decoders, map, coupled, pre }, 48_000.0, ch)
            }
            "vorbis" => {
                // Xiph lacing of the three headers (as in WebM's CodecPrivate).
                let d = description?;
                if d.first() != Some(&2) {
                    return None;
                }
                let mut at = 1;
                let mut sizes = [0usize; 2];
                for s in &mut sizes {
                    loop {
                        let x = *d.get(at)? as usize;
                        at += 1;
                        *s += x;
                        if x != 255 {
                            break;
                        }
                    }
                }
                let id = d.get(at..at + sizes[0])?;
                let setup = d.get(at + sizes[0] + sizes[1]..)?;
                let dec = cyber_media::vorbis::Decoder::new(id, setup)?;
                let ch = *id.get(11)? as usize;
                let r = u32::from_le_bytes(id.get(12..16)?.try_into().ok()?) as f64;
                if ch == 0 || r <= 0.0 {
                    return None;
                }
                half = (1u32 << (id.get(28).map_or(8, |b| b & 15).clamp(6, 13))) as f64 / 2.0 / r;
                (Kind::Vorbis(dec, ch, id.to_vec(), setup.to_vec()), r, ch)
            }
            "flac" => {
                // "fLaC" and the metadata blocks; only STREAMINFO (the first, 34 bytes) is needed: it is kept alone, marked last.
                let d = description?;
                if d.get(..4)? != b"fLaC" || d.get(4)? & 0x7F != 0 {
                    return None;
                }
                let mut head = b"fLaC".to_vec();
                head.extend_from_slice(&[0x80, 0, 0, 34]);
                head.extend_from_slice(d.get(8..42)?);
                let (info, _) = cyber_media::flac::info(&head)?;
                (Kind::Flac(head), info.rate as f64, info.channels as usize)
            }
            "pcm-u8" | "pcm-s16" | "pcm-s24" | "pcm-s32" | "pcm-f32" | "ulaw" | "alaw" => {
                let k = ["pcm-u8", "pcm-s16", "pcm-s24", "pcm-s32", "pcm-f32", "ulaw", "alaw"].into_iter().find(|k| *k == codec)?;
                (Kind::Pcm(k), rate, ch)
            }
            _ => return None,
        };
        if channels == 0 {
            return None;
        }
        Some(Decoder { kind, channels, rate, skip: 0, half })
    }

    /// A stream that begins before time 0: leave out the decoder's delay (Opus pre-skip); how many seconds later its first
    /// samples are (for Vorbis, the half block that its first packet does not give out).
    pub fn skip_start(&mut self) -> f64 {
        if let Kind::Opus { pre, .. } = &self.kind {
            self.skip = *pre;
            return *pre as f64 / 48_000.0;
        }
        self.half
    }

    /// After a flush the decoder begins again (a Vorbis stream needs its first packet again).
    pub fn flush(&mut self) {
        match &mut self.kind {
            Kind::Vorbis(d, _, id, setup) => {
                if let Some(n) = cyber_media::vorbis::Decoder::new(id, setup) {
                    *d = n;
                }
            }
            Kind::Opus { streams, coupled, .. } => {
                for (i, d) in streams.iter_mut().enumerate() {
                    *d = cyber_media::opus_dec::Decoder::new(if i < *coupled { 2 } else { 1 });
                }
            }
            _ => {}
        }
        self.skip = 0;
    }

    /// One packet → its samples (each channel as many), possibly none; `None` = broken.
    pub fn packet(&mut self, p: &[u8]) -> Option<Vec<Vec<f32>>> {
        let ch = self.channels;
        let mut out: Vec<Vec<f32>> = alloc::vec![Vec::new(); ch];
        match &mut self.kind {
            Kind::Opus { streams, map, coupled, .. } => {
                let mut got: Vec<Vec<Vec<f32>>> = Vec::with_capacity(streams.len());
                let mut at = 0;
                let n = streams.len();
                for (i, d) in streams.iter_mut().enumerate() {
                    let rest = p.get(at..)?;
                    let packet = if i + 1 < n {
                        let (q, used) = undelimit(rest)?;
                        at += used;
                        q
                    } else {
                        rest.to_vec()
                    };
                    let mut pcm = alloc::vec![Vec::new(); if i < *coupled { 2 } else { 1 }];
                    if !d.packet(&packet, &mut pcm) {
                        return None;
                    }
                    got.push(pcm);
                }
                let len = got.first().and_then(|g| g.first()).map_or(0, Vec::len);
                for (c, m) in map.iter().enumerate() {
                    out[c] = match m {
                        Some((s, k)) => got.get(*s).and_then(|g| g.get(*k)).cloned().unwrap_or_else(|| alloc::vec![0.0; len]),
                        None => alloc::vec![0.0; len],
                    };
                    out[c].resize(len, 0.0);
                }
            }
            Kind::Vorbis(d, n, _, _) => {
                let mut pcm = alloc::vec![Vec::new(); *n];
                d.packet(p, &mut pcm);
                let order = cyber_media::vorbis::wave_order(*n);
                for (c, o) in out.iter_mut().enumerate() {
                    let from = if order.len() == *n { order[c] } else { c };
                    *o = pcm.get(from).cloned().unwrap_or_default();
                }
            }
            Kind::Flac(head) => {
                // FLAC frames stand alone: the stream's head and this frame make a file of one frame.
                let mut file = head.clone();
                file.extend_from_slice(p);
                let s = cyber_media::flac::decode(&file, cyber_media::Limit::default())?;
                for (o, c) in out.iter_mut().zip(s.to_f32()) {
                    *o = c;
                }
            }
            Kind::Pcm(k) => {
                let size = match *k {
                    "pcm-s16" => 2,
                    "pcm-s24" => 3,
                    "pcm-s32" | "pcm-f32" => 4,
                    _ => 1,
                };
                for (i, s) in p.chunks_exact(size).enumerate() {
                    let v = match *k {
                        "pcm-u8" => (s[0] as f32 - 128.0) / 128.0,
                        "pcm-s16" => i16::from_le_bytes([s[0], s[1]]) as f32 / 32768.0,
                        "pcm-s24" => ((i32::from_le_bytes([0, s[0], s[1], s[2]]) >> 8) as f64 / 8_388_608.0) as f32,
                        "pcm-s32" => (i32::from_le_bytes([s[0], s[1], s[2], s[3]]) as f64 / 2_147_483_648.0) as f32,
                        "pcm-f32" => f32::from_le_bytes([s[0], s[1], s[2], s[3]]),
                        "ulaw" => ulaw(s[0]),
                        _ => alaw(s[0]),
                    };
                    out[i % ch].push(v);
                }
                let frames = out.iter().map(Vec::len).min().unwrap_or(0);
                for o in &mut out {
                    o.truncate(frames);
                }
            }
        }
        if self.skip > 0 {
            let cut = self.skip.min(out.first().map_or(0, Vec::len));
            for o in &mut out {
                o.drain(..cut);
            }
            self.skip -= cut;
        }
        Some(out)
    }
}

/// G.711 µ-law (ITU-T G.711), to −1 … 1.
fn ulaw(b: u8) -> f32 {
    let b = !b;
    let t = ((((b & 0x0F) as i32) << 3) + 0x84) << ((b & 0x70) >> 4);
    let v = if b & 0x80 != 0 { 0x84 - t } else { t - 0x84 };
    v as f32 / 32768.0
}

/// G.711 A-law, to −1 … 1.
fn alaw(b: u8) -> f32 {
    let b = b ^ 0x55;
    let seg = ((b & 0x70) >> 4) as i32;
    let mut t = ((b & 0x0F) as i32) << 4;
    t = match seg {
        0 => t + 8,
        1 => t + 0x108,
        _ => (t + 0x108) << (seg - 1),
    };
    let v = if b & 0x80 != 0 { t } else { -t };
    v as f32 / 32768.0
}
