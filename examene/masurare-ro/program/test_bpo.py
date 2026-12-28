"""Testele uneltelor bpo.py și compara_bpo.py.

    python -m unittest test_bpo        (din dosarul `program/`)

Testele cu PyTorch / transformers se sar dacă pachetele lipsesc (pe workstation sunt). Modelul-jucărie e făcut aici,
cu greutăți la întâmplare (sămânță fixă): un GPT-Neo cu 2 straturi (unul „global”, unul „local”) și un tokenizer
BPE pe octeți învățat pe câteva propoziții scrise în test. Nimic nu se descarcă. Dacă variabila `BPO_TOKENIZER_REAL`
arată spre un dosar cu tokenizerul unui model adevărat, se probează și el (separatorul și întoarcerea exactă).
"""

from __future__ import annotations

import json
import math
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

AICI = Path(__file__).resolve().parent
sys.path.insert(0, str(AICI))

import bpo  # noqa: E402
import compara_bpo  # noqa: E402

try:
    import torch  # noqa: F401
    import transformers  # noqa: F401
    import tokenizers  # noqa: F401
    ARE_TORCH = True
except ImportError:
    ARE_TORCH = False

PROPOZITII = [
    "Știința și țara noastră sunt frumoase.",
    "Ana are mere, iar Ion are pere.",
    "În anul 2025 s-au publicat multe legi noi.",
    "Curtea a respins excepția de neconstituționalitate.",
    "Ședința a început la ora zece și s-a terminat târziu.",
]


def scrie_jsonl(cale: Path, randuri: list[dict]) -> None:
    cale.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in randuri), encoding="utf-8")


