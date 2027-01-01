// cantar_mic: a tiny byte-level transformer trainer, written from scratch, used only as a
// measuring instrument for the "shelf scale" test (C-217 (B)). It is not Kronos.
//
// Each training step logs: step, learning rate, compass loss before the step, compass loss
// after the step (same fixed compass batch), and how many windows of each shelf were in the batch.
//
// Usage:
//   cantar_mic test
//   cantar_mic antreneaza --date DIR --rafturi a,b,c --martor NAME --busola FILE.bin
//       --samanta S --pasi N --lot B --lot-busola BB --fire K --jurnal OUT.csv

mod p5;

use std::sync::atomic::{AtomicUsize, Ordering};
use std::time::Instant;

static THREADS: AtomicUsize = AtomicUsize::new(1);
fn threads() -> usize {
    THREADS.load(Ordering::Relaxed)
}

#[derive(Clone, Copy)]
struct Cfg {
    v: usize,
    t: usize,
    d: usize,
    h: usize,
    f: usize,
    l: usize,
}

// splitmix64
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    fn unif(&mut self) -> f64 {
        (self.next() >> 11) as f64 / (1u64 << 53) as f64
    }
    fn below(&mut self, n: usize) -> usize {
        (self.next() % n as u64) as usize
    }
    fn normal(&mut self) -> f32 {
        let u1 = self.unif().max(1e-300);
        let u2 = self.unif();
        ((-2.0 * u1.ln()).sqrt() * (2.0 * std::f64::consts::PI * u2).cos()) as f32
    }
}

#[derive(Clone, Copy)]
struct SP(*mut f32);
unsafe impl Send for SP {}
unsafe impl Sync for SP {}
impl SP {
    fn get(&self) -> *mut f32 {
        self.0
    }
    // Caller guarantees disjoint regions across threads.
    #[allow(clippy::mut_from_ref)]
    unsafe fn sl(&self, off: usize, len: usize) -> &mut [f32] {
        std::slice::from_raw_parts_mut(self.get().add(off), len)
    }
}

fn par_for(n: usize, f: impl Fn(usize) + Sync) {
    let nt = threads().min(n.max(1));
    if nt <= 1 {
        for i in 0..n {
            f(i);
        }
        return;
    }
    let ctr = AtomicUsize::new(0);
    std::thread::scope(|s| {
        for _ in 0..nt {
            s.spawn(|| loop {
                let i = ctr.fetch_add(1, Ordering::Relaxed);
                if i >= n {
                    break;
                }
                f(i);
            });
        }
    });
}

// C[m,n] (+)= A[m,k] * B[k,n]
fn mm(a: &[f32], b: &[f32], c: &mut [f32], m: usize, k: usize, n: usize, acc: bool) {
    assert!(a.len() >= m * k && b.len() >= k * n && c.len() >= m * n);
    let nt = threads().min(m.max(1));
    let rows = (m + nt - 1) / nt;
    let body = |r0: usize, cchunk: &mut [f32]| {
        let rr = cchunk.len() / n;
        for i in 0..rr {
            let crow = &mut cchunk[i * n..(i + 1) * n];
            if !acc {
                crow.fill(0.0);
            }
            let arow = &a[(r0 + i) * k..(r0 + i + 1) * k];
            for p in 0..k {
                let av = arow[p];
                if av == 0.0 {
                    continue;
                }
                let brow = &b[p * n..(p + 1) * n];
                for j in 0..n {
                    crow[j] += av * brow[j];
                }
            }
        }
    };
    if nt <= 1 {
        body(0, &mut c[..m * n]);
        return;
    }
    std::thread::scope(|s| {
        for (ci, cchunk) in c[..m * n].chunks_mut(rows * n).enumerate() {
            let body = &body;
            s.spawn(move || body(ci * rows, cchunk));
        }
    });
}

fn transpose(a: &[f32], m: usize, n: usize) -> Vec<f32> {
    let mut t = vec![0.0f32; m * n];
    for i in 0..m {
        for j in 0..n {
            t[j * m + i] = a[i * n + j];
        }
    }
    t
}

