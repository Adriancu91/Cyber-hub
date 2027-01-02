#!/usr/bin/env python3
"""Martorul în Python al lui `perechi_ro` 0.2.0 (doar pentru comparație; scris separat, după regulile din `src/lib.rs`).
Folosire: python3 -I martor.py [--articole A --rafturi R --domenii D [--categorii C --in-viata-nasteri]]
          [--proverbe P [--proverbe-scoase L [--pastreaza-cod COD]]] [--texte T --piese S] [--scrie DOSAR]
Tipărește aceleași numere ca `perechi_ro` (JSON), ca să fie comparate cheie cu cheie; cu `--scrie`, scrie și perechile
(S1–S2), ca să fie comparate rând cu rând cu `compara_scrise.py` (fără `scrise` / `proba` în numere)."""
import json, sys

PRESCURTARI = {"Sf", "St", "Dr", "Prof", "nr", "Nr", "art", "Art", "sec", "cca", "Jr", "Sr", "d", "î", "n", "lb", "ed", "vol",
               "pag", "gen", "lt", "col", "mr", "cpt", "Mt", "Mr", "Gr", "Pr"}
NU_NUME = {"SFÂRȘIT", "SFÂRŞIT", "SFÎRȘIT", "SFÎRŞIT", "CORTINA", "PERSOANELE", "PERSONAJELE", "PERSOANE", "PERSONAJE",
           "DECORUL", "FINE", "END", "NOTE", "NOTA", "NOTĂ"}
SCENA = ["scena", "scenă", "actul", "act ", "tabloul", "partea ", "aceiași", "aceiaşi", "aceleași", "aceleaşi", "aceiaș", "aceiaş"]
MOTIVE = ["LISTA", "DEZAMBIG", "GOL", "FARA_FRAZA", "NU_INCEPE_CU_TITLUL", "FARA_ESTE_SUNT", "LUNGIME"]
SP = " \u00a0"


def cuv(t):
    return len(t.split())


def arg(n):
    a = sys.argv
    return a[a.index(n) + 1] if n in a else None


# ——— definiții ———
def titlu_scurt(t):
    t = t.strip()
    if t.endswith(")") and " (" in t:
        return t[:t.rindex(" (")].rstrip()
    return t


def prima_fraza(text):
    r = next((x.strip() for x in text.split("\n") if x.strip()), None)
    if r is None:
        return None
    for k, c in enumerate(r):
        if c != ".":
            continue
        j = k + 1
        if j >= len(r) or r[j] not in SP:
            continue
        while j < len(r) and r[j] in SP:
            j += 1
        if j >= len(r) or not r[j].isupper():
            continue
        s = k
        while s > 0 and r[s - 1].isalpha():
            s -= 1
        w = r[s:k]
        if len(w) == 1 or w in PRESCURTARI:
            continue
        return r[:k + 1]
    return r if r.endswith(".") else None


def inchide(r, deschis, inchis, la_virgula=False):
    d = 0
    for i, c in enumerate(r):
        if c == "(":
            d += 1
        elif c == ")":
            d -= 1
            if not la_virgula and d == 0:
                return i
        elif c == "," and la_virgula and d <= 0:
            return i
    return None


def dupa(f, t, ambele=False):
    if not t or not f.startswith(t):
        return "NU_INCEPE_CU_TITLUL"
    r = f[len(t):]
    if r and r[0].isalnum():
        return "NU_INCEPE_CU_TITLUL"
    r = r.lstrip(SP)
    luat = False
    if r.startswith("("):
        sf = inchide(r, "(", ")")
        if sf is None or cuv(r[1:sf]) > 12:
            return "FARA_ESTE_SUNT"
        r = r[sf + 1:].lstrip(SP)
        luat = True
    if (not luat or ambele) and r.startswith(","):
        rest = r[1:]
        sf = inchide(rest, "(", ")", la_virgula=True)
        if sf is None or cuv(rest[:sf]) > 12:
            return "FARA_ESTE_SUNT"
        r = rest[sf + 1:].lstrip(SP)
    if r.startswith("este "):
        return "este"
    if r.startswith("sunt "):
        return "sunt"
    return "FARA_ESTE_SUNT"


