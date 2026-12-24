"""e25-note, runda R4: vectorii de probă pentru `note_r4` (noteaza.py și scurgeri.py ale lui R4 în Rust).

Face, cu `random.Random(3030)`, examene R4 MICI inventate de program (în forma rândului din `examene/r4/EXAMEN/README.md`,
cu bucăți de text fără sens: diacritice cu sedilă și cu virgulă, majuscule, Σ, İ, spații Unicode, `\\r\\n`, emoji) și
fișiere de antrenare inventate (cu bucăți din textele examenului puse înăuntru, ca să fie potriviri; octeți UTF-8
stricați), rulează pe fiecare `main()` ADEVĂRAT al lui `noteaza.py` / `scurgeri.py` (importate neschimbate din
`examene/r4/program/`) și scrie ce a ieșit: ecranul, fișierul scris, codul de ieșire sau refuzul / numele excepției.
Testul Rust `note_r4/tests/vectori.rs` refăce totul și cere același rezultat, la octet. Nimic din subiectele oficiale nu
intră aici; nu sunt date de antrenare și nici examen.

    python3.12 -I vectori/fa_vectori_r4.py <dosarul examene/ din hub> vectori/r4.json   (scrie r4_noteaza_<k>.json, r4_scurgeri_<k>.json)
"""
from __future__ import annotations

import contextlib
import hashlib
import importlib
import io
import json
import os
import random
import re
import sys
import tempfile
from pathlib import Path

EXAMENE, IESIRE = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
R = random.Random(3030)
sys.path.insert(0, str(EXAMENE / "r4" / "program"))
noteaza = importlib.import_module("noteaza")
scurgeri = importlib.import_module("scurgeri")

CUVINTE = ["ana", "măr", "țară", "școală", "înger", "câine", "pâine", "ştiu", "ţară", "ȘTEFAN", "Ţară", "ŞCOALĂ", "a",
           "de", "x", "ΣΟΦΙΑ", "ΟΔΟΣ", "σοφός", "Σ", "İSTANBUL", "İ", "ǅ", "ẞ", "Å", "ﬁ", "😀", "٣", "12", "3,5", "=",
           "(", ")", "...", "„citat”", "'", '"', "\\", "\u00a0", "\u2003", "\t", "\n", "  ", "Ω", "ΐ", "ΑΣ'Β", "Σ.",
           "ﾟ", "\u0345", "Ⅻ", "Ⓐ", "ꭰ", "𐐀", "\u00ad", "\x1c"]


def text(n_min=2, n_max=8) -> str:
    return " ".join(R.choice(CUVINTE) for _ in range(R.randint(n_min, n_max)))


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def jsonl(randuri) -> str:
    asc = R.random() < 0.3
    sep = "\r\n" if R.random() < 0.1 else "\n"
    linii = [json.dumps(r, ensure_ascii=asc, sort_keys=R.random() < 0.5) for r in randuri]
    if R.random() < 0.15:
        linii.insert(R.randint(0, len(linii)), R.choice(["", "   ", "\u2003"]))
    return sep.join(linii) + (sep if R.random() < 0.9 else "")


PARTI_EN = ["R4-EN-MAT", "R4-EN-RO"]
PARTI_BAC = ["R4-BAC-MAT", "R4-BAC-RO"]


