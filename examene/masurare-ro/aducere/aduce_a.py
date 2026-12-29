"""§9, sursa A — aduce stenogramele Parlamentului European (legislatura 10, pagina în română a fiecărei zile de ședință).

    python aduce_a.py --dest D:/kronos/masurare_a_harta --harta --date 2024-07-19 2024-11-28 2024-12-16
    python aduce_a.py --dest D:/kronos/masurare_a --aduce --date 2024-07-19 2024-11-28 [--pana 2026-12-31]
                      [--max-pagini 400] [--pauza 2] [--viteza-max-kb 250] [--max-fisier-mb 20] [--max-total-mb 2000]
    python aduce_a.py --dest D:/kronos/masurare_a --verifica      # doar sumele paginilor deja aduse

Scris de agentul `examene`, 29 dec 2026 (versiunea 0.1). Nu scrie niciun text: doar aduce pagini publice pe mașina unde
rulează și scrie numere și adrese. Textele **nu intră în hub și nu intră în nicio antrenare** (doar măsurătoarea §9).

De ce așa: din cloud site-ul nu se citește (29 dec 04:30: paginile răspund 200, dar conținutul nu ajunge; `robots.txt`
nu s-a putut citi). Ce se știe sigur e doar **forma adresei** paginilor, văzută azi în rezultatele unei căutări publice:
`https://www.europarl.europa.eu/doceo/document/CRE-10-2024-11-28_RO.html` („Stenograma dezbaterilor - Joi, 28 noiembrie
2024”) și pagini pe puncte (`…CRE-10-2024-12-16-INT-2017008676419_RO.html`). Restul (cum e marcată limba fiecărei
intervenții, cum se trece de la o zi la alta) **nu se ghicește**: îl arată întâi `--harta`, rulat o dată pe TUF.

Pazele (ca la R4, `examene/r4/program/aduce.py`, verificate de centru):
1. **`robots.txt` întâi**, și trebuie să se citească (HTTP 200). Orice eroare, **inclusiv 404**, = oprire (hotărârea
   lui Adrian „404 = fără restricții” e doar pentru `subiecte.edu.ro`). Un rând `Content-Signal` cu ceva „=no” (de ex.
   `ai-train=no`) = oprire, cu rândul scris întocmai (aceeași regulă ca la `legislatie.just.ro`, centrul 28 dec 21:51).
   Fiecare adresă se cere doar dacă `robots.txt` o îngăduie și pentru numele programului, și pentru `*`.
2. **O singură gazdă** (`europarl.europa.eu`), nicio redirecționare spre altă gazdă; și pe gazdă, **doar** adresele
   `/doceo/document/CRE-10-AAAA-LL-ZZ_RO.html` (în afară de `robots.txt`). Orice altă adresă se scrie doar ca număr.
3. Datele: doar zilele **după 7 aprilie 2024** (`PROPUNERE_TEXT.md` §1.2) și până la `--pana`.
4. O cerere la cel puțin 2 secunde; cel mult 250 kB/s în medie; plafoane pe pagină (20 MB) și în total (2.000 MB),
   cu oprire curată (cod 2); cel mult `--max-pagini` pagini.

`--harta` (de rulat întâi, o dată): citește doar zilele date cu `--date` (cel mult 12), **nu scrie nicio pagină pe disc**
și scrie `HARTA_A.json` (≤ 900 kB, de pus în hub fără prelucrare) cu, pentru fiecare zi: codul, octeții, SHA-256,
titlul, dacă data din titlu = data din adresă, **numărători** (etichete + clase, atribute `lang`, semne „(XX)” la
începutul unui bloc și oriunde, pe limbă), tiparele legăturilor de pe aceeași gazdă (cifrele înlocuite cu `N`), zilele
CRE-10 legate din pagină, legăturile spre avizul juridic și rândurile despre drepturi (cel mult 200 de caractere).
**Niciun rând din intervenții.** Din ea se fixează `REGULA_A.json` (pentru `construieste_a.py`).

`--aduce`: pornește de la zilele `--date` și merge **doar** pe legăturile spre alte zile CRE-10 în română aflate în
pagini (așa cum le arată harta); fiecare pagină o singură dată, în `--dest/pagini/`; `MANIFEST_A.json`: adresa, data,
octeții, SHA-256, data aducerii, titlul și dacă data lui se potrivește, `robots`, avizul juridic (legătura).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from collections import Counter
from datetime import date, datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

VERSIUNE = "0.1"
AGENT = f"Kronos-examene-masurare-A/{VERSIUNE} (stenograme, aducere unica, doar masurare; fara antrenare)"
BAZA = "https://www.europarl.europa.eu"
DATA_LIMITA = date(2024, 4, 7)          # PROPUNERE_TEXT.md §1.2: doar text publicat DUPĂ această zi
MAX_HARTA_ZILE = 12
HARTA = "HARTA_A.json"
MANIFEST = "MANIFEST_A.json"
HARTA_MAX_OCTETI = 900_000
MB = 1024 * 1024
PAUZA_MINIMA = 2.0
VITEZA_IMPLICITA_KB = 250
CRE_RE = re.compile(r"^/doceo/document/CRE-10-(\d{4})-(\d{2})-(\d{2})_RO\.html$")
LIMBI_UE = ("BG", "ES", "CS", "DA", "DE", "ET", "EL", "EN", "FR", "GA", "HR", "IT", "LV", "LT", "HU", "MT", "NL", "PL",
            "PT", "RO", "SK", "SL", "FI", "SV")
_SEMN_INCEPUT = re.compile(r"^\s*\((%s)\)" % "|".join(LIMBI_UE))
_SEMN_ORIUNDE = re.compile(r"\((%s)\)" % "|".join(LIMBI_UE))
_TERMENI = re.compile(r"(?i)drept(?:ul|urile)? de autor|licen[țţt]|copyright|reproduc|aviz juridic|legal notice")
_LEGAL = re.compile(r"(?i)legal|disclaimer|copyright|aviz")
LUNI_RO = {"ianuarie": 1, "februarie": 2, "martie": 3, "aprilie": 4, "mai": 5, "iunie": 6, "iulie": 7, "august": 8,
           "septembrie": 9, "octombrie": 10, "noiembrie": 11, "decembrie": 12}
_DATA_TITLU = re.compile(r"(\d{1,2})\s+(%s)\s+(\d{4})" % "|".join(LUNI_RO), re.I)
BLOCURI = {"p", "div", "td", "li", "h1", "h2", "h3", "h4", "span"}


class Oprire(SystemExit):
    """Oprire cu mesaj (cod 1): nimic mai departe."""

    def __init__(self, mesaj: str):
        super().__init__(f"OPRIT: {mesaj}")


class RedirectionareRefuzata(Exception):
    pass


class AdresaInAfara(Exception):
    pass


class PreaMare(Exception):
    pass


class PlafonTotal(Exception):
    pass


def gazda_de(url: str) -> str:
    return urllib.parse.urlsplit(url).netloc.lower().removeprefix("www.")


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def data_din_adresa(url: str) -> date | None:
    m = CRE_RE.match(urllib.parse.urlsplit(url).path)
    if not m:
        return None
    try:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    except ValueError:
        return None


def adresa_zi(baza: str, d: date) -> str:
    return f"{baza}/doceo/document/CRE-10-{d.isoformat()}_RO.html"


def data_din_titlu(titlu: str) -> date | None:
    m = _DATA_TITLU.search(titlu or "")
    if not m:
        return None
    try:
        return date(int(m.group(3)), LUNI_RO[m.group(2).lower()], int(m.group(1)))
    except ValueError:
        return None


class _DoarAceeasiGazda(urllib.request.HTTPRedirectHandler):
    def __init__(self, gazda: str, jurnal):
        self.gazda, self.jurnal = gazda, jurnal

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        newurl = urllib.parse.urljoin(req.full_url, newurl)
        if gazda_de(newurl) != self.gazda:
            self.jurnal(f"redirecționare refuzată (altă gazdă): {req.full_url} → {newurl}")
            raise RedirectionareRefuzata(f"{req.full_url} → {newurl}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Client:
    def __init__(self, baza: str, pauza: float = PAUZA_MINIMA, viteza_max_kb: float = VITEZA_IMPLICITA_KB,
                 max_fisier: int = 20 * MB, max_total: int = 2000 * MB, jurnal=print,
                 ceas=time.monotonic, dormi=time.sleep):
        if not viteza_max_kb or viteza_max_kb <= 0:
            raise ValueError("--viteza-max-kb trebuie să fie mai mare ca 0")
        self.baza, self.gazda = baza.rstrip("/"), gazda_de(baza)
        self.pauza = max(pauza, PAUZA_MINIMA)
        self.viteza = viteza_max_kb * 1000.0
        self.bucata = max(1024, min(64 * 1024, int(self.viteza / 8)))
        self.max_fisier, self.max_total = max_fisier, max_total
        self.ceas, self.dormi, self.jurnal = ceas, dormi, jurnal
        self.ultima = -1e9
        self.cereri = 0
        self.descarcat = 0
        self.opener = urllib.request.build_opener(_DoarAceeasiGazda(self.gazda, jurnal))

    def _voie(self, url: str) -> None:
        p = urllib.parse.urlsplit(url)
        if gazda_de(url) != self.gazda:
            raise RedirectionareRefuzata(f"altă gazdă: {url}")
        if p.path != "/robots.txt" and not CRE_RE.match(p.path):
            raise AdresaInAfara(f"adresă în afara paginilor CRE-10 în română: {url}")

    def ia(self, url: str) -> tuple[bytes, dict]:
        self._voie(url)
        astept = self.pauza - (self.ceas() - self.ultima)
        if astept > 0:
            self.dormi(astept)
        self.ultima = self.ceas()
        self.cereri += 1
        req = urllib.request.Request(url, headers={"User-Agent": AGENT})
        with self.opener.open(req, timeout=60) as r:
            final = r.geturl()
            if gazda_de(final) != self.gazda:
                raise RedirectionareRefuzata(f"{url} → {final}")
            fp = urllib.parse.urlsplit(final).path
            if fp != "/robots.txt" and not CRE_RE.match(fp):
                raise AdresaInAfara(f"{url} → {final}")
            info = {"cod": getattr(r, "status", None), "url_final": final,
                    "fel_continut": r.headers.get("Content-Type", "") or ""}
            lung = r.headers.get("Content-Length")
            if lung and lung.isdigit() and int(lung) > self.max_fisier:
                raise PreaMare(f"{url}: anunțat {lung} > {self.max_fisier} octeți")
            buc, n, start = [], 0, self.ceas()
            while True:
                b = r.read(self.bucata)
                if not b:
                    break
                n += len(b)
                astept = n / self.viteza - (self.ceas() - start)
                if astept > 0:
                    self.dormi(astept)
                if n > self.max_fisier:
                    raise PreaMare(f"{url}: peste {self.max_fisier} octeți")
                if self.descarcat + n > self.max_total:
                    raise PlafonTotal(f"descărcat {self.descarcat + n} > {self.max_total} octeți")
                buc.append(b)
            self.descarcat += n
            return b"".join(buc), info


def citeste_robots(client: Client, jurnal) -> tuple[urllib.robotparser.RobotFileParser, dict]:
    """robots.txt trebuie să se citească (200). Orice eroare = oprire; Content-Signal cu „=no” = oprire."""
    url = f"{client.baza}/robots.txt"
    try:
        b, info = client.ia(url)
    except urllib.error.HTTPError as e:
        raise Oprire(f"robots.txt nu se poate citi (HTTP {e.code}); nu cer nimic altceva. La sursa A, orice eroare "
                     f"(și 404) = oprire.")
    except Exception as e:  # noqa: BLE001
        raise Oprire(f"robots.txt nu se poate citi ({type(e).__name__}: {e}); nu cer nimic altceva")
    text = b.decode("utf-8", "replace")
    semnale = [r.strip() for r in text.splitlines() if r.strip().lower().startswith("content-signal")]
    interzise = [r for r in semnale if re.search(r"=\s*no\b", r, re.I)]
    stare = {"cod": info["cod"], "octeti": len(b), "sha256": sha256(b), "content_signal": semnale}
    jurnal(f"robots.txt citit ({len(b)} octeți, SHA-256 {stare['sha256']}); Content-Signal: {semnale or 'niciunul'}")
    if interzise:
        raise Oprire(f"robots.txt are semnale care opresc folosirea: {interzise} — sursa nu se folosește nici pentru "
                     f"măsurare (regula de la legislatie.just.ro, centrul 28 dec 21:51); se scrie la centru.")
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(text.splitlines())
    return rp, stare


def ingaduit(rp, url: str) -> bool:
    return rp.can_fetch(AGENT, url) and rp.can_fetch("*", url)


class Structura(HTMLParser):
    """Doar numere despre pagină: nicio bucată din intervenții nu iese de aici (în afară de titlu și rândurile despre
    drepturi, scurte)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.etichete = Counter()
        self.lang = Counter()
        self.titlu = ""
        self._in_titlu = False
        self.legaturi: list[str] = []
        self._bloc: list[str] = []
        self.semne_inceput = Counter()
        self.semne_oriunde = Counter()
        self.blocuri = 0
        self.termeni: list[str] = []
        self._ignor = 0

    def _inchide_bloc(self):
        t = " ".join("".join(self._bloc).split())
        self._bloc = []
        if not t:
            return
        self.blocuri += 1
        m = _SEMN_INCEPUT.match(t)
        if m:
            self.semne_inceput[m.group(1)] += 1
        for m in _SEMN_ORIUNDE.finditer(t):
            self.semne_oriunde[m.group(1)] += 1
        if _TERMENI.search(t) and len(t) <= 200 and len(self.termeni) < 20 and t not in self.termeni:
            self.termeni.append(t)

    def handle_starttag(self, tag, attrs):
        t, d = tag.lower(), dict(attrs)
        if t in ("script", "style"):
            self._ignor += 1
        cls = " ".join(sorted((d.get("class") or "").split()))
        self.etichete[f"{t}.{cls}" if cls else t] += 1
        if d.get("lang"):
            self.lang[d["lang"]] += 1
        if t == "a" and d.get("href"):
            self.legaturi.append(d["href"].strip())
        if t == "title":
            self._in_titlu = True
        if t in BLOCURI or t == "br":
            self._inchide_bloc()

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("script", "style") and self._ignor:
            self._ignor -= 1
        if t == "title":
            self._in_titlu = False
        if t in BLOCURI:
            self._inchide_bloc()

    def handle_data(self, data):
        if self._ignor:
            return
        if self._in_titlu:
            self.titlu += data
            return
        self._bloc.append(data)

    def close(self):
        super().close()
        self._inchide_bloc()


