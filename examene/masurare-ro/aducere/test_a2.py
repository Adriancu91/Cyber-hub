"""Testele pentru harta_a2.py (doar biblioteca standard; un portal inventat pe 127.0.0.1).

    python -m unittest test_a2        (din dosarul `aducere/`)

Portalul de probă e inventat și **nu seamănă cu cel adevărat** (forma lui nu se știe încă): căile `/api/v2/zile`,
`/api/v2/texte` sunt nume de probă, iar textele sunt „cuvânt cuvânt …”, ca să nu intre nimic scris de un program în vreun
text de măsurare. Paza care contează: din răspunsuri **nu iese niciun text** (`SEMN` nu apare în ieșire).
"""

from __future__ import annotations

import contextlib
import hashlib
import http.server
import io
import json
import tempfile
import threading
import unittest
import urllib.parse
from pathlib import Path

import harta_a2

SEMN = "cuvântsemn"            # stă în fiecare text lung; nu are voie să apară în ieșire


def text_de(n: int) -> str:
    return " ".join([SEMN] + ["cuvânt"] * n)


SPEC = {
    "openapi": "3.0.1",
    "info": {"title": "Portal de probă", "version": "2.0",
             "license": {"name": "CC BY 4.0 - Attribution 4.0 International", "url": "https://licenta.example/by4"},
             "description": f"Maximum number of requests 500 in 5min\n{text_de(50)}"},
    "servers": [{"url": "https://PORTAL/api/v2"}],
    "paths": {
        "/zile/{zi-id}": {"get": {"parameters": [{"name": "zi-id", "in": "path", "required": True},
                                                 {"name": "format", "in": "query",
                                                  "schema": {"enum": ["application/ld+json", "application/json"]}}]}},
        "/texte": {"get": {"parameters": [{"name": "data-sedintei", "in": "query"},
                                          {"name": "language", "in": "query", "schema": {"enum": ["ro", "en"]}},
                                          {"name": "fel", "in": "query",
                                           "schema": {"type": "array", "items": {"enum": ["CRE_PLENARY", "MIN"]}}}]}},
    },
}


def raspuns_zi(zi: str) -> dict:
    return {"@context": {"x": "y"}, "data": [
        {"id": f"zi/{zi}/1", "originalLanguage": "RON", "rights": "CC BY 4.0",
         "text": {"@language": "ro", "@value": text_de(400)}, "link": f"https://alt.example/doceo/CRE-10-{zi}_RO.html"},
        {"id": f"zi/{zi}/2", "originalLanguage": "DEU", "text": {"@language": "ro", "@value": text_de(400)}},
        {"id": f"zi/{zi}/3", "originalLanguage": "RON", "titlu": {"ro": text_de(300), "en": "scurt"}},
        {"id": f"zi/{zi}/4", "nota": text_de(300)},
    ]}


class Portal:
    def __init__(self, robots: bytes = b"User-agent: *\nAllow: /\n", robots_cod: int = 200,
                 redirect_alt: bool = False, spec_in_afara: bool = False):
        cereri = self.cereri = []
        self.robots, self.robots_cod = robots, robots_cod
        portal = self

        class H(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                cereri.append(self.path)
                u = urllib.parse.urlsplit(self.path)
                if u.path == "/robots.txt":
                    if portal.robots_cod != 200:
                        self.send_error(portal.robots_cod)
                    else:
                        self._trimite(portal.robots, "text/plain")
                    return
                if redirect_alt:
                    self.send_response(302)
                    self.send_header("Location", "https://alt.example/api/v2")
                    self.end_headers()
                    return
                if u.path == "/api/v2":
                    leg = "/altundeva/openapi.json" if spec_in_afara else "/api/v2/openapi.json"
                    pag = (f'<html><body><p>Licence: CC BY 4.0</p><a href="/api/v2/zile/x">zile</a>'
                           f'<a href="https://alt.example/">afară</a><script>url: "{leg}"</script>'
                           f'<p>{text_de(30)}</p></body></html>')
                    self._trimite(pag.encode(), "text/html; charset=utf-8")
                    return
                if u.path == "/api/v2/openapi.json":
                    s = json.dumps(SPEC).replace("https://PORTAL", portal.baza)
                    self._trimite(s.encode(), "application/json")
                    return
                if u.path.startswith("/api/v2/zile/"):
                    self._trimite(json.dumps(raspuns_zi(u.path.rsplit("/", 1)[1]), ensure_ascii=False).encode(),
                                  "application/ld+json")
                    return
                self.send_error(404)

            def _trimite(self, b: bytes, fel: str):
                self.send_response(200)
                self.send_header("Content-Type", fel)
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)

        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        self.baza = f"http://127.0.0.1:{self.srv.server_address[1]}"
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def inchide(self):
        self.srv.shutdown()
        self.srv.server_close()


