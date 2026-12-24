//! Unealta de probă (cu std) pentru crate-ul `numarari`. Scrisă de noi.
//!   unealta construieste <simb.bin u16> <V> <K> <n_max> <iesire.tab>
//!   unealta prob <tab> <cerere.bin u16> <alfa> <iesire.f64>   (p a simbolului adevărat, poziție cu poziție)
//!   unealta dist <tab> <cerere.bin u16> <alfa> <n_poz> <iesire.f64>  (distribuția întreagă la primele n_poz poziții)
//!   unealta masoara <tab> <cerere.bin u16> <alfa> <repetari>
use numarari::{construieste, Tabel};
use std::time::Instant;

fn citeste_simb(cale: &str) -> Vec<u16> {
    let b = std::fs::read(cale).expect("citire");
    b.chunks_exact(2).map(|c| u16::from_le_bytes([c[0], c[1]])).collect()
}

fn scrie_f64(cale: &str, v: &[f64]) {
    let mut b = Vec::with_capacity(8 * v.len());
    for x in v {
        b.extend_from_slice(&x.to_le_bytes());
    }
    std::fs::write(cale, b).expect("scriere");
}

fn ctx(q: &[u16], i: usize, k: usize) -> &[u16] {
    &q[i.saturating_sub(k)..i]
}

fn median(mut v: Vec<f64>) -> f64 {
    v.sort_by(|a, b| a.partial_cmp(b).unwrap());
    v[v.len() / 2]
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    match a[1].as_str() {
        "construieste" => {
            let mut s = citeste_simb(&a[2]);
            let v: u32 = a[3].parse().unwrap();
            let k: usize = a[4].parse().unwrap();
            let n: usize = a[5].parse().unwrap();
            s.truncate(n);
            let t0 = Instant::now();
            let f = construieste(&s, v, k).expect("construire");
            let dt = t0.elapsed().as_secs_f64();
            std::fs::write(&a[6], &f).unwrap();
            let t = Tabel::deschide(&f).unwrap();
            let mut niv = String::new();
            for o in 1..=k {
                let (c, p) = t.marime_nivel(o);
                niv += &format!("{{\"k\":{},\"contexte\":{},\"perechi\":{}}},", o, c, p);
            }
            niv.pop();
            println!(
                "{{\"simboluri\":{},\"V\":{},\"K\":{},\"octeti\":{},\"secunde_construire\":{:.4},\"niveluri\":[{}]}}",
                s.len(), v, k, f.len(), dt, niv
            );
        }
        "prob" => {
            let f = std::fs::read(&a[2]).unwrap();
            let t = Tabel::deschide_verificat(&f).unwrap();
            let q = citeste_simb(&a[3]);
            let alfa: f64 = a[4].parse().unwrap();
            let p: Vec<f64> = (0..q.len()).map(|i| t.prob(ctx(&q, i, t.k()), q[i], alfa)).collect();
            scrie_f64(&a[5], &p);
        }
        "prob_fer" => {
            // ca „prob”, dar contextul nu trece peste marginea ferestrei de `w` simboluri
            // (ferestre fixe, fără suprapunere, începând de la 0) — ca modelul
            let f = std::fs::read(&a[2]).unwrap();
            let t = Tabel::deschide_verificat(&f).unwrap();
            let q = citeste_simb(&a[3]);
            let alfa: f64 = a[4].parse().unwrap();
            let w: usize = a[5].parse().unwrap();
            let p: Vec<f64> = (0..q.len())
                .map(|i| {
                    let s = (i / w) * w;
                    let lo = s.max(i.saturating_sub(t.k()));
                    t.prob(&q[lo..i], q[i], alfa)
                })
                .collect();
            scrie_f64(&a[6], &p);
        }
        "dist" => {
            let f = std::fs::read(&a[2]).unwrap();
            let t = Tabel::deschide_verificat(&f).unwrap();
            let q = citeste_simb(&a[3]);
            let alfa: f64 = a[4].parse().unwrap();
            let n: usize = a[5].parse().unwrap();
            let mut tot = Vec::new();
            let mut d = vec![0.0; t.v()];
            for i in 0..n.min(q.len()) {
                t.distributie(ctx(&q, i, t.k()), alfa, &mut d);
                tot.extend_from_slice(&d);
            }
            scrie_f64(&a[6], &tot);
        }
        "masoara" => {
            let f = std::fs::read(&a[2]).unwrap();
            let q = citeste_simb(&a[3]);
            let alfa: f64 = a[4].parse().unwrap();
            let rep: usize = a[5].parse().unwrap();
            let t0 = Instant::now();
            let t = Tabel::deschide(&f).unwrap();
            let s_desch = t0.elapsed().as_secs_f64();
            let t0 = Instant::now();
            let _ = Tabel::deschide_verificat(&f).unwrap();
            let s_desch_sha = t0.elapsed().as_secs_f64();
            // simbol cu simbol: la fiecare poziție, o căutare cu contextul de până la K simboluri
            let mut ns = Vec::new();
            let mut acc = 0.0;
            for _ in 0..rep {
                let t0 = Instant::now();
                for i in 0..q.len() {
                    acc += t.prob(ctx(&q, i, t.k()), q[i], alfa);
                }
                ns.push(t0.elapsed().as_secs_f64() * 1e9 / q.len() as f64);
            }
            // distribuția întreagă (ce trebuie la generare, pentru argmax peste amestec)
            let nd = q.len().min(20_000);
            let mut nsd = Vec::new();
            let mut d = vec![0.0; t.v()];
            for _ in 0..rep {
                let t0 = Instant::now();
                for i in 0..nd {
                    t.distributie(ctx(&q, i, t.k()), alfa, &mut d);
                    acc += d[q[i] as usize];
                }
                nsd.push(t0.elapsed().as_secs_f64() * 1e9 / nd as f64);
            }
            println!(
                "{{\"pozitii\":{},\"repetari\":{},\"ns_cautare_median\":{:.1},\"ns_cautare_min\":{:.1},\"ns_distributie_median\":{:.1},\"ms_deschide\":{:.3},\"ms_deschide_cu_sha\":{:.3},\"control\":{:.6}}}",
                q.len(), rep, median(ns.clone()), ns.iter().cloned().fold(f64::MAX, f64::min),
                median(nsd), s_desch * 1e3, s_desch_sha * 1e3, acc
            );
        }
        _ => panic!("comandă necunoscută"),
    }
}