class TestText(unittest.TestCase):
    def test_sedila_la_virgula(self):
        self.assertEqual(bpo.normalizeaza("ştiinţă ŞŢ", "virgula"), "știință ȘȚ")

    def test_virgula_la_sedila(self):
        self.assertEqual(bpo.normalizeaza("știință ȘȚ", "sedila"), "ştiinţă ŞŢ")

    def test_nfc_compune_virgula_combinata(self):
        self.assertEqual(bpo.normalizeaza("s\u0326i t\u0326", "virgula"), "și ț")
        self.assertEqual(bpo.normalizeaza("s\u0327i", "virgula"), "și")  # s + sedilă combinată → ş → ș

    def test_aceiasi_octeti_in_ambele_forme(self):
        t = "Şi ţara, şi Ştefan: ș ț Ș Ț ă â î"
        self.assertEqual(len(bpo.normalizeaza(t, "virgula").encode()), len(bpo.normalizeaza(t, "sedila").encode()))

    def test_restul_neschimbat(self):
        t = "  Ana\tare „mere” — 12,5 %\n\nș"
        self.assertEqual(bpo.normalizeaza(t, "virgula"), t)

    def test_forma_necunoscuta(self):
        with self.assertRaises(bpo.Refuz):
            bpo.normalizeaza("a", "alta")

    def test_documente_refuzuri(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "d.jsonl"
            for rau in ([{"id": "a", "text": "x"}, {"id": "a", "text": "y"}],
                        [{"id": "a", "text": ""}],
                        [{"id": "a"}],
                        [{"id": "a", "text": "un <|endoftext|> aici"}],
                        []):
                scrie_jsonl(f, rau)
                with self.assertRaises(bpo.Refuz, msg=str(rau)):
                    bpo.citeste_documente(f)
            scrie_jsonl(f, [{"id": "a", "text": "x", "data": "2025-01-01"}, {"id": "b", "text": "y"}])
            self.assertEqual([x["id"] for x in bpo.citeste_documente(f)], ["a", "b"])


def rand(id_, biti, octeti):
    return {"id": id_, "biti": biti, "octeti": octeti}


class TestCompara(unittest.TestCase):
    def setUp(self):
        import random
        r = random.Random(7)
        self.o = [r.randint(2000, 4000) for _ in range(250)]  # 250 de documente, ~750.000 de octeți
        self.b = [rand(f"d{i}", o * 1.5 * (1 + r.uniform(-0.05, 0.05)), o) for i, o in enumerate(self.o)]

    def a_ori(self, factor, zgomot=0.0, samanta=3):
        import random
        r = random.Random(samanta)
        return [rand(x["id"], x["biti"] * factor * (1 + r.uniform(-zgomot, zgomot)), x["octeti"]) for x in self.b]

    def test_identic_la_fel(self):
        r = compara_bpo.compara(self.b, self.b)
        self.assertEqual(r["delta"], 0.0)
        self.assertEqual(r["verdict"], "LA FEL")
        self.assertTrue(r["valabil"])

    def test_peste(self):
        r = compara_bpo.compara(self.a_ori(0.95, 0.02), self.b)
        self.assertEqual(r["verdict"], "PESTE")
        self.assertLess(r["interval_95"][1], 0)

    def test_sub(self):
        self.assertEqual(compara_bpo.compara(self.a_ori(1.05, 0.02), self.b)["verdict"], "SUB")

    def test_sub_un_procent_e_la_fel(self):
        r = compara_bpo.compara(self.a_ori(0.995), self.b)  # 0,5 %: intervalul e sub 0, dar |Δ| < 1 %
        self.assertLess(r["interval_95"][1], 0)
        self.assertEqual(r["verdict"], "LA FEL")

    def test_zgomot_mare_e_la_fel(self):
        r = compara_bpo.compara(self.a_ori(0.98, 0.9), self.b)
        self.assertLess(r["interval_95"][0], 0)
        self.assertGreater(r["interval_95"][1], 0)
        self.assertEqual(r["verdict"], "LA FEL")

    def test_determinist(self):
        a = self.a_ori(0.97, 0.1)
        self.assertEqual(compara_bpo.compara(a, self.b), compara_bpo.compara(a, self.b))

    def test_putine_documente_doar_se_scrie(self):
        r = compara_bpo.compara(self.a_ori(0.9)[:150], self.b[:150])
        self.assertEqual(r["verdict"], "DOAR SE SCRIE")
        self.assertEqual(r["verdict_daca_ar_fi_valabil"], "PESTE")

    def test_octeti_diferiti_refuz(self):
        a = self.a_ori(1.0)
        a[3] = rand(a[3]["id"], a[3]["biti"], a[3]["octeti"] + 1)
        with self.assertRaises(compara_bpo.Refuz):
            compara_bpo.compara(a, self.b)

    def test_ordine_diferita_refuz(self):
        with self.assertRaises(compara_bpo.Refuz):
            compara_bpo.compara(list(reversed(self.b)), self.b)

    def test_percentila_ca_numpy(self):
        v = [float(x) for x in range(1, 11)]
        self.assertAlmostEqual(compara_bpo.percentila(v, 0.025), 1.225)
        self.assertAlmostEqual(compara_bpo.percentila(v, 0.975), 9.775)

    def test_linia_de_comanda_si_refuzul_ferestrei(self):
        with tempfile.TemporaryDirectory() as d:
            fa, fb = Path(d) / "a.jsonl", Path(d) / "b.jsonl"
            scrie_jsonl(fa, self.a_ori(0.95))
            scrie_jsonl(fb, self.b)
            meta = {"setari": {"fereastra": 512, "forma": "virgula"}, "documente": {"sha256": "x"}, "model": {}}
            Path(str(fa) + ".meta.json").write_text(json.dumps(meta), encoding="utf-8")
            meta["setari"]["fereastra"] = 1024
            Path(str(fb) + ".meta.json").write_text(json.dumps(meta), encoding="utf-8")
            self.assertEqual(compara_bpo.main(["--a", str(fa), "--b", str(fb)]), 1)
            iesire = Path(d) / "r.json"
            self.assertEqual(compara_bpo.main(["--a", str(fa), "--b", str(fb), "--informativ",
                                               "--iesire", str(iesire)]), 0)
            self.assertTrue(json.loads(iesire.read_text(encoding="utf-8"))["verdict"].startswith("INFORMATIV"))
            self.assertEqual(compara_bpo.main(["--a", str(fa), "--b", str(fb), "--informativ",
                                               "--iesire", str(iesire)]), 1)  # nu scrie peste

    def test_biti_nefiniti_refuz(self):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "a.jsonl"
            f.write_text('{"id": "a", "biti": NaN, "octeti": 3}\n', encoding="utf-8")
            with self.assertRaises(compara_bpo.Refuz):
                compara_bpo.citeste(f)


def model_jucarie(dosar: Path, fereastra_locala: int = 4, pozitii: int = 64) -> None:
    """GPT-Neo cu 2 straturi și tokenizer BPE pe octeți, salvate în `dosar` (ca un model de pe Hugging Face)."""
    import torch
    from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers
    from transformers import GPTNeoConfig, GPTNeoForCausalLM, PreTrainedTokenizerFast

    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    t.decoder = decoders.ByteLevel()
    t.train_from_iterator(PROPOZITII * 3, trainers.BpeTrainer(
        vocab_size=300, special_tokens=["<|endoftext|>"], initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
    tok = PreTrainedTokenizerFast(tokenizer_object=t, eos_token="<|endoftext|>", bos_token="<|endoftext|>",
                                  unk_token="<|endoftext|>")
    tok.save_pretrained(dosar)
    torch.manual_seed(1228)
    cfg = GPTNeoConfig(vocab_size=len(tok), hidden_size=32, num_layers=2, num_heads=4,
                       attention_types=[[["global", "local"], 1]], max_position_embeddings=pozitii,
                       window_size=fereastra_locala, bos_token_id=tok.eos_token_id, eos_token_id=tok.eos_token_id)
    GPTNeoForCausalLM(cfg).eval().save_pretrained(dosar)


@unittest.skipUnless(ARE_TORCH, "fără PyTorch / transformers")
class TestModel(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.dosar = Path(cls.tmp.name) / "jucarie"
        model_jucarie(cls.dosar)
        cls.model = bpo.ModelHF(cls.dosar)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def biti_direct(self, simboluri, fereastra):
        """Același lucru, scris altfel: pentru fiecare țintă j, contextul e [început ferestrei lui j, j)."""
        import torch

        sir = self.model.inceput + simboluri
        total = 0.0
        for j in range(1, len(sir)):
            s = ((j - 1) // fereastra) * fereastra
            with torch.no_grad():
                lp = torch.log_softmax(self.model.logits(sir[s:j])[-1].double(), dim=-1)
            total -= lp[sir[j]].item() / math.log(2)
        return total

    def test_uniform_da_log2_v(self):
        import torch

        v = 50
        for w in (1, 3, 7, 100):
            biti, n = bpo.biti_document(lambda x: torch.zeros(len(x), v), [0], list(range(1, 20)), w)
            self.assertEqual(n, 19)
            self.assertAlmostEqual(biti, 19 * math.log2(v), places=4)  # float32

    def test_separatorul_nu_se_noteaza(self):
        import torch

        v = 8
        def logits(x):  # probabilitate aproape 1 pe simbolul 5, oriunde
            out = torch.full((len(x), v), -30.0)
            out[:, 5] = 30.0
            return out
        biti, n = bpo.biti_document(logits, [0, 0, 0], [5, 5, 5, 5], 2)
        self.assertEqual(n, 4)
        self.assertLess(biti, 1e-6)

    def test_ferestre_ca_socoteala_directa(self):
        simboluri = self.model.codifica(" ".join(PROPOZITII))
        self.assertGreater(len(simboluri), 40)
        for w in (5, 16, 64):
            biti, n = bpo.biti_document(self.model.logits, self.model.inceput, simboluri, w)
            self.assertEqual(n, len(simboluri))
            self.assertAlmostEqual(biti, self.biti_direct(simboluri, w), places=3)

    def test_fereastra_mai_mare_ajuta_sau_nu_conteaza_dar_difera(self):
        simboluri = self.model.codifica(" ".join(PROPOZITII))
        b5, _ = bpo.biti_document(self.model.logits, self.model.inceput, simboluri, 5)
        b64, _ = bpo.biti_document(self.model.logits, self.model.inceput, simboluri, 64)
        self.assertNotAlmostEqual(b5, b64, places=3)

    def test_separatorul_hf(self):
        self.assertEqual(self.model.inceput, [self.model.tok.eos_token_id])
        self.assertEqual(self.model.codifica("<|endoftext|>"), self.model.inceput)

    def test_intoarcere_exacta(self):
        for p in PROPOZITII + ["Ştiinţa cu sedilă, 2026: „ghilimele” … ✓"]:
            self.assertEqual(self.model.decodeaza(self.model.codifica(p)), p)

    def test_linia_de_comanda(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            docs = d / "docs.jsonl"
            scrie_jsonl(docs, [{"id": f"d{i}", "text": p, "data": "2025-05-01"} for i, p in enumerate(PROPOZITII)])
            sume = d / "SUME"
            sume.write_text("".join(f"{bpo.sha_fisier(f)}  {f.name}\n" for f in sorted(self.dosar.iterdir())),
                            encoding="utf-8")
            iesire = d / "o.jsonl"
            cmd = [sys.executable, "-X", "utf8", str(AICI / "bpo.py"), "--hf", str(self.dosar), "--sume", str(sume),
                   "--documente", str(docs), "--fereastra", "16", "--iesire", str(iesire), "--fire", "1"]
            r = subprocess.run(cmd, capture_output=True, text=True, env={**os.environ, "HF_HUB_OFFLINE": "1"})
            self.assertEqual(r.returncode, 0, r.stderr)
            randuri = [json.loads(x) for x in iesire.read_text(encoding="utf-8").splitlines()]
            self.assertEqual([x["id"] for x in randuri], [f"d{i}" for i in range(len(PROPOZITII))])
            self.assertEqual([x["octeti"] for x in randuri], [len(p.encode()) for p in PROPOZITII])
            meta = json.loads(Path(str(iesire) + ".meta.json").read_text(encoding="utf-8"))
            self.assertEqual(meta["documente"]["cate"], len(PROPOZITII))
            self.assertIn("model.safetensors", meta["model"])
            self.assertAlmostEqual(meta["total"]["bpo"], sum(x["biti"] for x in randuri) /
                                   sum(x["octeti"] for x in randuri), places=5)
            self.assertNotIn("Ana", iesire.read_text(encoding="utf-8"))  # nimic din text în ieșire
            r2 = subprocess.run(cmd, capture_output=True, text=True)  # a doua oară: nu scrie peste
            self.assertEqual(r2.returncode, 1)
            # aceleași cifre la a doua rulare, în alt fișier (determinist)
            iesire2 = d / "o2.jsonl"
            cmd2 = cmd[:-4] + ["--iesire", str(iesire2), "--fire", "1"]
            self.assertEqual(subprocess.run(cmd2, capture_output=True, text=True).returncode, 0)
            self.assertEqual(iesire.read_bytes(), iesire2.read_bytes())
            # suma greșită → refuz
            sume.write_text("0" * 64 + "  config.json\n", encoding="utf-8")
            cmd3 = cmd[:-4] + ["--iesire", str(d / "o3.jsonl"), "--fire", "1"]
            r3 = subprocess.run(cmd3, capture_output=True, text=True)
            self.assertEqual(r3.returncode, 1)
            self.assertIn("suma", r3.stderr)

    def test_fereastra_peste_context_refuz(self):
        with self.assertRaises(bpo.Refuz):
            bpo.noteaza(self.model, [{"id": "a", "text": "Ana"}], 65, "virgula")

    def test_document_lung_peste_context(self):
        text = " ".join(PROPOZITII * 6)  # mai multe simboluri decât cele 64 de poziții ale jucăriei
        rand = bpo.noteaza(self.model, [{"id": "a", "text": text}], 64, "virgula")[0]
        self.assertGreater(rand["simboluri"], 64)
        self.assertTrue(math.isfinite(rand["biti"]))

    def test_forma_schimba_bitii_nu_octetii(self):
        docs = [{"id": "a", "text": "Ştiinţa şi ţara"}]
        v = bpo.noteaza(self.model, docs, 16, "virgula")[0]
        s = bpo.noteaza(self.model, docs, 16, "sedila")[0]
        self.assertEqual(v["octeti"], s["octeti"])

    def test_tokenizer_nefidel_refuz(self):
        class Strica:
            context, inceput = 64, [0]
            def codifica(self, t): return [1, 2]
            def decodeaza(self, s): return "altceva"
            def logits(self, x): raise AssertionError("nu trebuia notat nimic")
        with self.assertRaises(bpo.Refuz):
            bpo.noteaza(Strica(), [{"id": "a", "text": "Ana"}], 16, "virgula")

    def test_adaptorul_kronos(self):
        """ModelKronos pe un obiect cu forma unui model Kronos (tok.codifica / decodeaza, retea(x, None), setari)."""
        hf = self.model

        class Tok:
            def codifica(self, t): return hf.codifica(t)
            def decodeaza(self, s): return hf.decodeaza(s)

        class Retea:
            def eval(self): pass
            def __call__(self, x, m):
                assert m is None
                return hf.retea(input_ids=x).logits

        class Fals:
            tok, retea, setari, dispozitiv = Tok(), Retea(), {"context": 64}, "cpu"
            def _are_pozitii(self): return False

        k = bpo.ModelKronos("nu-exista.pt", "x", model=Fals())
        self.assertEqual(k.inceput, hf.codifica("<|endoftext|>"))
        docs = [{"id": "a", "text": " ".join(PROPOZITII)}]
        self.assertEqual(bpo.noteaza(k, docs, 16, "virgula"), bpo.noteaza(hf, docs, 16, "virgula"))

        class CuPozitii(Fals):
            def _are_pozitii(self): return True
        with self.assertRaises(bpo.Refuz):
            bpo.ModelKronos("nu-exista.pt", "x", model=CuPozitii())


@unittest.skipUnless(ARE_TORCH and os.environ.get("BPO_REPO_KRONOS"), "fără BPO_REPO_KRONOS")
class TestKronosAdevarat(unittest.TestCase):
    """Cu repo-ul Kronos (BPO_REPO_KRONOS = rădăcina lui): un ModelGPT-jucărie adevărat, salvat și încărcat cu
    `unelte.masura_deoparte.incarca`; biții lui bpo.py = `biti_pentru(<|endoftext|> + text)` − log2 V (aceleași
    ferestre, fără „primul simbol uniform”)."""

    def test_ca_biti_pentru(self):
        radacina = Path(os.environ["BPO_REPO_KRONOS"]).resolve()
        sys.path.insert(0, str(radacina))
        from module.model_gpt import ModelGPT
        from module.tokenizer_bpe import antreneaza_bpe

        m = ModelGPT(n_straturi=2, n_capete=2, n_emb=32, context=32, tokenizer="bpe", dispozitiv="cpu")
        m.tok = antreneaza_bpe(" ".join(PROPOZITII) * 20, 300)
        m._construieste()
        with tempfile.TemporaryDirectory() as d:
            f = m.salveaza(str(Path(d) / "jucarie_kronos"))
            vechi = Path.cwd()
            os.chdir(radacina)
            try:
                k = bpo.ModelKronos(f, "module.model_gpt:ModelGPT")
            finally:
                os.chdir(vechi)
            text = " ".join(PROPOZITII * 3)
            r = bpo.noteaza(k, [{"id": "a", "text": text}], 32, "virgula")[0]
            asteptat = k.model.biti_pentru(bpo.SEPARATOR + bpo.normalizeaza(text)) - math.log2(k.model._marime_vocabular())
            self.assertAlmostEqual(r["biti"], asteptat, places=3)
            self.assertEqual(r["simboluri"], len(k.codifica(bpo.normalizeaza(text))))


@unittest.skipUnless(ARE_TORCH and os.environ.get("BPO_TOKENIZER_REAL"), "fără BPO_TOKENIZER_REAL")
class TestTokenizerReal(unittest.TestCase):
    def test_separator_si_intoarcere(self):
        from transformers import AutoTokenizer

        tok = AutoTokenizer.from_pretrained(os.environ["BPO_TOKENIZER_REAL"], local_files_only=True)
        self.assertIsNotNone(tok.eos_token_id)
        self.assertEqual(tok("<|endoftext|>", add_special_tokens=False)["input_ids"], [tok.eos_token_id])
        for p in PROPOZITII + ["Ştiinţa cu sedilă, 2026: „ghilimele” … ✓ \t\n  spații"]:
            ids = tok(p, add_special_tokens=False)["input_ids"]
            self.assertEqual(tok.decode(ids, clean_up_tokenization_spaces=False), p)


if __name__ == "__main__":
    unittest.main()
