"""Martorul Python pentru pasul 18 (`forma.lipire_rand`, REGULI-CURATARE.md §2b): rândurile unui paragraf de proză
lipite într-unul. Scris separat de codul Rust."""
from curata_martor import Pas
from forma_martor import MICI, MARI
from dubluri_martor import cuvinte_norm

PRAG_PLIN_PROC = 80   # un rând e „plin” dacă lungimea lui ≥ atâtea procente din lățime; ales pe proba (A) (alege_prag_lipire.py)
MIN_LATIME = 40       # sub atâtea semne lățimea textului: nu se lipește nimic (versuri, liste)
MIN_RANDURI = 5       # rânduri cu cel puțin 2 cuvinte, ca să se poată măsura lățimea
PROZA_PROC = 40       # textul e proză dacă cel puțin atâtea procente din rândurile cu ≥ 2 cuvinte sunt pline; ales pe (A)
PRAG_FRAZA_PROC = 85  # rândul încheiat cu . ! ? … urmat de literă mare și mai scurt de atât din lățime = sfârșit de paragraf
REGULA = "forma.lipire_rand"

def e_lista(s):
    if s[:1] in ("*", "-", "•", "–", "—"):
        return True
    j = 0
    while j < len(s) and "0" <= s[j] <= "9":
        j += 1
    return j > 0 and j < len(s) and s[j] in ".)"

def pas_lipire(t):
    p = Pas(18, REGULA, t)
    linii = []                       # (început, sfârșit, despărțitorul de după: "\n", "\f" sau None)
    a = 0
    for i, c in enumerate(t):
        if c == "\n" or c == "\f":
            linii.append((a, i, c)); a = i + 1
    linii.append((a, len(t), None))
    lung = sorted(b - a for a, b, _ in linii if len(cuvinte_norm(t[a:b])) >= 2)
    if len(lung) < MIN_RANDURI:
        return p
    W = lung[min((9 * len(lung)) // 10, len(lung) - 1)]
    if W < MIN_LATIME:
        return p
    def plin(a, b):
        return (b - a) * 100 >= PRAG_PLIN_PROC * W
    if sum(1 for x in lung if x * 100 >= PRAG_PLIN_PROC * W) * 100 < PROZA_PROC * len(lung):
        return p
    def gol(a, b):
        return all(c in " \t" for c in t[a:b])
    blocuri, cur = [], []
    for k, (a, b, sep) in enumerate(linii):
        if gol(a, b):
            if cur:
                blocuri.append(cur); cur = []
            continue
        cur.append(k)
        if sep != "\n":
            blocuri.append(cur); cur = []
    if cur:
        blocuri.append(cur)
    for bl in blocuri:
        n = len(bl)
        for j in range(n - 1):
            a1, b1, _ = linii[bl[j]]
            a2, b2, _ = linii[bl[j + 1]]
            sa, sb = t[a1:b1], t[a2:b2]
            if not plin(a1, b1):
                if sb[0] in MICI:
                    p.amb.append((b1, 1, "rând scurt urmat de literă mică"))
                continue
            if sb[0] in " \t" or e_lista(sb):
                continue
            if sa[-1] in "-\u00ad\u2010":
                p.amb.append((b1, 1, "cratimă la capăt de rând"))
                continue
            if sa[-1] in ".!?…" and sb[0] in MARI and (b1 - a1) * 100 < PRAG_FRAZA_PROC * W:
                continue
            p.sch.append((b1, 1, " "))
    return p