fn linear_fwd(x: &[f32], w: &[f32], bias: &[f32], n: usize, din: usize, dout: usize) -> Vec<f32> {
    let mut y = vec![0.0f32; n * dout];
    mm(x, w, &mut y, n, din, dout, false);
    for r in 0..n {
        let row = &mut y[r * dout..(r + 1) * dout];
        for j in 0..dout {
            row[j] += bias[j];
        }
    }
    y
}

#[allow(clippy::too_many_arguments)]
fn linear_bwd(
    x: &[f32],
    w: &[f32],
    dy: &[f32],
    n: usize,
    din: usize,
    dout: usize,
    dw: &mut [f32],
    db: Option<&mut [f32]>,
) -> Vec<f32> {
    let wt = transpose(w, din, dout);
    let mut dx = vec![0.0f32; n * din];
    mm(dy, &wt, &mut dx, n, dout, din, false);
    let xt = transpose(x, n, din);
    mm(&xt, dy, dw, din, n, dout, true);
    if let Some(db) = db {
        for r in 0..n {
            let row = &dy[r * dout..(r + 1) * dout];
            for j in 0..dout {
                db[j] += row[j];
            }
        }
    }
    dx
}

fn ln_fwd(x: &[f32], g: &[f32], b: &[f32], n: usize, d: usize) -> (Vec<f32>, Vec<f32>, Vec<f32>) {
    let mut y = vec![0.0f32; n * d];
    let mut mean = vec![0.0f32; n];
    let mut rstd = vec![0.0f32; n];
    for r in 0..n {
        let xr = &x[r * d..(r + 1) * d];
        let mu: f32 = xr.iter().sum::<f32>() / d as f32;
        let var: f32 = xr.iter().map(|v| (v - mu) * (v - mu)).sum::<f32>() / d as f32;
        let rs = 1.0 / (var + 1e-5).sqrt();
        mean[r] = mu;
        rstd[r] = rs;
        let yr = &mut y[r * d..(r + 1) * d];
        for j in 0..d {
            yr[j] = (xr[j] - mu) * rs * g[j] + b[j];
        }
    }
    (y, mean, rstd)
}

#[allow(clippy::too_many_arguments)]
fn ln_bwd(
    dy: &[f32],
    x: &[f32],
    mean: &[f32],
    rstd: &[f32],
    g: &[f32],
    n: usize,
    d: usize,
    dg: &mut [f32],
    db: &mut [f32],
) -> Vec<f32> {
    let mut dx = vec![0.0f32; n * d];
    let mut xhat = vec![0.0f32; d];
    let mut dxh = vec![0.0f32; d];
    for r in 0..n {
        let xr = &x[r * d..(r + 1) * d];
        let dyr = &dy[r * d..(r + 1) * d];
        let mut s1 = 0.0f32;
        let mut s2 = 0.0f32;
        for j in 0..d {
            xhat[j] = (xr[j] - mean[r]) * rstd[r];
            dxh[j] = dyr[j] * g[j];
            dg[j] += dyr[j] * xhat[j];
            db[j] += dyr[j];
            s1 += dxh[j];
            s2 += dxh[j] * xhat[j];
        }
        s1 /= d as f32;
        s2 /= d as f32;
        let dxr = &mut dx[r * d..(r + 1) * d];
        for j in 0..d {
            dxr[j] = rstd[r] * (dxh[j] - s1 - xhat[j] * s2);
        }
    }
    dx
}

const GC: f32 = 0.797_884_6; // sqrt(2/pi)
fn gelu(x: f32) -> f32 {
    0.5 * x * (1.0 + (GC * (x + 0.044715 * x * x * x)).tanh())
}
fn gelu_d(x: f32) -> f32 {
    let t = (GC * (x + 0.044715 * x * x * x)).tanh();
    0.5 * (1.0 + t) + 0.5 * x * (1.0 - t * t) * GC * (1.0 + 3.0 * 0.044715 * x * x)
}