def examen_mic(n_grup=None, n_bac=None, pasaje=0.5, scurt=False, acelasi=False) -> list[dict]:
    """Itemii unui examen R4 inventat: grupuri de alegere (4 variante) și documente de biți."""
    itemi = []
    for gi in range(R.randint(1, 4) if n_grup is None else n_grup):
        parte = R.choice(PARTI_EN)
        an = R.choice([2023, 2024, 2025, 2026])
        ses = R.choice(["examen", "simulare", "model"])
        if acelasi:
            parte, an, ses = R.choice(PARTI_EN), [2026, 2025][gi % 2], "examen"
        g = f"{parte}-{an}-{ses[:3]}-{gi:02d}"
        enunt = text(1, 2) if scurt else text()
        pas = (text(1, 3) if scurt else text(6, 16)) if R.random() < pasaje else ""
        prompt = (f"Text: {pas}\nÎntrebare: {enunt}\nRăspuns:" if pas else f"Întrebare: {enunt}\nRăspuns:")
        corect = R.randrange(4)
        for v in range(4):
            itemi.append({"id": f"{g}-v{v}", "examen": parte, "grup": g, "conditie": "alegere", "prompt": prompt,
                          "raspuns": " " + text(1, 2 if scurt else 5), "corect": v == corect, "pasaj": pas, "an": an, "sesiune": ses,
                          **({"url_subiect": "https://exemplu.invalid/s.pdf", "sha256_subiect": "0" * 64,
                              "temei": "probă inventată"} if R.random() < 0.1 else {})})
    for bi in range(R.randint(0, 3) if n_bac is None else n_bac):
        parte = R.choice(PARTI_BAC)
        an = R.choice([2023, 2024, 2025, 2026])
        ses = R.choice(["examen", "simulare", "model"])
        g = f"{parte}-{an}-{ses[:3]}-b{bi}"
        itemi.append({"id": f"{g}-v0", "examen": parte, "grup": g, "conditie": "biti", "prompt": "Rezolvare:\n",
                      "raspuns": text(1, 3) if scurt else text(4, 16), "corect": True, "pasaj": "", "an": an, "sesiune": ses})
    R.shuffle(itemi) if R.random() < 0.3 else None
    return itemi


def biti_pentru(itemi: list[dict]) -> list[dict]:
    rez = []
    for r in itemi:
        o = len(r["raspuns"].encode("utf-8"))
        x = R.random()
        if x < 0.18:
            b = float(R.randint(0, 3) * o)             # egalități pe octet
        elif x < 0.25:                                   # aproape egalități (sub și peste pragul de 1e-12)
            b = float(R.randint(1, 3) * o) * (1 + R.choice([1e-15, 4e-14, -3e-14, 2e-13, -2e-12, 1e-11]))
        elif x < 0.35:
            b = R.randint(0, 200)                        # întreg
        elif x < 0.4:
            b = round(R.uniform(0, 300), R.choice([0, 1, 3]))
        else:
            b = R.uniform(0, 500)
        rez.append({"id": r["id"], "biti": b, "octeti": o})
    return rez


