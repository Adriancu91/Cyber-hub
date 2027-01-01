// P-5 (C-221, Adrian's study "drumul RAM-placa"): short optimizer state on a 4 x 256 byte model.
// SIMULATION on the TUF processor. Written from scratch for the laboratory; it is not Kronos.
//
// Arms (same seed => same start weights and same windows in every arm):
//   0  m and v in f32
//   1  v stored as u8.8 with dice (unbiased stochastic rounding)
//   2  v stored as u8.8, round to nearest (the control: expected worse)
//   3  m stored as IEEE f16 (nearest) + v as u8.8 with dice
//   4  m stored as bf16 (nearest) + v as u8.8 with dice
// u8.8: v >= 0, code = (f32 bits + add) >> 15, read = code << 15; add = 15-bit fixed hash of
// (weight number, step) with dice, or 0x4000 without. The step itself is computed in f32.
//
//   cantar_mic p5 --date DIR --brat A --samanta S --pasi N --fire K --temp-opreste C --temp-reia C --iesire OUT.json

use crate::*;
use std::sync::atomic::Ordering;
use std::time::Instant;

fn mix(mut z: u64) -> u64 {
    z = z.wrapping_add(0x9E37_79B9_7F4A_7C15);
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
    z ^ (z >> 31)
}

pub fn u88(v: f32, add: u32) -> f32 {
    let b = v.to_bits();
    f32::from_bits(((b.wrapping_add(add)) >> 15) << 15)
}

pub fn bf16(x: f32) -> f32 {
    let b = x.to_bits();
    if x.is_nan() {
        return x;
    }
    let r = b.wrapping_add(0x7FFF + ((b >> 16) & 1));
    f32::from_bits(r & 0xFFFF_0000)
}

// IEEE binary16, round to nearest even, with subnormals; returned widened back to f32.
pub fn f16(x: f32) -> f32 {
    if !x.is_finite() {
        return x;
    }
    let a = x.abs();
    let s = x.signum();
    if a == 0.0 {
        return x;
    }
    if a >= 65520.0 {
        return s * f32::INFINITY;
    }
    let e = ((a.to_bits() >> 23) & 0xFF) as i32 - 127;
    // spacing of representable values around a
    let q = if e < -14 { 2f32.powi(-24) } else { 2f32.powi(e - 10) };
    let n = a / q;
    let fl = n.floor();
    let fr = n - fl;
    let r = if fr > 0.5 || (fr == 0.5 && (fl as u64) % 2 == 1) { fl + 1.0 } else { fl };
    s * r * q
}

fn cfg() -> Cfg {
    Cfg { v: 256, t: 128, d: 256, h: 4, f: 1024, l: 4 }
}

// tensors that get weight decay: the matrices
fn decays(c: &Cfg) -> Vec<bool> {
    let mut w = vec![true, true];
    for _ in 0..c.l {
        w.extend_from_slice(&[false, false, true, false, true, false, false, false, true, false, true, false]);
    }
    w.extend_from_slice(&[false, false, true]);
    w
}

struct Stats {
    m_zero: u64,
    m_nonzero: u64,
    v_zero: u64,
    v_nonzero: u64,
    nonfinite: u64,
}

fn eval(c: &Cfg, p: &[Vec<f32>], val: &[u8]) -> f64 {
    let mut rng = Rng(4242);
    let n = 640usize;
    let b = 32usize;
    let mut s = 0.0f64;
    for _ in 0..n / b {
        let mut inp = Vec::with_capacity(b * c.t);
        let mut tgt = Vec::with_capacity(b * c.t);
        for _ in 0..b {
            let w = window(val, c.t, &mut rng);
            inp.extend_from_slice(&w[..c.t]);
            tgt.extend_from_slice(&w[1..]);
        }
        s += forward(c, p, &inp, &tgt, b).loss;
    }
    (s / (n / b) as f64) / std::f64::consts::LN_2
}

