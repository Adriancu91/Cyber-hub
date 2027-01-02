# Martorul in Python pentru regula 7 (proba la intamplare, 0.3.0), doar pentru comparatie: python3 -I martor_proba.py <dosar> <samanta> <n> <grup>...
# Scrie pe iesire ce trebuie sa fie in proba_ids.tsv. Regulile 1-5 ca in martor.py; rangul = sha256("samanta\tid").
import hashlib, json, os, sys
d, sam, n, grupe = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]
dom = [l.split("\t")[:2] for l in open(os.path.join(d, "domenii.tsv"), encoding="utf-8").read().splitlines() if l.strip() and not l.startswith("#") and "\t" in l]
nume = []
for r, x in dom:
    if x not in nume: nume.append(x)
raf = {}
for l in open(os.path.join(d, "rafturi.tsv"), encoding="utf-8").read().splitlines():
    p = l.split("\t")
    if p and p[0]: raf[p[0]] = ([x for x in (p[2] if len(p) > 2 else "").split(",") if x], [x for x in (p[3] if len(p) > 3 else "").split(",") if x])
w2 = {l.split("\t")[0] for l in open(os.path.join(d, "w2_id_titlu.tsv"), encoding="utf-8").read().splitlines() if l}
lc = [l.strip().replace("_", " ") for l in open(os.path.join(d, "calitate.txt"), encoding="utf-8") if l.strip()]
cal = {str(o["id"]) for o in map(json.loads, open(os.path.join(d, "categorii.jsonl"), encoding="utf-8")) if any(c.replace("_", " ") in lc for c in o.get("categorii", []) + o.get("din_formate", []))}
alese = {g: [] for g in grupe}
for l in open(os.path.join(d, "articole.jsonl"), encoding="utf-8"):
    if not l.strip(): continue
    try: o = json.loads(l); i, t = str(o["id"]), o["text"]
    except Exception: continue
    if i not in raf: continue
    rr, ss = raf[i]
    if "AFARA-automat" in rr + ss or "SEMN-in-viata" in rr + ss or len(t) < 300: continue
    ds = {x for r, x in dom if r in rr}
    w = len(t.split())
    for g in grupe:
        dn, ciot = (g[:-5], True) if g.endswith(":ciot") else (g, False)
        ok = bool(ds - {x for x in nume if x.startswith("Dx-")}) if dn == "TOTAL" else dn in ds
        if ok and (not ciot or w < 100):
            alese[g].append((hashlib.sha256((sam + "\t" + i).encode()).hexdigest(), i, w, int(i in w2), int(i in cal), hashlib.sha256(t.encode()).hexdigest()))
print(f"# proba numara_domenii, samanta {sam}, n {n}")
for g in grupe: print(f"# grup {g}: {min(n, len(alese[g]))} alese din {len(alese[g])}")
print("grup\tnr\tid\tcuvinte\tw2\tcalitate\tsha256_text")
for g in grupe:
    for k, (_, i, w, iw, q, h) in enumerate(sorted(alese[g])[:n]): print(f"{g}\t{k + 1}\t{i}\t{w}\t{iw}\t{q}\t{h}")