fn attn_fwd(qkv: &[f32], b: usize, t: usize, d: usize, h: usize) -> (Vec<f32>, Vec<f32>) {
    let hd = d / h;
    let sc = 1.0 / (hd as f32).sqrt();
    let mut att = vec![0.0f32; b * h * t * t];
    let mut ay = vec![0.0f32; b * t * d];
    let ap = SP(att.as_mut_ptr());
    let yp = SP(ay.as_mut_ptr());
    par_for(b * h, |bh| {
        let bb = bh / h;
        let hh = bh % h;
        for i in 0..t {
            let qi = &qkv[(bb * t + i) * 3 * d + hh * hd..][..hd];
            let arow = unsafe { ap.sl((bh * t + i) * t, t) };
            let mut mx = f32::NEG_INFINITY;
            for j in 0..=i {
                let kj = &qkv[(bb * t + j) * 3 * d + d + hh * hd..][..hd];
                let mut s = 0.0f32;
                for e in 0..hd {
                    s += qi[e] * kj[e];
                }
                s *= sc;
                arow[j] = s;
                if s > mx {
                    mx = s;
                }
            }
            let mut sum = 0.0f32;
            for j in 0..=i {
                let e = (arow[j] - mx).exp();
                arow[j] = e;
                sum += e;
            }
            for j in 0..=i {
                arow[j] /= sum;
            }
            for j in i + 1..t {
                arow[j] = 0.0;
            }
            let yrow = unsafe { yp.sl((bb * t + i) * d + hh * hd, hd) };
            yrow.fill(0.0);
            for j in 0..=i {
                let pj = arow[j];
                let vj = &qkv[(bb * t + j) * 3 * d + 2 * d + hh * hd..][..hd];
                for e in 0..hd {
                    yrow[e] += pj * vj[e];
                }
            }
        }
    });
    (att, ay)
}

fn attn_bwd(day: &[f32], qkv: &[f32], att: &[f32], b: usize, t: usize, d: usize, h: usize) -> Vec<f32> {
    let hd = d / h;
    let sc = 1.0 / (hd as f32).sqrt();
    let mut dqkv = vec![0.0f32; b * t * 3 * d];
    let gp = SP(dqkv.as_mut_ptr());
    par_for(b * h, |bh| {
        let bb = bh / h;
        let hh = bh % h;
        let mut dp = vec![0.0f32; t];
        for i in 0..t {
            let arow = &att[(bh * t + i) * t..][..t];
            let dyi = &day[(bb * t + i) * d + hh * hd..][..hd];
            let mut dot = 0.0f32;
            for j in 0..=i {
                let vj = &qkv[(bb * t + j) * 3 * d + 2 * d + hh * hd..][..hd];
                let mut s = 0.0f32;
                for e in 0..hd {
                    s += dyi[e] * vj[e];
                }
                dp[j] = s;
                dot += s * arow[j];
                let pj = arow[j];
                let dvj = unsafe { gp.sl((bb * t + j) * 3 * d + 2 * d + hh * hd, hd) };
                for e in 0..hd {
                    dvj[e] += pj * dyi[e];
                }
            }
            let qi = &qkv[(bb * t + i) * 3 * d + hh * hd..][..hd];
            for j in 0..=i {
                let ds = arow[j] * (dp[j] - dot) * sc;
                if ds == 0.0 {
                    continue;
                }
                let kj = &qkv[(bb * t + j) * 3 * d + d + hh * hd..][..hd];
                {
                    let dqi = unsafe { gp.sl((bb * t + i) * 3 * d + hh * hd, hd) };
                    for e in 0..hd {
                        dqi[e] += ds * kj[e];
                    }
                }
                {
                    let dkj = unsafe { gp.sl((bb * t + j) * 3 * d + d + hh * hd, hd) };
                    for e in 0..hd {
                        dkj[e] += ds * qi[e];
                    }
                }
            }
        }
    });
    dqkv
}

