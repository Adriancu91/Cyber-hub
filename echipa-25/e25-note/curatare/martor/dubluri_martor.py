"""Martorul Python pentru §3 (dubluri) din REGULI-CURATARE.md. Scris separat de codul Rust."""
import json
from curata_martor import e_litera

BUCATA = 5          # cuvinte pe bucată
K = 64              # amprente MinHash
BENZI = 32          # benzi de câte 2 amprente (la Jaccard 0,5 o pereche ajunge candidată cu 99,99 %)
RAND = K // BENZI
P = (1 << 61) - 1
M64 = (1 << 64) - 1
TAU_MII = 500       # pragul (la mie), ales pe proba unelte/alege_prag.py (REGULI-CURATARE.md §3); nu se mai schimbă
TAU_C_MII = 800     # pragul cuprinderii (la mie), ales pe proba unelte/alege_prag_cuprins.py (§3b); nu se mai schimbă
MIN_CUV_C = 20      # textul mic trebuie să aibă cel puțin atâtea cuvinte ca să fie „cuprins” (pus dinainte, §3b)
PLAFON = 64         # o bucată aflată în mai mult de atâtea texte păstrate nu mai e folosită la căutarea candidaților

MARI_MICI = {**{chr(c): chr(c + 32) for c in range(0x41, 0x5B)},
             **{chr(c): chr(c + 32) for c in range(0xC0, 0xDF) if c != 0xD7},
             "Ă": "ă", "Â": "â", "Î": "î", "Ș": "ș", "Ț": "ț", "Ş": "ș", "Ţ": "ț", "ş": "ș", "ţ": "ț"}

def cuvinte_norm(text):
    out, cur = [], []
    for c in text:
        if e_litera(c) or "0" <= c <= "9":
            cur.append(MARI_MICI.get(c, c))
        elif cur:
            out.append("".join(cur)); cur = []
    if cur:
        out.append("".join(cur))
    return out

def fnv(s):
    h = 0xCBF29CE484222325
    for b in s.encode("utf-8"):
        h = ((h ^ b) * 0x100000001B3) & M64
    return h

def splitmix(seed):
    x = seed
    while True:
        x = (x + 0x9E3779B97F4A7C15) & M64
        z = x
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M64
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M64
        yield z ^ (z >> 31)

_g = splitmix(0x2525)
AB = []
for _ in range(K):
    a = next(_g) % (P - 1) + 1
    b = next(_g) % P
    AB.append((a, b))

def bucati(ws):
    if not ws:
        return set()
    if len(ws) < BUCATA:
        return {fnv(" ".join(ws))}
    return {fnv(" ".join(ws[i:i + BUCATA])) for i in range(len(ws) - BUCATA + 1)}

def amprente(S):
    return [min((a * (h % P) + b) % P for h in S) for a, b in AB]

def jd(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))

