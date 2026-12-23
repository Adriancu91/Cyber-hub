"""Testele programelor COD-1. Rulează cu `python -m pytest -q` sau `python -m unittest test_cod` din acest dosar.

Bucățile de cod din teste sunt doar pentru a verifica programele; nu sunt itemi de examen și nu intră în antrenare.
"""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
sys.path.insert(0, str(AICI))

import construieste  # noqa: E402
import noteaza  # noqa: E402
import scurgeri  # noqa: E402
from aduna import alege_mutanti  # noqa: E402
from comun import (aplica, candidati_mutanti, citeste_jsonl, docstring_humaneval, normal_cod,  # noqa: E402
                   program_mbpp, ruleaza, se_compileaza, sha256_fisier)
from ruleaza_teste import taie  # noqa: E402

COD = 'def f(a, b):\n    # a < b in comentariu\n    s = "x < y"\n    if a < b and not a == 0:\n        return a + 1\n    return b\n'
TESTE = ["assert f(1, 2) == 2", "assert f(3, 2) == 2", "assert f(0, 5) == 5"]


class TestMutanti(unittest.TestCase):
    def test_doar_semne_de_cod(self):
        c = candidati_mutanti(COD)
        vechi = sorted(m["vechi"].strip() for m in c)
        self.assertEqual(vechi, sorted(["<", "and", "not", "==", "0", "+", "1"]))
        for m in c:                                  # niciodată în comentariu sau în șir
            self.assertGreater(m["poz"], COD.index('"x < y"') + 6)

    def test_aplica_si_refuza(self):
        m = next(m for m in candidati_mutanti(COD) if m["vechi"] == "<")
        nou = aplica(COD, m)
        self.assertIn("if a <= b", nou)
        self.assertEqual(len(nou), len(COD) + 1)
        with self.assertRaises(ValueError):
            aplica(COD, {**m, "poz": m["poz"] + 1})

    def test_not_scos(self):
        m = next(m for m in candidati_mutanti(COD) if m["vechi"].strip() == "not")
        self.assertIn("and a == 0", aplica(COD, m))
        self.assertTrue(se_compileaza(aplica(COD, m)))

    def test_de_la(self):
        self.assertEqual(candidati_mutanti(COD, de_la=COD.index("return b")), [])

    def test_crlf(self):
        self.assertEqual(normal_cod("a\r\nb\rc"), "a\nb\nc")


class TestRulare(unittest.TestCase):
    def test_trece_pica_timp(self):
        self.assertEqual(ruleaza("assert 1 + 1 == 2\n"), "trece")
        self.assertEqual(ruleaza("assert 1 + 1 == 3\n"), "pica")
        self.assertEqual(ruleaza("raise ValueError\n"), "pica")
        self.assertEqual(ruleaza("while True:\n    pass\n", timp=1.0), "timp")

    def test_alege_doar_ce_pica(self):
        self.assertEqual(ruleaza(program_mbpp("", COD, TESTE)), "trece")
        mut, st = alege_mutanti("test-1", COD, 0, lambda t: program_mbpp("", t, TESTE))
        self.assertTrue(1 <= len(mut) <= 3)
        for m in mut:
            self.assertEqual(ruleaza(program_mbpp("", aplica(COD, m), TESTE)), "pica")
        self.assertEqual(st["pica"] >= len(mut), True)
        mut2, _ = alege_mutanti("test-1", COD, 0, lambda t: program_mbpp("", t, TESTE))
        self.assertEqual(mut, mut2)                                   # aceeași ordine la fiecare rulare