def definitie(titlu, text):
    t = titlu.strip()
    if t.startswith("Listă de") or t.startswith("Lista "):
        return "LISTA", None
    f = prima_fraza(text)
    if f is None:
        return "FARA_FRAZA", None
    if "se poate referi la" in f:
        return "DEZAMBIG", None
    if "[…]" in f:
        return "GOL", None
    x = titlu_scurt(t)
    v = dupa(f, x)
    if v not in ("este", "sunt"):
        return v, None
    if not (6 <= cuv(f) <= 60) or not f.endswith("."):
        return "LUNGIME", None
    return v, ("Ce %s %s?" % (v, x), f)


def largiri(titlu, text):
    t = titlu.strip()
    f = prima_fraza(text)
    if f is None or t.startswith("Listă de") or t.startswith("Lista ") or "se poate referi la" in f or "[…]" in f:
        return 0, 0
    if not (6 <= cuv(f) <= 60) or not f.endswith("."):
        return 0, 0
    x = titlu_scurt(t)
    v = dupa(f, x)
    if v in ("este", "sunt"):
        return 0, 0
    if v == "NU_INCEPE_CU_TITLUL":
        if ", " in x and x[:x.index(", ")]:
            return int(dupa(f, x[:x.index(", ")], True) in ("este", "sunt")), 0
        return 0, 0
    return 0, int(dupa(f, x, True) in ("este", "sunt"))


def nr():
    return {"perechi": 0, "cuvinte_intrebare": 0, "cuvinte_tipar": 0, "cuvinte_raspuns": 0}


def pune(n, q, t, r):
    n["perechi"] += 1; n["cuvinte_intrebare"] += q; n["cuvinte_tipar"] += t; n["cuvinte_raspuns"] += r


# ——— teatru ———
def litera_nume(c):
    return c.isupper() or c in "-.,'’[]—–"


def doar_romane(s):
    return all(c in "IVXLC" for c in s if c.isalpha())


def numar_scena(w):
    w = w.rstrip(".:-–—")
    return bool(w) and (w.isdigit() and w.isascii() or (doar_romane(w) and w.isalpha())
                        or w in ("întâi", "întîi", "ÎNTÂI", "ÎNTÎI", "al", "AL", "a", "A", "unic", "UNIC"))


def e_scena(l):
    mic = l.lower()
    for s in SCENA:
        if mic.startswith(s):
            if s.startswith("ace"):
                return True
            rest = mic[len(s):].lstrip()
            w = l[len(l) - len(rest):].split()
            return not rest or numar_scena(w[0])
    return ":" not in l and "," in l and any(c.isalpha() for c in l) and not any(c.islower() for c in l)


def fel(l):
    l = l.strip()
    if not l:
        return ("gol",)
    if e_scena(l):
        return ("scena",)
    idx = [i for i in (l.find(":"), l.find("(")) if i >= 0]
    sf = min(idx) if idx else len(l)
    cap, rest = l[:sf].rstrip(), l[sf:]
    w = cap.split()
    bune = bool(w) and all(all(litera_nume(c) for c in x) or (0 < k < len(w) - 1 and x in ("și", "şi", "cu")) for k, x in enumerate(w))
    nume = cap.strip().strip("-.—–").strip()
    # aceeași tăiere ca în Rust: spații albe și - . — – de la capete, repetat
    nume = cap
    while nume and (nume[0].isspace() or nume[0] in "-.—–"):
        nume = nume[1:]
    while nume and (nume[-1].isspace() or nume[-1] in "-.—–"):
        nume = nume[:-1]
    lit = sum(1 for c in nume if c.isalpha())
    if bune and lit >= 2 and not doar_romane(nume) and nume not in NU_NUME:
        return ("vorbitor", nume, rest)
    return ("text", l)