def dubluri(docs, tau_mii=TAU_MII, tau_c_mii=TAU_C_MII, plafon=PLAFON, toate=False):
    """docs: listă de (id, text), în ordine. Întoarce (raportul .jsonl, rezumatul .json). plafon=None: fără plafon;
    toate=True: fără benzi, fiecare text se compară cu toate cele păstrate (doar pentru măsură)."""
    exacte = {}
    pastrate = []          # (id, S, câte cuvinte)
    viu = []               # False = s-a dovedit cuprins într-un text venit după el
    galeti = {}
    postari = {}           # bucată -> listă de indici păstrați, sau None (plină)
    rap = []
    n = {"identice": 0, "aproape": 0, "goale": 0, "cuprinse": 0}
    comp = 0
    comp_c = 0
    for id_, text in docs:
        ws = cuvinte_norm(text)
        if not ws:
            rap.append(jd({"id": id_, "fel": "gol"})); n["goale"] += 1
            continue
        cheie = "\x1f".join(ws)
        if cheie in exacte:
            rap.append(jd({"id": id_, "fel": "identic", "dublura_lui": exacte[cheie]})); n["identice"] += 1
            continue
        S = bucati(ws)
        sig = amprente(S)
        benzi = [tuple(sig[RAND * j:RAND * j + RAND]) for j in range(BENZI)]
        cand = set()
        for j, bk in enumerate(benzi):
            cand.update(galeti.get((j, bk), ()))
        if toate:
            cand = set(range(len(pastrate)))
        best = None
        comp += len(cand)
        for c in sorted(cand):
            T = pastrate[c][1]
            inter = len(S & T)
            uni = len(S) + len(T) - inter
            if inter * 1000 >= tau_mii * uni:
                if best is None or inter * best[2] > best[1] * uni:
                    best = (c, inter, uni)
        # §3b: cuprins în. Loviturile în listele de căutare (doar texte vii); bucățile din liste pline = necunoscute.
        lov = {}
        necun = 0
        for h in S:
            if h in postari:
                p = postari[h]
                if p is None:
                    necun += 1
                else:
                    for k in p:
                        if viu[k]:
                            lov[k] = lov.get(k, 0) + 1
        inghite = None     # textul nou e „aproape” de unul păstrat, dar îl cuprinde și e mai mare: se păstrează cel nou
        if best is not None:
            c, inter, uni = best
            T = pastrate[c][1]
            if viu[c] and len(S) > len(T) and pastrate[c][2] >= MIN_CUV_C and inter * 1000 >= tau_c_mii * len(T):
                inghite = (c, inter)
            else:
                rap.append(jd({"id": id_, "fel": "aproape", "dublura_lui": pastrate[c][0], "comune": inter,
                               "reunite": uni, "jaccard_mii": inter * 1000 // uni}))
                n["aproape"] += 1
                continue
        mama = None
        if len(ws) >= MIN_CUV_C:
            for k in sorted(lov):
                T = pastrate[k][1]
                if len(T) >= len(S) and (lov[k] + necun) * 1000 >= tau_c_mii * len(S):
                    comp_c += 1
                    inter = len(S & T)
                    if inter * 1000 >= tau_c_mii * len(S) and (mama is None or inter > mama[1]):
                        mama = (k, inter)
        if mama is not None:
            k, inter = mama
            rap.append(jd({"id": id_, "fel": "cuprins", "mama": pastrate[k][0], "comune": inter, "bucati": len(S),
                           "cuprindere_mii": inter * 1000 // len(S)}))
            n["cuprinse"] += 1
            continue
        exacte[cheie] = id_
        kb = len(pastrate)
        pastrate.append((id_, S, len(ws)))
        viu.append(True)
        for j, bk in enumerate(benzi):
            galeti.setdefault((j, bk), []).append(kb)
        if inghite is not None:
            k, inter = inghite
            viu[k] = False
            T = pastrate[k][1]
            rap.append(jd({"id": pastrate[k][0], "fel": "cuprins", "mama": id_, "comune": inter,
                           "bucati": len(T), "cuprindere_mii": inter * 1000 // len(T)}))
            n["cuprinse"] += 1
        for k in sorted(lov):
            T = pastrate[k][1]
            if viu[k] and len(T) < len(S) and pastrate[k][2] >= MIN_CUV_C and (lov[k] + necun) * 1000 >= tau_c_mii * len(T):
                comp_c += 1
                inter = len(S & T)
                if inter * 1000 >= tau_c_mii * len(T):
                    viu[k] = False
                    rap.append(jd({"id": pastrate[k][0], "fel": "cuprins", "mama": id_, "comune": inter,
                                   "bucati": len(T), "cuprindere_mii": inter * 1000 // len(T)}))
                    n["cuprinse"] += 1
        for h in S:
            if h not in postari:
                postari[h] = [kb]
            else:
                p = postari[h]
                if p is not None:
                    if plafon is not None and len(p) >= plafon:
                        postari[h] = None
                    else:
                        p.append(kb)
    rez = {"format": "curatare-dubluri", "versiune": 2, "documente": len(docs), "pastrate": sum(viu),
           "identice": n["identice"], "aproape": n["aproape"], "cuprinse": n["cuprinse"], "goale": n["goale"],
           "prag_jaccard_mii": tau_mii, "prag_cuprindere_mii": tau_c_mii, "cuvinte_minime_cuprins": MIN_CUV_C,
           "cuvinte_pe_bucata": BUCATA, "amprente": K, "benzi": BENZI, "plafon_cautare": plafon if plafon is not None else 0,
           "comparatii": comp, "comparatii_cuprins": comp_c}
    return "".join(r + "\n" for r in rap), json.dumps(rez, ensure_ascii=False, indent=1) + "\n"

def jaccard(a, b):
    S, T = bucati(cuvinte_norm(a)), bucati(cuvinte_norm(b))
    if not S and not T:
        return 1.0
    return len(S & T) / len(S | T)