def strica_nota(itemi, biti, sc, man_ok):
    """Câte o stricăciune (sau nimic): fiecare atinge un refuz / o excepție a programului."""
    fel = R.choice(["bun"] * 12 + ["lipsa_id", "id_in_plus", "id_dublu", "octeti_gresit", "octeti_text", "octeti_real",
                                   "biti_neg", "biti_nan", "biti_text", "biti_inf_text", "biti_none", "fara_biti",
                                   "manifest_rau", "fara_manifest", "fara_itemi", "scurgeri_nezero", "scurgeri_lipsa",
                                   "fara_excluse_cheie", "excluse_text", "trei_variante", "doua_corecte",
                                   "raspuns_gol", "parte_necunoscuta", "id_fara_v", "id_v_rau", "fara_corect",
                                   "excluse_grup", "id_unicode", "excluse_dict", "ramase_zero_real", "biti_str_bun",
                                   "fara_raspunsuri", "rand_rau", "fara_conditie", "doar_bac", "egal_parti",
                                   "multe_lipsa", "multe_lipsa", "amestec", "amestec"])
    man = {"desfacute": {"itemi_r4.jsonl": {"sha256": None, "randuri": len(itemi)}}} if man_ok else None
    if fel == "multe_lipsa" and len(biti) > 5:
        for _ in range(R.randint(5, min(8, len(biti)))):
            biti.pop(R.randrange(len(biti)))
    elif fel == "multe_lipsa":
        for k in range(R.randint(5, 8)):
            biti.append({"id": f"ZZ-{k}-v1", "biti": 1.0, "octeti": 1})
    elif fel == "amestec":
        bac = [r for r in itemi if r["conditie"] == "biti"]
        en = sorted({r["examen"] for r in itemi if r["conditie"] == "alegere"})
        if bac and en:
            R.choice(bac)["examen"] = R.choice(en + ["R4-EN"])
        elif en:
            itemi.append({"id": "X-b-v0", "examen": R.choice(en), "grup": "X-b", "conditie": "biti", "raspuns": "abc",
                          "corect": True, "an": 2025, "sesiune": "examen"})
            biti.append({"id": "X-b-v0", "biti": 7.5, "octeti": 3})
    elif fel == "lipsa_id" and biti:
        biti.pop(R.randrange(len(biti)))
    elif fel == "id_in_plus":
        biti.append({"id": f"ZZ-{R.randint(0, 9)}-v1", "biti": 1.0, "octeti": 1})
    elif fel == "id_dublu" and biti:
        biti.append(dict(R.choice(biti)))
    elif fel == "octeti_gresit" and biti:
        R.choice(biti)["octeti"] += R.choice([1, -1])
    elif fel == "octeti_text" and biti:
        b = R.choice(biti)
        b["octeti"] = R.choice([f" {b['octeti']} ", f"{b['octeti']}", "x", f"{b['octeti']}.0", "1_0"])
    elif fel == "octeti_real" and biti:
        b = R.choice(biti)
        b["octeti"] = b["octeti"] + R.choice([0.0, 0.5, 0.99, 1.2])
    elif fel == "biti_neg" and biti:
        R.choice(biti)["biti"] = -R.uniform(0.001, 5)
    elif fel == "biti_nan" and biti:
        R.choice(biti)["biti"] = R.choice([float("nan"), float("inf"), float("-inf")])
    elif fel == "biti_text" and biti:
        R.choice(biti)["biti"] = R.choice(["abc", "", "1,5", "--1"])
    elif fel == "biti_inf_text" and biti:
        R.choice(biti)["biti"] = R.choice(["inf", "-Infinity", "nan", "NaN"])
    elif fel == "biti_str_bun" and biti:
        R.choice(biti)["biti"] = R.choice(["12.5", " 3 ", "1_000", "٣.٥", "1e2", "+.5"])
    elif fel == "biti_none" and biti:
        R.choice(biti)["biti"] = R.choice([None, [1], True])
    elif fel == "fara_biti" and biti:
        del R.choice(biti)["biti"]
    elif fel == "trei_variante":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            x = R.choice(g)
            if not x["corect"]:
                itemi.remove(x)
                biti[:] = [b for b in biti if b["id"] != x["id"]]
    elif fel == "doua_corecte":
        g = [r for r in itemi if r["conditie"] == "alegere" and not r["corect"]]
        if g:
            R.choice(g)["corect"] = R.choice([True, 1, "da"])
    elif fel == "raspuns_gol":
        g = [r for r in itemi if r["conditie"] == "alegere"] or itemi
        if g:
            x = R.choice(g)
            x["raspuns"] = ""
            for b in biti:
                if b["id"] == x["id"]:
                    b["octeti"] = 0
    elif fel == "parte_necunoscuta" and itemi:
        p = R.choice(["R4-EN-ALT", "R4-BAC-ALT"])
        for r in itemi:
            if r["examen"] == itemi[0]["examen"]:
                r["examen"] = p
    elif fel == "id_fara_v":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            x = R.choice(g)
            for b in biti:
                if b["id"] == x["id"]:
                    b["id"] = x["id"] = x["id"].replace("-v", "_w")
    elif fel in ("id_v_rau", "id_unicode"):
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            x = R.choice(g)
            nou = x["id"].rsplit("-v", 1)[0] + "-v" + (R.choice(["x", "1.0", "", "1__0", "_1", "1_"]) if fel == "id_v_rau"
                                                       else R.choice(["٣", " 2 ", "1_0", "+3", "07"]))
            for b in biti:
                if b["id"] == x["id"]:
                    b["id"] = nou
            x["id"] = nou
    elif fel == "fara_corect":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            del R.choice(g)["corect"]
    elif fel == "excluse_grup" and itemi:
        sc["excluse"] = sorted({r["grup"] for r in itemi if R.random() < 0.4})
    elif fel == "excluse_text":
        sc["excluse"] = R.choice(["R4", "", "abc"])
    elif fel == "excluse_dict" and itemi:
        sc["excluse"] = {itemi[0]["grup"]: 1, "alt": 2}
    elif fel == "scurgeri_nezero":
        sc["potriviri_ramase_in_ce_se_noteaza"] = R.choice([1, 3, "0", None])
    elif fel == "ramase_zero_real":
        sc["potriviri_ramase_in_ce_se_noteaza"] = R.choice([0.0, False])
    elif fel == "scurgeri_lipsa":
        del sc["potriviri_ramase_in_ce_se_noteaza"]
    elif fel == "fara_excluse_cheie":
        del sc["excluse"]
    elif fel == "rand_rau" and biti:
        R.choice(biti)["id"] = R.choice([["x"], {"a": 1}])
    elif fel == "fara_conditie" and itemi:
        del R.choice(itemi)["conditie"]
    return fel, man


