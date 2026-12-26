//! The VP8 decoder on broken frames: each frame of the IVF files given, changed `n` times (bytes changed, cut short),
//! must give an answer. `cargo run --release --example vp8_stricate -- n film.ivf ...`. Prints how many and the slowest.

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let n: usize = a[1].parse().unwrap();
    let mut seed = 12345u64;
    let mut next = || {
        seed ^= seed << 13;
        seed ^= seed >> 7;
        seed ^= seed << 17;
        (seed >> 16) as usize
    };
    let mut frames = Vec::new();
    for f in &a[2..] {
        let file = std::fs::read(f).unwrap();
        let mut at = 32;
        while at + 12 <= file.len() {
            let len = u32::from_le_bytes(file[at..at + 4].try_into().unwrap()) as usize;
            frames.push(file[at + 12..(at + 12 + len).min(file.len())].to_vec());
            at += 12 + len;
        }
    }
    let (mut done, mut ok, mut slowest) = (0, 0, 0f64);
    let mut dec = cyber_media::vp8_dec::Decoder::new();
    while done < n {
        let mut f = frames[next() % frames.len()].clone();
        if f.is_empty() {
            continue;
        }
        for _ in 0..1 + next() % 8 {
            let i = next() % f.len();
            f[i] = next() as u8;
        }
        if next() % 5 == 0 {
            f.truncate(next() % f.len());
        }
        let t = std::time::Instant::now();
        ok += dec.decode(&f).is_ok() as usize;
        slowest = slowest.max(t.elapsed().as_secs_f64() * 1000.0);
        done += 1;
    }
    println!("{done} broken frames, {ok} still decoded, slowest {slowest:.1} ms");
}
