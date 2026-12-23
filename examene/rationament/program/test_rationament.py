"""Testele programelor RAT-1. Rulează cu `python -m pytest -q` sau `python -m unittest test_rationament` din acest dosar.

Șirurile din teste sunt doar pentru a verifica programele; nu sunt itemi de examen și nu intră în antrenare.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
sys.path.insert(0, str(AICI))

import aduna_surse  # noqa: E402
import construieste  # noqa: E402
import noteaza  # noqa: E402
import scurgeri  # noqa: E402
from comun import CANARY_PIQA, calcule, citeste_jsonl, fara_calculator, numar_canonic, numere_din  # noqa: E402


class Comun(unittest.TestCase):
    def test_calculator(self):
        r = "He has 16 - 3 = <<16-3=13>>13 left.\nSo 13 * 2 = $<<13*2=26>>26.\n#### 26"
        self.assertEqual(fara_calculator(r), "He has 16 - 3 = 13 left.\nSo 13 * 2 = $26.\n#### 26")
        self.assertEqual(calcule(r), ["13", "26"])

    def test_numere(self):
        self.assertEqual(numar_canonic("1,200"), "1200")
        self.assertEqual(numar_canonic("18.0"), "18")
        self.assertEqual(numar_canonic("0.50"), "0.5")
        self.assertIsNone(numar_canonic("abc"))
        self.assertEqual(numere_din("$80,000 and 1.5 times, 3 cats"), ["80000", "1.5", "3"])


class Examen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r1 = citeste_jsonl(EXAMEN / "r1_piqa_ron.jsonl")
        cls.r2 = citeste_jsonl(EXAMEN / "r2_gsm8k.jsonl")
        cls.r3 = citeste_jsonl(EXAMEN / "r3_arc_easy.jsonl") + citeste_jsonl(EXAMEN / "r3_arc_challenge.jsonl")

    def test_marimi(self):
        self.assertEqual((len(self.r1), len(self.r2), len(self.r3)), (100, 1319, 3548))
        for nume in construieste.FISIERE:
            self.assertLessEqual((EXAMEN / nume).stat().st_size, 1_000_000, nume)

    def test_r2_variante(self):
        for it in self.r2:
            v = it["variante"]
            self.assertEqual(len(v), 4, it["id"])
            self.assertEqual(len(set(v)), 4, it["id"])
            self.assertEqual(v[it["corect"]], it["raspuns_final"])
            self.assertEqual(it["fel_variante"].count("corect"), 1)
            self.assertEqual(numar_canonic(it["rezolvare"].rsplit("####", 1)[1]), it["raspuns_final"], it["id"])
            self.assertNotIn("<<", it["rezolvare"])

    def test_r1_r3(self):
        for it in self.r1:
            self.assertEqual(len(it["variante"]), 2)
            self.assertIn(it["corect"], (0, 1))
            self.assertNotIn("ş", it["prompt"] + "".join(it["variante"]))
        for it in self.r3:
            self.assertTrue(0 <= it["corect"] < len(it["variante"]))

    def test_desfacere(self):
        with tempfile.TemporaryDirectory() as d:
            randuri = list(construieste.randuri(EXAMEN))
            calc = sum(len(construieste.calcule_din(i["rezolvare"])) for i in self.r2)
            self.assertGreater(calc, 1319 * 2)
            self.assertEqual(len(randuri), 100 * 2 + 1319 * 5 + calc + sum(len(i["variante"]) for i in self.r3))
            for r in randuri:
                if r["conditie"] == "calcul":
                    self.assertTrue(r["prompt"].endswith("="), r["id"])
                    self.assertIsNotNone(numar_canonic(r["raspuns"]), r["id"])
            self.assertEqual(len({r["id"] for r in randuri}), len(randuri))
            self.assertTrue(all(r["raspuns"].startswith(" ") for r in randuri if r["conditie"] != "calcul"))
            del d


def _itemi():
    r = []
    for g, corect in (("r1-0001", 1), ("r1-0002", 0)):
        for k in range(2):
            r.append({"id": f"{g}-v{k}", "grup": g, "examen": "R1", "conditie": "varianta",
                      "raspuns": " ab" if k == 0 else " abcd", "corect": k == corect})
    r.append({"id": "r2-0001-rez", "grup": "r2-0001", "examen": "R2", "conditie": "rezolvare",
              "raspuns": " 1234567890", "corect": True})
    r.append({"id": "r2-0001-c0", "grup": "r2-0001", "examen": "R2", "conditie": "calcul",
              "raspuns": " 42", "corect": True})
    return r


class Notare(unittest.TestCase):
    def _biti(self, itemi, bun=1.0, rau=9.0):
        return {r["id"]: {"id": r["id"], "biti": (bun if r["corect"] else rau) * len(r["raspuns"].encode()),
                          "octeti": len(r["raspuns"].encode())} for r in itemi}

    def test_perfect_si_invers(self):
        it = _itemi()
        n = noteaza.noteaza(it, self._biti(it), set())
        self.assertEqual(n["R1"]["acc_norm"], 1.0)
        self.assertAlmostEqual(n["R2"]["bpb_rezolvare"], 1.0)
        self.assertAlmostEqual(n["R2"]["bpb_calcule"], 1.0)
        self.assertEqual(n["R2"]["calcule"], 1)
        n = noteaza.noteaza(it, self._biti(it, bun=9.0, rau=1.0), set())
        self.assertEqual(n["R1"]["acc_norm"], 0.0)

    def test_egalitate_si_excluse(self):
        it = _itemi()
        n = noteaza.noteaza(it, self._biti(it, bun=2.0, rau=2.0), set())
        self.assertEqual(n["R1"]["acc_norm"], 0.5)
        n = noteaza.noteaza(it, self._biti(it), {"r1-0002"})
        self.assertEqual(n["R1"]["n"], 1)

    def test_refuza(self):
        it = _itemi()
        b = self._biti(it)
        b.pop("r1-0001-v0")
        with self.assertRaises(SystemExit):
            noteaza.noteaza(it, b, set())
        b = self._biti(it)
        b["r1-0001-v0"]["octeti"] += 1
        with self.assertRaises(SystemExit):
            noteaza.noteaza(it, b, set())


class Scurgeri(unittest.TestCase):
    def test_gaseste_si_santinela(self):
        ex = {"r1-0001": "Propoziție de probă suficient de lungă ca să aibă bucăți de cincizeci.",
              "r1-0002": "Altă propoziție de probă, tot destul de lungă pentru bucăți de cincizeci.",
              "r3e-0001": "Întrebare de probă care nu apare nicăieri în textul de antrenare, sigur."}
        with tempfile.TemporaryDirectory() as d:
            cale = Path(d) / "antrenare.txt"
            cale.write_text("bla bla " + ex["r1-0001"].upper() + " bla", encoding="utf-8")
            rez = scurgeri.cauta(ex, [cale], spune=lambda *a, **k: None)
            self.assertEqual(rez["excluse"], ["r1-0001"])
            cale.write_text("nimic " + CANARY_PIQA, encoding="utf-8")
            rez = scurgeri.cauta(ex, [cale], spune=lambda *a, **k: None)
            self.assertEqual(rez["excluse"], ["r1-0001", "r1-0002"])


class Surse(unittest.TestCase):
    def test_regula_fineweb(self):
        bun = ("Rezolvare: problema cere suma. Calculăm 12 + 30 = 42, apoi 42 - 2 = 40, deci 40 : 4 = 10. "
               "Verificare: rezultă că soluția e corectă. ") * 4
        self.assertTrue(aduna_surse.e_rationament(bun))
        self.assertFalse(aduna_surse.e_rationament("Un text oarecare despre vreme. " * 40))
        self.assertFalse(aduna_surse.e_rationament("12 + 30 = 42 deci rezolvare problema"))   # prea scurt


if __name__ == "__main__":
    unittest.main()