def curata(b):
    o, d = [], 0
    for c in b:
        if c == "(":
            d += 1; continue
        if c == ")" and d > 0:
            d -= 1; continue
        if d == 0:
            o.append(c)
    linii = []
    for l in "".join(o).split("\n"):
        r = " ".join(x for x in l.replace("\t", " ").split(" ") if x)
        if r:
            linii.append(r)
    s = "\n".join(linii).lstrip()
    if s.startswith(":"):
        s = s[1:].lstrip()
    for dl in ("— ", "– ", "- ", "—", "–"):
        if s.startswith(dl):
            s = s[len(dl):].lstrip(); break
    return s.rstrip()


def replici(text):
    p = {"cuvinte": cuv(text), "necuprins": 0}
    out, cur, sc = [], None, 0

    def inch():
        nonlocal cur
        if cur is None:
            return
        v, b = cur; cur = None
        t = curata(b)
        if not t:
            return
        if out and out[-1][0] == v and out[-1][2] == sc:
            out[-1][1] += "\n" + t; return
        out.append([v, t, sc])

    for l in text.split("\n"):
        f = fel(l)
        if f[0] == "scena":
            inch(); sc += 1; p["necuprins"] += cuv(l)
        elif f[0] == "vorbitor":
            inch(); cur = (f[1], f[2])
        elif f[0] == "text":
            if cur is not None:
                cur = (cur[0], cur[1] + "\n" + f[1])
            else:
                p["necuprins"] += cuv(f[1])
    inch()
    return out, p


def perechi(r):
    o, i = [], 0
    ok = lambda x: 1 <= cuv(x[1]) <= 80
    while i + 1 < len(r):
        if r[i][2] == r[i + 1][2] and r[i][0] != r[i + 1][0] and ok(r[i]) and ok(r[i + 1]):
            o.append((i, i + 1)); i += 2
        else:
            i += 1
    return o


# ——— 0.2.0: regula 2b a raftului (scrisă din nou după capul lui `numara_domenii`) ———
def semne_nastere(cat):
    an, decese = None, False
    for c in cat:
        c = c.strip()
        if c.startswith("Decese"):
            decese = True
        if c.startswith("Nașteri în "):
            r = c[len("Nașteri în "):]
            if 3 <= len(r) <= 4 and r.isascii() and r.isdigit():
                an = int(r) if an is None else max(an, int(r))
    return an, decese


def nastere_din_text(text):
    r = next((x.strip() for x in text.split("\n") if x.strip()), None)
    if r is None or "(n." not in r:
        return None
    p = r[r.index("(n.") + 1:]
    p = p[:p.index(")")] if ")" in p else p
    an = None
    for w in "".join(ch if ch in "0123456789" else " " for ch in p).split():
        if len(w) == 4:
            an = int(w); break
    moarte = "†" in p
    k = p.find("d.")
    while k >= 0:
        if k == 0 or p[k - 1] in " ;,(" or p[:k].endswith("–") or p[:k].endswith("—"):
            moarte = True
        k = p.find("d.", k + 1)
    return an, moarte


def poate_in_viata(cat, text):
    an_cat, decese = cat
    if decese:
        return False
    t = nastere_din_text(text)
    if t is not None and t[1]:
        return False
    an = an_cat if an_cat is not None else (t[0] if t is not None else None)
    return an is not None and an >= 1926


def scrie_parte(dosar, nume, linii):
    import os
    os.makedirs(dosar, exist_ok=True)
    with open(os.path.join(dosar, nume + ".jsonl"), "w", encoding="utf-8") as f:
        for o in linii:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")