const NPL: usize = 12;
fn pl(l: usize, k: usize) -> usize {
    2 + NPL * l + k
}
fn pf(c: &Cfg, k: usize) -> usize {
    2 + NPL * c.l + k
}

fn sizes(c: &Cfg) -> Vec<usize> {
    let mut s = vec![c.v * c.d, c.t * c.d];
    for _ in 0..c.l {
        s.extend_from_slice(&[
            c.d,
            c.d,
            c.d * 3 * c.d,
            3 * c.d,
            c.d * c.d,
            c.d,
            c.d,
            c.d,
            c.d * c.f,
            c.f,
            c.f * c.d,
            c.d,
        ]);
    }
    s.extend_from_slice(&[c.d, c.d, c.d * c.v]);
    s
}

fn zeros_like(c: &Cfg) -> Vec<Vec<f32>> {
    sizes(c).iter().map(|&n| vec![0.0f32; n]).collect()
}

fn init(c: &Cfg, rng: &mut Rng) -> Vec<Vec<f32>> {
    let mut p = zeros_like(c);
    let std = 0.02f32;
    let rstd = 0.02 / ((2 * c.l) as f32).sqrt();
    for x in p[0].iter_mut() {
        *x = rng.normal() * std;
    }
    for x in p[1].iter_mut() {
        *x = rng.normal() * std;
    }
    for l in 0..c.l {
        p[pl(l, 0)].fill(1.0);
        p[pl(l, 6)].fill(1.0);
        for &(k, s) in &[(2usize, std), (4, rstd), (8, std), (10, rstd)] {
            for x in p[pl(l, k)].iter_mut() {
                *x = rng.normal() * s;
            }
        }
    }
    p[pf(c, 0)].fill(1.0);
    for x in p[pf(c, 2)].iter_mut() {
        *x = rng.normal() * std;
    }
    p
}

struct LAct {
    x: Vec<f32>,
    ln1: Vec<f32>,
    m1: Vec<f32>,
    r1: Vec<f32>,
    qkv: Vec<f32>,
    att: Vec<f32>,
    ay: Vec<f32>,
    xm: Vec<f32>,
    ln2: Vec<f32>,
    m2: Vec<f32>,
    r2: Vec<f32>,
    hp: Vec<f32>,
    ha: Vec<f32>,
}

struct Act {
    b: usize,
    inp: Vec<u8>,
    tgt: Vec<u8>,
    la: Vec<LAct>,
    xf: Vec<f32>,
    lnf: Vec<f32>,
    mf: Vec<f32>,
    rf: Vec<f32>,
    probs: Vec<f32>,
    loss: f64,
}

