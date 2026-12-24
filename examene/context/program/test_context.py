"""Teste pentru programele examenului de context lung. Fără rețea, fără datele reale (doar text de probă făcut aici,
care nu intră nicăieri). Rulare: `python test_context.py` (sau `pytest`), de oriunde."""

from __future__ import annotations

import json
import random
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import aduna_belebele  # noqa: E402
import alege_fineweb  # noqa: E402
import construieste  # noqa: E402
import noteaza  # noqa: E402
from comun import coada_octeti, normalizeaza, scrie_jsonl, sha256_text  # noqa: E402

try:
    import numpy  # noqa: F401
    import scurgeri  # noqa: E402
except ImportError:  # pragma: no cover
    scurgeri = None

SILABE = ["ma", "re", "ta", "lu", "ni", "co", "pe", "si", "ra", "du", "ve", "ști", "ță", "în"]


def cuvinte(n: int, samanta: int) -> str:
    r = random.Random(samanta)
    return " ".join("".join(r.choice(SILABE) for _ in range(r.randint(1, 3))) for _ in range(n))


def randuri_belebele(n_pasaje: int = 6) -> list[dict]:
    rez = []
    for p in range(n_pasaje):
        pasaj = cuvinte(80, p) + "."
        for q in range(2):
            rez.append({"link": f"https://exemplu/{p}", "question_number": q + 1, "flores_passage": pasaj,
                        "question": f"întrebarea {p}-{q}?", "mc_answer1": "unu", "mc_answer2": "doi",
                        "mc_answer3": "trei", "mc_answer4": "patru", "correct_answer_num": str(q + 1),
                        "dialect": "ron_Latn", "ds": "2023-06-01"})
    return rez


class TestComun(unittest.TestCase):
    def test_coada(self):
        t = cuvinte(2000, 1)
        c = coada_octeti(t, 1000)
        self.assertLessEqual(len(c.encode()), 1000)
        self.assertTrue(t.endswith(c))
        self.assertTrue(t[: len(t) - len(c)].endswith(" "))      # tăiat la început de cuvânt
        self.assertEqual(coada_octeti("scurt", 1000), "scurt")

    def test_normalizare(self):
        self.assertEqual(normalizeaza("  şi ţară\r\n"), "și țară")


