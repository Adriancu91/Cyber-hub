"""Martorul Python pentru §4 (ghicirea limbii) din REGULI-CURATARE.md. Scris separat de codul Rust."""
import json, os, re
from curata_martor import e_litera
from dubluri_martor import MARI_MICI

MIN_NUMAR = 3       # o trigramă intră în tabel dacă apare de cel puțin atâtea ori (ro + en)
MIN_LITERE = 10     # sub atâtea litere: „scurt”
PRAG_MII = -7875    # media pe trigramă sub care e „altceva” (la mie), aleasă pe `dev` (unelte/proba_limba.py); nu se mai schimbă

def norm(text):
    out, sp = [], True
    for c in text:
        if e_litera(c):
            out.append(MARI_MICI.get(c, c)); sp = False
        elif not sp:
            out.append(" "); sp = True
    s = "".join(out)
    return s[:-1] if s.endswith(" ") else s

def trigrame(text):
    s = " " + norm(text) + " "
    return [s[i:i + 3] for i in range(len(s) - 2)] if len(s) >= 3 else []

_T = None
def tabel():
    global _T
    if _T is None:
        src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "tabele_limba.rs"),
                   encoding="utf-8").read()
        chei = json.loads(re.search(r'pub const CHEI: &str = (".*");', src).group(1))
        ro = [int(x) for x in re.search(r"pub const RO: \[i16; N\] = \[(.*?)\];", src, re.S).group(1).replace("\n", "").split(",") if x.strip()]
        en = [int(x) for x in re.search(r"pub const EN: \[i16; N\] = \[(.*?)\];", src, re.S).group(1).replace("\n", "").split(",") if x.strip()]
        nro = int(re.search(r"NEVAZUT_RO: i16 = (-?\d+);", src).group(1))
        nen = int(re.search(r"NEVAZUT_EN: i16 = (-?\d+);", src).group(1))
        d = {chei[3 * i:3 * i + 3]: (ro[i], en[i]) for i in range(len(ro))}
        _T = (d, nro, nen)
    return _T

def ghiceste(text, prag_mii=None):
    prag_mii = PRAG_MII if prag_mii is None else prag_mii
    d, nro, nen = tabel()
    litere = sum(1 for c in norm(text) if c != " ")
    gs = trigrame(text)
    sro = sum(d.get(g, (nro, nen))[0] for g in gs)
    sen = sum(d.get(g, (nro, nen))[1] for g in gs)
    n = len(gs)
    mro = sro // n if n else 0
    men = sen // n if n else 0
    if litere < MIN_LITERE:
        lb = "scurt"
    else:
        best, mb = ("ro", mro) if sro > sen else ("en", men)
        lb = best if mb * 1 >= prag_mii else "altceva"
        # comparația pe sume (nu pe medii rotunjite) hotărăște ro / en; pragul se aplică mediei rotunjite în jos
    return {"limba": lb, "litere": litere, "trigrame": n, "ro_mii": mro, "en_mii": men}
