"""Măsura „cât de departe e stilul nostru de W2” (runda a zecea, WIKITEXT.md §3), scrisă de e25-pachete. Doar biblioteca
standard + pyarrow (citirea copiei W2 publice). Pe articolele care sunt și în W2 (după id), compară textul desfăcut de
`pachet_kronos::wikitext` (programul `desface`) cu textul W2 al aceluiași id:
  întocmai  — rânduri nevide ale W2 care apar ca rând întocmai în textul nostru;
  aproape   — la fel, după ce ambele rânduri pierd spațiile, semnele de punctuație și literele mari;
  invers    — rândurile noastre nevide care apar întocmai în W2 (cât din ce scriem e „în stilul lor”);
  lungimea  — octeții noștri / octeții W2.
Articolele schimbate după noiembrie 2023 trag cifrele în jos oricum (nu e doar stilul).
    python3 -I masura_stil_w2.py <articole.jsonl> <dosar W2 cu train-*.parquet> [<pylib>] [--rau N]
"""
import json
import sys
import unicodedata
from pathlib import Path

art_f, w2d = Path(sys.argv[1]), Path(sys.argv[2])
rest = sys.argv[3:]
rau = 0
if "--rau" in rest:
    rau = int(rest[rest.index("--rau") + 1])
    del rest[rest.index("--rau"):rest.index("--rau") + 2]
if rest:
    sys.path.insert(0, rest[0])
import pyarrow.parquet as pq  # noqa: E402

art = {}
for r in art_f.open(encoding="utf-8"):
    d = json.loads(r)
    art[d["id"]] = d
w2 = {}
for f in sorted(w2d.glob("train-*.parquet")):
    t = pq.read_table(f, columns=["id", "text"])
    for i, tx in zip(t.column("id").to_pylist(), t.column("text").to_pylist()):
        if i in art:
            w2[i] = tx


def aprox(s):
    return "".join(c for c in s.casefold() if not (c.isspace() or unicodedata.category(c)[0] in "PZS"))


tot = int_ = apr = inv_tot = inv = lo = lw = 0
per = []
for i, x in w2.items():
    noi = art[i]["text"]
    ln = [r for r in noi.split("\n") if r.strip()]
    lw2 = [r for r in x.split("\n") if r.strip()]
    sn, sa = set(ln), {aprox(r) for r in ln}
    sw = set(lw2)
    a = sum(1 for r in lw2 if r in sn)
    b = sum(1 for r in lw2 if r in sn or aprox(r) in sa)
    tot += len(lw2)
    int_ += a
    apr += b
    inv_tot += len(ln)
    inv += sum(1 for r in ln if r in sw)
    lo += len(noi.encode())
    lw += len(x.encode())
    per.append((a / max(1, len(lw2)), i, art[i]["title"], [r for r in lw2 if r not in sn][:6], [r for r in ln if r not in sw][:6]))
print(f"articole comune {len(w2)} · rânduri W2 {tot}: întocmai {int_} ({100 * int_ / tot:.1f} %), "
      f"aproape {apr} ({100 * apr / tot:.1f} %) · rândurile noastre {inv_tot}: în W2 {inv} ({100 * inv / inv_tot:.1f} %)"
      f" · lungimea noastră / W2 = {lo / lw:.3f}")
for p in sorted(per)[:rau]:
    print(f"\n## {p[1]} {p[2]} ({100 * p[0]:.0f} %)\n  W2 fără pereche: {p[3]}\n  ale noastre fără pereche: {p[4]}")