fn forward(c: &Cfg, p: &[Vec<f32>], inp: &[u8], tgt: &[u8], b: usize) -> Act {
    let (t, d, v) = (c.t, c.d, c.v);
    let n = b * t;
    let mut x = vec![0.0f32; n * d];
    for r in 0..n {
        let tok = inp[r] as usize;
        let pos = r % t;
        let xr = &mut x[r * d..(r + 1) * d];
        for j in 0..d {
            xr[j] = p[0][tok * d + j] + p[1][pos * d + j];
        }
    }
    let mut la = Vec::with_capacity(c.l);
    for l in 0..c.l {
        let (ln1, m1, r1) = ln_fwd(&x, &p[pl(l, 0)], &p[pl(l, 1)], n, d);
        let qkv = linear_fwd(&ln1, &p[pl(l, 2)], &p[pl(l, 3)], n, d, 3 * d);
        let (att, ay) = attn_fwd(&qkv, b, t, d, c.h);
        let proj = linear_fwd(&ay, &p[pl(l, 4)], &p[pl(l, 5)], n, d, d);
        let mut xm = x.clone();
        for i in 0..n * d {
            xm[i] += proj[i];
        }
        let (ln2, m2, r2) = ln_fwd(&xm, &p[pl(l, 6)], &p[pl(l, 7)], n, d);
        let hp = linear_fwd(&ln2, &p[pl(l, 8)], &p[pl(l, 9)], n, d, c.f);
        let ha: Vec<f32> = hp.iter().map(|&z| gelu(z)).collect();
        let o = linear_fwd(&ha, &p[pl(l, 10)], &p[pl(l, 11)], n, c.f, d);
        let mut xn = xm.clone();
        for i in 0..n * d {
            xn[i] += o[i];
        }
        la.push(LAct { x, ln1, m1, r1, qkv, att, ay, xm, ln2, m2, r2, hp, ha });
        x = xn;
    }
    let (lnf, mf, rf) = ln_fwd(&x, &p[pf(c, 0)], &p[pf(c, 1)], n, d);
    let mut probs = vec![0.0f32; n * v];
    mm(&lnf, &p[pf(c, 2)], &mut probs, n, d, v, false);
    let mut loss = 0.0f64;
    for r in 0..n {
        let row = &mut probs[r * v..(r + 1) * v];
        let mx = row.iter().cloned().fold(f32::NEG_INFINITY, f32::max);
        let mut s = 0.0f32;
        for z in row.iter_mut() {
            *z = (*z - mx).exp();
            s += *z;
        }
        for z in row.iter_mut() {
            *z /= s;
        }
        loss -= (row[tgt[r] as usize].max(1e-30) as f64).ln();
    }
    loss /= n as f64;
    Act { b, inp: inp.to_vec(), tgt: tgt.to_vec(), la, xf: x, lnf, mf, rf, probs, loss }
}

fn backward(c: &Cfg, p: &[Vec<f32>], a: &Act, g: &mut [Vec<f32>]) {
    let (t, d, v) = (c.t, c.d, c.v);
    let b = a.b;
    let n = b * t;
    let mut dlog = a.probs.clone();
    for r in 0..n {
        dlog[r * v + a.tgt[r] as usize] -= 1.0;
    }
    let inv = 1.0 / n as f32;
    for z in dlog.iter_mut() {
        *z *= inv;
    }
    let dlnf = {
        let (gl, gr) = g.split_at_mut(pf(c, 2));
        let _ = gl;
        linear_bwd(&a.lnf, &p[pf(c, 2)], &dlog, n, d, v, &mut gr[0], None)
    };
    let mut dx = {
        let (g0, g1) = {
            let (lo, hi) = g.split_at_mut(pf(c, 1));
            (&mut lo[pf(c, 0)], &mut hi[0])
        };
        ln_bwd(&dlnf, &a.xf, &a.mf, &a.rf, &p[pf(c, 0)], n, d, g0, g1)
    };
    for l in (0..c.l).rev() {
        let la = &a.la[l];
        // MLP
        let dha = {
            let (lo, hi) = g.split_at_mut(pl(l, 11));
            linear_bwd(&la.ha, &p[pl(l, 10)], &dx, n, c.f, d, &mut lo[pl(l, 10)], Some(&mut hi[0]))
        };
        let mut dhp = dha;
        for i in 0..n * c.f {
            dhp[i] *= gelu_d(la.hp[i]);
        }
        let dln2 = {
            let (lo, hi) = g.split_at_mut(pl(l, 9));
            linear_bwd(&la.ln2, &p[pl(l, 8)], &dhp, n, d, c.f, &mut lo[pl(l, 8)], Some(&mut hi[0]))
        };
        let dxm_ln = {
            let (lo, hi) = g.split_at_mut(pl(l, 7));
            ln_bwd(&dln2, &la.xm, &la.m2, &la.r2, &p[pl(l, 6)], n, d, &mut lo[pl(l, 6)], &mut hi[0])
        };
        let mut dxm = dx;
        for i in 0..n * d {
            dxm[i] += dxm_ln[i];
        }
        // attention
        let day = {
            let (lo, hi) = g.split_at_mut(pl(l, 5));
            linear_bwd(&la.ay, &p[pl(l, 4)], &dxm, n, d, d, &mut lo[pl(l, 4)], Some(&mut hi[0]))
        };
        let dqkv = attn_bwd(&day, &la.qkv, &la.att, b, t, d, c.h);
        let dln1 = {
            let (lo, hi) = g.split_at_mut(pl(l, 3));
            linear_bwd(&la.ln1, &p[pl(l, 2)], &dqkv, n, d, 3 * d, &mut lo[pl(l, 2)], Some(&mut hi[0]))
        };
        let dx_ln = {
            let (lo, hi) = g.split_at_mut(pl(l, 1));
            ln_bwd(&dln1, &la.x, &la.m1, &la.r1, &p[pl(l, 0)], n, d, &mut lo[pl(l, 0)], &mut hi[0])
        };
        for i in 0..n * d {
            dxm[i] += dx_ln[i];
        }
        dx = dxm;
    }
    for r in 0..n {
        let tok = a.inp[r] as usize;
        let pos = r % t;
        for j in 0..d {
            g[0][tok * d + j] += dx[r * d + j];
            g[1][pos * d + j] += dx[r * d + j];
        }
    }
}

