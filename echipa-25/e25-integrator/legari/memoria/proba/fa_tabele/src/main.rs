// Builds the small invented tables of scenario `kronos-memoria` and the oracle of `--memoria-lambda 1` (table only).
use numarari::{construieste, construieste2, Tabel, Taieri};
fn main() {
    let a: Vec<String> = std::env::args().collect();
    let out = std::path::Path::new(&a[1]);
    let v = 16384u32;
    // invented symbols: a run 100..=131 repeated 6 times, between pieces of a fixed pseudo-random walk
    let mut s: Vec<u16> = Vec::new();
    let mut x: u32 = 12345;
    for r in 0..6 {
        for t in 100..=131u16 { s.push(t); }
        for _ in 0..40 + r * 7 { x = x.wrapping_mul(1103515245).wrapping_add(12345); s.push(((x >> 8) % v) as u16); }
    }
    let t1 = construieste(&s, v, 4).unwrap();
    let t2 = construieste2(&s, v, 3, Taieri { singur_de_la: 2, primele: 0, trepte: true, masa: false }).unwrap();
    let t96 = construieste(&s.iter().map(|&y| y % 96).collect::<Vec<_>>(), 96, 4).unwrap();
    let mut bad = t1.clone();
    let n = bad.len(); bad[n - 3] ^= 1;
    std::fs::write(out.join("v1.tab"), &t1).unwrap();
    std::fs::write(out.join("v2.tab"), &t2).unwrap();
    std::fs::write(out.join("v96.tab"), &t96).unwrap();
    std::fs::write(out.join("stricat.tab"), &bad).unwrap();
    // oracle: greedy on the table alone, alpha 4, from the prompt 100,101,102, 8 tokens
    let t = Tabel::deschide_verificat(&t1).unwrap();
    let mut seen: Vec<u16> = vec![100, 101, 102];
    let mut d = vec![0f64; v as usize];
    let mut got = Vec::new();
    for _ in 0..8 {
        t.distributie(&seen[seen.len().saturating_sub(4)..], 4.0, &mut d);
        let mut b = 0; for y in 0..d.len() { if d[y] > d[b] { b = y; } }
        got.push(b); seen.push(b as u16);
    }
    println!("v1 {} octeti, v2 {} octeti, simboluri {}; lambda 1 din 100,101,102: {:?}", t1.len(), t2.len(), s.len(), got);
    let t = numarari::Tabel2::deschide_verificat(&t2).unwrap();
    let mut seen: Vec<u16> = vec![100, 101, 102]; let mut got = Vec::new();
    for _ in 0..8 {
        t.distributie(&seen[seen.len().saturating_sub(3)..], 4.0, &mut d);
        let mut b = 0; for y in 0..d.len() { if d[y] > d[b] { b = y; } }
        got.push(b); seen.push(b as u16);
    }
    println!("v2 lambda 1: {:?}", got);
}