class TestC1(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        pasaje, intrebari = aduna_belebele.imparte(randuri_belebele(), "2026-12-23")
        scrie_jsonl(self.dir / "c1_pasaje.jsonl", pasaje)
        scrie_jsonl(self.dir / "c1_intrebari.jsonl", intrebari)
        self.pasaje, self.intrebari = pasaje, intrebari

    def test_impartire(self):
        self.assertEqual(len(self.pasaje), 6)
        self.assertEqual(len(self.intrebari), 12)
        self.assertEqual([q["corect"] for q in self.intrebari[:2]], [0, 1])

    def test_itemi(self):
        itemi = list(construieste.itemi_c1(self.dir))
        self.assertEqual(len(itemi), 12 * 5 * 4)
        self.assertEqual(itemi, list(construieste.itemi_c1(self.dir)))     # determinist
        pas = {p["id"]: p["text"] for p in self.pasaje}
        q = self.intrebari[0]
        dep = next(i for i in itemi if i["grup"] == f"{q['id']}-departe_4000")
        apr = next(i for i in itemi if i["grup"] == f"{q['id']}-aproape_4000")
        self.assertTrue(dep["prompt"].startswith("Text: " + pas[q["pasaj"]]))
        self.assertTrue(apr["prompt"].endswith(pas[q["pasaj"]] + f"\nÎntrebare: {q['intrebare']}\nRăspuns:"))
        def ctx(i):
            return sorted(i["prompt"][len("Text: "):].split("\nÎntrebare:")[0].split("\n\n"))
        self.assertEqual(ctx(dep), ctx(apr))                                     # aceleași pasaje, alt loc
        self.assertGreater(len(ctx(dep)), 1)
        self.assertEqual(sum(i["corect"] for i in itemi if i["grup"] == dep["grup"]), 1)


class TestC2(unittest.TestCase):
    def doc(self):
        baza = cuvinte(4000, 7)
        # un nume pus departe (la ~3.000 de octeți) și din nou în prima țintă, nu și în ultimii 1.000 de octeți
        i = construieste.index_la_octet(baza, 3000)
        text = baza[:i] + " zis Protopopescu " + baza[i:]
        j = construieste.index_la_octet(text, 10_100)
        j = text.index(" ", j)
        return text[:j] + " lui Protopopescu" + text[j:]

    def test_tinte_si_nume(self):
        text = self.doc()
        t = construieste.tinte(text)
        self.assertGreaterEqual(len(t), 3)
        for a, b in t:
            self.assertTrue(text[a].isspace())
            self.assertLess(abs(len(text[a:b].encode()) - 500), 40)
        itemi = list(construieste.itemi_c2([{"id": "d1"}], {"d1": text}))
        c3 = [i for i in itemi if i["examen"] == "C3"]
        self.assertTrue(any(i["raspuns"] == " Protopopescu" for i in c3))
        for i in itemi:
            k = int(i["conditie"][1:])
            self.assertLessEqual(len(i["prompt"].encode()), k)
            if i["examen"] == "C3" and k == 1000:
                self.assertNotIn(i["raspuns"].strip(), i["prompt"])            # dovada nu e aproape
            if i["examen"] == "C3" and k == 10000:
                self.assertIn(i["raspuns"].strip(), i["prompt"])               # dovada e departe

    def test_alegere(self):
        bun = {"id": "x", "url": "https://www.adevarul.ro/a", "dump": "CC-MAIN-2021-04", "date": "2021",
               "language_score": 0.99, "text": "\n".join(cuvinte(30, k) + " și țara." for k in range(120))}
        self.assertEqual(alege_fineweb.potrivit(bun), (True, ""))
        self.assertFalse(alege_fineweb.potrivit({**bun, "dump": "CC-MAIN-2023-06"})[0])
        self.assertFalse(alege_fineweb.potrivit({**bun, "url": "https://ro.wikipedia.org/x"})[0])
        self.assertFalse(alege_fineweb.potrivit({**bun, "text": bun["text"] + " scrie la a@b.ro"})[0])
        self.assertFalse(alege_fineweb.potrivit({**bun, "text": "scurt și țară"})[0])
        ales, _ = alege_fineweb.alege([bun, {**bun, "id": "y"}, {**bun, "id": "z"}])
        self.assertEqual(len(ales), 2)                                          # cel mult 2 pe domeniu
        self.assertEqual(ales[0]["sha256"], sha256_text(normalizeaza(bun["text"])))


class TestNotare(unittest.TestCase):
    def setUp(self):
        d = Path(tempfile.mkdtemp())
        pasaje, intrebari = aduna_belebele.imparte(randuri_belebele(), "2026-12-23")
        scrie_jsonl(d / "c1_pasaje.jsonl", pasaje)
        scrie_jsonl(d / "c1_intrebari.jsonl", intrebari)
        self.itemi = list(construieste.itemi_c1(d)) + list(construieste.itemi_c2([{"id": "d1"}], {"d1": TestC2().doc()}))

    def biti(self, corect_mai_bun=True):
        rez = {}
        for i in self.itemi:
            o = len(i["raspuns"].encode())
            b = o * (1.0 if (i.get("corect") == corect_mai_bun) else 3.0)
            if i["examen"] != "C1":
                b = o * {"k1000": 2.0, "k4000": 1.5, "k10000": 1.0}[i["conditie"]]
            rez[i["id"]] = {"id": i["id"], "biti": b, "octeti": o}
        return rez

    def test_note(self):
        n = noteaza.noteaza(self.itemi, self.biti())
        self.assertEqual(n["C1"]["scurt"]["corecte"], 1.0)
        self.assertEqual(n["C1"]["pierdere_10000"], 0.0)
        self.assertEqual(n["C2"]["castig_10000"], 1.0)
        self.assertEqual(n["C3"]["castig_4000"], 0.5)
        self.assertEqual(noteaza.noteaza(self.itemi, self.biti(False))["C1"]["scurt"]["corecte"], 0.0)
        scos = noteaza.noteaza(self.itemi, self.biti(), {"c1-0001"})
        self.assertEqual(scos["C1"]["scurt"]["n"], 11)

    def test_refuz(self):
        d = Path(tempfile.mkdtemp())
        scrie_jsonl(d / "itemi_c1.jsonl", [i for i in self.itemi if i["examen"] == "C1"])
        b = self.biti()
        rand = [v for k, v in b.items() if k.startswith("c1-")]
        scrie_jsonl(d / "r.jsonl", rand)
        noteaza.incarca(d, d / "r.jsonl", doar_c1=True)                         # merge (doar C1, anume)
        scrie_jsonl(d / "r.jsonl", rand[1:])
        with self.assertRaises(noteaza.Refuz):
            noteaza.incarca(d, d / "r.jsonl", doar_c1=True)                     # lipsește un id
        scrie_jsonl(d / "r.jsonl", [{**rand[0], "octeti": 999}] + rand[1:])
        with self.assertRaises(noteaza.Refuz):
            noteaza.incarca(d, d / "r.jsonl", doar_c1=True)                     # octeți greșiți

    def _dosar(self, cu_c2: bool) -> Path:
        d = Path(tempfile.mkdtemp())
        scrie_jsonl(d / "itemi_c1.jsonl", [i for i in self.itemi if i["examen"] == "C1"])
        if cu_c2:
            scrie_jsonl(d / "itemi_c2.jsonl", [i for i in self.itemi if i["examen"] != "C1"])
        return d

    def test_refuz_fara_c2(self):
        """Fără itemi_c2.jsonl: refuz limpede; doar cu --doar-c1 merge, și nota spune de ce lipsesc C2 / C3."""
        d = self._dosar(cu_c2=False)
        b = self.biti()
        scrie_jsonl(d / "r.jsonl", [v for k, v in b.items() if k.startswith("c1-")])
        with self.assertRaises(noteaza.Refuz) as e:
            noteaza.incarca(d, d / "r.jsonl")
        self.assertIn("itemi_c2.jsonl", str(e.exception))
        self.assertIn("--doar-c1", str(e.exception))
        ex = d / "examen"                                    # un MANIFEST de probă, fără sume (cel real e al datelor reale)
        ex.mkdir()
        (ex / "MANIFEST.json").write_text('{"fisiere": {}, "desfacute": {}}', encoding="utf-8")
        cod = noteaza.main(["--itemi", str(d), "--raspunsuri", str(d / "r.jsonl"), "--examen", str(ex)])
        self.assertEqual(cod, 2)
        cod = noteaza.main(["--itemi", str(d), "--raspunsuri", str(d / "r.jsonl"), "--examen", str(ex),
                            "--doar-c1", "--iesire", str(d / "nota.json")])
        self.assertEqual(cod, 0)
        nota = json.loads((d / "nota.json").read_text(encoding="utf-8"))
        self.assertEqual(nota["C2"], {})
        self.assertEqual(nota["nenotate"]["C2"], noteaza.MOTIV_DOAR_C1)
        self.assertEqual(nota["C1"]["scurt"]["corecte"], 1.0)

    def test_refuz_c2_gol_si_fara_c1(self):
        d = self._dosar(cu_c2=True)
        scrie_jsonl(d / "r.jsonl", list(self.biti().values()))
        itemi, _ = noteaza.incarca(d, d / "r.jsonl")                            # cu amândouă: merge
        self.assertTrue(any(i["examen"] == "C3" for i in itemi))
        scrie_jsonl(d / "itemi_c2.jsonl", [])
        with self.assertRaises(noteaza.Refuz):
            noteaza.incarca(d, d / "r.jsonl")                                   # C2 gol
        (d / "itemi_c1.jsonl").unlink()
        with self.assertRaises(noteaza.Refuz):
            noteaza.incarca(d, d / "r.jsonl", doar_c1=True)                     # fără C1: refuz mereu


@unittest.skipIf(scurgeri is None, "fără numpy")
class TestScurgeri(unittest.TestCase):
    def test_gaseste(self):
        a, b = cuvinte(300, 11), cuvinte(300, 12)
        d = Path(tempfile.mkdtemp())
        (d / "antrenare.txt").write_text(cuvinte(500, 13) + " " + a[100:400].upper() + " " + cuvinte(500, 14))
        rez = scurgeri.cauta({"c1-0001": a, "c1-0002": b}, [d / "antrenare.txt"], caractere=997, spune=lambda *x, **y: 0)
        self.assertEqual(rez["excluse"], ["c1-0001"])
        self.assertGreater(rez["pe_examen"]["C1"]["bucati_gasite"], 100)


if __name__ == "__main__":
    unittest.main()
