#!/usr/bin/env python3
"""Socoteala tranzitului unui micro-lot pe faza pe simboluri (6 x 512), scrisă de noi din citirea codului
Cyber-GPU 61b75ce (batch_ram.rs staged; train_step.rs batch_uploads; layer.rs EmbSegments::tokens),
pusă față în față cu rândurile MĂSURATE din raport. Doar procesor; nimic despre placă."""
import math, re, sys

ROWS = 6 * 512
def r256(n): return -(-n // 256) * 256
def tranzit(d):
    ins = 3 * r256(4 * ROWS)            # tok, tgt, rows
    ins += r256(4 * (d + 1)) + r256(4 * d)   # off (d+1), dst (d)
    out = r256(4 * ROWS) + r256(4)      # pierderile pe rând, norma
    return ins + out, ins + r256(4 * ROWS)   # (tranzit, capătul pierderilor)

def prim(f, lim):
    return next(d for d in range(1, 16385) if f(d) > lim)

raport = sys.argv[1]
pat = re.compile(r"tranzitul pe procesor \(P6-680, A\), pasul (\d+): distincte ([\d /]+) \(.*?tranzit ([\d /]+) B; capatul pierderilor ([\d /]+) B")
ok = tot = 0; ds = []
for line in open(raport, encoding="utf-8", errors="replace"):
    m = pat.search(line)
    if not m: continue
    d = [int(x) for x in m.group(2).split("/")]
    t = [int(x) for x in m.group(3).split("/")]
    c = [int(x) for x in m.group(4).split("/")]
    for di, ti, ci in zip(d, t, c):
        tot += 1; ds.append(di)
        if tranzit(di) == (ti, ci): ok += 1
        else: print("DIFERIT pasul", m.group(1), di, ti, ci, tranzit(di))
print(f"F-1: {ok} / {tot} perechi la octet")
print(f"F-2: d = 3072 -> {tranzit(3072)[0]} B")
print(f"F-3: tranzit > 73728 de la d = {prim(lambda d: tranzit(d)[0], 73728)}; > 61440 de la d = {prim(lambda d: tranzit(d)[0], 61440)}")
print(f"F-4: capatul pierderilor > 61440 de la d = {prim(lambda d: tranzit(d)[1], 61440)}")
V = 16384; n = ROWS
mu = V * (1 - (1 - 1 / V) ** n)
var = V * (1 - 1 / V) ** n + V * (V - 1) * (1 - 2 / V) ** n - (V * (1 - 1 / V) ** n) ** 2
sd = math.sqrt(var); m = sum(ds) / len(ds)
print(f"F-5: media masurata {m:.1f} (min {min(ds)}, max {max(ds)}); asteptat {mu:.1f} +- {sd:.1f} (3 sigma / sqrt(48) = {3*sd/math.sqrt(len(ds)):.1f})")
print(f"     primul lot rotunjit la 4 KiB: 71936 -> {-(-71936 // 4096) * 4096}; 59648 -> {-(-59648 // 4096) * 4096}; 60160 -> {-(-60160 // 4096) * 4096}")
