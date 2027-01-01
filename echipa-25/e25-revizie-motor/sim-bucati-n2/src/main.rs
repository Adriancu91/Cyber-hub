//! SIM-B2 (e25-revizie-motor, sesiunea 85): strica faza scurta pe bucati de la inceputul noptii 2 vorbirea pe simboluri?
//! SIMULARE pe procesor, model mic pe octeti, cu oracolul CPU al Cyber-GPU (`gpu_compute::train`, commit 29fecfc):
//! `loss_and_grad` (simboluri), `loss_and_grad_patches` (bucati, media a K simboluri la intrare, K tinte la iesire),
//! `clip_grad_norm` 1,0 si `AdamW` (beta 0,9 / 0,999, eps 1e-8, scaderea greutatilor 0,1), ca pe placa.
//! Textul: Project Gutenberg #1342 (domeniul public), fara antetul si coada proiectului. Scris de noi.
//!
//! Drumul, ca noptile 1 -> 2:
//! - "noaptea 1 mica": rata dupa ceasul Kronos (incalzire 5 %, racire 25 %, varf 6e-4), intai bucati, apoi simboluri;
//!   un pas pe simboluri costa 3 unitati de ceas, unul pe bucati 1 (pe placa 350 / 115,8 ms).
//! - "noaptea 2 mica": aceleasi greutati, m si v de la zero, varf 3e-4; 518 pasi pe bucati cu rata dupa ceasul placii
//!   (pasul ~0,1158 s, incalzirea 2160 s: rata urca de la 0 la 2,78 % din varf), apoi simboluri cu m si v mai departe.
//!   Martorul: aceleasi greutati, fara pasii pe bucati, simbolurile pornesc de la aceeasi ora a ceasului (60 s).
//! - Variantele: rata fazei pe bucati inmultita cu 0,25 / 1 / 4 / 16.
use gpu_compute::train::{
    clip_grad_norm, logits, logits_patches, loss_and_grad, loss_and_grad_patches, softmax_xent, softmax_xent_k, AdamW,
    Arch, Batch, PatchBatch,
};
use std::time::Instant;

const A: Arch = Arch { vocab: 256, ctx: 64, n_emb: 64, heads: 4, layers: 2 };
const B: usize = 8;
const K: usize = 4;
const NP: usize = 16; // pozitii pe bucati (16 din 64, ca 128 din 512 pe placa)

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 >> 12;
        self.0 ^= self.0 << 25;
        self.0 ^= self.0 >> 27;
        self.0.wrapping_mul(0x2545_F491_4F6C_DD1D)
    }
    fn unif(&mut self) -> f64 {
        (self.next() >> 11) as f64 / (1u64 << 53) as f64
    }
    fn normal(&mut self) -> f64 {
        let u1 = self.unif().max(1e-300);
        let u2 = self.unif();
        (-2.0 * u1.ln()).sqrt() * (2.0 * std::f64::consts::PI * u2).cos()
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
}

fn init(r: &mut Rng) -> Vec<Vec<f32>> {
    A.tensors()
        .iter()
        .map(|t| {
            let n = t.elements();
            let is_ln = t.name.contains("ln") && !t.name.contains("in_proj");
            if t.name.ends_with("bias") {
                vec![0.0; n]
            } else if is_ln {
                vec![1.0; n]
            } else {
                (0..n).map(|_| (0.02 * r.normal()) as f32).collect()
            }
        })
        .collect()
}

fn windows(text: &[u8], lo: usize, hi: usize, len: usize, r: &mut Rng) -> Vec<u32> {
    let mut w = Vec::with_capacity(B * len);
    for _ in 0..B {
        let s = lo + r.below(hi - lo - len);
        w.extend(text[s..s + len].iter().map(|&b| b as u32));
    }
    w
}

fn tok_step(p: &[Vec<f32>], w: &[u32]) -> (f32, Vec<Vec<f32>>) {
    let t = A.ctx;
    let mut inp = Vec::with_capacity(B * t);
    let mut tg = Vec::with_capacity(B * t);
    for b in 0..B {
        let s = &w[b * (t + 1)..(b + 1) * (t + 1)];
        inp.extend_from_slice(&s[..t]);
        tg.extend_from_slice(&s[1..]);
    }
    loss_and_grad(&A, p, &Batch { inputs: &inp, targets: &tg, batch: B, len: t }).unwrap()
}