struct Adam {
    m: Vec<Vec<f32>>,
    v: Vec<Vec<f32>>,
    t: i32,
}
impl Adam {
    fn step(&mut self, p: &mut [Vec<f32>], g: &[Vec<f32>], lr: f32) {
        self.t += 1;
        let (b1, b2) = (0.9f32, 0.95f32);
        let bc1 = 1.0 - b1.powi(self.t);
        let bc2 = 1.0 - b2.powi(self.t);
        for k in 0..p.len() {
            for i in 0..p[k].len() {
                let gi = g[k][i];
                let m = b1 * self.m[k][i] + (1.0 - b1) * gi;
                let v = b2 * self.v[k][i] + (1.0 - b2) * gi * gi;
                self.m[k][i] = m;
                self.v[k][i] = v;
                p[k][i] -= lr * (m / bc1) / ((v / bc2).sqrt() + 1e-8);
            }
        }
    }
}

fn clip(g: &mut [Vec<f32>], maxn: f64) -> f64 {
    let mut s = 0.0f64;
    for t in g.iter() {
        for &x in t {
            s += (x as f64) * (x as f64);
        }
    }
    let nrm = s.sqrt();
    if nrm > maxn {
        let k = (maxn / nrm) as f32;
        for t in g.iter_mut() {
            for x in t.iter_mut() {
                *x *= k;
            }
        }
    }
    nrm
}

fn grad_check() -> bool {
    THREADS.store(3, Ordering::Relaxed);
    let c = Cfg { v: 11, t: 5, d: 8, h: 2, f: 16, l: 2 };
    let mut rng = Rng(42);
    let mut p = init(&c, &mut rng);
    // make LN params and biases non-trivial so their grads are tested too
    for t in p.iter_mut() {
        for x in t.iter_mut() {
            *x += rng.normal() * 0.3;
        }
    }
    let b = 2;
    let inp: Vec<u8> = (0..b * c.t).map(|_| rng.below(c.v) as u8).collect();
    let tgt: Vec<u8> = (0..b * c.t).map(|_| rng.below(c.v) as u8).collect();
    let a = forward(&c, &p, &inp, &tgt, b);
    let mut g = zeros_like(&c);
    backward(&c, &p, &a, &mut g);
    let eps = 3e-3f32;
    let mut worst = 0.0f64;
    let mut bad = 0;
    let mut checked = 0;
    for k in 0..p.len() {
        for _ in 0..6 {
            let i = rng.below(p[k].len());
            let old = p[k][i];
            p[k][i] = old + eps;
            let lp = forward(&c, &p, &inp, &tgt, b).loss;
            p[k][i] = old - eps;
            let lm = forward(&c, &p, &inp, &tgt, b).loss;
            p[k][i] = old;
            let num = (lp - lm) / (2.0 * eps as f64);
            let ana = g[k][i] as f64;
            let err = (num - ana).abs();
            let tol = 2e-3 + 3e-2 * num.abs();
            checked += 1;
            if err > tol {
                bad += 1;
                eprintln!("tensor {k} idx {i}: analytic {ana:.6} numeric {num:.6}");
            }
            if err > worst {
                worst = err;
            }
        }
    }
    println!("grad check: {checked} coordinates, {bad} bad, worst abs err {worst:.2e}");
    // threads must not change results
    THREADS.store(1, Ordering::Relaxed);
    let a1 = forward(&c, &p, &inp, &tgt, b);
    let mut g1 = zeros_like(&c);
    backward(&c, &p, &a1, &mut g1);
    let same = a1.loss == a.loss && g1 == g;
    println!("1 thread vs 3 threads identical: {same}");
    bad == 0 && same
}

