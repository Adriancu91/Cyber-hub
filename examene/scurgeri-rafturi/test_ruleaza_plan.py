"""Testele lui ruleaza_plan.py (doar Python standard).   python3 -m unittest test_ruleaza_plan

Textele de aici sunt inventate în test (propoziții de umplutură), nu itemi adevărați."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))
import ruleaza_plan as rp  # noqa: E402

LUNG_A = "Pisica vecinului doarme toată ziua pe acoperișul magaziei de lemne din curte."
LUNG_B = "Trenul de dimineață pleacă din gară la șapte fără un sfert, dacă nu plouă."


def jl(cale: Path, randuri: list) -> Path:
    cale.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in randuri), encoding="utf-8")
    return cale


def sha(cale: Path) -> str:
    return hashlib.sha256(cale.read_bytes()).hexdigest()


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.ex = jl(self.d / "ex.jsonl", [{"id": "p1", "text": LUNG_A}, {"id": "p2", "text": LUNG_B}])
        self.r1 = jl(self.d / "r1.jsonl", [{"id": "a", "text": "curat"}, {"id": "b", "text": "zis: " + LUNG_A}])
        self.r2 = jl(self.d / "r2.jsonl", [{"id": "c", "text": LUNG_A + " " + LUNG_B}])
        self.r3 = jl(self.d / "r3.jsonl", [{"id": "d", "text": "nimic"}])

    def tearDown(self):
        self.tmp.cleanup()

    def plan(self, randuri: list, sha_r3: str | None = None) -> Path:
        p = {"versiune": "test",
             "examene": {"E": {"sha256": sha(self.ex), "fel": "text", "metoda": "caractere50"},
                         "L": {"sha256": None, "fel": "lista", "metoda": "cuvinte6"}},
             "rafturi": {"R1": {"sha256": sha(self.r1)}, "R2": {"sha256": sha(self.r2)},
                         "R3": {"sha256": sha_r3 or sha(self.r3)}, "R4": {"sha256": "0" * 64}},
             "randuri": randuri}
        cale = self.d / f"plan{len(list(self.d.iterdir()))}.json"
        cale.write_text(json.dumps(p), encoding="utf-8")
        return cale

    def test_verdictele(self):
        plan = self.plan([{"examen": "E", "raft": "R1", "astept_max_itemi": 1},
                          {"examen": "E", "raft": "R2", "astept_max_itemi": 1},
                          {"examen": "E", "raft": "R3", "astept_max_itemi": None},
                          {"examen": "E", "raft": "R4", "astept_max_itemi": 0},
                          {"examen": "L", "raft": "R1", "astept_max_itemi": 0}],
                         sha_r3="f" * 64)
        dosar = self.d / "iesiri"
        cod = rp.main(["--plan", str(plan), "--dosar", str(dosar), "--loc", f"E={self.ex}", "--loc", f"R1={self.r1}",
                       "--loc", f"R2={self.r2}", "--loc", f"R3={self.r3}"])
        self.assertEqual(cod, 1)  # R2 peste așteptare + R3 altă sumă
        rez = json.loads((dosar / "REZUMAT.json").read_text(encoding="utf-8"))
        v = [(r["raft"], r["examen"], r["verdict"]) for r in rez["randuri"]]
        self.assertEqual(v, [("R1", "E", "ÎN AȘTEPTARE"), ("R2", "E", "PESTE AȘTEPTARE"), ("R3", "E", "ALTĂ SUMĂ"),
                             ("R4", "E", "LIPSĂ"), ("R1", "L", "LIPSĂ")])
        self.assertEqual(rez["randuri"][0]["ids_itemi_atinsi"], ["p1"])
        self.assertEqual(rez["randuri"][1]["itemi_atinsi"], 2)
        self.assertEqual(rez["randuri"][2]["sha256_raft"], sha(self.r3))
        text = json.dumps(rez, ensure_ascii=False)
        self.assertNotIn("Pisica", text)  # nimic din texte
        self.assertNotIn('"b"', text)  # niciun id din raft în rezumat
        self.assertIn("b", (dosar / "E__R1.ids.txt").read_text(encoding="utf-8").splitlines()[1:])

    def test_doar_scris_si_suma_nula(self):
        lista = self.d / "lista.txt"
        lista.write_text("01 S Unde e gara?\n", encoding="utf-8")
        raft = jl(self.d / "r5.jsonl", [{"id": "x", "text": "Unde e gara? Nu știu."}])
        plan = self.plan([{"examen": "L", "raft": "R1", "astept_max_itemi": None}])
        p = json.loads(plan.read_text(encoding="utf-8"))
        p["rafturi"]["R1"]["sha256"] = sha(raft)
        plan.write_text(json.dumps(p), encoding="utf-8")
        dosar = self.d / "i2"
        self.assertEqual(rp.main(["--plan", str(plan), "--dosar", str(dosar), "--loc", f"L={lista}",
                                  "--loc", f"R1={raft}"]), 0)
        r = json.loads((dosar / "REZUMAT.json").read_text(encoding="utf-8"))["randuri"][0]
        self.assertEqual((r["verdict"], r["itemi_atinsi"], r["sha256_examen"]), ("DOAR SCRIS", 1, sha(lista)))

    def test_refuzuri(self):
        plan = self.plan([{"examen": "E", "raft": "R1", "astept_max_itemi": 0}])
        self.assertEqual(rp.main(["--plan", str(plan), "--dosar", str(self.d), "--loc", f"E={self.ex}"]), 2)  # există
        self.assertEqual(rp.main(["--plan", str(plan), "--dosar", str(self.d / "n"), "--loc", "X=/nu"]), 2)
        rau = self.plan([{"examen": "E", "raft": "R1", "astept_max_itemi": -1}])
        self.assertEqual(rp.main(["--plan", str(rau), "--dosar", str(self.d / "m")]), 2)

    def test_planul_din_hub(self):
        plan = rp.citeste_plan(AICI / "plan_tuf.json")
        self.assertEqual(len(plan["randuri"]), 10)
        for nume, x in {**plan["examene"], **plan["rafturi"]}.items():
            self.assertTrue(x["sha256"] is None or len(x["sha256"]) == 64, nume)


if __name__ == "__main__":
    unittest.main()
