"""Martorul Python pentru §5 (sita) din REGULI-CURATARE.md. Scris separat de codul Rust."""
import json
from curata_martor import e_litera, RO_DIA
from dubluri_martor import cuvinte_norm
import limba_martor as L

MIN_CUVINTE = 25          # SCURT sub atâtea cuvinte (pus dinainte)
PRAG_MARCAJ_MII = 100     # MARCAJ: semnele de marcaj, la mie din semnele textului; ales pe `dev` (unelte/proba_sita.py)
PRAG_LIMBA_MII = -8125   # LIMBA: media pe trigramă sub care textul întreg e „altceva”; aleasă pe `dev` (texte întregi,
                         # ro vechi și nou față de en, fr, es, pt); cea de la §4 (−7875) e pentru propoziții
SENSURI_MAX_CUV = 600
SENSURI_FRAZE = ("se poate referi la", "se mai poate referi la", "se pot referi la", "dezambiguizare")
TAIAT_MIN_CUV = 8
TERMINALE = set(".!?…\"”“»)]’'}>")
LACUNE_MIN = 3
LACUNE_LA_MIE = 5
DIA_MIN_LITERE = 300
DIA_PRAG_MII = 2
SPATIU = set(" \t\r\x0b\x0c\xa0")
SCOT = ("GOL", "SCURT", "MARCAJ", "LIMBA", "SENSURI")   # TAIAT e SEMN: pe `dev` scotea 2,9 % din textele bune (> 1 %)
TOATE = ("GOL", "SCURT", "MARCAJ", "LIMBA", "SENSURI", "TAIAT", "MARCAJ_PUTIN", "COADA_LISTA", "LACUNE", "FARA_DIACRITICE")

def e_ascii_lit(c):
    return ("a" <= c <= "z") or ("A" <= c <= "Z")

def marcaj(t):
    """(semne de marcaj, semne ale textului), fără spații și rânduri noi."""
    n = len(t)
    m = [False] * n
    i = 0
    while i < n:
        c = t[i]
        if t[i:i + 2] in ("{{", "}}", "[[", "]]", "{|", "|}"):
            m[i] = m[i + 1] = True
        if c == "'" and (i == 0 or t[i - 1] != "'"):
            j = i
            while j < n and t[j] == "'":
                j += 1
            if j - i >= 2:
                for k in range(i, j):
                    m[k] = True
        if c == "<":
            j = i + 1
            if j < n and t[j] == "/":
                j += 1
            if j < n and e_ascii_lit(t[j]):
                k = j
                while k < n and k - i <= 200 and t[k] not in "<>\n":
                    k += 1
                if k < n and k - i <= 200 and t[k] == ">":
                    for q in range(i, k + 1):
                        m[q] = True
        if c == "&":
            j = i + 1
            ok = False
            if j < n and t[j] == "#":
                j += 1
                if j < n and t[j] in "xX":
                    j += 1
                    k = j
                    while k < n and k - j < 6 and (t[k].isascii() and t[k] in "0123456789abcdefABCDEF"):
                        k += 1
                else:
                    k = j
                    while k < n and k - j < 7 and "0" <= t[k] <= "9":
                        k += 1
                ok = k > j and k < n and t[k] == ";"
            else:
                k = j
                while k < n and k - j < 8 and e_ascii_lit(t[k]):
                    k += 1
                ok = k - j >= 2 and k < n and t[k] == ";"
            if ok:
                for q in range(i, k + 1):
                    m[q] = True
        if (t.startswith("http://", i) or t.startswith("https://", i) or t.startswith("www.", i)) and \
                (i == 0 or not (e_litera(t[i - 1]) or "0" <= t[i - 1] <= "9")):
            k = i
            while k < n and t[k] not in SPATIU and t[k] != "\n":
                m[k] = True
                k += 1
        i += 1
    # rânduri de tabel
    p = 0
    for linie in t.split("\n"):
        s = linie.lstrip("".join(SPATIU))
        if s.startswith("|") or s.startswith("!") or s.startswith("{|"):
            for q in range(p, p + len(linie)):
                m[q] = True
        p += len(linie) + 1
    sem = sum(1 for i in range(n) if t[i] not in SPATIU and t[i] != "\n")
    mar = sum(1 for i in range(n) if m[i] and t[i] not in SPATIU and t[i] != "\n")
    return mar, sem

def linii_pline(t):
    out = []
    for l in t.split("\n"):
        if any(c not in SPATIU for c in l):
            out.append(l)
    return out

def sensuri(t, n):
    if n >= SENSURI_MAX_CUV:
        return False
    nt = " " + L.norm(t) + " "
    if not any(" " + f + " " in nt for f in SENSURI_FRAZE):
        return False
    lp = linii_pline(t)
    if len(lp) < 3:
        return False
    scurte = sum(1 for l in lp[1:] if len(cuvinte_norm(l)) <= 15)
    return scurte * 10 >= 6 * (len(lp) - 1)

