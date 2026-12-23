"""Aduce subiectele și baremele oficiale R4 de pe pagina ministerului (subiecte.edu.ro) și scrie manifestul.

    python aduce.py --dest D:/kronos/examene_r4 [--ani 2024 2025 2026] [--pauza 1.5]
    python aduce.py --dest D:/kronos/examene_r4 --verifica      # doar verifică sumele fișierelor deja aduse
    python aduce.py --dest D:/kronos/examene_r4 --compara MANIFEST_R4_SURSE.json   # aduce din nou și compară
                                                                # cu manifestul altei mașini (TUF → workstation)

Ce face, pe rând (doar Python standard; nu instalează nimic):
1. citește `robots.txt` al gazdei și respectă ce cere; dacă nu-l poate citi (orice eroare, și 404) sau dacă
   interzice, se oprește fără să descarce nimic și scrie de ce;
2. pornește de la `https://subiecte.edu.ro/<an>/` pentru fiecare an și merge pe legăturile paginilor **doar sub
   acea adresă** (cel mult `--pagini` pagini, adâncime 4), adunând legăturile spre .pdf și .zip;
3. păstrează doar ce trebuie (`comun.clasifica`): Evaluarea Națională clasa a VIII-a și Bacalaureatul, română și
   matematică, în limba română, subiecte + bareme (sesiunile: examen, simulare, modele);
4. le descarcă **o singură dată** (cu pauză între cereri), le desface pe cele .zip, și scrie pentru fiecare fișier:
   adresa, numele, anul, examenul, proba, sesiunea, felul (subiect / barem), octeții, SHA-256, data descărcării,
   pagina pe care a fost legătura și textul legăturii, temeiul („text oficial; licență neverificată; doar examen”);
5. caută pe paginile citite rânduri despre drepturi („drept de autor”, „licență”, „copyright”, „reproducere”) și le
   scrie întocmai în manifest (`termeni_gasiti`), ca temeiul să fie citit la sursă, nu ghicit.

Fișierele rămân în `--dest`, pe mașina unde rulează (întâi TUF, de Laborator — Adrian, 23 dec 19:44; apoi
workstation-ul, unde sunt datele lui Kronos, cu `--compara`). **Nu intră în hub și nu intră în nicio antrenare.**
În hub poate intra doar `MANIFEST_R4_SURSE.json` (adrese și sume, fără texte).
"""

from __future__ import annotations

import argparse
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import zipfile
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import ANI_IMPLICITI, GAZDA, TEMEI, clasifica, sha256_fisier, sha256_octeti  # noqa: E402

AGENT = "Kronos-examene-R4/1.0 (descarcare unica, doar examen; fara antrenare)"
MANIFEST = "MANIFEST_R4_SURSE.json"
_TERMENI = re.compile(r"(?i)drept(?:ul|urile)? de autor|licen[țţt]|copyright|reproduc|condi[țţ]ii de utilizare")


