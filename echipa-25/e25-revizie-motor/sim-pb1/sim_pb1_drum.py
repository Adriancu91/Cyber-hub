#!/usr/bin/env python3
"""SIM-PB1, informative: the median v_arm / v_f32 along the 4,000 steps (S1, sigma constant), 20,000 values.
Same model as sim_pb1.py (imported). Run: python3 -I sim_pb1_drum.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, sim_pb1 as s

s.N = 20_000
rng = np.random.default_rng(2)
sig0 = (10.0 ** rng.uniform(-7, -1, s.N)).astype(np.float32)
v = np.zeros(s.N, np.float32)
for t in range(s.WARM):
    g = rng.standard_normal(s.N, dtype=np.float32) * sig0
    v = s.B2 * v + (1 - s.B2) * g * g
vf = v.copy(); cz = s.enc(v, rng.integers(0, 1 << 15, s.N, dtype=np.uint64)); cn = s.enc(v, np.uint64(0x4000))
print("pasul  mediana_cu_zar  mediana_fara_zar")
for t in range(1, s.STEPS + 1):
    g = rng.standard_normal(s.N, dtype=np.float32) * sig0
    g2 = (1 - s.B2) * g * g
    vf = s.B2 * vf + g2
    cz = s.enc(s.B2 * s.dec(cz) + g2, rng.integers(0, 1 << 15, s.N, dtype=np.uint64))
    cn = s.enc(s.B2 * s.dec(cn) + g2, np.uint64(0x4000))
    if t in (50, 100, 250, 500, 1000, 2000, 4000):
        print(f"{t}  {np.median(s.dec(cz)/vf):.4f}  {np.median(s.dec(cn)/vf):.4f}")
