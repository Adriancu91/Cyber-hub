//! Compares our decoding with the samples ffmpeg wrote next to each file (`tools/set_proba.sh`), bit for bit.
//! Then breaks each file many times (cut short, bytes changed) and checks that nothing panics or runs away.
//! Usage: cargo run --release --example compara -- <folder> [broken copies per file]

use cyber_media::{Limit, Samples, decode};
use std::time::Instant;

fn interleaved(s: &Samples) -> (&'static str, Vec<u8>) {
    let mut out = Vec::new();
    match s {
        Samples::Int { bits, ch } => {
            for i in 0..ch.first().map_or(0, |c| c.len()) {
                for c in ch {
                    out.extend_from_slice(&((c[i] as u32) << (32 - bits)).to_le_bytes());
                }
            }
            ("s32", out)
        }
        Samples::Float(ch) => {
            for i in 0..ch.first().map_or(0, |c| c.len()) {
                for c in ch {
                    out.extend_from_slice(&c[i].to_le_bytes());
                }
            }
            ("f32", out)
        }
        Samples::Double(ch) => {
            for i in 0..ch.first().map_or(0, |c| c.len()) {
                for c in ch {
                    out.extend_from_slice(&c[i].to_le_bytes());
                }
            }
            ("f64", out)
        }
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let dir = std::path::Path::new(&args[1]);
    let broken: usize = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(0);
    let mut names: Vec<_> = std::fs::read_dir(dir)
        .unwrap()
        .filter_map(|e| e.ok().map(|e| e.path()))
        .filter(|p| matches!(p.extension().and_then(|e| e.to_str()), Some("flac" | "wav")))
        .collect();
    names.sort();
    let (mut good, mut bad, mut seconds) = (0, 0, 0.0);
    let mut rng = 0x9E37_79B9_7F4A_7C15u64;
    let mut next = move || {
        rng ^= rng << 13;
        rng ^= rng >> 7;
        rng ^= rng << 17;
        rng
    };
    let mut slowest = 0.0f64;
    for p in &names {
        let bytes = std::fs::read(p).unwrap();
        let t = Instant::now();
        let got = decode(&bytes, Limit::default());
        seconds += t.elapsed().as_secs_f64();
        let ok = match &got {
            None => {
                println!("NU SE DECODEAZĂ  {}", p.display());
                false
            }
            Some(s) => {
                let (kind, mine) = interleaved(&s.samples);
                let want = std::fs::read(p.with_extension(kind)).unwrap_or_default();
                if mine == want {
                    true
                } else {
                    let at = mine.iter().zip(&want).position(|(a, b)| a != b);
                    println!("DIFERIT ({kind}) {}: {} față de {} octeți, prima diferență la {:?}", p.display(), mine.len(), want.len(), at);
                    false
                }
            }
        };
        if ok { good += 1 } else { bad += 1 }
        for _ in 0..broken {
            let mut b = bytes.clone();
            match next() % 3 {
                0 => b.truncate((next() % (b.len() as u64 + 1)) as usize),
                1 => {
                    for _ in 0..1 + next() % 8 {
                        let i = (next() % b.len() as u64) as usize;
                        b[i] = next() as u8;
                    }
                }
                _ => {
                    let i = (next() % b.len().min(200) as u64) as usize;
                    b[i] ^= 1 << (next() % 8);
                }
            }
            let t = Instant::now();
            let _ = decode(&b, Limit { samples: 1 << 24 });
            slowest = slowest.max(t.elapsed().as_secs_f64());
        }
    }
    println!("la bit la fel: {good} / {}  (greșite: {bad}); decodare {:.0} ms în total", good + bad, seconds * 1000.0);
    if broken > 0 {
        println!("fișiere stricate: {} fără cădere; cel mai lent: {:.0} ms", broken * names.len(), slowest * 1000.0);
    }
}