fn patch_step(p: &[Vec<f32>], w: &[u32]) -> (f32, Vec<Vec<f32>>) {
    loss_and_grad_patches(&A, p, &PatchBatch::new(w, B, K).unwrap()).unwrap()
}

/// Pierderile medii pe setul deoparte (aceleasi ferestre la fiecare citire).
struct Eval {
    tok: Vec<Vec<u32>>,
    pat: Vec<Vec<u32>>,
}
impl Eval {
    fn tok(&self, p: &[Vec<f32>]) -> f64 {
        let t = A.ctx;
        let mut s = 0.0;
        for w in &self.tok {
            let mut inp = Vec::new();
            let mut tg = Vec::new();
            for b in 0..B {
                let x = &w[b * (t + 1)..(b + 1) * (t + 1)];
                inp.extend_from_slice(&x[..t]);
                tg.extend_from_slice(&x[1..]);
            }
            let lg = logits(&A, p, &Batch { inputs: &inp, targets: &tg, batch: B, len: t }).unwrap();
            let (rows, _) = softmax_xent(&lg, &tg, A.vocab).unwrap();
            s += rows.iter().sum::<f64>() / rows.len() as f64;
        }
        s / self.tok.len() as f64
    }
    fn pat(&self, p: &[Vec<f32>]) -> f64 {
        let mut s = 0.0;
        for w in &self.pat {
            let pb = PatchBatch::new(w, B, K).unwrap();
            let lg = logits_patches(&A, p, &pb).unwrap();
            let (rows, _) = softmax_xent_k(&lg, &pb.targets(), A.vocab, K).unwrap();
            s += rows.iter().sum::<f64>() / rows.len() as f64;
        }
        s / self.pat.len() as f64
    }
}

/// Ceasul Kronos: incalzire liniara 5 %, constanta, racire liniara la 0 in ultimele 25 %.
fn clock_lr(t: f64, budget: f64, peak: f64) -> f64 {
    let (w, c) = (0.05 * budget, 0.25 * budget);
    if t < w {
        peak * t / w
    } else if t < budget - c {
        peak
    } else {
        (peak * (budget - t) / c).max(0.0)
    }
}

