#!/usr/bin/env python3
"""T95 (e25-revizie-os, trecerea 95): pe părțile CI cu un singur scenariu, limita scenariului vine înaintea limitei jobului?
Scris de noi. Citește doar fișierele depozitului OS. Folosire: python3 -I proba.py <depozitul OS> <ci.yml de verificat>
Timpul de dinainte de ceasul scenariului: 17 min la viteza obișnuită (planul P6-767: partea întreagă 137 min la ~120 min
de scenariu), înmulțit cu 1,3 și 2,3 pentru mașinile lente (P6-446)."""
import re, subprocess, sys, os
osd, ci = sys.argv[1], sys.argv[2]
txt = open(ci).read()
# limita jobului build-and-test: primul timeout-minutes după "build-and-test:"
job = txt[txt.index("  build-and-test:"):]
job_min = int(re.search(r"\n    timeout-minutes: (\d+)", job).group(1))
lim = {}
for line in open(os.path.join(osd, "tests/scenarios.txt")):
    if line.startswith("#") or "|" not in line: continue
    f = line.rstrip("\n").split("|")
    m = re.search(r"(?:^|\s)timeout=(\d+)", f[-1])
    lim[f[0].strip()] = int(m.group(1)) if m else 60
single = []
for k in range(1, 41):
    out = subprocess.run([sys.executable, "-I", os.path.join(osd, "tools/shard.py"), f"{k}/40", "--treapta", "oficiala",
                          os.path.join(osd, "tests/scenarios.txt"), os.path.join(osd, "tests/durate-ci.txt")],
                         capture_output=True, text=True, cwd=osd).stdout.split()
    if len(out) == 1 and lim.get(out[0], 60) >= 3 * 3600:
        single.append((f"teste-{k}", out[0], lim[out[0]]))
print(f"limita jobului: {job_min} min; părți cu un singur scenariu lung: {len(single)}")
bad = 0; total = 0
for parte, name, s in single:
    for f in (1.0, 1.3, 2.3):
        inainte = 17 * f
        cine = "jobul taie intai" if inainte + s / 60 > job_min else "scenariul intai"
        total += 1; bad += cine.startswith("jobul")
        print(f"  {parte} {name}: {s/60:.0f} min + {inainte:.0f} min inainte (x{f}) = {inainte + s/60:.0f} min -> {cine}")
print(f"REZULTAT: {bad} / {total} cu jobul taiat inaintea mesajului scenariului")
sys.exit(1 if bad else 0)
