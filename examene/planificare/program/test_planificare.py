"""Testele programelor PLAN-1. Rulează cu `python -m pytest -q` sau `python -m unittest test_planificare` din acest dosar.

Șirurile din teste sunt doar pentru a verifica programele; nu sunt itemi de examen și nu intră în antrenare.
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
from aduna import decizii, variante_ordine, variante_urmator  # noqa: E402
from comun import (aplica, actiuni, citeste_enunt, citeste_jsonl, cheie_stare, curata_rand, distante,  # noqa: E402
                   reteta, sha256_fisier, text_actiune)

PAGINA = """{{recipesummary|category=Test}}
==Ingredients==
* 2 [[Cookbook:Egg|eggs]]
* [[Cookbook:Salt]]<ref>o notă</ref>
==Procedure==
# Break the '''eggs''' into a bowl.
# Add the salt and beat well with a fork.
# Cook in a hot pan for two minutes.
==Notes==
* nimic
"""

ENUNT = ("As initial conditions I have that, the red block is clear, the hand is empty, the red block is on top of "
         "the blue block and the blue block is on the table.\nMy goal is to have that the blue block is on top of "
         "the red block.")


class Comun(unittest.TestCase):
    def test_curata(self):
        self.assertEqual(curata_rand("Mix [[Cookbook:Flour|flour]] and [[w:Salt]] {{a|{{b}}}}<br/>now &amp; ''go''"),
                         "Mix flour and Salt now & go")

    def test_reteta(self):
        r = reteta("Cookbook:Test Omelette", PAGINA)
        self.assertEqual(r["titlu"], "Test Omelette")
        self.assertEqual(r["ingrediente"], ["2 eggs", "Salt"])
        self.assertEqual(r["pasi"][0], "Break the eggs into a bowl.")
        self.assertIsNone(reteta("Cookbook:X", PAGINA.replace("# Cook", "## Cook")))   # sub-pași: nu intră
        self.assertIsNone(reteta("Cookbook:X", PAGINA.replace("==Ingredients==", "==Other==")))

    def test_simulator(self):
        s, tinta = citeste_enunt(ENUNT)
        self.assertEqual(s["pe"], {"red": "blue", "blue": "masa"})
        self.assertEqual(actiuni(s), [("unstack", "red", "blue")])
        with self.assertRaises(ValueError):
            aplica(s, ("pick-up", "blue"))
        self.assertEqual(distante(s, tinta)[cheie_stare(s)], 4)   # unstack, put down, pick up, stack
        dec, d0 = decizii(ENUNT)
        self.assertEqual(d0, 4)
        self.assertEqual([d["variante"][d["corecte"][0]] for d in dec],
                         ["unstack the red block from on top of the blue block", "put down the red block",
                          "pick up the blue block", "stack the blue block on top of the red block"])
        self.assertEqual(text_actiune(("stack", "red", "blue")), "stack the red block on top of the blue block")

    def test_enunt_rau(self):
        with self.assertRaises(ValueError):          # blocul albastru nu are pe ce sta
            citeste_enunt(ENUNT.replace(" and the blue block is on the table", ""))
        with self.assertRaises(ValueError):          # roșul nu e liber, deși nimic nu e pe el
            citeste_enunt(ENUNT.replace("the red block is clear, ", ""))

    def test_variante(self):
        o = variante_ordine("x", 5)
        self.assertEqual(o[0], [0, 1, 2, 3, 4])
        self.assertEqual(len(o), 4)
        self.assertEqual(len({tuple(v) for v in o}), 4)
        self.assertEqual(variante_urmator("x", 1, 5)[0], 1)
        self.assertEqual(variante_urmator("x", 1, 5), variante_urmator("x", 1, 5))


class Examen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pl1 = citeste_jsonl(EXAMEN / "pl1_retete.jsonl")
        cls.pl2 = citeste_jsonl(EXAMEN / "pl2_blocuri.jsonl")
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dir = Path(cls.tmp.name)
        cls.randuri = list(construieste.randuri(EXAMEN))       # refăce și verifică PL2 cu simulatorul

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_marimi(self):
        self.assertEqual((len(self.pl1), len(self.pl2)), (500, 500))
        for nume in construieste.FISIERE:
            self.assertLessEqual((EXAMEN / nume).stat().st_size, 1_000_000, nume)

    def test_pl1(self):
        for it in self.pl1:
            self.assertLess(it["data_revizie"], "2022-11-30")
            self.assertEqual(len(it["urmator"]), len(it["pasi"]) - 1)

    def test_manifest(self):
        man = json.loads((EXAMEN / "MANIFEST.json").read_text(encoding="utf-8"))
        for nume, s in man["fisiere"].items():
            self.assertEqual(sha256_fisier(EXAMEN / nume), s["sha256"], nume)
        for nume, s in man["programe"].items():
            self.assertEqual(sha256_fisier(EXAMEN / nume), s["sha256"], nume)
        self.assertEqual(len(self.randuri), man["desfacute"][construieste.DESFACUT]["randuri"])

    def _biti(self, bun: bool):
        rez = {}
        for r in self.randuri:
            o = len(r["raspuns"].encode("utf-8"))
            rez[r["id"]] = {"id": r["id"], "octeti": o,
                            "biti": (1.0 if r["corect"] else 3.0) * o if bun else 2.0 * o}
        return rez

    def test_nota_perfecta_si_ghicit(self):
        nota = noteaza.noteaza(self.randuri, self._biti(True), set())
        for parte in ("PL1-urmator", "PL1-ordine", "PL2-drum", "PL2-start"):
            self.assertEqual(nota[parte]["acc_norm"], 1.0, parte)
        egal = noteaza.noteaza(self.randuri, self._biti(False), set())
        for parte in ("PL1-urmator", "PL2-drum"):
            self.assertAlmostEqual(egal[parte]["acc_norm"], egal[parte]["sansa"], places=3)
        self.assertEqual(egal["PL1-pasi"]["bpb_pasi"], 2.0)
        excl = noteaza.noteaza(self.randuri, self._biti(True), {"pl1-0001", "pl2-0001"})
        self.assertLess(excl["PL1-ordine"]["n"], nota["PL1-ordine"]["n"])

    def test_refuz(self):
        b = self._biti(True)
        r0 = self.randuri[0]["id"]
        b[r0] = {**b[r0], "octeti": b[r0]["octeti"] + 1}
        with self.assertRaises(SystemExit):
            noteaza.noteaza(self.randuri, b, set())
        b = self._biti(True)
        del b[r0]
        with self.assertRaises(SystemExit):
            noteaza.noteaza(self.randuri, b, set())

    def test_scurgeri(self):
        examen = scurgeri.texte_examen(EXAMEN)
        it1 = self.pl1[0]
        antrenare = ["un text oarecare " + it1["pasi"][0] + " și altceva",
                     "[STATEMENT]\nAs initial conditions I have that, the red block is clear, the hand is empty, "
                     "the red block is on top of the"]
        rez = scurgeri.cauta(examen, [antrenare], spune=lambda *a, **k: None)
        if len(it1["pasi"][0]) >= 50:
            self.assertIn(it1["id"], rez["excluse"])
        self.assertFalse(any(g.startswith("pl2-") for g in rez["excluse"]))     # șablonul nu scoate pe nimeni
        self.assertGreater(rez["pe_examen"]["PL2"]["sablon_gasit"], 0)


if __name__ == "__main__":
    unittest.main()
