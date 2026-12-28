"""Testele lui scurgeri_raft.py (doar Python standard).   python3 -m unittest test_scurgeri_raft

Textele de aici sunt inventate în test (propoziții de umplutură), nu itemi adevărați."""

from __future__ import annotations

import bz2
import json
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))
import scurgeri_raft as sr  # noqa: E402

CM_DOSAR = AICI.parent / "conversatie-mica" / "program"

LUNG_A = "Pisica vecinului doarme toată ziua pe acoperișul magaziei de lemne din curte."
LUNG_B = "Trenul de dimineață pleacă din gară la șapte fără un sfert, dacă nu plouă."
COMUN = "Mulțumesc frumos pentru răspuns, a fost de mare ajutor pentru mine."


def jl(cale: Path, randuri: list) -> Path:
    cale.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in randuri), encoding="utf-8")
    return cale


class T(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.cm = jl(self.d / "itemi_cm.jsonl", [
            {"id": "cm1", "prompt": "Întrebare: " + LUNG_A + "\nRăspuns:", "raspuns": " " + COMUN},
            {"id": "cm2", "prompt": "Întrebare: " + LUNG_B + "\nRăspuns:", "raspuns": " " + COMUN},
            {"id": "cm3", "prompt": "Întrebare: Altceva cu totul, fără legătură cu restul.\nRăspuns:", "raspuns": " " + COMUN},
        ])
        self.raft = jl(self.d / "raft.jsonl", [
            {"id": "r1", "text": "Un text oarecare. " + LUNG_A.upper().replace("Ș", "Ş") + " Și altceva."},
            {"id": "r2", "text": "Doar formula: " + COMUN},
            {"id": "r3", "titlu": "nimic", "corp": ["paragraf curat", {"x": "tot curat"}]},
        ])

    def tearDown(self):
        self.tmp.cleanup()

    def ruleaza(self, *arg) -> tuple[int, dict]:
        iesire = self.d / f"o{len(list(self.d.iterdir()))}.json"
        cod = sr.main([*arg, "--iesire", str(iesire)])
        return cod, (json.loads(iesire.read_text(encoding="utf-8")) if cod == 0 else {})

    def test_cm_caractere50(self):
        ids = self.d / "scoase.txt"
        cod, r = self.ruleaza("--examen", str(self.cm), "--fel", "cm", "--metoda", "caractere50",
                              "--raft", str(self.raft), "--ids-scoase", str(ids))
        self.assertEqual(cod, 0)
        self.assertEqual(r["inregistrari"], 3)
        self.assertEqual(r["inregistrari_atinse"], 1)  # r1 (litere mari + sedilă: tot găsit); r2 = formulă comună
        self.assertEqual(r["ids_itemi_atinsi"], ["cm1"])
        self.assertGreater(r["bucati_comune"], 0)
        self.assertEqual([x for x in ids.read_text(encoding="utf-8").splitlines() if not x.startswith("#")], ["r1"])
        self.assertNotIn("Pisica", json.dumps(r, ensure_ascii=False))

    @unittest.skipUnless((CM_DOSAR / "scoate_din_set.py").is_file(), "fără conversatie-mica/program")
    def test_la_fel_ca_scoate_din_set(self):
        sys.path.insert(0, str(CM_DOSAR))
        import scoate_din_set as sds

        ids_v, num_v = self.d / "v.txt", self.d / "v.json"
        self.assertEqual(sds.main(["--itemi", str(self.cm), "--set", str(self.raft), "--ids-scoase", str(ids_v),
                                   "--numaratori", str(num_v)]), 0)
        ids_n = self.d / "n.txt"
        cod, r = self.ruleaza("--examen", str(self.cm), "--fel", "cm", "--metoda", "caractere50",
                              "--raft", str(self.raft), "--ids-scoase", str(ids_n))
        vechi = json.loads(num_v.read_text(encoding="utf-8"))
        self.assertEqual((vechi["bucati_proprii"], vechi["bucati_comune"], vechi["scoase"]),
                         (r["bucati_proprii"], r["bucati_comune"], r["inregistrari_atinse"]))
        f = lambda p: [x for x in p.read_text(encoding="utf-8").splitlines() if not x.startswith("#")]  # noqa: E731
        self.assertEqual(f(ids_v), f(ids_n))

    def test_lista_cuvinte6(self):
        lista = self.d / "lista-adrian-01.txt"
        lista.write_text("# lista de probă\n01 S Bună ziua, ce mai faci azi?\n02 C Cât fac doi plus trei?\n"
                         "03 F " + LUNG_B + "\n", encoding="utf-8")
        raft = jl(self.d / "carti.jsonl", [
            {"id": "c1", "text": "El a întrebat: cât fac DOI plus trei? Nimeni n-a răspuns."},  # 02, scurtă, întreagă
            {"id": "c2", "text": "Pleacă din gară la șapte fără un sfert, spunea mama."},  # 6 cuvinte din 03
            {"id": "c3", "text": "Bună ziua tuturor, ce zi frumoasă."},  # doar o parte din 01: nu
        ])
        cod, r = self.ruleaza("--examen", str(lista), "--fel", "lista", "--metoda", "cuvinte6", "--raft", str(raft))
        self.assertEqual(cod, 0)
        self.assertEqual(r["prag_comuna"], 0)
        self.assertEqual(r["inregistrari_atinse"], 2)
        self.assertEqual(r["ids_itemi_atinsi"], ["02", "03"])

    def test_lista_in_alta_forma_refuz(self):
        lista = self.d / "lista.txt"
        lista.write_text("1 S Bună\n", encoding="utf-8")
        cod, _ = self.ruleaza("--examen", str(lista), "--fel", "lista", "--metoda", "cuvinte6", "--raft", str(self.raft))
        self.assertEqual(cod, 2)

    def test_txt_cu_separator_si_bz2(self):
        txt = self.d / "amestec.txt.bz2"
        with bz2.open(txt, "wt", encoding="utf-8") as f:
            f.write("primul document curat\n<|endoftext|>\nal doilea " + LUNG_B + "\n<|endoftext|>\nal treilea curat")
        ids = self.d / "s.txt"
        cod, r = self.ruleaza("--examen", str(self.cm), "--fel", "cm", "--metoda", "caractere50",
                              "--raft", str(txt), "--ids-scoase", str(ids))
        self.assertEqual((r["inregistrari"], r["inregistrari_atinse"]), (3, 1))
        self.assertIn("amestec.txt.bz2:doc2", ids.read_text(encoding="utf-8"))

    def test_text_si_mai_multe_rafturi(self):
        proba = jl(self.d / "proba.jsonl", [{"id": "p1", "text": LUNG_A}, {"id": "p2", "text": LUNG_B}])
        alt = jl(self.d / "alt.jsonl", [{"id": "a1", "text": LUNG_B}])
        cod, r = self.ruleaza("--examen", str(proba), "--fel", "text", "--metoda", "caractere50",
                              "--raft", str(self.raft), "--raft", str(alt))
        self.assertEqual((r["inregistrari"], r["itemi_atinsi"]), (4, 2))

    def test_nu_scrie_peste_si_id_dublat(self):
        iesire = self.d / "x.json"
        iesire.write_text("{}", encoding="utf-8")
        self.assertEqual(sr.main(["--examen", str(self.cm), "--fel", "cm", "--metoda", "caractere50",
                                  "--raft", str(self.raft), "--iesire", str(iesire)]), 2)
        dublat = jl(self.d / "d.jsonl", [{"id": "a", "text": "x"}, {"id": "a", "text": "y"}])
        cod, _ = self.ruleaza("--examen", str(dublat), "--fel", "text", "--metoda", "caractere50", "--raft", str(self.raft))
        self.assertEqual(cod, 2)

    def test_normalizarea_ca_r4(self):
        self.assertEqual(sr.normal("ŞTIINŢĂ  \n și"), "știință și")
        self.assertEqual(sr.cuvinte("Ştiinţa, s\u0326i 2025!"), ["știința", "și", "2025"])

    def test_r4_pe_grupuri(self):
        """Variantele aceluiași grup nu fac din enunț o formulă comună; instrucțiunea din 3 grupuri da; pasajul o dată."""
        instr = "Scrieți pe foaia de examen litera corespunzătoare răspunsului corect."
        pas = "Era o dimineață liniștită de toamnă, iar frunzele ruginii acopereau aleea din parcul orașului."
        rand = []
        for g, enunt in (("g1", LUNG_A), ("g2", LUNG_B), ("g3", "Câte laturi are un pătrat desenat pe tablă?")):
            for k, v in enumerate(("unu", "doi", "trei", "patru")):
                pr = (f"Text: {pas}\nÎntrebare: " if g != "g3" else "Întrebare: ") + instr + " " + enunt + "\nRăspuns:"
                rand.append({"id": f"{g}-v{k}", "grup": g, "conditie": "alegere", "prompt": pr, "raspuns": " " + v})
        rand.append({"id": "b1-sI-doc", "grup": "b1-sI", "conditie": "biti", "prompt": "x", "raspuns": COMUN})
        ex = jl(self.d / "itemi_r4.jsonl", rand)
        unit = sr.unitati_r4([json.loads(x) for x in ex.read_text(encoding="utf-8").splitlines()])
        self.assertEqual([u for u, _ in unit], ["g1", "g2", "g3", "b1-sI", "g1#pasaj"])
        raft = jl(self.d / "dezbateri.jsonl", [
            {"id": "e1", "text": "Domnule președinte, " + instr + " Mulțumesc."},  # doar formula comună: nu
            {"id": "e2", "text": "Citez: " + LUNG_A},  # enunțul g1
            {"id": "e3", "text": "Ieri: " + pas},  # pasajul, o singură dată
        ])
        ids = self.d / "r4s.txt"
        cod, r = self.ruleaza("--examen", str(ex), "--fel", "r4", "--metoda", "caractere50", "--raft", str(raft),
                              "--ids-scoase", str(ids))
        self.assertEqual(cod, 0)
        self.assertEqual(r["examen"]["itemi"], 5)
        self.assertEqual(r["ids_itemi_atinsi"], ["g1", "g1#pasaj"])
        self.assertEqual([x for x in ids.read_text(encoding="utf-8").splitlines() if not x.startswith("#")],
                         ["e2", "e3"])

    def test_scurte_ca_inainte(self):
        """sr-1.1 caută întrebările scurte pe lungimi; rezultatul = căutarea veche, una câte una (sr-1.0)."""
        import random
        rnd = random.Random(20261228)
        voc = ["ana", "are", "mere", "cât", "fac", "doi", "trei", "unde", "este", "gara", "azi", "ce"]
        prop = {}
        for n in range(40):
            k = rnd.randint(1, 8)
            prop[tuple(rnd.choice(voc) for _ in range(k)) if k < 6 else
                 tuple(rnd.choice(voc) for _ in range(6))] = {f"i{n}"}
        for _ in range(30):
            text = " ".join(rnd.choice(voc) for _ in range(rnd.randint(0, 60)))
            vechi = set()
            c = sr.cuvinte(text)
            for i in range(len(c) - 5):
                vechi |= prop.get(tuple(c[i:i + 6]), set())
            for b in (b for b in prop if len(b) < 6):
                if any(tuple(c[i:i + len(b)]) == b for i in range(len(c) - len(b) + 1)):
                    vechi |= prop[b]
            self.assertEqual(sr.potriviri([text], prop, "cuvinte6"), vechi)


if __name__ == "__main__":
    unittest.main()
