"""Testele lui verifica_rezumat.py (doar Python standard).   python3 -m unittest test_verifica_rezumat

Rezumatul de probă e făcut chiar de `ruleaza_plan.py`, pe fișiere inventate în test (propoziții de umplutură), ca
verificarea să fie judecată pe ce dă unealta, nu pe ce cred eu că dă."""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))
import ruleaza_plan as rp  # noqa: E402
import verifica_rezumat as vr  # noqa: E402
from test_ruleaza_plan import LUNG_A, LUNG_B, jl, sha  # noqa: E402


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = self.d = Path(self.tmp.name)
        ex = jl(d / "ex.jsonl", [{"id": "p1", "text": LUNG_A}, {"id": "p2", "text": LUNG_B}])
        r1 = jl(d / "r1.jsonl", [{"id": "a", "text": "curat"}, {"id": "b", "text": "zis: " + LUNG_A}])
        r2 = jl(d / "r2.jsonl", [{"id": "c", "text": LUNG_A + " " + LUNG_B}])
        r3 = jl(d / "r3.jsonl", [{"id": "e", "text": "nimic"}])
        p = {"versiune": "test",
             "examene": {"E": {"sha256": sha(ex), "fel": "text", "metoda": "caractere50"},
                         "F": {"sha256": "0" * 64, "fel": "text", "metoda": "caractere50"}},
             "rafturi": {"R1": {"sha256": sha(r1)}, "R2": {"sha256": sha(r2)}, "R3": {"sha256": sha(r3)}},
             "randuri": [{"examen": "E", "raft": "R1", "astept_max_itemi": 1},
                         {"examen": "E", "raft": "R2", "astept_max_itemi": 1},
                         {"examen": "E", "raft": "R3", "astept_max_itemi": None},
                         {"examen": "F", "raft": "R1", "astept_max_itemi": 0}]}
        self.plan = d / "plan.json"
        self.plan.write_text(json.dumps(p), encoding="utf-8")
        cod = rp.main(["--plan", str(self.plan), "--dosar", str(d / "iesire"),
                       "--loc", f"E={ex}", "--loc", f"R1={r1}", "--loc", f"R2={r2}", "--loc", f"R3={r3}"])
        self.assertEqual(cod, 1)  # R2 are 2 itemi atinși > 1: PESTE AȘTEPTARE
        self.rez = json.loads((d / "iesire" / "REZUMAT.json").read_text(encoding="utf-8"))

    def tearDown(self):
        self.tmp.cleanup()

    def v(self, rez):
        return vr.verifica(self.plan.read_bytes(), rez)

    def test_rezumatul_uneltei_e_bun(self):
        g, numar = self.v(self.rez)
        self.assertEqual(g, [])
        self.assertEqual(numar, {"ÎN AȘTEPTARE": 1, "PESTE AȘTEPTARE": 1, "DOAR SCRIS": 1, "LIPSĂ": 1})

    def test_asteptarea_schimbata_dupa_cifre(self):
        r = copy.deepcopy(self.rez)
        r["randuri"][1]["astept_max_itemi"] = 5
        r["randuri"][1]["verdict"] = "ÎN AȘTEPTARE"
        g, _ = self.v(r)
        self.assertTrue(any("așteptarea 5" in x for x in g))

    def test_verdict_gresit_si_ids(self):
        r = copy.deepcopy(self.rez)
        r["randuri"][1]["verdict"] = "ÎN AȘTEPTARE"
        r["randuri"][0]["ids_itemi_atinsi"] = []
        g, _ = self.v(r)
        self.assertTrue(any("verdictul" in x for x in g))
        self.assertTrue(any("id-uri" in x for x in g))

    def test_alta_suma_si_alt_plan(self):
        r = copy.deepcopy(self.rez)
        r["randuri"][0]["sha256_raft"] = "1" * 64
        r["plan"]["sha256"] = "2" * 64
        g, _ = self.v(r)
        self.assertTrue(any("suma raftului" in x for x in g))
        self.assertTrue(any("suma planului" in x for x in g))

    def test_refuz_la_laborator(self):
        r = copy.deepcopy(self.rez)
        r["randuri"][2] = {k: r["randuri"][2][k] for k in ("examen", "raft", "astept_max_itemi", "sha256_examen",
                                                           "sha256_raft", "secunde")} | {"verdict": "REFUZ"}
        g, _ = self.v(r)
        self.assertTrue(any("REFUZ" in x for x in g))

    def test_camp_de_text_in_plus(self):
        r = copy.deepcopy(self.rez)
        r["randuri"][0]["text"] = "ceva"
        g, _ = self.v(r)
        self.assertTrue(any("cheile" in x for x in g))

    def test_main_coduri(self):
        bun = self.d / "bun.json"
        bun.write_text(json.dumps(self.rez, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(vr.main(["--plan", str(self.plan), "--rezumat", str(bun)]), 0)
        rau = copy.deepcopy(self.rez)
        rau["randuri"].pop()
        (self.d / "rau.json").write_text(json.dumps(rau, ensure_ascii=False), encoding="utf-8")
        self.assertEqual(vr.main(["--plan", str(self.plan), "--rezumat", str(self.d / "rau.json")]), 1)
        self.assertEqual(vr.main(["--plan", str(self.plan), "--rezumat", str(self.d / "nu-e.json")]), 2)


if __name__ == "__main__":
    unittest.main()