class TestNotare(unittest.TestCase):
    def itemi(self):
        r = []
        for g, n in (("cd1-001", 3), ("cd2-011", 2)):
            for j in range(n):
                r.append({"id": f"{g}-v{j}", "grup": g, "examen": g[:3].upper(), "conditie": "alegere",
                          "raspuns": "x" * (10 + j), "corect": j == 0})
        r.append({"id": "cd2-012-v0", "grup": "cd2-012", "examen": "CD2", "conditie": "solutie",
                  "raspuns": "y" * 20, "corect": True})
        return r

    def test_note(self):
        it = self.itemi()
        b = {r["id"]: {"id": r["id"], "biti": 5.0 if r["corect"] else 20.0, "octeti": len(r["raspuns"])}
             for r in it}
        b["cd2-011-v1"]["biti"] = 1.0                                 # la cd2-011 modelul alege greșit
        n = noteaza.noteaza(it, b, set())
        self.assertEqual(n["CD1-alegere"]["acc_norm"], 1.0)
        self.assertEqual(n["CD2-alegere"]["acc_norm"], 0.0)
        self.assertEqual(n["CD-alegere"]["n"], 2)
        self.assertAlmostEqual(n["CD-alegere"]["sansa"], (1 / 3 + 1 / 2) / 2, places=4)
        self.assertEqual(n["CD-solutie"]["n"], 3)
        self.assertAlmostEqual(n["CD-solutie"]["bpb_solutie"], 15 / 40, places=6)
        n2 = noteaza.noteaza(it, b, {"cd2-011"})
        self.assertEqual(n2["CD-alegere"]["n"], 1)

    def test_refuza(self):
        it = self.itemi()
        b = {r["id"]: {"id": r["id"], "biti": 1.0, "octeti": len(r["raspuns"])} for r in it}
        b.pop("cd1-001-v2")
        with self.assertRaises(SystemExit):
            noteaza.noteaza(it, b, set())
        b = {r["id"]: {"id": r["id"], "biti": 1.0, "octeti": 99} for r in it}
        with self.assertRaises(SystemExit):
            noteaza.noteaza(it, b, set())

    def test_taie(self):
        self.assertEqual(taie("    return 1\ndef g():\n", ["\ndef", "\nclass"]), "    return 1")
        self.assertEqual(taie("x = 1\n[DONE] rest", ["[DONE]"]), "x = 1\n")
        self.assertEqual(taie("fara oprire", ["[DONE]"]), "fara oprire")


class TestScurgeri(unittest.TestCase):
    def test_informativ(self):
        self.assertFalse(scurgeri.informativ(tuple("1 , 2 , 3 , 3 , 3 , 4 , 4".split())))
        self.assertTrue(scurgeri.informativ(tuple("for i in range ( len ( arr ) ) : x = 1".split())))

    def test_gaseste(self):
        it = {"id": "cd2-900", "examen": "CD2", "text": "Write a function to count the vowels that appear in the "
              "given sentence written by someone", "teste": ["assert numara_vocale('ana') == 2"],
              "solutie": "def numara_vocale(s):\n    return sum(1 for c in s if c in 'aeiou')\n"}
        prop = {"cd2-900": {k: set(v) for k, v in scurgeri.texte_problema(it).items()}}
        with tempfile.TemporaryDirectory() as d:
            c = Path(d) / "antrenare.txt"
            c.write_text("altceva\nWrite a function to count the vowels that appear in the given sentence\n",
                         encoding="utf-8")
            r = scurgeri.cauta(prop, set(), [c], spune=lambda *a: None)
            rez = scurgeri.rezumat(prop, r, [c.name])
            self.assertEqual(rez["excluse"], ["cd2-900"])
            self.assertEqual(rez["motive"]["enunt"], 1)
            c.write_text("nimic comun aici\n", encoding="utf-8")
            r = scurgeri.cauta(prop, set(), [c], spune=lambda *a: None)
            self.assertEqual(scurgeri.rezumat(prop, r, [c.name])["excluse"], [])

    def test_docstring(self):
        p = 'def f(x):\n    """ Întoarce x.\n    >>> f(1)\n    1\n    """\n'
        self.assertIn("Întoarce x.", docstring_humaneval(p))


class TestExamen(unittest.TestCase):
    @unittest.skipUnless((EXAMEN / "MANIFEST.json").exists(), "examenul nu e încă adunat")
    def test_sumele_si_desfacerea(self):
        man = construieste.verifica_examen(EXAMEN)
        itemi = [it for f in construieste.FISIERE for it in citeste_jsonl(EXAMEN / f)]
        self.assertEqual(len(itemi), 662)
        with tempfile.TemporaryDirectory() as d:
            sys.argv = ["construieste.py", "--examen", str(EXAMEN), "--iesire", d, "--fara-teste"]
            construieste.main()
            for n in (construieste.DESFACUT, construieste.GENERARE):
                self.assertEqual(sha256_fisier(Path(d) / n), man["desfacute"][n]["sha256"])
            r = citeste_jsonl(Path(d) / construieste.DESFACUT)
            self.assertEqual(sum(1 for x in r if x["corect"]), 662)
            self.assertEqual(len({x["id"] for x in r}), len(r))

    @unittest.skipUnless((EXAMEN / "MANIFEST.json").exists(), "examenul nu e încă adunat")
    def test_cateva_mutanti_pica(self):
        itemi = [it for f in construieste.FISIERE for it in citeste_jsonl(EXAMEN / f)]
        for it in itemi[::97]:
            self.assertIsNone(construieste.verifica_teste(it))


if __name__ == "__main__":
    unittest.main()