def taiat(t):
    lp = linii_pline(t)
    if not lp:
        return False
    u = lp[-1]
    if len(cuvinte_norm(u)) < TAIAT_MIN_CUV:
        return False
    s = u.rstrip("".join(SPATIU))
    return s[-1] not in TERMINALE

def e_lista(l):
    s = l.lstrip("".join(SPATIU))
    if s[:1] in ("*", "-", "•", "–", "#"):
        return True
    j = 0
    while j < len(s) and "0" <= s[j] <= "9":
        j += 1
    if j > 0 and j < len(s) and s[j] in ".)":
        return True
    return len(cuvinte_norm(l)) <= 4

def coada_lista(t):
    lp = linii_pline(t)
    if len(lp) < 8:
        return False
    k = max(5, (3 * len(lp) + 9) // 10)
    coada = lp[-k:]
    li = sum(1 for l in coada if e_lista(l))
    return li * 10 >= 8 * len(coada)

def lacune(t):
    n = len(t)
    k = 0
    for i in range(n):
        c = t[i]
        if c == "(":
            j = i + 1
            while j < n and t[j] in " ,;–-":
                j += 1
            if j < n and t[j] == ")":
                k += 1
        elif c in ",.;:" and i > 0 and t[i - 1] == " ":
            j = i - 1
            while j >= 0 and t[j] == " ":
                j -= 1
            if j >= 0 and (e_litera(t[j]) or "0" <= t[j] <= "9") and (i + 1 == n or t[i + 1] in SPATIU or t[i + 1] == "\n"):
                k += 1
        elif c == " " and i > 0 and e_litera(t[i - 1]):
            j = i
            while j < n and t[j] == " ":
                j += 1
            if j - i >= 2 and j < n and e_litera(t[j]):
                k += 1
        if c == ",":
            j = i + 1
            while j < n and t[j] == " ":
                j += 1
            if j < n and t[j] == ",":
                k += 1
    return k

def judeca(t, raft="ro"):
    """Întoarce (verdict, reguli, câmpuri)."""
    n = len(cuvinte_norm(t))
    if n == 0:
        return "deoparte", ["GOL"], {"cuvinte": 0}
    if n < MIN_CUVINTE:
        return "deoparte", ["SCURT"], {"cuvinte": n}
    r = []
    mar, sem = marcaj(t)
    mm = mar * 1000 // sem
    if mm >= PRAG_MARCAJ_MII:
        r.append("MARCAJ")
    v = L.ghiceste(t, prag_mii=PRAG_LIMBA_MII)
    if v["limba"] != raft and v["limba"] != "scurt":
        r.append("LIMBA")
    if sensuri(t, n):
        r.append("SENSURI")
    if taiat(t):
        r.append("TAIAT")
    if mar > 0 and mm < PRAG_MARCAJ_MII:
        r.append("MARCAJ_PUTIN")
    if coada_lista(t):
        r.append("COADA_LISTA")
    k = lacune(t)
    if k >= LACUNE_MIN and k * 1000 >= LACUNE_LA_MIE * n:
        r.append("LACUNE")
    litere = sum(1 for c in t if e_litera(c))
    dia = sum(1 for c in t if c in RO_DIA)
    dm = dia * 1000 // litere if litere else 0
    if raft == "ro" and v["limba"] == "ro" and litere >= DIA_MIN_LITERE and dia * 1000 < DIA_PRAG_MII * litere:
        r.append("FARA_DIACRITICE")
    verdict = "deoparte" if any(x in SCOT for x in r) else ("semn" if r else "trece")
    return verdict, r, {"cuvinte": n, "marcaj_mii": mm, "limba": v["limba"], "diacritice_mii": dm, "lacune": k}

def jd(o):
    return json.dumps(o, ensure_ascii=False, separators=(",", ":"))

def sita(docs, raft="ro"):
    rap = []
    nr = {"trece": 0, "semn": 0, "deoparte": 0}
    pe = {x: 0 for x in TOATE}
    for id_, t in docs:
        v, r, c = judeca(t, raft)
        nr[v] += 1
        for x in r:
            pe[x] += 1
        rap.append(jd({"id": id_, "verdict": v, "reguli": r, **c}))
    rez = {"format": "curatare-sita", "versiune": 1, "documente": len(docs), "limba_raftului": raft, **nr,
           "reguli": pe, "min_cuvinte": MIN_CUVINTE, "prag_marcaj_mii": PRAG_MARCAJ_MII, "prag_limba_mii": PRAG_LIMBA_MII}
    return "".join(x + "\n" for x in rap), json.dumps(rez, ensure_ascii=False, indent=1) + "\n"