def caz_nota(i: int) -> dict:
    if R.random() < 0.1:
        itemi = examen_mic(n_grup=0, n_bac=R.randint(1, 3), scurt=True)
    else:
        itemi = examen_mic(scurt=True)
    biti = biti_pentru(itemi)
    sc = {"potriviri_ramase_in_ce_se_noteaza": 0, "excluse": [], "ani_scosi": R.choice([[], ["EN 2024"], ["BAC 2023", "EN 2025"]]),
          "data_surse": R.choice(["2024-04-30", None, 2024, 1.5])}
    if R.random() < 0.2:
        del sc["ani_scosi"]
    if R.random() < 0.2:
        del sc["data_surse"]
    fel, man = strica_nota(itemi, biti, sc, R.random() < 0.98)
    f_itemi = jsonl(itemi)
    fisiere = {"dest/itemi_r4.jsonl": f_itemi, "biti.jsonl": jsonl(biti),
               "scurgeri_r4.json": json.dumps(sc, ensure_ascii=R.random() < 0.5, indent=R.choice([None, 1]))}
    if fel == "fara_raspunsuri":
        fisiere["biti.jsonl"] = None
    if fel == "fara_itemi":
        fisiere["dest/itemi_r4.jsonl"] = None
    if man is not None and fel != "fara_manifest":
        man["desfacute"]["itemi_r4.jsonl"]["sha256"] = sha(f_itemi.encode()) if fel != "manifest_rau" else "f" * 64
        fisiere["dest/MANIFEST.json"] = json.dumps(man, indent=R.choice([None, 2]))
    fisiere = {k: v for k, v in fisiere.items() if v is not None}
    nume_rasp = R.choice(["biti.jsonl", "./biti.jsonl"])
    argv = ["--dest", "dest", "--raspunsuri", nume_rasp, "--excluse", "scurgeri_r4.json", "--iesire", "nota.json"]
    py = ruleaza(noteaza.main, fisiere, argv, "nota.json", fara_argv=True)
    return {"nume": f"nota-{i:03d}-{fel}", "program": "noteaza", "fisiere": codifica(fisiere), "argv": argv, "python": py}


def codifica(fisiere: dict) -> dict:
    rez = {}
    for k, v in fisiere.items():
        b = v if isinstance(v, bytes) else v.encode("utf-8")
        try:
            rez[k] = {"t": b.decode("utf-8")}
        except UnicodeDecodeError:
            rez[k] = {"h": b.hex()}
    return rez