fn arg(args: &[String], name: &str) -> String {
    for i in 0..args.len() {
        if args[i] == name && i + 1 < args.len() {
            return args[i + 1].clone();
        }
    }
    panic!("missing argument {name}");
}

fn pkg_temp_zone() -> Option<String> {
    for i in 0..32 {
        let ty = format!("/sys/class/thermal/thermal_zone{i}/type");
        if let Ok(s) = std::fs::read_to_string(&ty) {
            if s.trim() == "x86_pkg_temp" {
                return Some(format!("/sys/class/thermal/thermal_zone{i}/temp"));
            }
        }
    }
    None
}
fn read_temp(z: &Option<String>) -> i64 {
    match z {
        Some(p) => std::fs::read_to_string(p).ok().and_then(|s| s.trim().parse().ok()).unwrap_or(0),
        None => 0,
    }
}

fn window(data: &[u8], t: usize, rng: &mut Rng) -> Vec<u8> {
    let s = rng.below(data.len() - t - 1);
    data[s..s + t + 1].to_vec()
}

fn train(args: &[String]) {
    let dir = arg(args, "--date");
    let names: Vec<String> = arg(args, "--rafturi").split(',').map(|s| s.to_string()).collect();
    let martor = arg(args, "--martor");
    let busola_f = arg(args, "--busola");
    let seed: u64 = arg(args, "--samanta").parse().unwrap();
    let steps: usize = arg(args, "--pasi").parse().unwrap();
    let lot: usize = arg(args, "--lot").parse().unwrap();
    let lotb: usize = arg(args, "--lot-busola").parse().unwrap();
    let nth: usize = arg(args, "--fire").parse().unwrap();
    let jurnal = arg(args, "--jurnal");
    let lr_max: f32 = 1e-3;
    let warm = 50usize;
    let block = 50usize;
    let temp_stop = 90_000i64;
    let temp_go = 82_000i64;
    THREADS.store(nth, Ordering::Relaxed);
    let c = Cfg { v: 256, t: 128, d: 256, h: 4, f: 1024, l: 4 };
    let shelves: Vec<Vec<u8>> = names
        .iter()
        .map(|nm| std::fs::read(format!("{dir}/{nm}.bin")).expect("shelf file"))
        .collect();
    let mi = names.iter().position(|x| *x == martor).expect("martor among shelves");
    let busola = std::fs::read(&busola_f).expect("busola file");
    let nparams: usize = sizes(&c).iter().sum();
    eprintln!(
        "cantar_mic 0.1.0: {} x {}, T {}, params {}, lot {}, lot busola {}, pasi {}, samanta {}, fire {}",
        c.l, c.d, c.t, nparams, lot, lotb, steps, seed, nth
    );
    for (nm, s) in names.iter().zip(shelves.iter()) {
        eprintln!("  raft {nm}: {} octeti{}", s.len(), if *nm == martor { " (martor amestecat)" } else { "" });
    }
    eprintln!("  busola: {} octeti", busola.len());
    let mut rng_init = Rng(seed.wrapping_mul(1_000_003).wrapping_add(1));
    let mut rng_win = Rng(seed.wrapping_mul(1_000_003).wrapping_add(2));
    let mut rng_bus = Rng(7_777); // same compass batches for every seed
    let mut p = init(&c, &mut rng_init);
    let mut adam = Adam { m: zeros_like(&c), v: zeros_like(&c), t: 0 };
    let zone = pkg_temp_zone();
    let mut out = String::new();
    let mut bin: Vec<u8> = Vec::new();
    let mut btg: Vec<u8> = Vec::new();
    let mut win_counter: u64 = 0;
    let mut pauses = 0usize;
    let t0 = Instant::now();
    for step in 0..steps {
        // thermal guard
        if read_temp(&zone) >= temp_stop {
            pauses += 1;
            while read_temp(&zone) > temp_go {
                std::thread::sleep(std::time::Duration::from_secs(5));
            }
        }
        if step % block == 0 {
            bin.clear();
            btg.clear();
            for _ in 0..lotb {
                let w = window(&busola, c.t, &mut rng_bus);
                bin.extend_from_slice(&w[..c.t]);
                btg.extend_from_slice(&w[1..]);
            }
        }
        let lr = if step < warm {
            lr_max * (step + 1) as f32 / warm as f32
        } else {
            let pr = (step - warm) as f32 / (steps - warm).max(1) as f32;
            lr_max * (0.1 + 0.9 * 0.5 * (1.0 + (std::f32::consts::PI * pr).cos()))
        };
        let before = forward(&c, &p, &bin, &btg, lotb).loss;
        let mut counts = vec![0usize; names.len()];
        let mut inp = Vec::with_capacity(lot * c.t);
        let mut tgt = Vec::with_capacity(lot * c.t);
        for _ in 0..lot {
            let r = rng_win.below(names.len());
            counts[r] += 1;
            let mut w = window(&shelves[r], c.t, &mut rng_win);
            win_counter += 1;
            if r == mi {
                // shuffle the symbols of this window (seed and window number)
                let mut pr = Rng(seed ^ win_counter.wrapping_mul(0xD1B5_4A32_D192_ED03));
                for i in (1..w.len()).rev() {
                    let j = pr.below(i + 1);
                    w.swap(i, j);
                }
            }
            inp.extend_from_slice(&w[..c.t]);
            tgt.extend_from_slice(&w[1..]);
        }
        let a = forward(&c, &p, &inp, &tgt, lot);
        let mut g = zeros_like(&c);
        backward(&c, &p, &a, &mut g);
        drop(a);
        let gn = clip(&mut g, 1.0);
        adam.step(&mut p, &g, lr);
        let after = forward(&c, &p, &bin, &btg, lotb).loss;
        out.push_str(&format!("{},{:.6e},{:.7},{:.7}", step, lr, before, after));
        for k in &counts {
            out.push_str(&format!(",{k}"));
        }
        out.push('\n');
        if step % 10 == 0 || step + 1 == steps {
            std::fs::write(&jurnal, &out).expect("write log");
            eprintln!(
                "pas {step}: busola {before:.4} -> {after:.4}, norma {gn:.3}, {:.1} s, temp {} C, pauze {pauses}",
                t0.elapsed().as_secs_f64(),
                read_temp(&zone) / 1000
            );
        }
    }
    std::fs::write(&jurnal, &out).expect("write log");
    eprintln!("gata: {} pasi in {:.1} s, pauze termice {pauses}", steps, t0.elapsed().as_secs_f64());
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    match args.get(1).map(|s| s.as_str()) {
        Some("test") => {
            if !grad_check() {
                std::process::exit(1);
            }
        }
        Some("antreneaza") => train(&args),
        Some("p5") => p5::run(&args),
        Some("p5-test") => {
            if !p5::self_test() {
                std::process::exit(1);
            }
        }
        _ => {
            eprintln!("usage: cantar_mic test | antreneaza ... | p5 ... | p5-test");
            std::process::exit(2);
        }
    }
}
