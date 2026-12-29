"""Testele pentru aduce_a.py și construieste_a.py (doar biblioteca standard; un site inventat pe 127.0.0.1).

    python -m unittest test_a        (din dosarul `aducere/`)

Paginile de probă sunt inventate și **nu seamănă cu site-ul adevărat** (forma lui nu se știe încă): textul lor e
„cuvânt cuvânt …”, ca să nu intre nimic scris de un program în vreun text de măsurare.
"""

from __future__ import annotations

import contextlib
import http.server
import io
import json
import tempfile
import threading
import unittest
from datetime import date
from pathlib import Path

import aduce_a
import construieste_a

ZILE = ["2024-03-11", "2024-07-19", "2024-11-28", "2024-12-16", "2025-01-20"]
LUNI = {1: "ianuarie", 3: "martie", 7: "iulie", 11: "noiembrie", 12: "decembrie"}


def text_de(n_cuvinte: int) -> str:
    return " ".join(["cuvânt"] * n_cuvinte)


def pagina(zi: str, legate: list[str], titlu_gresit: bool = False) -> bytes:
    d = date.fromisoformat(zi)
    td = date(d.year, d.month, d.day + 1) if titlu_gresit else d
    leg = "".join(f'<a href="/doceo/document/CRE-10-{z}_RO.html">zi</a>' for z in legate)
    blocuri = [
        ("RO", 300), ("EN", 300), ("RO", 20), ("RO", 400), (None, 300), ("RO", 5000), ("FR", 200), ("RO", 250),
    ]
    corp = []
    for limba, n in blocuri:
        semn = f"({limba}) " if limba else ""
        corp.append(f'<div class="interv"><p class="vorb">Numele Vorbitorului</p>'
                    f'<p>{semn}{text_de(n)}</p><p class="proc">(Ședința a fost suspendată)</p></div>')
    return (f"<html><head><title>Stenograma dezbaterilor - Joi, {td.day} {LUNI[td.month]} {td.year}</title>"
            f"<script>var x='(RO) nu e text';</script></head><body>{leg}"
            f'<a href="/legal-notice/ro">Aviz juridic</a><a href="https://alt.example/x">afară</a>'
            f"{''.join(corp)}<p>© Uniunea Europeană, sursa: Parlamentul European. Reproducerea este autorizată.</p>"
            f"</body></html>").encode("utf-8")


class Site:
    def __init__(self, robots: bytes | None = b"User-agent: *\nAllow: /\n", robots_cod: int = 200,
                 redirect_alt: bool = False, titlu_gresit: set[str] = frozenset()):
        cereri = self.cereri = []
        legaturi = {"2024-07-19": ["2024-03-11", "2024-11-28"], "2024-11-28": ["2024-12-16", "2024-07-19"],
                    "2024-12-16": ["2025-01-20"], "2025-01-20": []}

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                cereri.append(self.path)
                if self.path == "/robots.txt":
                    if robots is None or robots_cod != 200:
                        self.send_error(robots_cod)
                        return
                    self._trimite(robots, "text/plain")
                    return
                if redirect_alt:
                    self.send_response(302)
                    self.send_header("Location", "https://alt.example/pagina")
                    self.end_headers()
                    return
                for z in ZILE:
                    if self.path == f"/doceo/document/CRE-10-{z}_RO.html":
                        self._trimite(pagina(z, legaturi.get(z, []), z in titlu_gresit), "text/html; charset=utf-8")
                        return
                self.send_error(404)

            def _trimite(self, b, fel):
                self.send_response(200)
                self.send_header("Content-Type", fel)
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.baza = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def gata(self):
        self.srv.shutdown()
        self.srv.server_close()