def tipar(path: str) -> str:
    return re.sub(r"\d", "N", path)


def descrie_pagina(html: bytes, url: str, client_gazda: str) -> dict:
    s = Structura()
    s.feed(html.decode("utf-8", "replace"))
    s.close()
    tipare, zile, legal, alte_gazde = Counter(), set(), [], Counter()
    for h in s.legaturi:
        if h.startswith(("mailto:", "javascript:", "#", "tel:")):
            continue
        u = urllib.parse.urljoin(url, h).split("#")[0]
        if gazda_de(u) != client_gazda:
            alte_gazde[gazda_de(u)] += 1
            continue
        p = urllib.parse.urlsplit(u).path
        tipare[tipar(p)] += 1
        d = data_din_adresa(u)
        if d:
            zile.add(d.isoformat())
        if _LEGAL.search(p) and u not in legal and len(legal) < 10:
            legal.append(u)
    titlu = " ".join(s.titlu.split())
    dt, da = data_din_titlu(titlu), data_din_adresa(url)
    return {"titlu": titlu[:200], "data_titlu": dt.isoformat() if dt else None,
            "data_la_fel": bool(dt and da and dt == da), "blocuri_text": s.blocuri,
            "semne_limba_la_inceput_de_bloc": dict(s.semne_inceput.most_common()),
            "semne_limba_oriunde": dict(s.semne_oriunde.most_common()),
            "atribute_lang": dict(s.lang.most_common(30)),
            "etichete_si_clase": dict(s.etichete.most_common(60)),
            "tipare_legaturi_aceeasi_gazda": dict(tipare.most_common(40)),
            "legaturi_alte_gazde": dict(alte_gazde.most_common(15)),
            "zile_cre10_legate": sorted(zile), "legaturi_aviz_juridic": legal, "randuri_despre_drepturi": s.termeni}


