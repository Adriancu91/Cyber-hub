#!/usr/bin/env python3
"""SIM-PB1 (e25-revizie-motor, sesiunea 87): does v stored as u8.8 without dither drift away from f32 v within
4,000 steps when it starts from a settled v (a night's checkpoint), and does the dithered code stay on it?
Only the second moment v of AdamW is simulated; written from scratch from the rule in the study (u8.8 =
(f32 bits + add) >> 15, read back = code << 15). Run: python3 -I sim_pb1.py"""
import numpy as np

N = 100_000
B2 = 0.999
WARM = 20_000
STEPS = 4_000

def enc(v, add):
    b = v.astype(np.float32).view(np.uint32).astype(np.uint64)
    return ((b + add) >> 15).astype(np.uint32)

def dec(c):
    return (c.astype(np.uint32) << 15).view(np.float32)

def run(scen, seed=1):
    rng = np.random.default_rng(seed)
    sig0 = (10.0 ** rng.uniform(-7, -1, N)).astype(np.float32)
    v = np.zeros(N, np.float32)
    for t in range(WARM):
        g = rng.standard_normal(N, dtype=np.float32) * sig0
        v = B2 * v + (1 - B2) * g * g
    # one settled f32 v, coded once for both short arms (the same start point for all)
    vf = v.copy()
    cz = enc(v, rng.integers(0, 1 << 15, N, dtype=np.uint64))
    cn = enc(v, np.uint64(0x4000))
    for t in range(STEPS):
        f = t / STEPS
        s = {"S1": 1.0, "S2": 1.0 - 0.3 * f, "S3": 1.0 + 0.3 * f}[scen]
        g = rng.standard_normal(N, dtype=np.float32) * (sig0 * np.float32(s))
        g2 = (1 - B2) * g * g
        vf = B2 * vf + g2
        cz = enc(B2 * dec(cz) + g2, rng.integers(0, 1 << 15, N, dtype=np.uint64))
        cn = enc(B2 * dec(cn) + g2, np.uint64(0x4000))
    rz = dec(cz) / vf
    rn = dec(cn) / vf
    return float(np.median(rz)), float(np.median(rn)), float(np.mean(np.sqrt(vf / dec(cn)))), int(np.sum(~np.isfinite(rn)) + np.sum(~np.isfinite(rz)))

if __name__ == "__main__":
    print("scenariu  mediana_cu_zar  mediana_fara_zar  pasul_relativ_fara_zar(media sqrt(vf/vn))  nefinite")
    for sc in ("S1", "S2", "S3"):
        z, n, st, nf = run(sc)
        print(f"{sc}  {z:.4f}  {n:.4f}  {st:.4f}  {nf}")