def ruleaza(main, fisiere: dict, argv: list, iesire: str, fara_argv=False) -> dict:
    vechi = os.getcwd()
    with tempfile.TemporaryDirectory() as t:
        os.chdir(t)
        try:
            for nume, cont in fisiere.items():
                Path(nume).parent.mkdir(parents=True, exist_ok=True)
                Path(nume).write_bytes(cont if isinstance(cont, bytes) else cont.encode("utf-8"))
            Path("dest").mkdir(exist_ok=True)
            ecran = io.StringIO()
            with contextlib.redirect_stdout(ecran):
                try:
                    if fara_argv:
                        sys.argv = ["noteaza.py"] + argv
                        main()
                        rez = 0
                    else:
                        rez = main(argv)
                except SystemExit as e:
                    rez = e.code if isinstance(e.code, str) else int(e.code or 0)
                except Exception as e:  # noqa: BLE001
                    rez = type(e).__name__
            f = Path(iesire)
            cont = f.read_bytes().decode("utf-8") if f.exists() else None
        finally:
            os.chdir(vechi)
    e = re.sub(r"(?m), \d+ s$", ", # s", ecran.getvalue())
    return {"ecran": e, "iesire": rez, "fisier": cont}


# ------------------------------------------------------------------ scurgeri
def variaza(t: str) -> str:
    """Aceeași bucată, cum ar putea apărea în antrenare: majuscule, sedile, spații altfel."""
    x = R.random()
    if x < 0.3:
        t = t.upper()
    elif x < 0.5:
        t = t.replace("ș", "ş").replace("ț", "ţ").replace("Ș", "Ş")
    if R.random() < 0.4:
        t = re.sub(r" ", lambda _m: R.choice([" ", "  ", "\n", "\t", "\u00a0", "\r\n"]), t)
    return t


def bucata_din(t: str) -> str:
    if len(t) <= 55:
        return t
    a = R.randrange(0, len(t) - 50)
    return t[a:a + R.randint(50, min(len(t) - a, 160))]


def antrenare(itemi: list[dict], fel: str):
    intr, pas, _m = scurgeri.texte_examen(itemi)
    if fel == "jsonl_taiat":
        lungi = [x for x in intr.values() if len(x) > 60 and " " in x[20:-20]]
        if lungi:
            x = R.choice(lungi)
            k = x.index(" ", 20)
            return (json.dumps({"text": x[:k]}, ensure_ascii=False) + "\n" + json.dumps({"text": x[k + 1:]}) + "\n"), k
    surse = list(intr.values()) + list(pas.values())
    parti = []
    for _ in range(R.randint(2, 10)):
        if surse and R.random() < 0.85:
            s = R.choice(surse)
            parti.append(variaza(s if R.random() < 0.4 else bucata_din(s)))
        else:
            parti.append(text(3, 20))
    if fel == "jsonl":
        randuri = []
        for p in parti:
            o = R.choice([{"text": p}, {"a": p, "b": 3, "c": text(1, 3)}, [p], {"n": {"t": p}}, "x"])
            randuri.append(json.dumps(o, ensure_ascii=R.random() < 0.5))
        if R.random() < 0.3:
            randuri.insert(R.randint(0, len(randuri)), R.choice(["{rău", "", "  ", "nul"]))
        return R.choice(["\n", "\r\n"]).join(randuri) + "\n"
    s = R.choice(["\n", " ", "\r\n", "\r", ""]).join(parti)
    b = s.encode("utf-8")
    if R.random() < 0.2:
        poz = R.randint(0, len(b))
        b = b[:poz] + R.choice([b"\xff", b"\xc3", b"\xe2\x82", b"\xf0\x9f\x98", b"\xed\xa0\x80", b"\x80\x80"]) + b[poz:]
    return b