def harta(client: Client, rp, zile: list[date], jurnal) -> dict:
    pagini = []
    for d in zile[:MAX_HARTA_ZILE]:
        url = adresa_zi(client.baza, d)
        rez = {"data": d.isoformat(), "url": url}
        if d <= DATA_LIMITA:
            rez["stare"] = "sărită: nu e după 7 apr 2024"
        elif not ingaduit(rp, url):
            rez["stare"] = "sărită: robots.txt nu îngăduie"
        else:
            try:
                b, info = client.ia(url)
                rez.update({"stare": "citită", **info, "octeti": len(b), "sha256": sha256(b),
                            **descrie_pagina(b, info["url_final"], client.gazda)})
            except urllib.error.HTTPError as e:
                rez["stare"] = f"HTTP {e.code}"
            except (RedirectionareRefuzata, AdresaInAfara, PreaMare) as e:
                rez["stare"] = f"refuzată: {e}"
        jurnal(f"harta {d}: {rez['stare']}")
        pagini.append(rez)
    return {"pagini": pagini}


def aduce(client: Client, rp, start: list[date], pana: date, max_pagini: int, dest: Path, jurnal) -> dict:
    (dest / "pagini").mkdir(parents=True, exist_ok=True)
    de_vazut = sorted({d for d in start if DATA_LIMITA < d <= pana})
    vazute: set[date] = set()
    fisiere, incercari, oprit = [], [], None
    while de_vazut and len(vazute) < max_pagini:
        d = de_vazut.pop(0)
        if d in vazute:
            continue
        vazute.add(d)
        url = adresa_zi(client.baza, d)
        if not ingaduit(rp, url):
            incercari.append({"data": d.isoformat(), "stare": "robots.txt nu îngăduie"})
            continue
        try:
            b, info = client.ia(url)
        except urllib.error.HTTPError as e:
            incercari.append({"data": d.isoformat(), "stare": f"HTTP {e.code}"})
            continue
        except (RedirectionareRefuzata, AdresaInAfara, PreaMare) as e:
            incercari.append({"data": d.isoformat(), "stare": f"refuzată: {e}"})
            continue
        except PlafonTotal as e:
            oprit = f"plafonul total atins ({e})"
            jurnal(f"OPRIT CURAT: {oprit}")
            break
        desc = descrie_pagina(b, info["url_final"], client.gazda)
        tinta = dest / "pagini" / f"CRE-10-{d.isoformat()}_RO.html"
        tinta.write_bytes(b)
        fisiere.append({"url": url, "data": d.isoformat(), "octeti": len(b), "sha256": sha256(b),
                        "fisier_local": f"pagini/{tinta.name}", "titlu": desc["titlu"],
                        "data_titlu_la_fel": desc["data_la_fel"],
                        "data_aducerii": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
        incercari.append({"data": d.isoformat(), "stare": "adusă"})
        for z in desc["zile_cre10_legate"]:
            zd = date.fromisoformat(z)
            if DATA_LIMITA < zd <= pana and zd not in vazute and zd not in de_vazut:
                de_vazut.append(zd)
        de_vazut.sort()
        jurnal(f"adusă {d} ({len(b)} octeți); de văzut încă {len(de_vazut)}")
    if de_vazut and not oprit and len(vazute) >= max_pagini:
        oprit = f"--max-pagini {max_pagini} atins; rămase {len(de_vazut)} zile"
        jurnal(f"OPRIT CURAT: {oprit}")
    return {"fisiere": sorted(fisiere, key=lambda f: f["data"]), "incercari": incercari, "oprit": oprit}


def verifica(dest: Path) -> int:
    man = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))
    rele = [f["fisier_local"] for f in man["fisiere"]
            if not (dest / f["fisier_local"]).exists() or sha256((dest / f["fisier_local"]).read_bytes()) != f["sha256"]]
    print(f"{len(man['fisiere']) - len(rele)} / {len(man['fisiere'])} ok" + (f"; RĂU: {rele[:10]}" if rele else ""))
    return 1 if rele else 0


