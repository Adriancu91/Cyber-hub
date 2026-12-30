import contextlib
import io
import json
import os
import tempfile
import unittest

import acoperire_plecare as ap

S1, S2, S3 = "a" * 64, "b" * 64, "c" * 64


class TestAcoperire(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.plecare = os.path.join(self.d, "PLECARE.tsv")
        with open(self.plecare, "w", encoding="utf-8") as f:
            f.write("nr\tparte\traft\trol\tfisier_pe_TUF\toctetii\tsha256\tfata_de_LISTA\n")
            f.write(f"1\tA\tunu\tinvatare\tx\t1\t{S1}\tok\n")
            f.write(f"1i\tA\tunu\tinsotitor\tx\t1\t{'d' * 64}\tok\n")
            f.write(f"2\tB\tdoi\tinvatare\tx\t1\t{S2}\tok\n")
            f.write(f"3\tC\ttrei\tinvatare\tx\t1\t{S3}\tok\n")

    def rezumat(self, randuri):
        cale = os.path.join(self.d, f"r{len(os.listdir(self.d))}.json")
        with open(cale, "w", encoding="utf-8") as f:
            json.dump({"plan": {"nume": "plan_x.json"}, "randuri": randuri}, f)
        return cale

    def ruleaza(self, rez):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            cod = ap.main(["--plecare", self.plecare] + sum((["--rezumat", r] for r in rez), []))
        return cod, out.getvalue()

    def test_toate_romana_verificate_zero(self):
        r = self.rezumat([{"examen": "R4", "raft": "unu", "sha256_raft": S1, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"},
                          {"examen": "R4", "raft": "doi", "sha256_raft": S2, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"}])
        cod, out = self.ruleaza([r])
        self.assertEqual(cod, 0)
        self.assertIn("română (A+B) 2 / 2 verificate, atinse 0", out)
        self.assertNotIn("insotitor", out)

    def test_dupa_suma_nu_dupa_nume(self):
        r = self.rezumat([{"examen": "R4", "raft": "unu", "sha256_raft": "e" * 64, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"},
                          {"examen": "R4", "raft": "alt-nume", "sha256_raft": S2, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"}])
        cod, out = self.ruleaza([r])
        self.assertEqual(cod, 1)
        self.assertIn("1 / 2 verificate", out)

    def test_atins_si_lipsa(self):
        r = self.rezumat([{"examen": "R4", "raft": "unu", "sha256_raft": S1, "itemi_atinsi": 2, "verdict": "PESTE AȘTEPTARE"},
                          {"examen": "R4", "raft": "doi", "sha256_raft": S2, "verdict": "LIPSĂ"},
                          {"examen": "CM-1", "raft": "doi", "sha256_raft": S2, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"}])
        cod, out = self.ruleaza([r])
        self.assertEqual(cod, 1)
        self.assertIn("1 / 2 verificate, atinse 1", out)

    def test_engleza_nu_cere(self):
        r = self.rezumat([{"examen": "R4", "raft": "unu", "sha256_raft": S1, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"},
                          {"examen": "R4", "raft": "doi", "sha256_raft": S2, "itemi_atinsi": 0, "verdict": "ÎN AȘTEPTARE"}])
        cod, out = self.ruleaza([r])
        self.assertEqual(cod, 0)
        self.assertIn("engleză (C) 1 în afara examenului", out)


if __name__ == "__main__":
    unittest.main()
