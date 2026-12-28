# Martorul de măsurare al rețetei `dgt-tm-2012` v0 (DGT-TM, ediția 2013 = actele din 2012), sesiunea biblioteca, 28 dec 2026.
# Doar Python standard. Folosire: python3 -I tm_martor.py <Vol_2012_N.zip> [...] → numărătorile pe regulile TM1–TM6 (JSON).
# TM1: din fiecare fișier .tmx (un act, numele = numărul CELEX), segmentele <tuv lang="RO-RO"><seg>, în ordinea din fișier.
# TM2: ş ţ Ş Ţ (sedilă) → ș ț Ș Ț. TM3: actele de îndreptare (CELEX cu „R(”) afară întregi.
# TM4: segmentele fără nicio literă sau doar trimiteri la Jurnalul Oficial („JO L 196, 28.7.2011, p. 3.”) afară.
# TM5: un segment identic cu unul văzut înainte (în oricare act) afară. TM6: actele rămase sub 50 de cuvinte afară.
import json, sys, zipfile

SED = str.maketrans("şţŞŢ", "șțȘȚ")


def seg_ro(t):
    out, i = [], 0
    while True:
        a = t.find('<tuv lang="RO-RO">', i)
        if a < 0:
            return out
        b = t.find("<seg>", a); c = t.find("</seg>", b)
        if b < 0 or c < 0:
            return out
        s = t[b + 5:c]
        for x, y in (("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'"), ("&amp;", "&")):
            s = s.replace(x, y)
        out.append(s.strip())
        i = c


def doar_trimitere(s):
    return s.startswith("JO ") and s.endswith(".") and len(s) < 60


def cuv(s):
    return len(s.split())


n = {"acte": 0, "acte_cu_ro": 0, "seg_ro": 0, "cuv_ro": 0, "TM3_acte_indreptare": 0, "TM3_cuv": 0,
     "TM4_seg": 0, "TM5_seg_dubluri": 0, "TM5_cuv": 0, "TM6_acte_scurte": 0, "TM6_cuv": 0, "acte_raft": 0, "cuv_raft": 0}
vazute = set()
for zf in sys.argv[1:]:
    z = zipfile.ZipFile(zf)
    for nume in sorted(x for x in z.namelist() if x.endswith(".tmx")):
        n["acte"] += 1
        t = z.read(nume).decode("utf-16")
        segs = [s.translate(SED) for s in seg_ro(t)]
        if not segs:
            continue
        n["acte_cu_ro"] += 1; n["seg_ro"] += len(segs); w = sum(cuv(s) for s in segs); n["cuv_ro"] += w
        if "R(" in nume:
            n["TM3_acte_indreptare"] += 1; n["TM3_cuv"] += w
            continue
        bune = []
        for s in segs:
            if not any(ch.isalpha() for ch in s) or doar_trimitere(s):
                n["TM4_seg"] += 1
                continue
            if s in vazute:
                n["TM5_seg_dubluri"] += 1; n["TM5_cuv"] += cuv(s)
                continue
            vazute.add(s); bune.append(s)
        w = sum(cuv(s) for s in bune)
        if w < 50:
            n["TM6_acte_scurte"] += 1; n["TM6_cuv"] += w
            continue
        n["acte_raft"] += 1; n["cuv_raft"] += w
print(json.dumps(n, ensure_ascii=False))
