"""Martorul Python pentru §2 (forma textului) din REGULI-CURATARE.md. Scris separat de codul Rust."""
from curata_martor import Pas, e_litera, cuvinte

MICI = set("abcdefghijklmnopqrstuvwxyzăâîșțşţ") | {chr(c) for c in range(0xDF, 0xF7)} | {chr(c) for c in range(0xF8, 0x100)}
MARI = set("ABCDEFGHIJKLMNOPQRSTUVWXYZĂÂÎȘȚŞŢ") | {chr(c) for c in range(0xC0, 0xDF) if c != 0xD7}
SPATII = {0xA0, 0x1680, 0x202F, 0x205F, 0x3000} | set(range(0x2000, 0x200B))
SCOASE = {0x200B, 0x2060, 0xFEFF}
CRATIME = ("-", "\u00ad", "\u2010")
DREAPTA = set("un o a ai am au ați aș ar i l s n".split())   # fără le mi ți și ne vă se: sunt și silabe de sfârșit (ca-le, bi-ne)
STANGA = set("într dintr printr s n c m l v Într Dintr Printr S N C M L V".split())

def pas_capat_rand(t):
    p = Pas(10, "forma.capat_rand", t)
    i = 0
    while i < len(t):
        if t[i] == "\r":
            if i + 1 < len(t) and t[i + 1] == "\n":
                p.sch.append((i, 2, "\n")); i += 2; continue
            p.sch.append((i, 1, "\n"))
        elif t[i] in "\u2028\u2029":
            p.sch.append((i, 1, "\n"))
        i += 1
    return p

def capat_de_rand_dupa(t, i):
    """Doar spații / taburi de la i până la \\n (sau sfârșit)."""
    while i < len(t) and t[i] in " \t":
        i += 1
    return i >= len(t) or t[i] == "\n"

def pas_spatii_speciale(t):
    p = Pas(11, "forma.spatii_speciale", t)
    for i, c in enumerate(t):
        o = ord(c)
        if o in SPATII:
            p.sch.append((i, 1, " "))
        elif o in SCOASE:
            p.sch.append((i, 1, ""))
        elif c == "\u00ad" and not capat_de_rand_dupa(t, i + 1):
            p.sch.append((i, 1, ""))
        elif o < 0x20 and c not in "\t\n\f":
            p.amb.append((i, 1, "semn de control C0"))
    return p

def cheie(linie):
    s = linie.strip(" \t")
    out, i = [], 0
    while i < len(s):
        if "0" <= s[i] <= "9":
            while i < len(s) and "0" <= s[i] <= "9":
                i += 1
            out.append("#")
        else:
            out.append(s[i]); i += 1
    return "".join(out)