def caz_scurgeri(i: int) -> dict:
    acelasi = R.random() < 0.35
    itemi = examen_mic(n_grup=R.randint(4, 6) if acelasi else R.randint(1, 5), n_bac=R.randint(0, 3), pasaje=0.6,
                       acelasi=acelasi)
    baza = json.loads(json.dumps(itemi))
    fel = R.choice(["bun"] * 10 + ["fara_fisier", "data_rea", "data_saptamana", "an_text", "an_rau", "examen_fara_liniuta",
                                   "fara_itemi", "an_lista", "prompt_fara_intrebare", "raspuns_int", "parquet",
                                   "data_veche", "data_noua", "fara_sesiune", "an_real", "gol",
                                   "jumatate", "jumatate", "jsonl_taiat", "jsonl_taiat", "jsonl_taiat", "granita", "granita",
                                   "doi_ani", "doi_ani", "doi_ani", "text_fara_intrebare", "text_fara_intrebare",
                                   "saptamana_53", "saptamana_53", "granita_model", "granita_model"])
    if fel == "doi_ani":
        itemi = examen_mic(n_grup=R.randint(4, 6), n_bac=R.randint(0, 2), pasaje=0.3, acelasi=True)
        baza = json.loads(json.dumps(itemi))
    if fel == "an_text":
        for r in itemi:
            r["an"] = str(r["an"])
    elif fel == "an_real":
        for r in itemi:
            r["an"] = float(r["an"])
    elif fel == "an_rau":
        R.choice(itemi)["an"] = R.choice(["doi", "", 0, 10000])
    elif fel == "an_lista":
        R.choice(itemi)["an"] = [2024]
    elif fel == "examen_fara_liniuta":
        for r in itemi:
            r["examen"] = "R4EN"
    elif fel == "prompt_fara_intrebare":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            x = R.choice(g)
            for r in itemi:
                if r["grup"] == x["grup"]:
                    r["prompt"] = R.choice(["Text: fără întrebare " + text(), "altceva " + text(), "Întrebare: " + text()])
    elif fel == "text_fara_intrebare":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            x = R.choice(g)
            nou = "Text: " + text(6, 14)
            for r in itemi:
                if r["grup"] == x["grup"]:
                    r["prompt"] = nou
    elif fel == "granita_model":
        for r in itemi:
            r["an"], r["sesiune"] = 2025, R.choice(["model", "model", "simulare", "examen"])
    elif fel == "raspuns_int":
        R.choice(itemi)["raspuns"] = 7
    elif fel == "fara_sesiune":
        del R.choice(itemi)["sesiune"]
    elif fel == "gol":
        itemi = []
        baza = []
    fisiere: dict = {}
    if fel != "fara_itemi":
        fisiere["dest/itemi_r4.jsonl"] = jsonl(itemi)
    nume = []
    taiat = None
    if fel == "jumatate":
        g = [r for r in itemi if r["conditie"] == "alegere"]
        if g:
            pas = "".join(R.choice("abcdefgh") for _ in range(51))
            for r in itemi:
                if r["grup"] == g[0]["grup"]:
                    r["prompt"] = f"Text: {pas}\nÎntrebare: {r['grup']}\nRăspuns:"
            fisiere["jumatate.txt"] = "alt text\n" + pas[:50] + "\nsfârșit"
            nume.append("jumatate.txt")
            fisiere["dest/itemi_r4.jsonl"] = jsonl(itemi)
    if fel == "doi_ani":
        intr = list(scurgeri.texte_examen(itemi)[0].values())
        R.shuffle(intr)
        fisiere["toate.txt"] = "\n".join(variaza(x) for x in intr)
        nume.append("toate.txt")
    for k in range(R.randint(1, 3)):
        tip = R.choice(["txt", "txt", "jsonl", "fara"])
        n = {"txt": f"antrenare{k}.txt", "jsonl": f"conv{k}.jsonl", "fara": f"date{k}"}[tip]
        try:
            sursa = itemi if itemi else baza
            assert all(isinstance(x, str) for x in scurgeri.texte_examen(sursa)[0].values())
        except Exception:  # noqa: BLE001
            sursa = baza
        cont = antrenare(sursa, "jsonl_taiat" if fel == "jsonl_taiat" and tip == "jsonl" else
                         ("jsonl" if tip == "jsonl" else "txt")) if sursa else b"nimic"
        if isinstance(cont, tuple):
            cont, taiat = cont
        fisiere[n] = cont
        nume.append(R.choice([n, "./" + n, "date//" + n]) if R.random() < 0.15 else n)
        if nume[-1].startswith("date//"):
            fisiere["date/" + n] = fisiere.pop(n)
    if fel == "fara_fisier":
        nume.append("lipseste.txt")
    if fel == "parquet":
        nume.append("x.parquet")
        fisiere["x.parquet"] = b"PAR1"
    argv = ["--dest", "dest", "--antrenare", *nume, "--iesire", "s.json"]
    if fel == "data_rea":
        argv += ["--data-surse", R.choice(["2024-13-01", "azi", "2024-4-30", "2023-02-29", "2024-W53", "2024-W00"])]
    elif fel == "data_saptamana":
        argv += ["--data-surse", R.choice(["2024-W18-2", "2025W01", "20250101", "2020-W53-7", "2026-W53-4"])]
    elif fel in ("jumatate", "jsonl_taiat"):
        argv += ["--data-surse", "2000-01-01"]
    elif fel == "saptamana_53":
        argv += ["--data-surse", R.choice(["2024-W53", "2026-W53-4", "2020-W53", "2021-W53-1", "2032-W53-1", "2026W537"])]
    elif fel == "granita_model":
        argv += ["--data-surse", R.choice(["2024-09-15", "2024-09-30", "2024-10-01", "2025-02-28", "2025-03-01"])]
    elif fel == "granita":
        argv += ["--data-surse", R.choice(["2024-09-15", "2025-09-15", "2024-06-01", "2025-03-01", "2025-02-15",
                                            "2024-10-01", "2025-05-31"])]
    elif fel == "data_veche":
        argv += ["--data-surse", "2000-01-01"]
    elif fel == "data_noua":
        argv += ["--data-surse", "2030-01-01"]
    elif R.random() < 0.3:
        argv += ["--data-surse", R.choice(["2024-04-30", "2025-06-01", "2023-10-01"])]
    if taiat is not None:
        argv += ["--caractere", str(taiat)]
    elif R.random() < 0.7:
        argv += ["--caractere", str(R.choice([1, 7, 49, 50, 51, 64, 100, 333, 0, -1]))]
    py = ruleaza(scurgeri.main, fisiere, argv, "s.json")
    return {"nume": f"scurgeri-{i:03d}-{fel}", "program": "scurgeri", "fisiere": codifica(fisiere), "argv": argv,
            "python": py}