pub fn run(args: &[String]) {
    let dir = arg(args, "--date");
    let arm: u32 = arg(args, "--brat").parse().unwrap();
    let seed: u64 = arg(args, "--samanta").parse().unwrap();
    let steps: usize = arg(args, "--pasi").parse().unwrap();
    let nth: usize = arg(args, "--fire").parse().unwrap();
    let out_f = arg(args, "--iesire");
    assert!(arm <= 4, "arm 0..4");
    THREADS.store(nth, Ordering::Relaxed);
    let c = cfg();
    let inv = std::fs::read(format!("{dir}/inv.bin")).expect("inv.bin");
    let val = std::fs::read(format!("{dir}/val.bin")).expect("val.bin");
    let (lr_max, warm, wd, b1, b2, eps, lot) = (1e-3f32, 100usize, 0.1f32, 0.9f32, 0.999f32, 1e-8f32, 16usize);
    // thermal guard, in C: pause the step at >= stop, resume at <= go (the lab brake is 98 C)
    let temp_stop: i64 = arg(args, "--temp-opreste").parse::<i64>().unwrap() * 1000;
    let temp_go: i64 = arg(args, "--temp-reia").parse::<i64>().unwrap() * 1000;
    let dec = decays(&c);
    let mut rng_init = Rng(seed.wrapping_mul(1_000_003).wrapping_add(1));
    let mut rng_win = Rng(seed.wrapping_mul(1_000_003).wrapping_add(2));
    let mut p = init(&c, &mut rng_init);
    let mut m = zeros_like(&c);
    let mut v = zeros_like(&c);
    let mut offs = vec![0u64];
    for t in p.iter() {
        let l = *offs.last().unwrap();
        offs.push(l + t.len() as u64);
    }
    let nparams = *offs.last().unwrap();
    eprintln!("p5: brat {arm}, samanta {seed}, pasi {steps}, params {nparams}, fire {nth}");
    let checks: Vec<usize> = vec![250, 375, 500, 750, 1000, 1125, 1250, 1500, 1750, 2000, 2500, 3000]
        .into_iter()
        .filter(|&s| s <= steps)
        .chain(std::iter::once(steps))
        .collect();
    let zone = pkg_temp_zone();
    let mut curve: Vec<(usize, f64)> = Vec::new();
    let mut st = Stats { m_zero: 0, m_nonzero: 0, v_zero: 0, v_nonzero: 0, nonfinite: 0 };
    let mut pauses = 0usize;
    let mut paused_s = 0.0f64;
    let mut tmax = 0i64;
    let t0 = Instant::now();
    for step in 1..=steps {
        let tc = read_temp(&zone);
        tmax = tmax.max(tc);
        if tc >= temp_stop {
            pauses += 1;
            paused_s -= Instant::now().duration_since(t0).as_secs_f64();
            while read_temp(&zone) > temp_go {
                std::thread::sleep(std::time::Duration::from_secs(2));
            }
            paused_s += Instant::now().duration_since(t0).as_secs_f64();
        }
        let lr = if step <= warm {
            lr_max * step as f32 / warm as f32
        } else {
            let pr = (step - warm) as f32 / (steps - warm).max(1) as f32;
            lr_max * (0.1 + 0.9 * 0.5 * (1.0 + (std::f32::consts::PI * pr).cos()))
        };
        let mut inp = Vec::with_capacity(lot * c.t);
        let mut tgt = Vec::with_capacity(lot * c.t);
        for _ in 0..lot {
            let w = window(&inv, c.t, &mut rng_win);
            inp.extend_from_slice(&w[..c.t]);
            tgt.extend_from_slice(&w[1..]);
        }
        let a = forward(&c, &p, &inp, &tgt, lot);
        let mut g = zeros_like(&c);
        backward(&c, &p, &a, &mut g);
        drop(a);
        clip(&mut g, 1.0);
        let bc1 = 1.0 - b1.powi(step as i32);
        let bc2 = 1.0 - b2.powi(step as i32);
        let count = checks.contains(&step);
        for k in 0..p.len() {
            let base = offs[k];
            for i in 0..p[k].len() {
                let gi = g[k][i];
                let mut mi = b1 * m[k][i] + (1.0 - b1) * gi;
                let mut vi = b2 * v[k][i] + (1.0 - b2) * gi * gi;
                // store (and the step reads back the stored value, as the engine would next step)
                let raw_m = mi;
                let raw_v = vi;
                mi = match arm {
                    3 => f16(mi),
                    4 => bf16(mi),
                    _ => mi,
                };
                vi = match arm {
                    1 | 3 | 4 => {
                        let h = mix(((base + i as u64) << 20) ^ step as u64) as u32 & 0x7FFF;
                        u88(vi, h)
                    }
                    2 => u88(vi, 0x4000),
                    _ => vi,
                };
                if count {
                    if raw_m != 0.0 {
                        st.m_nonzero += 1;
                        if mi == 0.0 {
                            st.m_zero += 1;
                        }
                    }
                    if raw_v != 0.0 {
                        st.v_nonzero += 1;
                        if vi == 0.0 {
                            st.v_zero += 1;
                        }
                    }
                    if !mi.is_finite() || !vi.is_finite() {
                        st.nonfinite += 1;
                    }
                }
                m[k][i] = mi;
                v[k][i] = vi;
                if dec[k] {
                    p[k][i] *= 1.0 - lr * wd;
                }
                p[k][i] -= lr * (mi / bc1) / ((vi / bc2).sqrt() + eps);
            }
        }
        if count {
            let bpb = eval(&c, &p, &val);
            curve.push((step, bpb));
            eprintln!(
                "pas {step}: {bpb:.5} biti/octet, {:.0} s, temp {} C, pauze {pauses} ({paused_s:.0} s)",
                t0.elapsed().as_secs_f64(),
                read_temp(&zone) / 1000
            );
        }
    }
    let secs = t0.elapsed().as_secs_f64();
    let mut js = String::new();
    js.push_str(&format!(
        "{{\"brat\": {arm}, \"samanta\": {seed}, \"pasi\": {steps}, \"greutati\": {nparams}, \"secunde\": {secs:.1}, \"pauze_termice\": {pauses}, \"secunde_in_pauza\": {paused_s:.1}, \"temp_max_c\": {}, ",
        tmax / 1000
    ));
    js.push_str(&format!(
        "\"m_ajunse_zero\": {}, \"m_nenule\": {}, \"v_ajunse_zero\": {}, \"v_nenule\": {}, \"nefinite\": {}, \"curba\": [",
        st.m_zero, st.m_nonzero, st.v_zero, st.v_nonzero, st.nonfinite
    ));
    for (i, (s, b)) in curve.iter().enumerate() {
        js.push_str(&format!("{}[{s}, {b:.6}]", if i > 0 { ", " } else { "" }));
    }
    js.push_str("]}\n");
    std::fs::write(&out_f, js).expect("write result");
    eprintln!("gata: {steps} pasi in {secs:.1} s");
}