class Ceas:
    """Ceas fals: dormitul doar mută ceasul (testele țin o secundă, nu minute)."""

    def __init__(self):
        self.t = 1000.0

    def __call__(self):
        return self.t

    def dormi(self, s):
        self.t += s


def ruleaza(portal: Portal, args: list[str]) -> tuple[int, str]:
    c = Ceas()
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            cod = harta_a2.main(args + ["--baza", portal.baza], ceas=c, dormi=c.dormi)
        except SystemExit as e:
            cod = e.code if isinstance(e.code, int) else 1
            out.write(str(e.code))
    return cod, out.getvalue()


ZILE = ["2024-03-11", "2024-07-19", "2024-11-28"]


class TestHartaA2(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        self.portale: list[Portal] = []

    def tearDown(self):
        for p in self.portale:
            p.inchide()
        self.tmp.cleanup()

    def portal(self, **kw) -> Portal:
        p = Portal(**kw)
        self.portale.append(p)
        return p

    def descriere(self, p: Portal) -> Path:
        cod, out = ruleaza(p, ["--dest", str(self.d), "--descriere"])
        self.assertEqual(cod, 0, out)
        return self.d / harta_a2.DESCRIERE

    def cai(self, desc: Path, cereri: list[dict], fixat: bool = True, sha: str | None = None) -> Path:
        c = {"fixat": fixat, "descriere_sha256": sha or hashlib.sha256(desc.read_bytes()).hexdigest(), "cereri": cereri}
        t = self.d / "CAI_A2.json"
        t.write_text(json.dumps(c), encoding="utf-8")
        return t

    BUNE = [{"cale": "/api/v2/zile/MTG-{data}", "parametri": {"format": "application/ld+json"},
             "accept": "application/ld+json"}]

    def fise(self, p: Portal, cai: Path, desc: Path, zile=ZILE) -> tuple[int, str]:
        return ruleaza(p, ["--dest", str(self.d), "--fise", "--cai", str(cai), "--descriere-json", str(desc),
                           "--date", *zile])

    # --- robots.txt ---
    def test_robots_503_opreste_dupa_o_cerere(self):
        p = self.portal(robots_cod=503)
        cod, out = ruleaza(p, ["--dest", str(self.d), "--descriere"])
        self.assertEqual(cod, 1)
        self.assertIn("503", out)
        self.assertEqual(p.cereri, ["/robots.txt"])
        self.assertFalse((self.d / harta_a2.DESCRIERE).exists())

    def test_robots_404_opreste(self):
        p = self.portal(robots_cod=404)
        cod, out = ruleaza(p, ["--dest", str(self.d), "--descriere"])
        self.assertEqual(cod, 1)
        self.assertEqual(p.cereri, ["/robots.txt"])

    def test_content_signal_no_opreste(self):
        p = self.portal(robots=b"User-agent: *\nContent-Signal: search=yes, ai-train=no\nAllow: /\n")
        cod, out = ruleaza(p, ["--dest", str(self.d), "--descriere"])
        self.assertEqual(cod, 1)
        self.assertIn("ai-train=no", out)
        self.assertEqual(p.cereri, ["/robots.txt"])

    def test_robots_interzice_api(self):
        p = self.portal(robots=b"User-agent: *\nDisallow: /api/\n")
        self.descriere(p)
        j = json.loads((self.d / harta_a2.DESCRIERE).read_text(encoding="utf-8"))
        self.assertIn("robots.txt nu îngăduie", j["surse"][0]["stare"])
        self.assertEqual(p.cereri, ["/robots.txt"])

    # --- timpul 1 ---
    def test_descriere_numele_caile_licenta(self):
        p = self.portal()
        t = self.descriere(p)
        j = json.loads(t.read_text(encoding="utf-8"))
        self.assertEqual(p.cereri, ["/robots.txt", "/api/v2", "/api/v2/openapi.json"])
        self.assertEqual(len(j["specuri"]), 1)
        sp = j["specuri"][0]
        self.assertEqual(sp["licenta"]["nume"], "CC BY 4.0 - Attribution 4.0 International")
        self.assertEqual(sorted(sp["cai"]), ["/texte", "/zile/{zi-id}"])
        self.assertEqual(sp["cai"]["/texte"]["get"]["parametri"]["fel"]["valori"], ["CRE_PLENARY", "MIN"])
        self.assertIn("Maximum number of requests 500 in 5min", sp["randuri_despre_licenta_si_limite"])
        self.assertIn("Licence: CC BY 4.0", j["surse"][0]["randuri_despre_licenta_si_limite"])
        self.assertIn("/api/v2/zile/x", j["surse"][0]["cai_legate_sub_api"])
        self.assertNotIn(SEMN, t.read_text(encoding="utf-8"))
        self.assertLessEqual(t.stat().st_size, harta_a2.IESIRE_MAX)
        self.assertGreaterEqual(j["pauza_minima_masurata_s"], 2.0)

    def test_descriere_nu_ia_fisiere_in_afara_caii(self):
        p = self.portal(spec_in_afara=True)
        t = self.descriere(p)
        j = json.loads(t.read_text(encoding="utf-8"))
        self.assertEqual(j["specuri"], [])
        self.assertNotIn("/altundeva/openapi.json", p.cereri)

    def test_redirectionare_alta_gazda_refuzata(self):
        p = self.portal(redirect_alt=True)
        t = self.descriere(p)
        j = json.loads(t.read_text(encoding="utf-8"))
        self.assertIn("refuzată", j["surse"][0]["stare"])

    def test_client_refuza_alta_cale(self):
        c = harta_a2.Client("https://data.europarl.europa.eu", dormi=lambda s: None)
        for u in ("https://data.europarl.europa.eu/altceva", "https://www.europarl.europa.eu/api/v2",
                  "https://data.europarl.europa.eu/api/v20"):
            with self.assertRaises(harta_a2.Refuzat):
                c.ia(u)
        self.assertEqual(c.cereri, 0)

    def test_pauza_nu_scade_sub_2(self):
        c = harta_a2.Client("https://data.europarl.europa.eu", pauza=0.1)
        self.assertEqual(c.pauza, 2.0)

    # --- timpul 2: CAI_A2.json se verifică față de descriere ---
    def test_cai_nefixat_opreste(self):
        p = self.portal()
        desc = self.descriere(p)
        n = len(p.cereri)
        cod, out = self.fise(p, self.cai(desc, self.BUNE, fixat=False), desc)
        self.assertEqual(cod, 1)
        self.assertIn("nu e fixat", out)
        self.assertEqual(len(p.cereri), n)

    def test_suma_descrierii_gresita_opreste(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, self.BUNE, sha="0" * 64), desc)
        self.assertEqual(cod, 1)
        self.assertIn("suma descrierii", out)

    def test_cale_ghicita_opreste(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, [{"cale": "/api/v2/speeches", "parametri": {}}]), desc)
        self.assertEqual(cod, 1)
        self.assertIn("nu apare în descriere", out)

    def test_parametru_ghicit_opreste(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, [{"cale": "/api/v2/texte", "parametri": {"limba": "ro"}}]), desc)
        self.assertEqual(cod, 1)
        self.assertIn("'limba'", out)

    def test_valoare_nepermisa_opreste(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, [{"cale": "/api/v2/texte", "parametri": {"language": "xx"}}]), desc)
        self.assertEqual(cod, 1)
        self.assertIn("nu e printre cele permise", out)

    def test_prea_multe_cereri_pe_zi(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, self.BUNE * 3), desc)
        self.assertEqual(cod, 1)

    def test_fise_doar_numere(self):
        p = self.portal()
        desc = self.descriere(p)
        cod, out = self.fise(p, self.cai(desc, self.BUNE), desc)
        self.assertEqual(cod, 0, out)
        t = self.d / harta_a2.HARTA
        brut = t.read_text(encoding="utf-8")
        self.assertNotIn(SEMN, brut)
        j = json.loads(brut)
        r = j["raspunsuri"]
        self.assertEqual(r[0]["stare"], "sărită: nu e după 7 apr 2024")
        self.assertNotIn("/api/v2/zile/MTG-2024-03-11", p.cereri)
        z = r[1]
        self.assertEqual(z["stare"], "citită")
        self.assertTrue(z["e_json"])
        self.assertEqual(z["texte_lungi_pe_eticheta"]["ro|lungi"], 3)
        self.assertEqual(z["texte_lungi_pe_eticheta"]["fără-etichetă|lungi"], 1)
        self.assertEqual(z["campuri_de_limba"]["originalLanguage=RON"], 2)
        self.assertEqual(z["campuri_de_limba"]["originalLanguage=DEU"], 1)
        self.assertEqual(z["legaturi_gazde"], {"alt.example": 1})
        self.assertIn("CC BY 4.0", z["valori_licenta"])
        self.assertEqual(j["cereri"], 1 + 2)                 # robots + 2 zile (prima sărită)
        self.assertGreaterEqual(j["pauza_minima_masurata_s"], 2.0)

    def test_prea_multe_zile(self):
        p = self.portal()
        desc = self.descriere(p)
        zile = [f"2024-08-{z:02d}" for z in range(1, 14)]
        cod, out = self.fise(p, self.cai(desc, self.BUNE), desc, zile)
        self.assertEqual(cod, 1)

    def test_descrie_raspuns_ne_json(self):
        r = harta_a2.descrie_raspuns(f'<doc xml:lang="ro"><p lang="ro">{text_de(5)}</p></doc>'.encode(), "text/xml")
        self.assertEqual(r, {"e_json": False, "atribute_lang": {"ro": 2}})

    def test_cai_a2_din_dosar_e_nefixat(self):
        c = json.loads((Path(__file__).parent / "CAI_A2.json").read_text(encoding="utf-8"))
        self.assertIs(c["fixat"], False)


if __name__ == "__main__":
    unittest.main()
