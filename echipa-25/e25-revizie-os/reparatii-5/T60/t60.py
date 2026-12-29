#!/usr/bin/env python3
"""RO60-1 (e25-revizie-os, trecerea 60): a #513 row refused before step 1 ends the list GATA.

Model on the CPU of two pieces of the OS, with their word lists read from the OS source given as argument:
  - ciclu.rs `train_verdicts`: which report lines become the summary ("kronos --gpu: antrenare " + one of `ends`);
  - coada_lista.rs `verdict`: GATA unless a summary line holds one of `BAD`.
The report of a refused row is built from the real refusal texts of `train_513_resident` (gpu_i14.rs: every
`lines.push(...)` right before a `return Ok(false)` without a verdict word), after the mini run's TRECE, plus the
row the fix adds (only if the source has it). Expected: ESUAT and "NU A RULAT" in the summary, for every refusal.
Usage: python3 t60.py <OS checkout>
"""
import re
import sys

root = sys.argv[1]
i14 = open(f"{root}/kernel/src/drivers/gpu_i14.rs", encoding="utf-8").read().split("\n")
ciclu = open(f"{root}/kernel/src/shell/ciclu.rs", encoding="utf-8").read()
coada = open(f"{root}/kernel/src/shell/coada_lista.rs", encoding="utf-8").read()

ends = re.findall(r'"([^"]*)"', re.search(r"let ends = \[([^\]]*)\]", ciclu).group(1))
bad = re.findall(r'"([^"]*)"', re.search(r"const BAD: \[&str; \d+\] = \[([^\]]*)\]", coada).group(1))
bad.append("PACHETUL CERUT NU E PE DISC")  # NOT_THERE, a constant elsewhere (does not matter here)

start = next(i for i, l in enumerate(i14) if l.startswith("fn train_513_resident"))
stop = next(i for i in range(start + 1, len(i14)) if re.match(r"^(pub(\(crate\))? )?fn ", i14[i]))
refusals, buf = [], None
for l in i14[start:stop]:
    if "lines.push(" in l:
        buf = ""
    if buf is not None:
        buf += " " + l.strip()
    if "return Ok(false)" in l and buf:
        m = re.search(r'format!\(\s*"((?:[^"\\]|\\.)*)"', buf)
        if m and not any(w in m.group(1) for w in ("NU A RULAT", "NU A TERMINAT", "NU TRECE")):
            refusals.append(m.group(1))
        buf = None

fixed = "RO60-1 (e25-revizie-os)" in "\n".join(i14)
tag = "antrenare #513 pe placa (arena in VRAM)"
mini = "gpu0: kronos --gpu: antrenare mini pe placa (arena in VRAM): TRECE (antrenarea cu arena in VRAM = oracolul)"


def fill(fmt):
    out, k = fmt, 0
    while "{}" in out:
        out = out.replace("{}", ["gpu0", tag][k] if k < 2 else "X", 1)
        k += 1
    return out


def train_verdicts(text):
    rows = []
    for l in text.split("\n"):
        at = l.find("kronos --gpu: antrenare ")
        if at < 0:
            continue
        r = l[at + len("kronos --gpu: "):].strip()
        if any(e in r for e in ends):
            rows.append(r)
    return "; ".join(rows) if rows else "antrenare mini pe placa: niciun rezultat (vezi raportul)"


fails = 0
for f in refusals:
    rep = [mini, fill(f)]
    if fixed:
        rep.append("gpu0: kronos --gpu: antrenare #513 pe placa: NU A RULAT: refuzat inainte de primul pas (vezi randul de mai sus); nimic trimis")
    summary = "kronos: lant: gpu0: rezultat lant: toti pasii au trecut; " + train_verdicts("\n".join(rep))
    word = "ESUAT" if any(b in summary for b in bad) else "GATA"
    ok = word == "ESUAT" and "NU A RULAT" in summary
    fails += not ok
    print(f"{'TRECE' if ok else 'PICA '} {word:5} {f[:110]}")
print(f"refuzuri inainte de primul pas fara rand de verdict: {len(refusals)}; reparatia in sursa: {'DA' if fixed else 'NU'}; "
      f"{'TOATE TREC' if fails == 0 else f'{fails} PICA'}")
sys.exit(1 if fails else 0)