def main():
    rez = {"format": "perechi_ro", "versiune": "0.2.0"}
    dosar = arg("--scrie")
    if arg("--articole"):
        dom = []
        for l in open(arg("--domenii"), encoding="utf-8"):
            l = l.rstrip("\r\n")
            if not l.strip() or l.startswith("#"):
                continue
            p = l.split("\t")
            if len(p) >= 2 and p[0].strip() and p[1].strip():
                dom.append((p[0].strip(), p[1].strip()))
        nume = []
        for _, d in dom:
            if d not in nume:
                nume.append(d)
        raft = {}
        for l in open(arg("--rafturi"), encoding="utf-8"):
            p = l.rstrip("\r\n").split("\t")
            if p[0].strip() and len(p) >= 2:
                lst = lambda s: [x.strip() for x in s.split(",") if x.strip()]
                raft[p[0].strip()] = (lst(p[2]) if len(p) > 2 else [], lst(p[3]) if len(p) > 3 else [])
        v2b = "--in-viata-nasteri" in sys.argv
        nasteri = {}
        if v2b:
            for l in open(arg("--categorii"), encoding="utf-8"):
                if not l.strip():
                    continue
                a = json.loads(l)
                cat = [x.replace("_", " ") for k in ("categorii", "din_formate") for x in (a.get(k) or [])]
                sn = semne_nastere(cat)
                if sn != (None, False):
                    nasteri[str(a["id"])] = sn
        n = {"citite": 0, "randuri_stricate": 0, "fara_rand_raft": 0, "in_afara_raftului": 0}
        if v2b:
            n["in_viata_nascut"] = 0
        n["numarate_pe_raft"] = 0
        scrise_d = []
        mot = {m: 0 for m in MOTIVE}
        este = sunt = d2b = d3b = 0
        tot, pd = nr(), {x: nr() for x in nume if not x.startswith("Dx-")}
        for l in open(arg("--articole"), encoding="utf-8"):
            if not l.strip():
                continue
            n["citite"] += 1
            a = json.loads(l)
            i, text, titlu = str(a["id"]), a["text"], a.get("title", "")
            if i not in raft:
                n["fara_rand_raft"] += 1; continue
            rf, sm = raft[i]
            if "AFARA-automat" in rf + sm or "SEMN-in-viata" in rf + sm or len(text) < 300:
                n["in_afara_raftului"] += 1; continue
            ds = sorted({nume.index(d) for r in rf for (rr, d) in dom if rr == r})
            ds = [k for k in ds if not nume[k].startswith("Dx-")]
            if not ds:
                n["in_afara_raftului"] += 1; continue
            if v2b and poate_in_viata(nasteri.get(i, (None, False)), text):
                n["in_viata_nascut"] += 1; continue
            n["numarate_pe_raft"] += 1
            v, p = definitie(titlu, text)
            if p is None:
                mot[v] += 1
                x, y = largiri(titlu, text); d2b += x; d3b += y
                continue
            este += v == "este"; sunt += v == "sunt"
            q, r = cuv(p[0]), cuv(p[1])
            pune(tot, q, 2, r)
            for k in ds:
                pune(pd[nume[k]], q, 2, r)
            scrise_d.append({"id": "d:" + i, "parte": "definitii", "sursa": "Wikipedia RO: " + titlu.strip(), "domenii": [nume[k] for k in ds],
                             "intrebare": p[0], "raspuns": p[1], "cuvinte_tipar": 2})
        if dosar:
            scrie_parte(dosar, "definitii", scrise_d)
        rez["definitii"] = dict(n, motive=mot, este=este, sunt=sunt,
                                doar_numarate_largiri={"D2b_titlu_fara_virgula": d2b, "D3b_paranteza_si_apozitie": d3b},
                                total=tot, pe_domeniu=pd)
    if arg("--proverbe"):
        c = {"citite": 0, "randuri_stricate": 0, "pe_pagina": 0, "fara_explicatie_sau_cu_gol": 0}
        tot = nr()
        pastreaza = [sys.argv[k + 1] for k, x in enumerate(sys.argv) if x == "--pastreaza-cod"]
        scoase, pe_cod, scrise_p = {}, {}, []
        if arg("--proverbe-scoase"):
            for l in open(arg("--proverbe-scoase"), encoding="utf-8"):
                l = l.rstrip("\r\n")
                if not l.strip() or l.startswith("#"):
                    continue
                q = l.split("\t")
                if len(q) >= 2 and q[0].strip().isdigit() and q[1].strip() not in pastreaza:
                    scoase[int(q[0].strip())] = q[1].strip()
        for rand, l in enumerate(open(arg("--proverbe"), encoding="utf-8"), 1):
            if not l.strip():
                continue
            c["citite"] += 1
            a = json.loads(l)
            if a.get("pagina", "").strip() != "Proverbe românești":
                continue
            c["pe_pagina"] += 1
            p, e = (a.get("text") or "").strip(), (a.get("explicatie") or "").strip()
            if not p or not e or "[…]" in p or "[…]" in e:
                c["fara_explicatie_sau_cu_gol"] += 1; continue
            if p.endswith(".") and not p.endswith(".."):
                p = p[:-1]
            if rand in scoase:
                pe_cod[scoase[rand]] = pe_cod.get(scoase[rand], 0) + 1; continue
            q = "Ce înseamnă proverbul «%s»?" % p
            pune(tot, cuv(q), 3, cuv(e))
            scrise_p.append({"id": "p:%d" % rand, "parte": "proverbe", "sursa": "Wikicitat RO: Proverbe românești", "intrebare": q, "raspuns": e, "cuvinte_tipar": 3})
        if arg("--proverbe-scoase"):
            c["in_lista_de_scos"] = len(scoase)
            c["scoase_din_lista"] = dict(sorted(pe_cod.items()))
            if pastreaza:
                c["coduri_pastrate"] = pastreaza
        if dosar:
            scrie_parte(dosar, "proverbe", scrise_p)
        rez["proverbe"] = dict(c, total=tot)
    if arg("--texte"):
        piese, desc, scrise_t = [], {}, []
        for l in open(arg("--piese"), encoding="utf-8"):
            l = l.rstrip("\r\n")
            if l.strip() and not l.startswith("#") and l.split("\t")[0].strip():
                piese.append(l.split("\t")[0].strip())
                desc[piese[-1]] = ", ".join(x.strip() for x in l.split("\t")[1:] if x.strip())
        g = {}
        for l in open(arg("--texte"), encoding="utf-8"):
            a = json.loads(l)
            if str(a["id"]) in piese:
                g[str(a["id"])] = a["text"]
        tot, lst, semn, intra, ies = nr(), [], 0, 0, 0
        for i in piese:
            if i not in g:
                lst.append({"id": i, "lipsa": True}); ies += 1; continue
            r, p = replici(g[i])
            per = perechi(r)
            ac = 0 if p["cuvinte"] == 0 else 1000 - p["necuprins"] * 1000 // p["cuvinte"]
            s = sum(1 for a, b in per if r[a][1].rstrip().endswith("?"))
            cw = sum(cuv(r[a][1]) + cuv(r[b][1]) for a, b in per)
            lst.append({"id": i, "acoperire_miimi": ac, "replici": len(r), "perechi": len(per), "cu_semn": s, "cuvinte_perechi": cw})
            if ac >= 800:
                intra += 1; semn += s
                for k, (a, b) in enumerate(per, 1):
                    pune(tot, cuv(r[a][1]), 0, cuv(r[b][1]))
                    src = "Wikisource RO: piesa %s" % i + (" (%s)" % desc[i] if desc[i] else "")
                    scrise_t.append({"id": "t:%s:%d" % (i, k), "parte": "teatru", "sursa": src, "intrebare": r[a][1], "raspuns": r[b][1],
                                     "cuvinte_tipar": 0, "cu_semn": r[a][1].rstrip().endswith("?")})
            else:
                ies += 1
        if dosar:
            scrie_parte(dosar, "teatru", scrise_t)
        rez["teatru"] = {"piese": lst, "piese_cerute": len(piese), "piese_intra": intra, "piese_ies": ies, "cu_semn": semn, "total": tot}
    json.dump(rez, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