pub fn self_test() -> bool {
    let mut ok = true;
    // u8.8 keeps zero and is unbiased with dice
    ok &= u88(0.0, 0x7FFF) == 0.0;
    let x = 1.2345e-9f32;
    let mut s = 0.0f64;
    let n = 200_000u64;
    for i in 0..n {
        s += u88(x, mix(i) as u32 & 0x7FFF) as f64;
    }
    let bias = (s / n as f64 - x as f64) / x as f64;
    ok &= bias.abs() < 2e-4;
    let near = u88(x, 0x4000);
    ok &= ((near - x) / x).abs() < 1.0 / 512.0 + 1e-6;
    // f16 against known values
    ok &= f16(1.0) == 1.0 && f16(65504.0) == 65504.0 && f16(1e6).is_infinite();
    ok &= f16(1.0 + 1.0 / 4096.0) == 1.0; // below half an ulp (ulp 2^-10)
    ok &= f16(1.0 + 3.0 / 2048.0) == 1.0 + 2.0 / 1024.0; // 1.5 ulp -> even (2 ulp)
    ok &= f16(2f32.powi(-24)) == 2f32.powi(-24) && f16(2f32.powi(-26)) == 0.0;
    ok &= f16(-3.0e-5) < 0.0;
    // bf16
    ok &= bf16(1.0) == 1.0 && bf16(1.0 + 1.0 / 512.0) == 1.0 && bf16(1.0 + 3.0 / 256.0) == 1.0 + 4.0 / 256.0;
    eprintln!("p5 test: bias u8.8 cu zar {bias:.2e}, rotunjit {near:e} fata de {x:e}: {}", if ok { "TRECE" } else { "PICA" });
    ok
}