def main() -> int:
    assert sys.version_info[:2] == (3, 12)
    cazuri = [caz_nota(i) for i in range(260)] + [caz_scurgeri(i) for i in range(200)]
    for prog in ("noteaza", "scurgeri"):
        ale = [c for c in cazuri if c["program"] == prog]
        for k in range(0, len(ale), 90):          # câte 90 de cazuri pe fișier (fișierele din hub ≤ 1 MB)
            tot = {"despre": f"vectorii note_r4 pentru {prog}.py al lui R4 (rulat neschimbat); date inventate",
                   "python": sys.version.split()[0], "cazuri": ale[k:k + 90]}
            f = IESIRE.parent / f"{IESIRE.stem}_{prog}_{k // 90 + 1}.json"
            f.write_text(json.dumps(tot, ensure_ascii=False, indent=0) + "\n", encoding="utf-8")
            assert f.stat().st_size < 1_000_000, f
            print(f.name, f.stat().st_size, "octeți")
    fel: dict = {}
    for c in cazuri:
        k = (c["program"], c["python"]["iesire"] if not isinstance(c["python"]["iesire"], str)
             or not c["python"]["iesire"].startswith("REFUZ") else "REFUZ")
        fel[k] = fel.get(k, 0) + 1
    for k, v in sorted(fel.items(), key=str):
        print(k, v)
    print(f"{len(cazuri)} cazuri")
    return 0


if __name__ == "__main__":
    sys.exit(main())