def ruleaza(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            cod = aduce_a.main(argv + ["--pauza", "0"])
        except SystemExit as e:
            cod = e.code
    return cod, out.getvalue()


class Rapid(unittest.TestCase):
    """Pauza minimă de 2 s e pusă în cod; în teste o scurtăm din afară (PAUZA_MINIMA = 0) — codul nu are opțiune pentru asta."""

    def setUp(self):
        self._p = aduce_a.PAUZA_MINIMA
        aduce_a.PAUZA_MINIMA = 0.0
        self.tmp = tempfile.TemporaryDirectory()
        self.dest = Path(self.tmp.name) / "d"

    def tearDown(self):
        aduce_a.PAUZA_MINIMA = self._p
        self.tmp.cleanup()


class TestRobots(Rapid):
    def test_robots_404_opreste(self):
        s = Site(robots=None, robots_cod=404)
        try:
            cod, _ = ruleaza(["--dest", str(self.dest), "--harta", "--date", "2024-11-28", "--baza", s.baza])
        finally:
            s.gata()
        self.assertIn("OPRIT", str(cod))
        self.assertEqual(s.cereri, ["/robots.txt"])

    def test_content_signal_ai_train_no_opreste(self):
        s = Site(robots=b"User-agent: *\nContent-Signal: search=yes, ai-train=no\nAllow: /\n")
        try:
            cod, _ = ruleaza(["--dest", str(self.dest), "--aduce", "--date", "2024-11-28", "--baza", s.baza])
        finally:
            s.gata()
        self.assertIn("ai-train=no", str(cod))
        self.assertEqual(s.cereri, ["/robots.txt"])

    def test_disallow_nu_cere(self):
        s = Site(robots=b"User-agent: *\nDisallow: /doceo/\n")
        try:
            cod, _ = ruleaza(["--dest", str(self.dest), "--aduce", "--date", "2024-11-28", "--baza", s.baza])
        finally:
            s.gata()
        self.assertEqual(cod, 0)
        self.assertEqual(s.cereri, ["/robots.txt"])
        man = json.loads((self.dest / aduce_a.MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(man["fisiere"], [])

    def test_disallow_pentru_numele_programului(self):
        s = Site(robots=b"User-agent: Kronos-examene-masurare-A\nDisallow: /\n\nUser-agent: *\nAllow: /\n")
        try:
            ruleaza(["--dest", str(self.dest), "--aduce", "--date", "2024-11-28", "--baza", s.baza])
        finally:
            s.gata()
        self.assertEqual(s.cereri, ["/robots.txt"])


class TestPaze(Rapid):
    def test_redirectionare_spre_alta_gazda_refuzata(self):
        s = Site(redirect_alt=True)
        try:
            cod, _ = ruleaza(["--dest", str(self.dest), "--aduce", "--date", "2024-11-28", "--baza", s.baza])
        finally:
            s.gata()
        man = json.loads((self.dest / aduce_a.MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual(man["fisiere"], [])
        self.assertIn("refuzată", man["incercari"][0]["stare"])

    def test_adresa_in_afara_refuzata(self):
        c = aduce_a.Client("http://127.0.0.1:1", pauza=0)
        with self.assertRaises(aduce_a.AdresaInAfara):
            c.ia("http://127.0.0.1:1/legal-notice/ro")
        with self.assertRaises(aduce_a.RedirectionareRefuzata):
            c.ia("https://alt.example/doceo/document/CRE-10-2024-11-28_RO.html")

    def test_limita_de_viteza(self):
        timp = [0.0]
        dormit = []

        def ceas():
            return timp[0]

        def dormi(s):
            dormit.append(s)
            timp[0] += s

        site = Site()
        try:
            c = aduce_a.Client(site.baza, pauza=0, viteza_max_kb=2, ceas=ceas, dormi=dormi)
            b, _ = c.ia(f"{site.baza}/doceo/document/CRE-10-2024-11-28_RO.html")
        finally:
            site.gata()
        self.assertGreaterEqual(timp[0], len(b) / 2000.0 - 1e-6)     # media ≤ 2 kB/s

    def test_plafon_pe_pagina(self):
        site = Site()
        try:
            c = aduce_a.Client(site.baza, pauza=0, max_fisier=1000)
            with self.assertRaises(aduce_a.PreaMare):
                c.ia(f"{site.baza}/doceo/document/CRE-10-2024-11-28_RO.html")
        finally:
            site.gata()

    def test_pauza_minima_in_cod(self):
        self.assertEqual(self._p, 2.0)
        aduce_a.PAUZA_MINIMA = self._p
        self.assertEqual(aduce_a.Client("http://x", pauza=0).pauza, 2.0)


class TestHarta(Rapid):
    def test_harta_doar_numere(self):
        s = Site()
        try:
            cod, out = ruleaza(["--dest", str(self.dest), "--harta", "--date", "2024-03-11", "2024-11-28",
                                "--baza", s.baza])
        finally:
            s.gata()
        self.assertEqual(cod, 0)
        raw = (self.dest / aduce_a.HARTA).read_text(encoding="utf-8")
        h = json.loads(raw)
        self.assertNotIn("cuvânt cuvânt", raw)                  # nimic din intervenții
        self.assertNotIn("Numele Vorbitorului", raw)
        self.assertFalse((self.dest / "pagini").exists())       # nicio pagină pe disc
        p0, p1 = h["pagini"]
        self.assertIn("sărită", p0["stare"])                    # 2024-03-11 e înainte de 7 apr 2024
        self.assertEqual(p1["stare"], "citită")
        self.assertTrue(p1["data_la_fel"])
        self.assertEqual(p1["semne_limba_la_inceput_de_bloc"], {"RO": 5, "EN": 1, "FR": 1})
        self.assertEqual(p1["etichete_si_clase"]["div.interv"], 8)
        self.assertEqual(p1["zile_cre10_legate"], ["2024-07-19", "2024-12-16"])
        self.assertTrue(any("legal-notice" in u for u in p1["legaturi_aviz_juridic"]))
        self.assertEqual(p1["legaturi_alte_gazde"], {"alt.example": 1})
        self.assertTrue(any("Reproducerea" in r for r in p1["randuri_despre_drepturi"]))
        self.assertEqual(s.cereri, ["/robots.txt", "/doceo/document/CRE-10-2024-11-28_RO.html"])

    def test_harta_cel_mult_12_zile(self):
        cod, _ = ruleaza(["--dest", str(self.dest), "--harta", "--date"] + [f"2025-01-{z:02d}" for z in range(1, 14)]
                         + ["--baza", "http://127.0.0.1:1"])
        self.assertIn("OPRIT", str(cod))


class TestAduceConstruieste(Rapid):
    REGULA = {"fixat": True, "bloc": {"tag": "div", "clasa": "interv"}, "vorbitor": {"tag": "p", "clasa": "vorb"},
              "procedura": {"tag": "p", "clasa": "proc"},
              "semn_limba": {"fel": "paranteza_la_inceput", "regex": "^\\(([A-Z]{2})\\)\\s*"},
              "fara_semn_inseamna": None}

    def aduce(self, **kw):
        s = Site(**kw)
        try:
            cod, _ = ruleaza(["--dest", str(self.dest), "--aduce", "--date", "2024-07-19", "--pana", "2024-12-31",
                              "--baza", s.baza])
        finally:
            s.gata()
        return cod, s

    def regula(self, **schimb):
        r = {**self.REGULA, **schimb}
        cale = Path(self.tmp.name) / "REGULA.json"
        cale.write_text(json.dumps(r), encoding="utf-8")
        return cale

    def constr(self, regula: Path, *extra):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            try:
                return construieste_a.main(["--dest", str(self.dest), "--regula", str(regula), *extra]), out.getvalue()
            except SystemExit as e:
                return e.code, out.getvalue()

    def test_aduce_merge_pe_legaturi_si_respecta_datele(self):
        cod, s = self.aduce()
        self.assertEqual(cod, 0)
        man = json.loads((self.dest / aduce_a.MANIFEST).read_text(encoding="utf-8"))
        self.assertEqual([f["data"] for f in man["fisiere"]], ["2024-07-19", "2024-11-28", "2024-12-16"])
        self.assertNotIn("/doceo/document/CRE-10-2024-03-11_RO.html", s.cereri)    # înainte de limită
        self.assertNotIn("/doceo/document/CRE-10-2025-01-20_RO.html", s.cereri)    # după --pana
        self.assertEqual(len(s.cereri), len(set(s.cereri)))                         # fiecare o singură dată
        self.assertEqual(aduce_a.verifica(self.dest), 0)
        (self.dest / man["fisiere"][0]["fisier_local"]).write_bytes(b"stricat")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(aduce_a.verifica(self.dest), 1)

    def test_regula_nefixata_opreste(self):
        self.aduce()
        cod, _ = self.constr(Path(__file__).resolve().parent / "REGULA_A.json")
        self.assertIn("nu e fixată", str(cod))
        self.assertFalse((self.dest / "proba_a.jsonl").exists())

    def test_regula_fara_bloc_opreste(self):
        self.aduce()
        cod, _ = self.constr(self.regula(bloc={"tag": None, "clasa": None}))
        self.assertIn("bloc", str(cod))

    def test_construieste_doar_ro_fara_nume_si_procedura(self):
        self.aduce()
        cod, out = self.constr(self.regula())
        self.assertEqual(cod, 0, out)
        randuri = [json.loads(r) for r in (self.dest / "proba_a.jsonl").read_text(encoding="utf-8").splitlines()]
        rap = json.loads((self.dest / "proba_a.raport.json").read_text(encoding="utf-8"))
        n = rap["numaratori"]
        # pe zi: 8 blocuri; RO 5 (300, 20, 400, 5000, 250 de cuvinte); 20 → sub 1.000 o.; 5000 → peste 30.000 o.
        self.assertEqual(n["pagini"], 3)
        self.assertEqual(n["blocuri"], 24)
        self.assertEqual(n["limba_RO"], 15)
        self.assertEqual(n["limba_fara_semn"], 3)
        self.assertEqual(n["ro_scoase_sub_1000_octeti"], 3)
        self.assertEqual(n["ro_scoase_peste_30000_octeti"], 3)
        self.assertEqual(len(randuri), 9)
        for r in randuri:
            self.assertEqual(set(r), {"id", "text", "data", "sursa"})
            self.assertNotIn("Numele", r["text"])
            self.assertNotIn("Ședința", r["text"])
            self.assertFalse(r["text"].startswith("(RO)"))
            self.assertRegex(r["id"], r"^ep-\d{4}-\d{2}-\d{2}-\d{4}$")
            self.assertTrue(set(r["text"].split()) <= {"cuvânt"})
        self.assertIn("DOAR SE SCRIE", rap["verdict_posibil"])     # 9 documente < 200
        self.assertEqual(rap["iesire_sha256"], aduce_a.sha256((self.dest / "proba_a.jsonl").read_bytes()))
        # nu suprascrie
        cod2, _ = self.constr(self.regula())
        self.assertIn("există deja", str(cod2))

    def test_fara_semn_inseamna_ro(self):
        self.aduce()
        self.constr(self.regula(fara_semn_inseamna="RO"))
        rap = json.loads((self.dest / "proba_a.raport.json").read_text(encoding="utf-8"))
        self.assertEqual(rap["documente"], 12)                    # + cele 3 fără semn, de 300 de cuvinte

    def test_scoate_si_ordinea_determinista(self):
        self.aduce()
        self.constr(self.regula(), "--iesire", str(self.dest / "p1.jsonl"))
        r1 = json.loads((self.dest / "p1.raport.json").read_text(encoding="utf-8"))
        lista = self.dest / "scoate.txt"
        lista.write_text(r1["id_uri"][0] + "\n", encoding="utf-8")
        self.constr(self.regula(), "--iesire", str(self.dest / "p2.jsonl"), "--scoate", str(lista))
        r2 = json.loads((self.dest / "p2.raport.json").read_text(encoding="utf-8"))
        self.assertEqual(r2["id_uri"], r1["id_uri"][1:])
        self.assertEqual(r2["numaratori"]["ro_scoase_lista_de_scos"], 1)
        self.constr(self.regula(), "--iesire", str(self.dest / "p3.jsonl"))
        self.assertEqual((self.dest / "p1.jsonl").read_bytes(), (self.dest / "p3.jsonl").read_bytes())

    def test_titlu_cu_alta_zi_scoate_pagina(self):
        self.aduce(titlu_gresit={"2024-11-28"})
        self.constr(self.regula())
        rap = json.loads((self.dest / "proba_a.raport.json").read_text(encoding="utf-8"))
        self.assertEqual(rap["numaratori"]["pagini_scoase_data_nedovedita"], 1)
        self.assertNotIn("2024-11-28", rap["zile"])

    def test_alegerea_se_opreste_la_tinte(self):
        # 300 de documente de câte 3.000 o.: se iau 200 (200 × 3.000 = 600.000 o.)
        docs = [{"id": f"ep-2025-01-01-{k:04d}", "_o": 3000} for k in range(300)]
        ales, octeti = [], 0
        import hashlib
        for x in sorted(docs, key=lambda x: hashlib.sha256(x["id"].encode()).hexdigest()):
            if (len(ales) >= construieste_a.TINTA_DOC and octeti >= construieste_a.TINTA_OCTETI) \
                    or len(ales) >= construieste_a.MAX_DOC:
                break
            ales.append(x)
            octeti += x["_o"]
        self.assertEqual((len(ales), octeti), (200, 600_000))


class TestMici(unittest.TestCase):
    def test_data_din_titlu(self):
        self.assertEqual(aduce_a.data_din_titlu("Stenograma dezbaterilor - Joi, 28 noiembrie 2024"), date(2024, 11, 28))
        self.assertIsNone(aduce_a.data_din_titlu("fără dată"))

    def test_data_din_adresa(self):
        self.assertEqual(aduce_a.data_din_adresa("https://www.europarl.europa.eu/doceo/document/CRE-10-2024-11-28_RO.html"),
                         date(2024, 11, 28))
        self.assertIsNone(aduce_a.data_din_adresa(
            "https://www.europarl.europa.eu/doceo/document/CRE-10-2024-12-16-INT-2017008676419_RO.html"))
        self.assertIsNone(aduce_a.data_din_adresa("https://www.europarl.europa.eu/doceo/document/CRE-10-2024-11-28_EN.html"))


if __name__ == "__main__":
    unittest.main()
