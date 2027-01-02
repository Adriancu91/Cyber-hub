"""Teste pentru verifica_note.py — toate cifrele sunt INVENTATE."""
import copy
import json
import os
import subprocess
import sys
import unittest
from decimal import Decimal

AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AICI)
import verifica_note as v  # noqa: E402

with open(os.path.join(AICI, "exemplu_inventat.json"), encoding="utf-8") as f:
    EX = json.load(f)


class Teste(unittest.TestCase):
    def rez(self, c=None):
        return v.socoteste(copy.deepcopy(c or EX))

    def test_rotunjire_jumatate_in_sus(self):
        self.assertEqual(v.r6(Decimal("1.3322077")), Decimal("1.332208"))
        self.assertEqual(v.r6(Decimal("1.0000005")), Decimal("1.000001"))
        # pragul scris al liniei noi: 1,373410 × 0,97 → 1,332208
        self.assertEqual(v.r6(Decimal("1.373410") * v.F_CRESTE), Decimal("1.332208"))
        self.assertEqual(v.r6(Decimal("1.020744") * v.F_CMX), Decimal("1.153441"))

    def test_praguri_la_fel(self):
        r = self.rez()
        self.assertEqual(r["praguri_refacute"], {"creste": "1.358000", "nu_creste": "1.400000", "paza_cmx": "1.130000"})
        self.assertEqual(r["nepotriviri"], [])

    def test_prag_diferit_si_ordine_gresita(self):
        c = copy.deepcopy(EX)
        c["praguri_kronos"]["creste"] = "1.358001"
        c["praguri_kronos"]["ora_commit"] = "2027-01-02T02:00:00+02:00"
        s = " | ".join(self.rez(c)["nepotriviri"])
        self.assertIn("creste", s)
        self.assertIn("NU sunt înaintea", s)

    def test_verdict_N1(self):
        n1 = self.rez()["N1"]
        # 1,30 ≤ 1,358 → crește; paza (1,0·103501 + 1,2·80259)/183760 = 1,087352 ≤ 1,124434; CM-X 1,10 ≤ 1,13
        self.assertEqual(n1["cm1"], "crește")
        self.assertEqual(n1["paza_romana"], "1.087352")
        self.assertEqual(n1["verdict"], "CREȘTE")
        self.assertFalse(n1["pe_de_rost"])

    def test_verdict_N2_si_toceste(self):
        n2 = self.rez()["N2"]
        self.assertEqual(n2["r"], "0.961538")          # 1,25 / 1,30
        self.assertEqual(n2["cm1"], "crește")
        self.assertEqual(n2["paza_cmx_prag"], "1.243000")
        self.assertEqual(n2["verdict"], "CREȘTE")
        self.assertFalse(n2["toceste_paza"])           # 1,09 − 1,087352 < 0,005
        self.assertTrue(n2["toceste_pe_de_rost"])      # diferența 0,35 > 0,30 la N2, nu la N1
        self.assertTrue(n2["toceste"])
        self.assertFalse(n2["informativ_cmx_fata_de_prag_absolut"]["tine"])  # 1,15 > 1,13

    def test_paza_picata_da_nu_creste(self):
        c = copy.deepcopy(EX)
        c["N2"]["paza_media"] = 1.2
        n2 = self.rez(c)["N2"]
        self.assertTrue(n2["verdict"].startswith("NU CREȘTE"))
        self.assertIn("paza română", n2["verdict"])

    def test_nevalid_sub_150(self):
        c = copy.deepcopy(EX)
        c["N1"]["itemi_x"] = 149
        r = self.rez(c)
        self.assertTrue(r["N1"]["verdict"].startswith("NEVALID"))
        self.assertTrue(r["N2"]["verdict"].startswith("NEVALID"))

    def test_alegerea_chat_doua_citiri(self):
        # N1 CREȘTE, N2 PARȚIAL: la literă N1 (verdict „mai bun”), citirea propusă N2
        c = copy.deepcopy(EX)
        c["N2"]["cm_d"] = 1.29
        r = self.rez(c)
        self.assertEqual(r["N2"]["verdict"], "PARȚIAL")
        self.assertEqual(r["alegerea_chat"], {"citirea_la_litera": "N1", "citirea_propusa_examene": "N2"})
        self.assertTrue(any("alegerea" in x for x in r["de_lamurit"]))

    def test_toceste_rotunjire(self):
        # diferența nerotunjită 0,0050002 > 0,005; rotunjite: 1,085001 − 1,080001 = 0,005000, nu
        c = copy.deepcopy(EX)
        c["N1"] = dict(c["N1"]); c["N1"].pop("paza_bpb_wiki"); c["N1"].pop("paza_bpb_carti")
        c["N1"]["paza_media"] = "1.0800006"
        c["N2"]["paza_media"] = "1.0850008"
        r = self.rez(c)
        self.assertTrue(r["N2"]["toceste_paza"])
        self.assertTrue(any("tocește" in x for x in r["de_lamurit"]))

    def test_media_din_raport_nepotrivita(self):
        c = copy.deepcopy(EX)
        c["N1"]["paza_media"] = 1.1
        self.assertTrue(any("media pazei" in x for x in self.rez(c)["nepotriviri"]))

    def test_la_limita(self):
        c = copy.deepcopy(EX)
        c["N1"]["cm_d"] = "1.358000"
        r = self.rez(c)
        self.assertEqual(r["N1"]["cm1"], "crește")     # egal cu pragul = crește (≤)
        self.assertTrue(r["la_limita"])

    def test_ore_cu_fusuri_diferite_E90_1(self):
        # 01:00 la +02:00 = 23:00 UTC, înaintea lui 23:30 UTC: în ordine (ca text ieșea invers)
        c = copy.deepcopy(EX)
        c["praguri_kronos"]["ora_commit"] = "2027-01-02T01:00:00+02:00"
        c["praguri_kronos"]["ora_prima_nota"] = "2027-01-01T23:30:00Z"
        r = self.rez(c)
        self.assertEqual(r["ordinea_pragurilor"]["rezultat"], "în ordine")
        self.assertEqual(r["nepotriviri"], [])
        # invers: ca text „2027-01-01T23:45:00Z” < „2027-01-02T00:30:00+02:00”, dar 00:30 +02:00 = 22:30 UTC, înaintea pragurilor
        c["praguri_kronos"]["ora_commit"] = "2027-01-01T23:45:00Z"
        c["praguri_kronos"]["ora_prima_nota"] = "2027-01-02T00:30:00+02:00"
        r = self.rez(c)
        self.assertEqual(r["ordinea_pragurilor"]["rezultat"], "NU în ordine")
        self.assertTrue(any("NU sunt înaintea" in x for x in r["nepotriviri"]))

    def test_ora_fara_fus_de_lamurit_E90_1(self):
        c = copy.deepcopy(EX)
        c["praguri_kronos"]["ora_prima_nota"] = "2027-01-02 01:30"
        r = self.rez(c)
        self.assertEqual(r["ordinea_pragurilor"]["rezultat"], "de lămurit")
        self.assertEqual(r["nepotriviri"], [])
        self.assertTrue(any("nu are fus" in x for x in r["de_lamurit"]))
        c["praguri_kronos"]["ora_prima_nota"] = "ieri seara"
        r = self.rez(c)
        self.assertEqual(r["ordinea_pragurilor"]["rezultat"], "de lămurit")
        self.assertTrue(any("nu se citește" in x for x in r["de_lamurit"]))

    def test_r_rotunjit_de_lamurit_E90_2(self):
        # r = 1,2610005 / 1,30 = 0,97000038…: afișat 0.970000 („crește”), nerotunjit > 0,97 („parțial”)
        c = copy.deepcopy(EX)
        c["N2"]["cm_d"] = "1.2610005"
        r = self.rez(c)
        self.assertEqual(r["N2"]["r"], "0.970000")
        self.assertEqual(r["N2"]["cm1"], "parțial")
        self.assertTrue(any("clasa N2" in x for x in r["de_lamurit"]))
        self.assertFalse(any("clasa N2" in x for x in self.rez()["de_lamurit"]))

    def test_linia_de_comanda(self):
        p = subprocess.run([sys.executable, "-I", os.path.join(AICI, "verifica_note.py"),
                            os.path.join(AICI, "exemplu_inventat.json")], capture_output=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(json.loads(p.stdout.decode("utf-8"))["N1"]["verdict"], "CREȘTE")
        p = subprocess.run([sys.executable, "-I", os.path.join(AICI, "verifica_note.py"), os.devnull], capture_output=True)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