class Legaturi(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.legaturi: list[tuple[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "a":
            d = dict(attrs)
            if d.get("href"):
                self._href = d["href"]
                self._text = []
        elif tag.lower() in ("frame", "iframe") and dict(attrs).get("src"):
            self.legaturi.append((dict(attrs)["src"], "(cadru)"))

    def handle_endtag(self, tag):
        if tag.lower() == "a" and self._href is not None:
            self.legaturi.append((self._href, " ".join("".join(self._text).split())))
            self._href = None

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)
        self.text.append(data)


def legaturi_din(html: str, baza: str) -> tuple[list[tuple[str, str]], str]:
    p = Legaturi()
    p.feed(html)
    rez = []
    for href, text in p.legaturi:
        href = href.strip()
        if href.startswith(("mailto:", "javascript:", "#")):
            continue
        rez.append((urllib.parse.urljoin(baza, href).split("#")[0], text))
    return rez, " ".join("".join(p.text).split())


def sub_prefix(url: str, prefix: str) -> bool:
    u, p = urllib.parse.urlsplit(url), urllib.parse.urlsplit(prefix)
    gazda_u = u.netloc.lower().removeprefix("www.")
    gazda_p = p.netloc.lower().removeprefix("www.")
    return gazda_u == gazda_p and u.path.startswith(p.path)


class Client:
    def __init__(self, pauza: float):
        self.pauza = pauza
        self.ultima = 0.0
        self.cereri = 0

    def ia(self, url: str, incercari: int = 3) -> bytes:
        for k in range(incercari):
            astept = self.pauza - (time.monotonic() - self.ultima)
            if astept > 0:
                time.sleep(astept)
            self.ultima = time.monotonic()
            self.cereri += 1
            try:
                req = urllib.request.Request(url, headers={"User-Agent": AGENT})
                with urllib.request.urlopen(req, timeout=60) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                if e.code in (403, 404, 410):
                    raise
                if k == incercari - 1:
                    raise
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                if k == incercari - 1:
                    raise
            time.sleep(5 * (k + 1))
        raise RuntimeError("nu se ajunge aici")


def e_fisier(url: str) -> str | None:
    p = urllib.parse.urlsplit(url).path.lower()
    for ext in (".pdf", ".zip"):
        if p.endswith(ext):
            return ext
    return None


def e_pagina(url: str) -> bool:
    p = urllib.parse.urlsplit(url).path.lower()
    return p.endswith("/") or p.endswith((".html", ".htm", ".php")) or "." not in p.rsplit("/", 1)[-1]


def cauta(client: Client, robots, ani, max_pagini: int, jurnal, baza: str = f"https://{GAZDA}") -> tuple[dict, list, list]:
    """Întoarce (fisiere: url → {pagina, text}, termeni, pagini_citite)."""
    fisiere: dict[str, dict] = {}
    termeni: list[dict] = []
    citite: list[str] = []
    for an in ani:
        start = f"{baza}/{an}/"
        coada = [(start, 0)]
        vazute = {start}
        while coada and len(citite) < max_pagini:
            url, adanc = coada.pop(0)
            if not robots.can_fetch(AGENT, url):
                jurnal(f"robots.txt nu dă voie: {url}")
                continue
            try:
                html_b = client.ia(url)
            except Exception as e:  # noqa: BLE001
                jurnal(f"pagina nu s-a citit: {url} ({type(e).__name__}: {e})")
                if adanc == 0 and url.startswith("https://"):
                    alt = "http://" + url[len("https://"):]          # anii vechi răspund uneori doar pe http
                    if alt not in vazute:
                        vazute.add(alt)
                        coada.append((alt, 0))
                continue
            citite.append(url)
            html = html_b.decode("utf-8", errors="replace")
            legaturi, text = legaturi_din(html, url)
            for m in _TERMENI.finditer(text):
                a, b = max(0, m.start() - 160), min(len(text), m.end() + 160)
                termeni.append({"pagina": url, "text": text[a:b]})
            for leg, ttext in legaturi:
                ext = e_fisier(leg)
                if ext:
                    if sub_prefix(leg, f"{baza}/") and leg not in fisiere:
                        fisiere[leg] = {"pagina": url, "text_legatura": ttext, "ext": ext}
                elif adanc < 4 and e_pagina(leg) and sub_prefix(leg, url if adanc == 0 else start) \
                        and sub_prefix(leg, start) and leg not in vazute:
                    vazute.add(leg)
                    coada.append((leg, adanc + 1))
    return fisiere, termeni, citite


def adauga(intrari: list, dest: Path, continut: bytes, url: str, nume: str, membru: str | None, info: dict,
           cls: dict, acum: str) -> None:
    sha = sha256_octeti(continut)
    tinta = dest / "fisiere" / f"{sha[:16]}_{re.sub(r'[^A-Za-z0-9_.-]', '_', nume)}"
    if not tinta.exists():
        tinta.write_bytes(continut)
    intrari.append({"url": url, "membru_zip": membru, "nume": nume, **cls, "octeti": len(continut), "sha256": sha,
                    "fisier_local": str(tinta.relative_to(dest)).replace("\\", "/"), "data_descarcarii": acum,
                    "pagina": info["pagina"], "text_legatura": info["text_legatura"], "temei": TEMEI})


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dest", type=Path, required=True, help="dosarul local (în afara hub-ului și a datelor de antrenare)")
    p.add_argument("--ani", type=int, nargs="+", default=list(ANI_IMPLICITI))
    p.add_argument("--pauza", type=float, default=1.5, help="secunde între două cereri")
    p.add_argument("--pagini", type=int, default=300, help="cel mult atâtea pagini citite")
    p.add_argument("--verifica", action="store_true")
    p.add_argument("--compara", type=Path, help="manifestul altei rulări: după aducere, aceleași adrese → aceleași sume?")
    p.add_argument("--baza", default=f"https://{GAZDA}", help=argparse.SUPPRESS)   # doar pentru teste
    a = p.parse_args()
    dest: Path = a.dest
    if a.verifica:
        man = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))
        rele = [f["fisier_local"] for f in man["fisiere"]
                if not (dest / f["fisier_local"]).exists() or sha256_fisier(dest / f["fisier_local"]) != f["sha256"]]
        print(f"{len(man['fisiere']) - len(rele)} / {len(man['fisiere'])} ok" + (f"; RĂU: {rele[:10]}" if rele else ""))
        sys.exit(1 if rele else 0)
    (dest / "fisiere").mkdir(parents=True, exist_ok=True)
    jurnal_l: list[str] = []

    def jurnal(t: str) -> None:
        jurnal_l.append(t)
        print(t, flush=True)

    client = Client(a.pauza)
    robots = urllib.robotparser.RobotFileParser()
    try:
        text_robots = client.ia(f"{a.baza}/robots.txt").decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"OPRIT: robots.txt nu se poate citi (HTTP {e.code}); nu descarc nimic. Condiția de rulare "
                         f"(Adrian, 23 dec 19:44): fără regulile site-ului citite, nu se aduce nimic.")
    except Exception as e:  # noqa: BLE001
        raise SystemExit(f"OPRIT: robots.txt nu se poate citi ({type(e).__name__}: {e}); nu descarc nimic")
    robots.parse(text_robots.splitlines())
    jurnal(f"robots.txt citit ({len(text_robots)} caractere)")
    if not robots.can_fetch(AGENT, f"{a.baza}/{a.ani[0]}/"):
        raise SystemExit("OPRIT: robots.txt nu dă voie la paginile de subiecte; nu descarc nimic")
    acum = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    fisiere, termeni, citite = cauta(client, robots, a.ani, a.pagini, jurnal, a.baza)
    jurnal(f"pagini citite: {len(citite)}; legături spre fișiere: {len(fisiere)}")
    intrari: list[dict] = []
    respinse = 0
    for url, info in sorted(fisiere.items()):
        nume = urllib.parse.unquote(url.rsplit("/", 1)[-1])
        cls = clasifica(url, nume)
        if info["ext"] == ".pdf" and cls is None:
            respinse += 1
            continue
        if info["ext"] == ".zip" and cls is None and not re.search(r"(?i)roman|matemat|e_[ac]_", nume):
            respinse += 1
            continue
        if not robots.can_fetch(AGENT, url):
            jurnal(f"robots.txt nu dă voie: {url}")
            continue
        try:
            continut = client.ia(url)
        except Exception as e:  # noqa: BLE001
            jurnal(f"nu s-a descărcat: {url} ({type(e).__name__}: {e})")
            continue
        if info["ext"] == ".pdf":
            adauga(intrari, dest, continut, url, nume, None, info, cls, acum)
            continue
        try:
            z = zipfile.ZipFile(io.BytesIO(continut))
        except zipfile.BadZipFile:
            jurnal(f"zip stricat: {url}")
            continue
        (dest / "fisiere" / "zip").mkdir(exist_ok=True)
        (dest / "fisiere" / "zip" / f"{sha256_octeti(continut)[:16]}_{nume}").write_bytes(continut)
        for m in z.namelist():
            if not m.lower().endswith(".pdf"):
                continue
            mn = m.rsplit("/", 1)[-1]
            c2 = clasifica(url.rsplit("/", 1)[0] + "/" + m, mn)
            if c2 is None:
                respinse += 1
                continue
            adauga(intrari, dest, z.read(m), url, mn, m, info, c2, acum)
    man = {"nume": "R4 — subiectele oficiale EN VIII și Bacalaureat (doar examen)", "gazda": GAZDA,
           "data_descarcarii": acum, "ani": a.ani, "pagini_citite": len(citite), "cereri": client.cereri,
           "respinse_la_clasificare": respinse, "termeni_gasiti": termeni[:50], "jurnal": jurnal_l[-200:],
           "regula": "doar ca examen, niciodată ca text de învățare; textele nu intră în hub (Adrian, 23 dec 2026 10:48)",
           "fisiere": sorted(intrari, key=lambda f: (f["examen"], f["an"] or 0, f["sesiune"], f["proba"], f["nume"]))}
    (dest / MANIFEST).write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    pe = {}
    for f in intrari:
        k = f"{f['examen']} {f['an']} {f['sesiune']} {f['proba']} {f['fel']}"
        pe[k] = pe.get(k, 0) + 1
    for k, v in sorted(pe.items()):
        print(f"  {k}: {v}")
    print(f"MANIFEST: {dest / MANIFEST} — {len(intrari)} fișiere, SHA-256 {sha256_fisier(dest / MANIFEST)}")
    if a.compara:
        alt = {(f["url"], f.get("membru_zip")): f["sha256"]
               for f in json.loads(a.compara.read_text(encoding="utf-8"))["fisiere"]}
        aici = {(f["url"], f.get("membru_zip")): f["sha256"] for f in intrari}
        dif = sorted(str(k) for k in set(alt) | set(aici) if alt.get(k) != aici.get(k))
        print(f"COMPARARE cu {a.compara.name}: {len(set(alt) & set(aici)) - len([k for k in set(alt) & set(aici) if alt[k] != aici[k]])}"
              f" la fel, {len(dif)} diferite sau lipsă" + (f": {dif[:10]}" if dif else ""))
        sys.exit(1 if dif else 0)


if __name__ == "__main__":
    main()