fn step(p: &mut Vec<Vec<f32>>, adam: &mut AdamW, lr: f64, (loss, mut g): (f32, Vec<Vec<f32>>)) -> f32 {
    clip_grad_norm(&mut g, 1.0);
    adam.lr = lr;
    adam.step(p, &g).unwrap();
    loss
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let text = std::fs::read(&args[1]).expect("textul");
    let p1: usize = args.get(2).map(|s| s.parse().unwrap()).unwrap_or(2000);
    let s1: usize = args.get(3).map(|s| s.parse().unwrap()).unwrap_or(1000);
    let cut = text.len() * 9 / 10;
    let mut r = Rng(0x5EED_2027_0101);
    let ev = Eval {
        tok: (0..8).map(|_| windows(&text, cut, text.len(), A.ctx + 1, &mut r)).collect(),
        pat: (0..8).map(|_| windows(&text, cut, text.len(), (NP + 1) * K, &mut r)).collect(),
    };
    println!("SIM-B2: text {} octeti (antrenare {}, deoparte {}); model {:?}; lot {}; K {}", text.len(), cut, text.len() - cut, A, B, K);
    let mut p = init(&mut r);
    println!("start: pierderea deoparte simboluri {:.4}, bucati {:.4} (ln 256 = 5,5452)", ev.tok(&p), ev.pat(&p));

    // ---- noaptea 1 mica
    let budget = (p1 + 3 * s1) as f64;
    let mut adam = AdamW::new(&p, 6e-4, 0.9, 0.999, 1e-8, 0.1);
    let t0 = Instant::now();
    let mut clock = 0.0;
    let mut last = 0.0;
    for k in 0..p1 {
        let w = windows(&text, 0, cut, (NP + 1) * K, &mut r);
        let g = patch_step(&p, &w);
        last = step(&mut p, &mut adam, clock_lr(clock, budget, 6e-4), g);
        clock += 1.0;
        if k == 0 {
            println!("  (un pas pe bucati: {:.1} ms)", t0.elapsed().as_secs_f64() * 1e3);
        }
    }
    let (n1_pat_mid, n1_tok_mid) = (ev.pat(&p), ev.tok(&p));
    println!("noaptea 1 mica: {} pasi pe bucati (ultimul {:.4}); deoparte: bucati {:.4}, simboluri {:.4}", p1, last, n1_pat_mid, n1_tok_mid);
    for _ in 0..s1 {
        let w = windows(&text, 0, cut, A.ctx + 1, &mut r);
        let g = tok_step(&p, &w);
        last = step(&mut p, &mut adam, clock_lr(clock, budget, 6e-4), g);
        clock += 3.0;
    }
    let n1 = p.clone();
    let (n1_pat, n1_tok) = (ev.pat(&n1), ev.tok(&n1));
    println!("noaptea 1 mica: + {} pasi pe simboluri (ultimul {:.4}, ceasul {} / {}); deoparte: bucati {:.4}, simboluri {:.4}; {:.0} s",
        s1, last, clock, budget, n1_pat, n1_tok, t0.elapsed().as_secs_f64());
    println!("  uitarea pe bucati in faza pe simboluri: {:+.4} (pe placa: ~5,31 -> 7,99, +2,68)", n1_pat - n1_pat_mid);

    // ---- noaptea 2 mica: 518 pasi pe bucati cu ceasul placii, apoi simboluri; martorul fara bucati
    let peak2 = 3e-4;
    let (warm, dt_p, dt_s) = (2160.0, 60.0 / 518.0, 0.35);
    let checkpoints = [0usize, 1, 10, 50, 100, 200, 300];
    let s2 = 300;
    let mut runs: Vec<(String, f64)> = vec![("martor (fara bucati)".into(), 0.0)];
    for m in [0.25, 1.0, 4.0, 16.0] {
        runs.push((format!("bucati 518 pasi, rata x{m}"), m));
    }
    let mut seed = 0xB2_0000u64;
    for (name, mult) in runs {
        seed += 1;
        let mut rr = Rng(0xDA7A_2027 ^ 77); // aceleasi ferestre pe simboluri la toate variantele
        let mut rp = Rng(0xB0C4_2027 + seed);
        let mut q = n1.clone();
        let mut ad = AdamW::new(&q, peak2, 0.9, 0.999, 1e-8, 0.1);
        let mut pat_first = f32::NAN;
        let mut pat_lastq = 0.0f64;
        if mult > 0.0 {
            for k in 0..518 {
                let t = k as f64 * dt_p;
                let w = windows(&text, 0, cut, (NP + 1) * K, &mut rp);
                let g = patch_step(&q, &w);
                let l = step(&mut q, &mut ad, mult * peak2 * t / warm, g);
                if k == 0 {
                    pat_first = l;
                }
                if k >= 389 {
                    pat_lastq += l as f64 / 129.0;
                }
            }
        }
        let (pb, tb) = (ev.pat(&q), ev.tok(&q));
        let frac = if mult > 0.0 { (n1_pat - pb) / (n1_pat - n1_pat_mid) } else { 0.0 };
        println!("== {name}: dupa faza pe bucati: deoparte bucati {:.4} ({:+.4}; refacut {:.0} % din uitare), simboluri {:.4} ({:+.4} fata de N1 mic)",
            pb, pb - n1_pat, 100.0 * frac, tb, tb - n1_tok);
        if mult > 0.0 {
            println!("   pe lotul de antrenare: primul pas pe bucati {:.4}, media ultimului sfert {:.4} (pe placa 7,9861 / 6,4695)", pat_first, pat_lastq);
        }
        let mut line = String::new();
        let mut first_tok = f32::NAN;
        for k in 0..=s2 {
            if checkpoints.contains(&k) {
                line += &format!(" [{k}] {:.4}", ev.tok(&q));
            }
            if k == s2 {
                break;
            }
            let t = 60.0 + k as f64 * dt_s;
            let w = windows(&text, 0, cut, A.ctx + 1, &mut rr);
            let g = tok_step(&q, &w);
            let l = step(&mut q, &mut ad, peak2 * t / warm, g);
            if k == 0 {
                first_tok = l;
            }
        }
        println!("   primul pas pe simboluri (lotul lui): {:.4}; deoparte dupa [pasi pe simboluri]:{line}", first_tok);
    }
    println!("gata in {:.0} s", t0.elapsed().as_secs_f64());
}
