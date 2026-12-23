"""e25-note, runda a patra: vectorii de probă pentru `desface_examene` (construieste.py în Rust).

Face, cu `random.Random(2929)`, examene MICI inventate de program (bucăți de text fără sens, cu diacritice, spații și cifre
Unicode, ghilimele, semne de control, emoji; lumi cu blocuri alese la întâmplare; mutanți pe caractere de mai mulți
octeți; fișiere stricate), rulează pe fiecare `main()` ADEVĂRAT al lui `construieste.py` (importat neschimbat din
`examene/<examen>/program/`) și scrie ce a ieșit: ce s-a scris pe ecran, codul de ieșire sau refuzul / excepția și
sumele fișierelor desfăcute. Testul Rust `tests/vectori.rs` refăce totul și cere același rezultat, la octet.
Nimic din examenele adevărate nu intră aici; nu sunt date de antrenare și nici examen.

    python3.12 -I vectori/fa_vectori_desfacere.py <dosarul examene/ din hub> vectori/desfacere.json
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import random
import sys
import tempfile
import types
from pathlib import Path

EXAMENE, IESIRE = Path(sys.argv[1]).resolve(), Path(sys.argv[2])
R = random.Random(2929)

BUCATI = ["ana", "măr", "țară", "școală", "înger", "câine", "pâine", "ştiu", "ţigan", "ȘTEFAN", "Ţară", "a", "de", "x",
          '"', "'", "\\", "\n", "\t", "\r", "\x01", "\x1f", "\x7f", "\u2003", "\u00a0", "\x1c", "\u2028", "\u200b",
          "٣", "१२", "😀", "𝟘", "é", "ﬁ", "=", "$", ",", ".", "-", "5", "12", "3.5", "1,200", "  ", " ", "<>", "{}", "[]"]


def text(n_min=1, n_max=8) -> str:
    return " ".join(R.choice(BUCATI) for _ in range(R.randint(n_min, n_max)))


def cuv() -> str:
    return "".join(R.choice("abcdefgăîșțâ") for _ in range(R.randint(1, 6)))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def jsonl(randuri) -> str:
    asc = R.random() < 0.4
    sep = "\r\n" if R.random() < 0.15 else "\n"
    linii = [json.dumps(r, ensure_ascii=asc) for r in randuri]
    if R.random() < 0.2:
        linii.insert(R.randint(0, len(linii)), R.choice(["", "   ", "\u2003", "\x1c\x1f"]))
    return sep.join(linii) + (sep if R.random() < 0.8 else "")


def incarca(examen: str):
    for m in ("noteaza", "comun", "construieste", "aduna", "alege_fineweb"):
        sys.modules.pop(m, None)
    dosar = str(EXAMENE / examen / "program")
    sys.path.insert(0, dosar)
    try:
        return importlib.import_module("construieste")
    finally:
        sys.path.remove(dosar)


def ruleaza(examen: str, fisiere: dict, argv_extra: list, parquet=None) -> dict:
    mod = incarca(examen)
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        ex, out = t / "EXAMEN", t / "itemi"
        ex.mkdir()
        for nume, cont in fisiere.items():
            (ex / nume).write_bytes(cont.encode("utf-8"))
        argv = ["--examen", str(ex), "--iesire", str(out)] + argv_extra
        if parquet is not None:
            pq = t / "fals.parquet"
            pq.write_bytes(b"fals")
            fals = types.ModuleType("alege_fineweb")
            fals.SHA256_PARQUET = sha(b"fals")
            fals.citeste_parquet = lambda _c: [{"id": i, "text": x} for i, x in parquet]
            sys.modules["alege_fineweb"] = fals
            argv += ["--parquet", str(pq)]
        ecran = io.StringIO()
        complet = True
        with contextlib.redirect_stdout(ecran):
            try:
                if examen == "context":
                    rez = mod.main(argv)
                else:
                    sys.argv = ["construieste.py"] + argv
                    mod.main()
                    rez = 0
            except SystemExit as e:
                rez = e.code if isinstance(e.code, str) else int(e.code or 0)
                complet = isinstance(rez, int) or "nu are suma din MANIFEST" in rez
            except Exception as e:  # noqa: BLE001
                rez = type(e).__name__
                complet = False
        sys.modules.pop("alege_fineweb", None)
        iesiri = []
        if complet:
            for f in sorted(out.glob("*.jsonl")) if out.exists() else []:
                b = f.read_bytes()
                iesiri.append([f.name, sha(b), b.count(b"\n"), len(b)])
        return {"ecran": ecran.getvalue(), "iesire": rez, "complet": complet, "fisiere": iesiri}


def manifest(fisiere: dict, desfacute: dict, strica: str | None) -> str:
    m = {"fisiere": {n: {"sha256": sha(c.encode()), "octeti": len(c.encode())} for n, c in fisiere.items()},
         "desfacute": desfacute}
    if strica == "fisier" and m["fisiere"]:
        n = R.choice(sorted(m["fisiere"]))
        if R.random() < 0.5:
            m["fisiere"][n]["sha256"] = "0" * 64
        else:
            m["fisiere"][n]["octeti"] += 1
    if strica == "lipsa":
        m["fisiere"]["nu_exista.jsonl"] = {"sha256": "0" * 64, "octeti": 0}
    return json.dumps(m, ensure_ascii=R.random() < 0.5, indent=R.choice([None, 2]))


def caz_cu_manifest(examen: str, fisiere: dict, desfacut: str, extra_fara: list) -> list[dict]:
    """Un caz: fără verificare, cu manifest bun, sau cu manifest stricat (fișier, desfăcut, rânduri, lipsă)."""
    fel = R.choice(["fara"] * 3 + ["bun"] * 5 + ["fisier", "desfacut", "randuri", "lipsa", "fara_manifest"])
    if fel == "fara":
        return [dict(examen=examen, fisiere=fisiere, optiune=True, python=ruleaza(examen, fisiere, extra_fara))]
    proba = ruleaza(examen, fisiere, extra_fara)
    d = {}
    for nume, s, n, _o in proba["fisiere"]:
        d[nume] = {"sha256": s, "randuri": n}
    if desfacut not in d:
        d[desfacut] = {"sha256": "1" * 64, "randuri": 0}
    if fel == "desfacut":
        d[desfacut]["sha256"] = "f" * 64
    if fel == "randuri":
        d[desfacut]["randuri"] += 1
    f2 = dict(fisiere)
    if fel != "fara_manifest":
        f2["MANIFEST.json"] = manifest(fisiere, d, fel if fel in ("fisier", "lipsa") else None)
    return [dict(examen=examen, fisiere=f2, optiune=False, python=ruleaza(examen, f2, []))]


# ---------------------------------------------------------------- raționament

REZOLVARI = ["= 5", "=$1,200.50", "=-3", "= $-4", "=\u2003٣٤", "==7", "=.5", "=5.", "=1,2,3.4.5", "=  x", "=$", "=-",
             "= -$5", "=\n12", "=१२,३", "=0.00", "=12.", "<<3+4=7>>7", "=𝟘", "=5,", "=,5", "= 3.5.6", "=\x1c5",
             "=\x1f$7", "=\x1d-3", "=\x1e\u3000 12"]


def rationament() -> list[dict]:
    cazuri = []
    for c in range(70):
        r1 = [{"id": f"r1-{c}-{k}" if R.random() < 0.9 else k, "examen": "R1", "prompt": text(),
               "variante": [text(1, 3) for _ in range(R.randint(0, 3))], "corect": R.choice([0, 1, True, 2.0])}
              for k in range(R.randint(0, 3))]
        r2 = [{"id": f"r2-{c}-{k}", "examen": "R2", "intrebare": text(),
               "rezolvare": " ".join(R.choice(REZOLVARI + [text(1, 3)]) for _ in range(R.randint(0, 6))),
               "variante": [text(1, 2) for _ in range(R.randint(1, 4))], "corect": R.randint(0, 3)}
              for k in range(R.randint(0, 4))]
        r3 = [{"id": f"r3-{c}-{k}", "examen": "R3", "parte": R.choice(["easy", "challenge", 7]), "intrebare": text(),
               "variante": [text(1, 2) for _ in range(R.randint(1, 4))], "corect": R.randint(0, 3)}
              for k in range(R.randint(0, 3))]
        strica = R.random()
        if strica < 0.08:
            r3.append({"id": "x", "examen": R.choice(["R9", "a'b", 'a"b', "a'\"b", 5, "ș\n"]), "intrebare": "q"})
        elif strica < 0.13:
            r1.append({"id": "y", "examen": "R1", "variante": ["a"], "corect": 0})          # fără prompt → KeyError
        elif strica < 0.17:
            r2.append({"id": "z", "examen": "R2", "intrebare": "q", "rezolvare": "r", "variante": [3], "corect": 0})
        elif strica < 0.20:
            r1.append(["nu", "e", "dict"])
        fis = {"r1_piqa_ron.jsonl": jsonl(r1), "r2_gsm8k.jsonl": jsonl(r2), "r3_arc_easy.jsonl": jsonl(r3[:1]),
               "r3_arc_challenge.jsonl": jsonl(r3[1:])}
        if R.random() < 0.04:
            del fis["r3_arc_challenge.jsonl"]
        if R.random() < 0.03:
            fis["r2_gsm8k.jsonl"] = '{"id": "a", "examen": "R2",'
        cazuri += caz_cu_manifest("rationament", fis, "itemi_rat.jsonl", ["--fara-verificare"])
    for ex in ["a'b", 'a"b', "a'\"b", "x\x1c\x7f😀\u200b\u00e9'", "\u2028\x85\U000e0001", 0]:
        fis = {"r1_piqa_ron.jsonl": "", "r2_gsm8k.jsonl": jsonl([{"id": "m", "examen": ex}]),
               "r3_arc_easy.jsonl": "", "r3_arc_challenge.jsonl": ""}
        cazuri.append(dict(examen="rationament", fisiere=fis, optiune=True,
                           python=ruleaza("rationament", fis, ["--fara-verificare"])))
    return cazuri


# ---------------------------------------------------------------- planificare

CULORI = ("red", "blue", "orange", "yellow", "white", "magenta", "black", "cyan", "green", "violet", "silver", "gold")


def lume(nb: int):
    blocuri = R.sample(CULORI, nb)
    stive: list[list[str]] = []
    for b in blocuri:
        if stive and R.random() < 0.5:
            R.choice(stive).append(b)
        else:
            stive.append([b])
    fapte = []
    for s in stive:
        fapte.append(f"the {s[-1]} block is clear")
    fapte.append("the hand is empty")
    for s in stive:
        for i in range(1, len(s)):
            fapte.append(f"the {s[i]} block is on top of the {s[i - 1]} block")
        fapte.append(f"the {s[0]} block is on the table")
    R.shuffle(fapte)
    tinta = []
    alese = R.sample(blocuri, nb)
    for i in range(1, R.randint(2, nb) if nb >= 2 else 1):
        tinta.append(f"the {alese[i]} block is on top of the {alese[i - 1]} block")
    if not tinta:
        tinta = [f"the {blocuri[0]} block is on top of the {blocuri[-1]} block"]

    def fraza(l):
        return l[0] if len(l) == 1 else ", ".join(l[:-1]) + ", and " + l[-1] if R.random() < 0.15 else \
            ", ".join(l[:-1]) + " and " + l[-1]
    return f"As initial conditions I have that, {fraza(fapte)}.\nMy goal is to have that {fraza(tinta)}."


def planificare() -> list[dict]:
    mod = incarca("planificare")
    from aduna import decizii  # noqa: PLC0415 (cel încărcat chiar acum, din examene/planificare/program)
    cazuri = []
    for c in range(70):
        pl1 = []
        for k in range(R.randint(0, 3)):
            n = R.randint(1, 5)
            pasi = [text(1, 4) for _ in range(n)]
            urm = [[i] + R.sample(range(i + 1, n), min(R.randint(0, 3), n - i - 1)) for i in range(n - 1)]
            ordine = [list(range(n))]
            for _ in range(R.randint(0, 3)):
                o = list(range(n))
                if n >= 2:
                    i = R.randrange(n - 1)
                    o[i], o[i + 1] = o[i + 1], o[i]
                ordine.append(o)
            it = {"id": f"pl1-{c}-{k}", "examen": "PL1", "titlu": text(1, 3),
                  "ingrediente": [text(1, 3) for _ in range(R.randint(0, 3))], "pasi": pasi, "urmator": urm,
                  "ordine": ordine}
            s = R.random() * 2
            if s < 0.05 and urm:
                urm[0][0] = 1
            elif s < 0.08 and urm and len(urm[0]) > 1:
                urm[0].append(urm[0][1])
            elif s < 0.11 and urm:
                urm[-1].append(n + 2)
            elif s < 0.14:
                ordine[0] = ordine[0][::-1] if n > 1 else [5]
            elif s < 0.17:
                ordine.append([0] * n)
            elif s < 0.19:
                it["urmator"] = []
            pl1.append(it)
        pl2 = []
        for k in range(R.randint(0, 3)):
            enunt = lume(R.randint(1, 4))
            for _ in range(30 if R.random() < 0.9 else 0):   # de obicei o lume în care ținta nu e deja atinsă
                try:
                    decizii(enunt)
                    break
                except (SystemExit, ValueError):
                    enunt = lume(R.randint(2, 4))
            if R.random() < 0.1:
                enunt = R.choice(["  ", "\u2003", "\n"]) + enunt + R.choice(["  ", "\x1c", "\n\n"])
            try:
                dec, d0 = decizii(enunt)
            except (SystemExit, ValueError):
                dec, d0 = [], 0
            it = {"id": f"pl2-{c}-{k}", "examen": "PL2", "enunt": enunt, "lungime_optima": d0, "decizii": dec}
            s = R.random() * 2
            if s < 0.04 and dec:
                dec[-1]["ramas"] += 1
            elif s < 0.07:
                it["lungime_optima"] = d0 + 1
            elif s < 0.10:
                it["enunt"] = enunt.replace("the hand is empty", "the hand is full")
            elif s < 0.12:
                it["enunt"] = enunt.replace("is clear", "is cleared", 1)
            elif s < 0.14:
                it["enunt"] = enunt.replace("red", "roșu")
            elif s < 0.16:
                it["enunt"] = enunt.replace("My goal", "Our goal")
            pl2.append(it)
        if R.random() < 0.05:
            pl2.append({"id": "q", "examen": R.choice(["PL3", 3])})
        fis = {"pl1_retete.jsonl": jsonl(pl1), "pl2_blocuri.jsonl": jsonl(pl2)}
        cazuri += caz_cu_manifest("planificare", fis, "itemi_plan.jsonl", ["--fara-verificare"])
    del mod
    return cazuri


# ---------------------------------------------------------------- context

LITERE_C2 = ["Ionescu", "Mărășești", "Țara", "Ștefan", "Bucureşti", "Ana", "Olt", "Âncă", "Îngerul", "Iași", "Ionescuu",
             "ana", "măr", "și", "de", "la", "era", "în", "noapte", "pe", "unde", ".", ",", "!", "„", "”", "—", "(", "\n",
             "\r\n", "  ", "\u2003", " \n", "ţară", "x1", "Ion3", "Ionescu_", "1000", "😀", "é", "\t", "-", "…"]


RARE = ["Zorescu", "Ștrâmbu", "Țâruvea", "Ăbucești", "Îvanu"]
FORME = ["{}", "{}", "{}", "\n{}", ". {}", "x{}", "{}1", "{}é", "{}_", "\u2003{}", "„{}"]
LITERE_C2 += ["\u2003", "\u2003", "\u00a0", "\x1c", "\u3000"] + [f.format(n) for n in RARE for f in FORME]


def text_c2(n: int) -> tuple[str, str]:
    """Un text din bucățile LITERE_C2 (indicele fiecăreia scris ca un caracter, chr(48 + i)); numele rare (RARE) sunt
    plantate cu o probabilitate mică, ca să apară uneori departe și nu aproape (C3)."""
    obisnuite = [i for i, x in enumerate(LITERE_C2) if not any(r in x for r in RARE)]
    rare = [i for i, x in enumerate(LITERE_C2) if any(r in x for r in RARE)]
    p = R.choice([0.004, 0.01, 0.02])
    indici = "".join(chr(48 + (R.choice(rare) if R.random() < p else R.choice(obisnuite))) for _ in range(n))
    return indici, " ".join(LITERE_C2[ord(c) - 48] for c in indici)


def context() -> list[dict]:
    cazuri = []
    for c in range(60):
        n = R.randint(1, 14)
        pasaje = [{"id": f"p{c}-{i}" if R.random() < 0.95 else i, "link_original": f"L{R.randint(0, 4)}",
                   "text": text(20, 120)} for i in range(n)]
        if R.random() < 0.1:
            pasaje.append(dict(pasaje[0], text=text(5, 10)))
        intr = []
        for k in range(R.randint(0, 3)):
            q = {"id": f"q{c}-{k}", "pasaj": R.choice(pasaje)["id"], "intrebare": text(2, 6),
                 "variante": [text(1, 3) for _ in range(4)], "corect": R.randint(0, 3)}
            s = R.random()
            if s < 0.04:
                q["variante"].append("e")
            elif s < 0.07:
                q["pasaj"] = "nu-exista"
            intr.append(q)
        fis = {"c1_pasaje.jsonl": jsonl(pasaje), "c1_intrebari.jsonl": jsonl(intr)}
        parquet = None
        sumar_c2 = None
        if c >= 15:                                    # C2 + C3, cu un „parquet” fals (doar rândurile id / text)
            docs, rand_pq, reteta = [], [], {}
            for d in range(R.randint(1, 3)):
                ind, t = text_c2(R.randint(800, 3500))
                did = f"doc-{c}-{d}"
                norm = incarca("context").normalizeaza(t)
                docs.append({"id": did, "sha256": sha(norm.encode()) if R.random() < 0.96 else "0" * 64})
                rand_pq.append([did, t])
                reteta[did] = ind
            if R.random() < 0.05:
                rand_pq.pop()
            rand_pq.append(["altul", "text străin"])
            R.shuffle(rand_pq)
            fis["c2_documente.json"] = json.dumps({"documente": docs}, ensure_ascii=R.random() < 0.5)
            parquet = rand_pq
            sumar_c2 = [[i, reteta.get(i)] for i, _t in rand_pq]
        fel = R.choice(["fara", "bun", "bun", "rau", "fara_cheie"])
        proba = ruleaza("context", fis, [], parquet)
        if fel != "fara" and isinstance(proba["iesire"], int):
            d = {n: {"sha256": s} for n, s, _r, _o in proba["fisiere"]}
            if fel == "rau":
                d[R.choice(sorted(d))]["sha256"] = "e" * 64
            if fel == "fara_cheie":
                d.pop(R.choice(sorted(d)))
            fis["MANIFEST.json"] = json.dumps({"desfacute": d})
            proba = ruleaza("context", fis, [], parquet)
        caz = dict(examen="context", fisiere=fis, optiune=parquet is not None, python=proba)
        if parquet is not None:
            caz["parquet"] = [[i, ind if ind is not None else t] for (i, ind), (_i, t) in zip(sumar_c2, parquet)]
            caz["parquet_reteta"] = [ind is not None for _i, ind in sumar_c2]
        cazuri.append(caz)
    return cazuri


# ---------------------------------------------------------------- cod

def cod() -> list[dict]:
    cazuri = []
    for c in range(60):
        itemi = {"cd1_humaneval.jsonl": [], "cd2_mbpp.jsonl": []}
        for f in itemi:
            for k in range(R.randint(0, 3)):
                sol = text(2, 10)
                mut = []
                for _ in range(R.randint(0, 3)):
                    n = len(sol)
                    p = R.randint(0, max(n - 1, 0))
                    lv = R.randint(0, 3)
                    m = {"poz": p, "vechi": sol[p:p + lv], "nou": text(1, 1)}
                    s = R.random()
                    if s < 0.1:
                        m["poz"] = p - n                       # indice negativ: Python numără de la capăt
                    elif s < 0.13:
                        m["poz"] = n + 3
                        m["vechi"] = ""
                    elif s < 0.16:
                        m["vechi"] = m["vechi"] + "§"          # nu se potrivește → ValueError
                    elif s < 0.18:
                        m["poz"] = -n - 5
                        m["vechi"] = ""
                    mut.append(m)
                if f.startswith("cd1"):
                    it = {"id": f"cd1-{c}-{k}", "examen": "CD1", "prompt": text(2, 8), "solutie": sol, "mutanti": mut,
                          "test": text(), "entry_point": cuv()}
                else:
                    it = {"id": f"cd2-{c}-{k}", "examen": R.choice(["CD2", "CD2", "CDX"]), "text": text(2, 8),
                          "teste": [text(1, 4) for _ in range(R.randint(0, 3))], "solutie": sol, "mutanti": mut,
                          "setup": ""}
                if R.random() < 0.03:
                    del it["solutie"]
                itemi[f].append(it)
        fis = {n: jsonl(v) for n, v in itemi.items()}
        cazuri.append(dict(examen="cod", fisiere=fis, optiune=False, python=ruleaza("cod", fis, ["--fara-teste"])))
    return cazuri


def main() -> None:
    assert sys.version_info[:2] == (3, 12)
    cazuri = rationament() + planificare() + context() + cod()
    for k, c in enumerate(cazuri):
        c["nume"] = f"{c['examen']}-{k:03d}"
    out = {"python": sys.version.split()[0], "samanta": 2929, "litere_c2": LITERE_C2, "cazuri": cazuri}
    IESIRE.write_text(json.dumps(out, ensure_ascii=True, indent=None) + "\n", encoding="utf-8")
    tipuri = {}
    for c in cazuri:
        r = c["python"]["iesire"]
        cheie = (c["examen"], "nota" if isinstance(r, int) else ("REFUZ" if str(r).startswith("REFUZ") else r))
        tipuri[cheie] = tipuri.get(cheie, 0) + 1
    print(len(cazuri), "de cazuri;", IESIRE.stat().st_size, "octeți")
    for k in sorted(tipuri, key=str):
        print(" ", k, tipuri[k])


if __name__ == "__main__":
    main()
