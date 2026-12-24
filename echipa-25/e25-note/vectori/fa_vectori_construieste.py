"""e25-note, runda R6 (1): vectorii de probă pentru `construieste_r4` (`construieste.py` al lui R4 în Rust).

Face, cu `random.Random(<sămânța>)`, „examene” MICI inventate de program: subiecte și bareme cu cuvinte fără sens, în
forma pe care o taie `construieste.py` (titluri „SUBIECTUL …”, itemi numerotați, variante a)–d) sau a. – d., bareme cu
litera în toate felurile din 1.6–1.9, rânduri de subsol, semne de control, semne Symbol din zona privată, ş/ţ cu sedilă,
cifre Unicode, `\\r\\n`, `\\f`), plus manifeste ca ale lui `aduce.py` (perechi, fișiere fără pereche, dubluri, Bac E.c
istorie, sume greșite, fișiere lipsă, chei lipsă). NIMIC din subiectele oficiale nu intră aici; nu sunt date de antrenare
și nici examen: sunt cazuri de test pentru tăiere.

Pe fiecare rulează `construieste.construieste` ADEVĂRAT (`examene/r4/program/`, importat neschimbat):
- felul `A`: cititorul PDF e înlocuit (`text_pdf` dă textul scris de program, sau `PdfNecitit`), ca să încerc multe tăieri;
- felul `B`: PDF-uri de probă scrise aici, citite cu cititorul „propriu” adevărat (`pdftext.py`), cap la cap.
Scrie ce a ieșit: suma SHA-256 a fiecărui fișier scris și a ecranului, sau refuzul / numele excepției. Fișierul: un
caz pe rând (JSON), arhivat zlib (`.jsonl.z`), ca să stea mic în hub.

    python3.12 -I vectori/fa_vectori_construieste.py <dosarul examene/ din hub> <ieșire.jsonl.z> <sămânța> <câte> A|B [dosar-complet]
(în hub: 6969 × 400 A și 7070 × 120 B; `dosar-complet` = scrie și fișierele întregi, pentru a vedea o diferență)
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
import zlib
from pathlib import Path

EXAMENE, IESIRE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SAMANTA, CATE, FEL = int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
COMPLET = Path(sys.argv[6]) if len(sys.argv) > 6 else None
R = random.Random(SAMANTA)
sys.path.insert(0, str(EXAMENE / "r4" / "program"))
cz = importlib.import_module("construieste")
pdftext = importlib.import_module("pdftext")
TEXT_PDF_ADEVARAT = cz.text_pdf

CUVINTE = ["ana", "are", "mere", "țară", "școală", "înger", "câine", "pâine", "ştiu", "ţară", "ȘTEFAN", "Ăla", "mic",
           "x", "y", "2", "13", "3,5", "=", "(a+b)", "„citat”", "–", "—", "%", "!", "?", "zero", "una", "cât", "fără",
           "măr", "frunză", "nor", "lună", "drum", "sus", "jos", "Rezolvare", "corect", "răspuns", "varianta", "litera",
           "e", "este", "sau", "/", ":", "a", "b", "c", "d", "A", "B", "I", "II", "p", "5p", "2 p", "puncte", "adevărat",
           "fals", "□", "a)", "b.", "c)", "(d)", "Ω", "ﬁ", "İ", "Σ"]
CUV_RO = [c for c in CUVINTE if c.isalpha() and len(c) > 2]
CURATE = [c for c in CUVINTE if c not in ("(a+b)", "a", "b", "c", "d", "A", "B", "a)", "b.", "c)", "(d)", "□", "adevărat", "fals",
                                         "e", "corect", "răspuns", "varianta", "litera", "p", "5p", "2 p", "puncte")]


def cuv(a=1, b=6, lista=None) -> str:
    if lista is None:
        lista = CUVINTE if R.random() < 0.12 else CURATE
    return " ".join(R.choice(lista) for _ in range(R.randint(a, b)))


def ciudat(s: str) -> str:
    """Strică ușor un rând: spații Unicode, semne de control, sedile, zona privată, U+FFFD, cratime moi."""
    if R.random() < 0.82:
        return s
    k = R.randrange(10)
    if k == 0:
        return s.replace(" ", R.choice(["\u00a0", "\t", "  ", "\u2007", "\u202f", " \u00ad"]), 1)
    if k == 1:
        return s + R.choice(["\x01", "\x03", "\x7f", "\x1b"])
    if k == 2:
        return s.replace("ș", "ş").replace("ț", "ţ")
    if k == 3:
        return s + " " + R.choice(["\uf0b0", "\uf0a2", "\uf0d7", "\uf05b", "\uf0e6", "\uf0f9", "\uf020", "\uf0b1"])
    if k == 4:
        return s + " \ufffd"
    if k == 5:
        return s.upper()
    if k == 6:
        return "  " + s + "  "
    if k == 7:
        return s + "\r"
    if k == 8:
        return s.replace("a", "a\u0306", 1)          # „ă” desfăcut (NFC îl unește)
    return s + " \ue123"


SUBSOL = ["Pagina 1 din 3", "pagina 2 din 4", "Probă scrisă la matematică", "Evaluarea Națională pentru absolvenții",
          "Examenul de bacalaureat național", "Ministerul Educației", "Centrul Național de Politici", "Test 3",
          "Testul 12", "Varianta 4", "Model", "2 / 5", "• Toate subiectele sunt obligatorii.", "• Timpul de lucru efectiv",
          "• Se acordă zece puncte din oficiu.", "Pagina din", "Modelul", "varianta 7", "Probă orală"]

TITLURI = {"I": ["SUBIECTUL I", "SUBIECTUL I.", "Subiectul I", "SUBIECTUL  I", "subiectul i", "  SUBIECTUL I (30 de puncte)",
                 "SUBIECTUL I – Scrieți litera", "SUBIECTUL Ia"],
           "II": ["SUBIECTUL al II-lea", "SUBIECTUL II", "Subiectul al II-lea.", "SUBIECTUL al II-lea (30 de puncte)",
                  "SUBIECTUL al\nII-lea", "SUBIECTUL al II-leaX"],
           "III": ["SUBIECTUL al III-lea", "SUBIECTUL III", "Subiectul al III-lea (30 de puncte)"]}


def titlu(n: str) -> str:
    return R.choice(TITLURI[n]) if R.random() < 0.9 else TITLURI[n][0]


def variante(fel_punct: bool) -> str:
    lit = list("abcd")
    k = R.random()
    if k < 0.03:
        lit = lit[:3]
    elif k < 0.05:
        lit = ["a", "c", "b", "d"]
    elif k < 0.07:
        lit = ["a", "b", "b", "c", "d"]
    semn = "." if fel_punct else ")"
    if R.random() < 0.1:
        semn = R.choice([")", ".", ") ", " )"])
    parti = []
    for c in lit:
        r = R.random()
        if r < 0.015:
            v = ""
        elif r < 0.03:
            v = cuv(80, 90)
        elif r < 0.045:
            v = R.choice(["+", "=", "√", "…"])
        elif r < 0.06:
            v = ("ș" * 150 + "a" * 160)[: R.choice([299, 300, 301])]     # lungimea la margine (300)
        else:
            v = cuv(1, 4)
        if r > 0.97 and parti:
            v = parti[-1].split(" ", 1)[-1].upper()                  # aceeași variantă, cu litere mari
        parti.append(f"{c}{semn} {v}")
    sep = R.choice([" ", " ", "\n", "  ", "\t"])
    return ciudat(sep.join(parti)) if R.random() < 0.5 else sep.join(parti)


def item(n: int, mat: bool, fel_punct: bool) -> list[str]:
    pref = R.choice(["", "", "5p ", "(5p) ", "5 puncte ", "(2 puncte) ", "4p "])
    nr = str(n) if R.random() > 0.02 else "0"
    if R.random() < 0.03:
        nr = "".join(chr(0x660 + int(c)) for c in nr)      # cifre arabe-indiene (\d le prinde)
    sep = R.choice([". ", ".  ", ".\t", "."])
    enunt = cuv(1, 3) if R.random() < 0.03 else cuv(3, 12, CURATE)
    if R.random() < 0.03:
        enunt += " a) " + cuv(1, 2)
    rand = [ciudat(f"{pref}{nr}{sep}{enunt}")]
    if R.random() < 0.08:
        rand.append(ciudat(cuv(2, 6)))
    if R.random() < 0.85:
        v = variante(fel_punct)
        rand.extend(v.split("\n"))
    return rand


def barem_item(n: int, lit: str, ro: bool) -> str:
    k = R.random()
    if ro and R.random() < 0.3:
        k = R.uniform(0.45, 0.72)
    p = R.choice(["5p", "2p", "5 p", "", "2 puncte"])
    if k < 0.35:
        s = f"{n}. {lit}) {p}"
    elif k < 0.45:
        s = f"{n}. {lit}. {p}"
    elif k < 0.55:
        s = f"{n}. {lit} {p}"
    elif k < 0.62:
        s = f"{n}. {R.choice(['varianta', 'Varianta corectă', 'răspuns corect:', 'Răspunsul corect –', 'litera'])} {lit} {p}"
    elif k < 0.72:
        s = f"{n}. {R.choice(['Pentru indicarea răspunsului corect', 'răspuns corect', 'Pentru răspunsul corect este', 'răspunsul foarte bine ales corect', 'RĂSPUNS CORECT'])}{R.choice([':', ' –', ' -', ''])} {R.choice(['', 'varianta ', 'litera ', 'Varianta ', 'LITERA ', 'Litera '])}{lit}{R.choice(['', ' ', '.', ' 2p', ' a treia', ' (5p)', ', ', ' și b'])}"
    elif k < 0.78:
        s = f"{n}. {lit}), {R.choice('abcd')}) {p}"
    elif k < 0.84:
        s = f"{n}. {cuv(2, 5)} {p}"
    elif k < 0.88:
        s = f"{n}. {lit.upper()}) {p}"
    elif k < 0.92:
        s = f"{n}. {lit} –"
    elif k < 0.96:
        s = f"{n}. {cuv(1, 3)} {lit} {cuv(0, 2)}"
    else:
        s = f"{n}. {cuv(1, 3, CUV_RO)} {lit} {cuv(1, 2, CUV_RO)}{R.choice([', ', ' – ', ' (', '. '])}{cuv(1, 2, CUV_RO)}"
    return ciudat(s)


def doc_alegere(ro: bool) -> tuple[str, str]:
    sub, bar = [], []
    for _ in range(R.randint(0, 2)):
        sub.append(R.choice(SUBSOL))
    for sect in ("I", "II", "III"):
        if R.random() < 0.06:
            continue
        sub.append(titlu(sect))
        if R.random() < 0.15:
            sub.append(R.choice(["Încercuiește litera corespunzătoare răspunsului corect.", "Citește textul:",
                                 "(30 de puncte)", "A. Citește cu atenție", "Scrie pe foaia de examen", "1"]))
        if ro and sect != "III" and R.random() < 0.3:
            inc = R.choice(["Citește textul ", "Scrie ", "A. ", "(10 puncte) ", "Notează "])
            sub.append((inc + "x" * 130)[: R.choice([118, 119, 120, 121])])
        if ro and sect != "III":
            for _ in range(R.randint(0, 4)):
                sub.append(ciudat(cuv(5, 20, CUV_RO)))
                if R.random() < 0.1:
                    sub.append(R.choice(SUBSOL))
        fp = ro and R.random() < 0.5
        n_it = R.randint(0, 6)
        nume = list(range(1, n_it + 1))
        if R.random() < 0.08 and nume:
            nume = nume[:1] + nume[2:]                 # un număr sărit
        if R.random() < 0.05:
            nume = [2, 1, 2, 3][:n_it]
        lit = []
        for n in nume:
            sub.extend(item(n, not ro, fp))
            lit.append(R.choice("abcd"))
            if R.random() < 0.08:
                sub.append(R.choice(SUBSOL))
        if R.random() < 0.08:
            sub.append("\f")
        if R.random() < 0.9:
            bar.append(titlu(sect))
            if R.random() < 0.1:
                bar.append("SUBIECTUL I și SUBIECTUL al II-lea: se punctează doar rezultatul")
            for k, n in enumerate(nume):
                if R.random() < 0.05:
                    continue
                bar.append(barem_item(n, lit[k], ro))
                if R.random() < 0.1:
                    bar.append(ciudat(cuv(1, 5)))
    if R.random() < 0.1:
        sub.insert(0, "SUBIECTUL I și SUBIECTUL al II-lea: se punctează doar rezultatul")
    return "\n".join(sub), "\n".join(bar)


def doc_biti(mat: bool) -> tuple[str, str]:
    sub, bar = [R.choice(SUBSOL)], []
    if R.random() < 0.93:
        sub.append(titlu("I"))
    n_par = R.randint(0, 12)
    for _ in range(n_par):
        sub.append(ciudat(R.choice(["5p ", "", "(5p) "]) + cuv(4, 14)))
        if R.random() < 0.15:
            sub.append(R.choice(SUBSOL))
    if R.random() < 0.6:
        for n in range(1, R.randint(1, 4)):
            sub.append(f"{R.choice(['5p ', ''])}{n}. {cuv(3, 10)}")
    sub.append(titlu("II"))
    sub.append("1. " + cuv(3, 8))
    if R.random() < 0.9:
        bar.append(titlu("I"))
    if R.random() < 0.3:
        lung = R.randint(185, 215)
        bar.append(("1. " + "ășț mic " * 40)[:lung])
        sub.insert(2, ("ășț " * 70)[:lung])
        if R.random() < 0.7:
            bar.append(("ășț mic " * 40)[:R.randint(190, 230)])
            bar.extend(R.choice([["3", "p"], ["12", "p", "p"], ["x", "2", "p", "y"], ["3p", "12", "x p"], ["5", "p."],
                                 ["12", "3p", "p"], ["2", "5p", "", "p"], ["a 12", "3 p", "p", "x"]]))
    for n in range(1, R.randint(1, 7)):
        bar.append(ciudat(f"{n}. {cuv(4, 15)} {R.choice(['3p', '2p', ''])}"))
        if R.random() < 0.1:
            bar.append(R.choice(SUBSOL))
        if R.random() < 0.2:
            bar.extend(R.choice([["3", "p"], ["12", "p", "p"], ["", "2", "p"], ["3p", "12", "x p"], ["5", "p."]]))
        if R.random() < 0.3:
            bar.append(R.choice(["3p", "2 p", " 5p "]))
    bar.append(titlu("II"))
    return "\n".join(sub), "\n".join(bar)


# ---------------------------------------------------------------- manifestul
def nume_fisier(examen: str, proba: str, an, fel: str, k: int) -> str:
    if examen == "EN":
        p = "Matematica" if proba == "matematica" else "Limba_si_literatura_romana"
        mij = R.choice(["Test", "Model", "Simulare"]) if fel == "subiect" else R.choice(["bar", "Barem", "barem"])
        return f"ENVIII_{p}_{an}_{mij}_{k:02d}_LRO.pdf"
    if proba == "matematica":
        p = R.choice(["E_c_matematica_M_mate-info", "E_c_matematica_M_tehnologic", "E_c_matematica_M_st-nat"])
    else:
        p = R.choice(["E_a_romana_real_tehn", "E_a_romana_uman"])
    mij = "var" if fel == "subiect" else R.choice(["bar_var", "barem_var"])
    return f"{p}_{an}_{mij}_{k:02d}_LRO.pdf"


def un_caz(i: int, d: Path, pdf: bool):
    """Scrie fișierele în `d`; întoarce (fișierele {cale: octeți}, texte {sha: ("T", text) | ("N", mesaj)}, al_doilea)."""
    (d / "fisiere").mkdir()
    fis, fisiere, texte = [], {}, {}

    def pune(nume: str, examen: str, proba: str, sesiune: str, fel: str, an, text: str | None, necitit: str | None):
        if pdf:
            continut = pdf_de_proba(text if text is not None else "")
        else:
            continut = f"proba-{SAMANTA}-{i}-{len(fis)}-{R.random()}".encode()
            texte[hashlib.sha256(continut).hexdigest()] = ("T", text) if necitit is None else ("N", necitit)
        sha = hashlib.sha256(continut).hexdigest()
        local = f"fisiere/{sha[:16]}_{nume}"
        (d / local).write_bytes(continut)
        fisiere[local] = continut
        e = {"url": f"https://subiecte.edu.ro/{an}/{'evaluarenationala' if examen == 'EN' else 'bacalaureat'}/{nume}",
             "membru_zip": None, "nume": nume, "examen": examen, "proba": proba, "sesiune": sesiune, "fel": fel, "an": an,
             "octeti": len(continut), "sha256": sha, "fisier_local": local, "data_descarcarii": "2026-12-24T10:00:00",
             "pagina": "https://subiecte.edu.ro/", "text_legatura": nume, "temei": "proba"}
        fis.append(e)
        return e

    for k in range(R.randint(1, 4)):
        examen = R.choice(["EN", "EN", "BAC"])
        proba = R.choice(["matematica", "romana"])
        an = R.choice([2024, 2025, 2026, 2025, None]) if R.random() < 0.97 else "2025"
        sesiune = R.choice(["examen", "simulare", "model"])
        if examen == "EN":
            s, b = doc_alegere(proba == "romana")
        else:
            s, b = doc_biti(proba == "matematica")
        for fel, t in (("subiect", s), ("barem", b)):
            if R.random() < 0.06:
                continue                                   # fără pereche
            nec = None if R.random() > 0.05 else R.choice(["criptat cu AES (necitit)", "nu e PDF", "nicio pagină găsită"])
            if pdf and nec:
                t, nec = None, None
            nume = nume_fisier(examen, proba, an if an is not None else 2025, fel, k)
            e = pune(nume, examen, proba, sesiune, fel, an, t, nec)
            if R.random() < 0.04:                          # același fișier de două ori (ex. în .zip și separat)
                fis.append(dict(e, url=e["url"] + "?2"))
            if R.random() < 0.03:                          # un al doilea subiect cu aceeași cheie → „_dublu”
                pune(nume, examen, proba, sesiune, fel, an, t if t else "", None)
    if R.random() < 0.15:
        pune(f"E_c_istorie_2025_var_0{R.randint(1, 9)}_LRO.pdf", "BAC", "matematica", "examen", "subiect", 2025,
             "SUBIECTUL I\n1. " + cuv(3, 6), None)
    if R.random() < 0.08 and fis:
        x = dict(R.choice(fis))
        x["nume"] = f"E_c_istorie_2024_var_0{R.randint(1, 9)}_LRO.pdf"
        fis.append(x)
    if R.random() < 0.03 and fis:
        R.choice(fis)["sha256"] = "0" * 64                 # REFUZ
    if R.random() < 0.02 and fis:
        R.choice(fis)["fisier_local"] = "fisiere/lipseste.pdf"
    if R.random() < 0.02 and fis:
        R.choice(fis).pop(R.choice(["url", "nume", "fel", "an"]))
    if R.random() < 0.02 and fis:
        R.choice(fis)["proba"] = "istorie"
    R.shuffle(fis)
    man = json.dumps({"versiune": "1.6", "fisiere": fis}, ensure_ascii=R.random() < 0.5, indent=R.choice([None, 1]))
    (d / "MANIFEST_R4_SURSE.json").write_text(man, encoding="utf-8")
    fisiere["MANIFEST_R4_SURSE.json"] = man.encode("utf-8")
    al = R.choice([None, None, None, "propriu"])
    return fisiere, texte, al


# ---------------------------------------------------------------- PDF-urile de probă (felul B)
SPECIALE = {"ă": 1, "â": 2, "î": 3, "ș": 4, "ț": 5, "Ă": 6, "Â": 7, "Î": 8, "Ș": 11, "Ț": 12, "\uf0b0": 14, "\uf0e6": 15}


def sir(s: str) -> bytes:
    out = bytearray()
    for c in s:
        if c in SPECIALE:
            out.append(SPECIALE[c])
        else:
            try:
                out += c.encode("cp1252")
            except UnicodeEncodeError:
                out += b"?"
    return bytes(out).replace(b"\\", b"\\\\").replace(b"(", b"\\(").replace(b")", b"\\)")


def pdf_de_proba(text: str) -> bytes:
    """Un PDF scris aici: rândurile textului, pe pagini (`\\f`), cu un font WinAnsi + ToUnicode pentru diacritice și
    două semne din zona privată; uneori o coloană a doua, rânduri mutate, spații prin poziție."""
    pagini = text.replace("\r", "").split("\f")
    obiecte = [b"<< /Type /Catalog /Pages 2 0 R >>", None]
    copii = []
    font_nr = 3
    cmap = (b"/CIDInit /ProcSet findresource begin 12 dict begin begincmap\n1 begincodespacerange <00> <FF> "
            b"endcodespacerange\n" + b"%d beginbfchar\n" % len(SPECIALE)
            + b"".join(b"<%02X> <%04X>\n" % (v, ord(k)) for k, v in SPECIALE.items())
            + b"endbfchar\nendcmap CMapName currentdict /CMap defineresource pop end end\n")
    obiecte.append(b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding /ToUnicode 4 0 R >>")
    obiecte.append(b"<< /Length %d >>\nstream\n" % len(cmap) + cmap + b"endstream")
    for p in pagini:
        flux = b"BT /F1 11 Tf 14 TL 50 800 Td\n"
        for k, r in enumerate(p.split("\n")):
            r = r.replace("\t", " ")
            if R.random() < 0.05 and " " in r:
                a, b = r.split(" ", 1)                      # cuvintele unui rând în două bucăți, pe același y
                flux += (b"T* " if k else b"") + b"(" + sir(a) + b") Tj " + b"(" + b" " + sir(b) + b") Tj\n"
            else:
                flux += (b"T* " if k else b"") + b"(" + sir(r) + b") Tj\n"
        flux += b"ET\n"
        if R.random() < 0.1:
            flux += b"BT /F1 9 Tf 400 60 Td (" + sir(R.choice(SUBSOL)) + b") Tj ET\n"
        comp = zlib.compress(flux) if R.random() < 0.8 else flux
        filtru = b" /Filter /FlateDecode" if comp is not flux else b""
        obiecte.append(b"<< /Length %d%s >>\nstream\n" % (len(comp), filtru) + comp + b"\nendstream")
        cont = len(obiecte)
        obiecte.append(b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Contents %d 0 R "
                       b"/Resources << /Font << /F1 %d 0 R >> >> >>" % (cont, font_nr))
        copii.append(len(obiecte))
    obiecte[1] = b"<< /Type /Pages /Kids [" + b" ".join(b"%d 0 R" % c for c in copii) + b"] /Count %d >>" % len(copii)
    out = bytearray(b"%PDF-1.4\n")
    poz = []
    for i, o in enumerate(obiecte, 1):
        poz.append(len(out))
        out += b"%d 0 obj\n" % i + o + b"\nendobj\n"
    x = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(obiecte) + 1)
    for p in poz:
        out += b"%010d 00000 n \n" % p
    out += b"trailer\n<< /Size %d /Root 1 0 R >>\nstartxref\n%d\n%%%%EOF\n" % (len(obiecte) + 1, x)
    return bytes(out)


# ---------------------------------------------------------------- rularea
def ruleaza(d: Path, texte: dict, al) -> dict:
    if FEL == "A":
        def text_pdf(cale, extractor="auto"):
            t = texte[hashlib.sha256(Path(cale).read_bytes()).hexdigest()]
            if t[0] == "N":
                raise pdftext.PdfNecitit(f"propriu: {t[1]}")
            return t[1], "propriu"
        cz.text_pdf = text_pdf
    else:
        cz.text_pdf = TEXT_PDF_ADEVARAT
    ecran = io.StringIO()
    try:
        with contextlib.redirect_stdout(ecran):
            r = cz.construieste(d, "propriu", al)
            print(json.dumps({k: r[k] for k in ("perechi", "itemi_pe_parte")}, ensure_ascii=False))
            print(f"fără pereche: {len(r['fara_pereche'])}; detalii în raport_construire.json; uitați-vă în previzualizare.txt")
            print(open(d / "SHA256SUMS", encoding="utf-8").read())
    except SystemExit as e:
        return {"refuz": str(e)}
    except Exception as e:  # noqa: BLE001
        return {"python": type(e).__name__}
    iesite = {}
    for p in sorted(d.rglob("*")):
        rel = str(p.relative_to(d))
        if p.is_file() and not rel.startswith("fisiere/") and rel != "MANIFEST_R4_SURSE.json":
            iesite[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    iesite["<ecran>"] = hashlib.sha256(ecran.getvalue().encode("utf-8")).hexdigest()
    return {"ok": iesite}


def main() -> int:
    linii = []
    feluri: dict = {}
    for i in range(CATE):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t)
            fisiere, texte, al = un_caz(i, d, FEL == "B")
            rez = ruleaza(d, texte, al)
            if COMPLET is not None:
                tinta = COMPLET / f"{FEL}{SAMANTA}-{i:04d}"
                tinta.mkdir(parents=True, exist_ok=True)
                for p in d.rglob("*"):
                    if p.is_file():
                        (tinta / p.relative_to(d)).parent.mkdir(parents=True, exist_ok=True)
                        (tinta / p.relative_to(d)).write_bytes(p.read_bytes())
        k = next(iter(rez))
        feluri[k] = feluri.get(k, 0) + 1
        linii.append(json.dumps({"nume": f"{FEL}{SAMANTA}-{i:04d}", "al_doilea": al,
                                 "fisiere": {c: b.hex() if FEL == "B" else b.decode("latin-1") for c, b in fisiere.items()},
                                 "texte": texte, "iesire": rez}, ensure_ascii=False))
    IESIRE.write_bytes(zlib.compress(("\n".join(linii) + "\n").encode("utf-8"), 9))
    print(f"{CATE} cazuri {FEL}: {feluri}; {IESIRE.stat().st_size} octeți", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
