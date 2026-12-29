"""Testul planului 3 (`plan_tuf_3.json`), doar Python standard.   python3 -m unittest test_plan3

Planul 3 = R4 × rafturile noi care au sume în hub și n-au avut încă verificarea R4 (Curtea UE v2, DGT-TM v3, legile
istorice, Alecsandri 1866). Programele sunt aceleași ca la M-83 și la plan-2; nou e doar planul."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))
import ruleaza_plan as rp  # noqa: E402
import verifica_rezumat as vr  # noqa: E402

PLAN = AICI / "plan_tuf_3.json"
HEX64 = re.compile(r"[0-9a-f]{64}")


class TPlan3(unittest.TestCase):
    def test_forma(self):
        plan = rp.citeste_plan(PLAN)
        self.assertEqual(plan["versiune"], "plan-3")
        self.assertEqual({r["examen"] for r in plan["randuri"]}, {"R4"})
        # același R4 ca la M-83 și plan-2
        p2 = rp.citeste_plan(AICI / "plan_tuf_2.json")
        self.assertEqual(plan["examene"]["R4"], {**p2["examene"]["R4"], "unde": plan["examene"]["R4"]["unde"]})
        # fiecare raft are suma întreagă (nu scurtă): fișierul care intră, nu altul
        for nume, raft in plan["rafturi"].items():
            self.assertRegex(raft["sha256"], HEX64, nume)
        self.assertEqual([r["raft"] for r in plan["randuri"]],
                         ["curia-ro-v2", "dgt-tm-v3", "legi-istorice-ro", "alecsandri-1866"])
        self.assertEqual([r["astept_max_itemi"] for r in plan["randuri"]], [0, 0, 0, 1])

    def test_dgt_tm_e_v3_nu_v1(self):
        plan = rp.citeste_plan(PLAN)
        p1 = rp.citeste_plan(AICI / "plan_tuf.json")
        self.assertNotEqual(plan["rafturi"]["dgt-tm-v3"]["sha256"], p1["rafturi"]["dgt-tm-2012"]["sha256"])

    def test_fara_fisiere_lipsa_si_rezumat_bun(self):
        # fără --loc: fiecare rând iese LIPSĂ, nimic rulat; rezumatul trece verificarea, cu planul neschimbat
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "iesire"
            cod = rp.main(["--plan", str(PLAN), "--dosar", str(d)])
            self.assertEqual(cod, 0)
            rez = json.loads((d / "REZUMAT.json").read_text(encoding="utf-8"))
            g, numar = vr.verifica(PLAN.read_bytes(), rez)
            self.assertEqual(g, [])
            self.assertEqual(numar, {"LIPSĂ": 4})

    def test_alta_suma_se_opreste(self):
        # un fișier care nu e cel din plan (de ex. DGT-TM v1) nu se rulează: ALTĂ SUMĂ, cod 1
        with tempfile.TemporaryDirectory() as t:
            f = Path(t) / "tm1.jsonl"
            f.write_text(json.dumps({"id": "x", "text": "altceva"}) + "\n", encoding="utf-8")
            cod = rp.main(["--plan", str(PLAN), "--dosar", str(Path(t) / "iesire"), "--loc", f"dgt-tm-v3={f}"])
            self.assertEqual(cod, 1)
            rez = json.loads((Path(t) / "iesire" / "REZUMAT.json").read_text(encoding="utf-8"))
            rand = [r for r in rez["randuri"] if r["raft"] == "dgt-tm-v3"][0]
            self.assertEqual(rand["sha256_raft"], rp.sr.sha_fisier(f))   # suma scrisă, ca să se vadă care fișier era
            self.assertIn(rand["verdict"], ("LIPSĂ", "ALTĂ SUMĂ"))     # LIPSĂ = întâi lipsește R4 (examenul e citit primul)


if __name__ == "__main__":
    unittest.main()