def scrie_json(tinta: Path, obiect: dict, plafon: int | None = None) -> Path:
    b = json.dumps(obiect, ensure_ascii=False, indent=1).encode("utf-8")
    if plafon and len(b) > plafon:
        raise Oprire(f"{tinta.name} ar avea {len(b)} octeți > {plafon}")
    tinta.write_bytes(b)
    return tinta


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dest", type=Path, required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--harta", action="store_true")
    g.add_argument("--aduce", action="store_true")
    g.add_argument("--verifica", action="store_true")
    p.add_argument("--date", nargs="+", type=date.fromisoformat, default=[])
    p.add_argument("--pana", type=date.fromisoformat, default=date.today())
    p.add_argument("--max-pagini", type=int, default=400)
    p.add_argument("--pauza", type=float, default=PAUZA_MINIMA)
    p.add_argument("--viteza-max-kb", type=float, default=VITEZA_IMPLICITA_KB)
    p.add_argument("--max-fisier-mb", type=float, default=20)
    p.add_argument("--max-total-mb", type=float, default=2000)
    p.add_argument("--baza", default=BAZA, help=argparse.SUPPRESS)      # doar pentru teste
    a = p.parse_args(argv)
    if a.verifica:
        return verifica(a.dest)
    if not a.date:
        raise Oprire("dă cel puțin o zi cu --date (de ex. 2024-11-28)")
    a.dest.mkdir(parents=True, exist_ok=True)
    jurnal_l: list[str] = []

    def jurnal(t: str) -> None:
        jurnal_l.append(t)
        print(t, flush=True)

    client = Client(a.baza, a.pauza, a.viteza_max_kb, int(a.max_fisier_mb * MB), int(a.max_total_mb * MB), jurnal)
    jurnal(f"aduce_a {VERSIUNE}; pauza {client.pauza:g} s; viteza ≤ {client.viteza / 1000:g} kB/s; plafoane "
           f"{client.max_fisier} / {client.max_total} octeți; doar gazda {client.gazda}, doar CRE-10 _RO")
    rp, stare_robots = citeste_robots(client, jurnal)
    acum = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    comun = {"sursa": "A — stenogramele Parlamentului European, legislatura 10, pagina în română", "gazda": client.gazda,
             "data_rularii": acum, "program": f"aduce_a.py {VERSIUNE}", "agent": AGENT, "robots": stare_robots,
             "data_limita": f"după {DATA_LIMITA.isoformat()}",
             "temei": "aviz juridic al Parlamentului (refolosire îngăduită cu sursa numită; citit de centru 28 dec pe "
                      "o copie oficială) — de confirmat de bibliotecă; doar măsurare, niciodată antrenare"}
    if a.harta:
        if len(a.date) > MAX_HARTA_ZILE:
            raise Oprire(f"la --harta cel mult {MAX_HARTA_ZILE} zile")
        try:
            h = harta(client, rp, a.date, jurnal)
            oprit = None
        except PlafonTotal as e:
            h, oprit = {"pagini": []}, f"plafonul total atins ({e})"
        rez = {**comun, "fel": "HARTA (fără pagini scrise pe disc, fără text din intervenții)", **h,
               "cereri": client.cereri, "octeti_descarcati": client.descarcat, "oprit": oprit, "jurnal": jurnal_l[-100:]}
        t = scrie_json(a.dest / HARTA, rez, HARTA_MAX_OCTETI)
        print(f"HARTA: {t} — {sum(1 for x in h['pagini'] if x.get('stare') == 'citită')} / {len(h['pagini'])} citite, "
              f"{client.cereri} cereri, {t.stat().st_size} octeți, SHA-256 {sha256(t.read_bytes())}")
        return 2 if oprit else 0
    r = aduce(client, rp, a.date, a.pana, a.max_pagini, a.dest, jurnal)
    man = {**comun, "fel": "MANIFEST (adrese și sume; textele rămân pe mașina asta)", "pana": a.pana.isoformat(),
           **r, "cereri": client.cereri, "octeti_descarcati": client.descarcat, "jurnal": jurnal_l[-200:]}
    t = scrie_json(a.dest / MANIFEST, man)
    print(f"MANIFEST: {t} — {len(r['fisiere'])} zile aduse, {client.cereri} cereri, SHA-256 {sha256(t.read_bytes())}")
    return 2 if r["oprit"] else 0


if __name__ == "__main__":
    sys.exit(main())