def pas_antete(t):
    p = Pas(12, "forma.antete", t)
    # paginile: bucățile dintre \f; rândurile fiecărei pagini cu (început, sfârșit) în t
    pagini, a = [], 0
    for k in range(len(t) + 1):
        if k == len(t) or t[k] == "\f":
            rs, b = [], a
            for j in range(a, k + 1):
                if j == k or t[j] == "\n":
                    rs.append((b, j)); b = j + 1
            pagini.append(rs)
            a = k + 1
    n = len(pagini)
    if n < 3:
        return p
    prag = max(3, -(-3 * n // 10))     # cel puțin 3 pagini și cel puțin 30 % din pagini
    def plin(r):
        return t[r[0]:r[1]].strip(" \t") != ""
    sus = [0] * n
    jos = [len(rs) - 1 for rs in pagini]
    scoase = set()
    for _runda in range(2):
        for capat in ("sus", "jos"):
            idx = []
            for q, rs in enumerate(pagini):
                if capat == "sus":
                    while sus[q] < len(rs) and (not plin(rs[sus[q]]) or (q, sus[q]) in scoase):
                        sus[q] += 1
                    idx.append(sus[q] if sus[q] < len(rs) and sus[q] <= jos[q] else None)
                else:
                    while jos[q] >= 0 and (not plin(rs[jos[q]]) or (q, jos[q]) in scoase):
                        jos[q] -= 1
                    idx.append(jos[q] if jos[q] >= 0 and jos[q] >= sus[q] else None)
            numar = {}
            for q, j in enumerate(idx):
                if j is not None:
                    r = pagini[q][j]
                    if r[1] - r[0] <= 100:
                        k = cheie(t[r[0]:r[1]])
                        numar[k] = numar.get(k, 0) + 1
            for q, j in enumerate(idx):
                if j is not None:
                    r = pagini[q][j]
                    if r[1] - r[0] <= 100 and numar[cheie(t[r[0]:r[1]])] >= prag:
                        scoase.add((q, j))
    for q, j in sorted(scoase):
        r = pagini[q][j]
        p.sch.append((r[0], r[1] - r[0], ""))
    p.sch.sort()
    return p

def pas_despartire(t):
    p = Pas(13, "forma.despartire", t)   # regula se scrie pe fiecare schimbare (trei feluri)
    cuv = list(cuvinte(t))
    toate = {}
    for a, b in cuv:
        toate[t[a:b]] = toate.get(t[a:b], 0) + 1
    perechi = set()
    for (a1, b1), (a2, b2) in zip(cuv, cuv[1:]):
        if a2 == b1 + 1 and t[b1] == "-":
            perechi.add((t[a1:b1], t[a2:b2]))
    sch = []
    for a, b in cuv:
        if b >= len(t) or t[b] not in CRATIME:
            continue
        h = b
        j = h + 1
        while j < len(t) and t[j] in " \t":
            j += 1
        if j >= len(t) or t[j] != "\n":
            continue
        j += 1
        while j < len(t) and t[j] in " \t":
            j += 1
        if j >= len(t) or not e_litera(t[j]):
            continue
        w = t[a:b]
        r_end = j
        while r_end < len(t) and e_litera(t[r_end]):
            r_end += 1
        r = t[j:r_end]
        if t[j] not in MICI:
            p.amb.append((h, 1, "cratimă la capăt de rând urmată de literă mare"))
            continue
        if toate.get(w + r, 0) > 0:
            sch.append((h, j - h, "", "forma.despartire"))
        elif (w, r) in perechi or r in DREAPTA or w in STANGA:
            sch.append((h, j - h, "-", "forma.despartire_cratima"))
        elif t[h] == "\u00ad":
            sch.append((h, j - h, "", "forma.despartire"))
        else:
            sch.append((h, j - h, "", "forma.despartire_fara_dovada"))
    p.sch = [(a, l, n) for a, l, n, _r in sch]
    p.reguli = [r for _a, _l, _n, r in sch]
    return p

def pas_lipite(t):
    p = Pas(14, "forma.lipite", t)
    for i in range(2, len(t) - 2):
        if (t[i] in ".!?,;:" and t[i - 1] in MICI and e_litera(t[i - 2]) and t[i + 1] in MARI and t[i + 2] in MICI):
            p.sch.append((i + 1, 0, " "))
    return p

def pas_spatii_capat(t):
    p = Pas(15, "forma.spatii_capat", t)
    i = 0
    while i < len(t):
        if t[i] in " \t":
            j = i
            while j < len(t) and t[j] in " \t":
                j += 1
            if j >= len(t) or t[j] in "\n\f":
                p.sch.append((i, j - i, ""))
            i = j
        else:
            i += 1
    return p

def pas_spatii_multiple(t):
    p = Pas(16, "forma.spatii_multiple", t)
    i = 0
    while i < len(t):
        if t[i] == " ":
            j = i
            while j < len(t) and t[j] == " ":
                j += 1
            if j - i >= 2 and i > 0 and t[i - 1] not in "\n\f\t":
                p.sch.append((i, j - i, " "))
            i = j
        else:
            i += 1
    return p

def pas_linii_goale(t):
    p = Pas(17, "forma.linii_goale", t)
    i, n = 0, len(t)
    while i < n:
        if t[i] != "\n":
            i += 1; continue
        j = i
        while j < n and t[j] == "\n":
            j += 1
        L = j - i
        if i == 0:
            p.sch.append((i, L, ""))
        elif j == n:
            if L >= 2:
                p.sch.append((i, L, "\n"))
        elif t[j] == "\f" or t[i - 1] == "\f":
            p.sch.append((i, L, ""))
        elif L >= 3:
            p.sch.append((i, L, "\n\n"))
        i = j
    return p

REGULI_FORMA = ["forma.capat_rand", "forma.spatii_speciale", "forma.antete", "forma.despartire",
                "forma.despartire_cratima", "forma.despartire_fara_dovada", "forma.lipite", "forma.spatii_capat",
                "forma.spatii_multiple", "forma.linii_goale"]

PASI_FORMA = [pas_capat_rand, pas_spatii_speciale, pas_antete, pas_despartire, pas_lipite, pas_spatii_capat,
              pas_spatii_multiple, pas_linii_goale]
