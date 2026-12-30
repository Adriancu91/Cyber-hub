"""Testul planului 4 (`plan_tuf_4.json`), doar Python standard.   python3 -m unittest test_plan4

Planul 4 = R4 (și `lista-adrian-01`, dacă lista e pe TUF) × rafturile amestecului fără web (Adrian, 30 dec 15:27) care
n-au avut încă nicio verificare: DGT-TM 0.3.1, Wikivoyage RO, proverbele, Wikipedia nouă, raftul `adrian` (ChatGPT,
Claude, canalele, v0.8). Programele sunt aceleași ca la M-83, plan-2 și plan-3; nou e doar planul."""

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

PLAN = AICI / "plan_tuf_4.json"
HEX64 = re.compile(r"[0-9a-f]{64}")


class TPlan4(unittest.TestCase):
    def test_forma(self):
        plan = rp.citeste_plan(PLAN)
        self.assertEqual(plan["versiune"], "plan-4")
        # același R4 și aceeași listă ca la plan-1 (doar „unde” e alt text)
        p1 = rp.citeste_plan(AICI / "plan_tuf.json")
        for ex in ("R4", "lista-adrian-01"):
            self.assertEqual(plan["examene"][ex], {**p1["examene"][ex], "unde": plan["examene"][ex]["unde"]})
        self.assertNotIn("CM-1", plan["examene"])                  # CM-1 rămâne la workstation (surse_zero.json)
        self.assertEqual([r["raft"] for r in plan["randuri"] if r["examen"] == "R4"],
                         ["dgt-tm-0.3.1", "wikivoyage-ro", "proverbe", "wiki-nou", "adrian-chatgpt-v08",
                          "adrian-claude-v08", "adrian-canale-v08"])
        self.assertEqual([r["astept_max_itemi"] for r in plan["randuri"] if r["examen"] == "R4"], [0, 0, 0, 2, 0, 0, 0])
        self.assertEqual({r["astept_max_itemi"] for r in plan["randuri"] if r["examen"] == "lista-adrian-01"}, {None})
        for nume, raft in plan["rafturi"].items():                 # suma: întreagă sau niciuna (se scrie la rulare)
            self.assertTrue(raft["sha256"] is None or HEX64.fullmatch(raft["sha256"]), nume)
            self.assertNotIn("sha256_scurt", raft)

    def test_dgt_tm_e_031_nu_v3_nici_v1(self):
        plan = rp.citeste_plan(PLAN)
        tm = plan["rafturi"]["dgt-tm-0.3.1"]["sha256"]
        self.assertNotEqual(tm, rp.citeste_plan(AICI / "plan_tuf_3.json")["rafturi"]["dgt-tm-v3"]["sha256"])
        self.assertNotEqual(tm, rp.citeste_plan(AICI / "plan_tuf.json")["rafturi"]["dgt-tm-2012"]["sha256"])

    def test_niciun_raft_deja_verificat(self):
        # planul 4 nu repetă rafturile din planurile 1–3 (aceeași sumă = același fișier)
        plan = rp.citeste_plan(PLAN)
        vechi = set()
        for n in ("plan_tuf.json", "plan_tuf_2.json", "plan_tuf_3.json"):
            vechi |= {r.get("sha256") for r in rp.citeste_plan(AICI / n)["rafturi"].values()} - {None}
        noi = {r["sha256"] for r in plan["rafturi"].values()} - {None}
        self.assertEqual(noi & vechi, set())

    def test_fara_fisiere_lipsa_si_rezumat_bun(self):
        with tempfile.TemporaryDirectory() as t:
            d = Path(t) / "iesire"
            cod = rp.main(["--plan", str(PLAN), "--dosar", str(d)])
            self.assertEqual(cod, 0)
            rez = json.loads((d / "REZUMAT.json").read_text(encoding="utf-8"))
            g, numar = vr.verifica(PLAN.read_bytes(), rez)
            self.assertEqual(g, [])
            self.assertEqual(numar, {"LIPSĂ": 10})

    def test_raft_fara_suma_ruleaza_si_scrie_suma(self):
        # lista și raftul `adrian` n-au sumă în plan: se rulează, își scriu suma, verdictul e DOAR SCRIS (fără așteptare).
        # Textele de aici sunt probe scrise de mână, nu întrebări ale lui Adrian.
        with tempfile.TemporaryDirectory() as t:
            t = Path(t)
            lista = t / "lista-adrian-01.txt"
            lista.write_text("# probă\n01 S o întrebare de probă cu destule cuvinte la rând aici\n", encoding="utf-8")
            raft = t / "adrian.jsonl"
            raft.write_text(json.dumps({"id": "m1", "text": "Mesaj de probă: o întrebare de probă cu destule cuvinte "
                                        "la rând aici."}, ensure_ascii=False) + "\n", encoding="utf-8")
            cod = rp.main(["--plan", str(PLAN), "--dosar", str(t / "iesire"), "--loc", f"lista-adrian-01={lista}",
                           "--loc", f"adrian-chatgpt-v08={raft}"])
            self.assertEqual(cod, 0)
            rez = json.loads((t / "iesire" / "REZUMAT.json").read_text(encoding="utf-8"))
            rand = [r for r in rez["randuri"] if r["examen"] == "lista-adrian-01" and r["raft"] == "adrian-chatgpt-v08"][0]
            self.assertEqual(rand["verdict"], "DOAR SCRIS")
            self.assertEqual(rand["sha256_raft"], rp.sr.sha_fisier(raft))
            self.assertEqual(rand["itemi_atinsi"], 1)
            g, numar = vr.verifica(PLAN.read_bytes(), rez)
            self.assertEqual(g, [])
            self.assertEqual(numar, {"LIPSĂ": 9, "DOAR SCRIS": 1})


if __name__ == "__main__":
    unittest.main()
