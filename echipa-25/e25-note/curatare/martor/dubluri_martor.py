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

def dubluri(docs, tau_mii=TAU_MII):
    """docs: listă de (id, text), în ordine. Întoarce (raportul .jsonl, rezumatul .json)."""
    exacte = {}
    pastrate = []          # (id, S)
    galeti = {}
    rap = []
    n = {"identice": 0, "aproape": 0, "goale": 0}
    comp = 0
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
        best = None
        comp += len(cand)
        for c in sorted(cand):
            T = pastrate[c][1]
            inter = len(S & T)
            uni = len(S) + len(T) - inter
            if inter * 1000 >= tau_mii * uni:
                if best is None or inter * best[2] > best[1] * uni:
                    best = (c, inter, uni)
        if best is not None:
            c, inter, uni = best
            rap.append(jd({"id": id_, "fel": "aproape", "dublura_lui": pastrate[c][0], "comune": inter,
                           "reunite": uni, "jaccard_mii": inter * 1000 // uni}))
            n["aproape"] += 1
            continue
        exacte[cheie] = id_
        k = len(pastrate)
        pastrate.append((id_, S))
        for j, bk in enumerate(benzi):
            galeti.setdefault((j, bk), []).append(k)
    rez = {"format": "curatare-dubluri", "versiune": 1, "documente": len(docs), "pastrate": len(pastrate),
           "identice": n["identice"], "aproape": n["aproape"], "goale": n["goale"], "prag_jaccard_mii": tau_mii,
           "cuvinte_pe_bucata": BUCATA, "amprente": K, "benzi": BENZI, "comparatii": comp}
    return "".join(r + "\n" for r in rap), json.dumps(rez, ensure_ascii=False, indent=1) + "\n"

def jaccard(a, b):
    S, T = bucati(cuvinte_norm(a)), bucati(cuvinte_norm(b))
    if not S and not T:
        return 1.0
    return len(S & T) / len(S | T)
