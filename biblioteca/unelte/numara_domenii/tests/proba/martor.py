# Martorul in Python (doar pentru comparatie, regulile din src/lib.rs): python3 -I martor.py <dosar>
import json, sys, os
d = sys.argv[1]
dom = [l.split("\t")[:2] for l in open(os.path.join(d, "domenii.tsv"), encoding="utf-8").read().splitlines() if l.strip() and not l.startswith("#") and "\t" in l]
nume = []
for r, x in dom:
    if x not in nume: nume.append(x)
raf = {}
for l in open(os.path.join(d, "rafturi.tsv"), encoding="utf-8").read().splitlines():
    p = l.split("\t")
    if p and p[0]:
        raf[p[0]] = ([x for x in (p[2] if len(p) > 2 else "").split(",") if x], [x for x in (p[3] if len(p) > 3 else "").split(",") if x])
w2 = {l.split("\t")[0] for l in open(os.path.join(d, "w2_id_titlu.tsv"), encoding="utf-8").read().splitlines() if l}
cal = set()
lc = [l.strip().replace("_", " ") for l in open(os.path.join(d, "calitate.txt"), encoding="utf-8") if l.strip()]
for l in open(os.path.join(d, "categorii.jsonl"), encoding="utf-8"):
    o = json.loads(l)
    if any(c.replace("_", " ") in lc for c in o.get("categorii", []) + o.get("din_formate", [])): cal.add(str(o["id"]))
z = lambda: dict(articole=0, cuvinte=0, articole_w2=0, cuvinte_w2=0, cioturi=0, cuvinte_cioturi=0, calitate=0, cuvinte_calitate=0)
pe = {n: z() for n in nume}; tot = z(); c = dict(citite=0, stricate=0, fara_rand=0, A=0, V=0, S=0, F=0, X=0)
def add(n, w, iw, q):
    n["articole"] += 1; n["cuvinte"] += w
    if q: n["calitate"] += 1; n["cuvinte_calitate"] += w
    if iw: n["articole_w2"] += 1; n["cuvinte_w2"] += w
    if w < 100: n["cioturi"] += 1; n["cuvinte_cioturi"] += w
for l in open(os.path.join(d, "articole.jsonl"), encoding="utf-8"):
    if not l.strip(): continue
    c["citite"] += 1
    try: o = json.loads(l); i, t = str(o["id"]), o["text"]
    except Exception: c["stricate"] += 1; continue
    if i not in raf: c["fara_rand"] += 1; continue
    rr, ss = raf[i]
    if "AFARA-automat" in rr + ss: c["A"] += 1; continue
    if "SEMN-in-viata" in rr + ss: c["V"] += 1; continue
    if len(t) < 300: c["S"] += 1; continue
    ds = sorted({nume.index(x) for r, x in dom if r in rr})
    if not ds: c["F"] += 1; continue
    w = len(t.split())
    for k in ds: add(pe[nume[k]], w, i in w2, i in cal)
    if any(not nume[k].startswith("Dx-") for k in ds): add(tot, w, i in w2, i in cal)
    else: c["X"] += 1
print(json.dumps(dict(c=c, pe=pe, tot=tot), ensure_ascii=False, sort_keys=True))
