"""§9, calea A′ — harta portalului de date deschise al Parlamentului European (`data.europarl.europa.eu`), DOAR NUMERE.

    python harta_a2.py --dest ~/kronos-masurare-a2 --descriere
    python harta_a2.py --dest ~/kronos-masurare-a2 --fise --cai CAI_A2.json --descriere-json HARTA_A2_DESCRIERE.json \
                       --date 2024-07-19 2024-10-10 2024-11-13 2024-11-14 2024-11-25 2024-11-26 2024-11-28 2024-12-16 \
                              2024-12-17 2024-12-19

Scris de agentul `examene`, 30 dec 2026 (versiunea 0.1). „Da”-ul lui Adrian pentru gazdă: `DECIZII.md`, 29 dec 21:45
(doar `data.europarl.europa.eu`; robots.txt și condițiile întâi; doar pentru textul de probă §9; nu intră în antrenare,
nu intră în hub). Programul **nu scrie nicio pagină pe disc** și nu scoate niciun rând din intervenții: doar numere,
nume de căi și de parametri, sume.

De ce în doi timpi: căile exacte ale interfeței nu le știu cuvânt cu cuvânt (le-am văzut doar într-un rezumat, 29 dec) și
nu le ghicesc. **Timpul 1, `--descriere`:** `robots.txt`, apoi pagina `/api/v2` și cel mult 3 fișiere de descriere a
interfeței legate din ea, pe aceeași gazdă, sub `/api/v2/` → `HARTA_A2_DESCRIERE.json`: căile, metodele, numele
parametrilor, valorile lor permise (de ex. felurile de documente), licența scrisă în descriere, rândurile despre licență
și limite (≤ 200 de caractere). **Timpul 2, `--fise`:** doar după ce `CAI_A2.json` e completat din descriere și fixat
(„fixat”: true, suma descrierii scrisă în el) — programul refuză orice cale sau parametru care nu apare în descriere.
Pentru fiecare zi: cel mult 2 cereri; din răspuns doar numărători (câte texte lungi au eticheta „ro”, ce valori au
câmpurile de limbă, spre ce gazde trimit legăturile) → `HARTA_A2.json`.

Pazele (ca la `aduce_a.py`, verificat de centru):
1. `robots.txt` întâi și trebuie să răspundă 200. Orice eroare (și 404, și 503 — portalul e închis de sărbători până pe
   4 ian 2027, Laboratorul 29 dec 22:40) = oprire. Un rând `Content-Signal` cu „=no” = oprire. Fiecare adresă doar dacă
   `robots.txt` o îngăduie și numelui programului, și lui `*`.
2. O singură gazdă, nicio redirecționare în afara ei; pe gazdă doar `/robots.txt`, `/api/v2` și ce e sub `/api/v2/`.
3. Doar zile după 7 aprilie 2024; cel mult 12 zile; o cerere la ≥ 2 s (limita portalului: 500 de cereri în 5 minute;
   noi: ≤ 150); ≤ 250 kB/s; 20 MB pe răspuns, 200 MB în total; ieșirea ≤ 900 kB.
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
from pathlib import Path

VERSIUNE = "0.1"
AGENT = f"Kronos-examene-harta-A2/{VERSIUNE} (portal date deschise, doar numere, doar masurare; fara antrenare)"
BAZA = "https://data.europarl.europa.eu"
RADACINA = "/api/v2"
DATA_LIMITA = date(2024, 4, 7)
MAX_ZILE = 12
MAX_SPEC = 3
MAX_CERERI_ZI = 2
IESIRE_MAX = 900_000
MB = 1024 * 1024
PAUZA_MINIMA = 2.0
VITEZA_KB = 250
LUNG_TEXT = 1000                                   # „text lung” = un șir de ≥ 1.000 de caractere
DESCRIERE = "HARTA_A2_DESCRIERE.json"
HARTA = "HARTA_A2.json"
_TERMENI = re.compile(r"(?i)licen[cțţst]|cc[ -]?by|creative commons|copyright|drept(ul|urile)? de autor|reuse|"
                      r"re-use|max(imum)? number of requests|requests? (per|in)|rate limit|user-agent|robot")
_SPEC_RE = re.compile(r"""["'(=\s](/api/v2/[A-Za-z0-9_./-]*(?:openapi|swagger|api-docs)[A-Za-z0-9_./-]*)""", re.I)
_LANG_CHEIE = re.compile(r"(?i)lang")
_LICENTA_CHEIE = re.compile(r"(?i)licen|rights")
LIMBI_UE = {"bg", "es", "cs", "da", "de", "et", "el", "en", "fr", "ga", "hr", "it", "lv", "lt", "hu", "mt", "nl", "pl",
            "pt", "ro", "sk", "sl", "fi", "sv"}


class Oprire(SystemExit):
    def __init__(self, mesaj: str):
        super().__init__(f"OPRIT: {mesaj}")


class Refuzat(Exception):
    """Redirecționare spre altă gazdă sau adresă în afara `/api/v2`."""


class PreaMare(Exception):
    pass


class PlafonTotal(Exception):
    pass


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def gazda_de(url: str) -> str:
    return urllib.parse.urlsplit(url).netloc.lower()


def cale_ingaduita(cale: str) -> bool:
    return cale == "/robots.txt" or cale == RADACINA or cale.startswith(RADACINA + "/")


class _DoarAceeasiGazda(urllib.request.HTTPRedirectHandler):
    def __init__(self, gazda: str, jurnal):
        self.gazda, self.jurnal = gazda, jurnal

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        newurl = urllib.parse.urljoin(req.full_url, newurl)
        if gazda_de(newurl) != self.gazda or not cale_ingaduita(urllib.parse.urlsplit(newurl).path):
            self.jurnal(f"redirecționare refuzată: {req.full_url} → {newurl}")
            raise Refuzat(f"{req.full_url} → {newurl}")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


class Client:
    def __init__(self, baza: str, pauza: float = PAUZA_MINIMA, viteza_kb: float = VITEZA_KB,
                 max_fisier: int = 20 * MB, max_total: int = 200 * MB, jurnal=print,
                 ceas=time.monotonic, dormi=time.sleep):
        if not viteza_kb or viteza_kb <= 0:
            raise ValueError("--viteza-max-kb trebuie să fie mai mare ca 0")
        self.baza, self.gazda = baza.rstrip("/"), gazda_de(baza)
        self.pauza = max(pauza, PAUZA_MINIMA)
        self.viteza = viteza_kb * 1000.0
        self.bucata = max(1024, min(64 * 1024, int(self.viteza / 8)))
        self.max_fisier, self.max_total = max_fisier, max_total
        self.ceas, self.dormi, self.jurnal = ceas, dormi, jurnal
        self.ultima, self.cereri, self.descarcat = -1e9, 0, 0
        self.pauze: list[float] = []
        self.opener = urllib.request.build_opener(_DoarAceeasiGazda(self.gazda, jurnal))

    def ia(self, url: str, accept: str | None = None) -> tuple[bytes, dict]:
        p = urllib.parse.urlsplit(url)
        if gazda_de(url) != self.gazda or not cale_ingaduita(p.path):
            raise Refuzat(f"în afara gazdei / a căii {RADACINA}: {url}")
        astept = self.pauza - (self.ceas() - self.ultima)
        if astept > 0:
            self.dormi(astept)
        if self.cereri:
            self.pauze.append(self.ceas() - self.ultima)
        self.ultima = self.ceas()
        self.cereri += 1
        antet = {"User-Agent": AGENT}
        if accept:
            antet["Accept"] = accept
        with self.opener.open(urllib.request.Request(url, headers=antet), timeout=60) as r:
            final = r.geturl()
            if gazda_de(final) != self.gazda or not cale_ingaduita(urllib.parse.urlsplit(final).path):
                raise Refuzat(f"{url} → {final}")
            info = {"cod": getattr(r, "status", None), "fel_continut": r.headers.get("Content-Type", "") or ""}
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


def citeste_robots(client: Client, jurnal):
    url = f"{client.baza}/robots.txt"
    try:
        b, info = client.ia(url)
    except urllib.error.HTTPError as e:
        raise Oprire(f"robots.txt nu se poate citi (HTTP {e.code}); nu cer nimic altceva. La A′ orice eroare = oprire "
                     f"(503 = portalul închis; se reia după redeschidere, fără ocolire).")
    except Exception as e:  # noqa: BLE001
        raise Oprire(f"robots.txt nu se poate citi ({type(e).__name__}: {e}); nu cer nimic altceva")
    if info["cod"] != 200:
        raise Oprire(f"robots.txt a răspuns {info['cod']}, nu 200")
    text = b.decode("utf-8", "replace")
    semnale = [r.strip() for r in text.splitlines() if r.strip().lower().startswith("content-signal")]
    interzise = [r for r in semnale if re.search(r"=\s*no\b", r, re.I)]
    stare = {"cod": info["cod"], "octeti": len(b), "sha256": sha256(b), "content_signal": semnale}
    jurnal(f"robots.txt citit ({len(b)} octeți, SHA-256 {stare['sha256']}); Content-Signal: {semnale or 'niciunul'}")
    if interzise:
        raise Oprire(f"robots.txt are semnale care opresc folosirea: {interzise}; se scrie la centru.")
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(text.splitlines())
    return rp, stare


def ingaduit(rp, url: str) -> bool:
    return rp.can_fetch(AGENT, url) and rp.can_fetch("*", url)


def randuri_termeni(text: str, maxim: int = 30) -> list[str]:
    """Rânduri scurte (≤ 200 de caractere) despre licență și limite, din paginile de descriere (nu din intervenții)."""
    ies: list[str] = []
    for bucata in re.split(r"<[^>]+>|\n|\\n", text):
        t = " ".join(bucata.split())
        if t and len(t) <= 200 and _TERMENI.search(t) and t not in ies:
            ies.append(t)
            if len(ies) >= maxim:
                break
    return ies


def descrie_spec(spec: dict) -> dict:
    """Din descrierea OpenAPI: doar nume (căi, metode, parametri), valorile permise și licența."""
    info = spec.get("info") or {}
    lic = info.get("license") or {}
    cai = {}
    for cale, ops in sorted((spec.get("paths") or {}).items())[:400]:
        if not isinstance(ops, dict):
            continue
        comuni = ops.get("parameters") or []
        d = {}
        for metoda, op in ops.items():
            if metoda.lower() not in ("get", "head") or not isinstance(op, dict):
                continue
            param = {}
            for pr in (comuni + (op.get("parameters") or []))[:60]:
                if not isinstance(pr, dict) or "name" not in pr:
                    continue
                sch = pr.get("schema") or {}
                enum = sch.get("enum") or (sch.get("items") or {}).get("enum") or pr.get("enum") or []
                param[str(pr["name"])[:80]] = {"in": pr.get("in"), "obligatoriu": bool(pr.get("required")),
                                               "valori": [str(v)[:60] for v in enum[:80]]}
            d[metoda.lower()] = {"parametri": param}
        cai[cale[:200]] = d
    servere = [str(s.get("url", ""))[:200] for s in (spec.get("servers") or []) if isinstance(s, dict)]
    return {"titlu": str(info.get("title", ""))[:200], "versiune": str(info.get("version", ""))[:40],
            "licenta": {"nume": str(lic.get("name", ""))[:200], "url": str(lic.get("url", ""))[:200]},
            "servere": servere[:10], "nr_cai": len(spec.get("paths") or {}), "cai": cai,
            "randuri_despre_licenta_si_limite": randuri_termeni(str(info.get("description", "")), 20)}


def descriere(client: Client, rp, jurnal) -> dict:
    surse, specuri = [], []
    url = client.baza + RADACINA
    if not ingaduit(rp, url):
        return {"surse": [{"url": url, "stare": "sărită: robots.txt nu îngăduie"}], "specuri": []}
    try:
        b, info = client.ia(url)
    except urllib.error.HTTPError as e:
        return {"surse": [{"url": url, "stare": f"HTTP {e.code}"}], "specuri": []}
    except (Refuzat, PreaMare) as e:
        return {"surse": [{"url": url, "stare": f"refuzată: {e}"}], "specuri": []}
    text = b.decode("utf-8", "replace")
    legate, in_afara, sub_api = [], 0, []
    for m in _SPEC_RE.finditer(text):
        u = urllib.parse.urljoin(url + "/", m.group(1))
        if u not in legate:
            legate.append(u)
    for m in re.finditer(r"""(?:href|src|url)\s*[=:]\s*["']([^"']+)["']""", text, re.I):
        u = urllib.parse.urljoin(url + "/", m.group(1))
        cu = urllib.parse.urlsplit(u).path
        if gazda_de(u) != client.gazda or not cale_ingaduita(cu):
            in_afara += 1
        elif cu not in sub_api and len(sub_api) < 40:
            sub_api.append(cu[:200])
    surse.append({"url": url, "stare": "citită", **info, "octeti": len(b), "sha256": sha256(b),
                  "descrieri_legate": legate[:10], "legaturi_in_afara_caii": in_afara, "cai_legate_sub_api": sub_api,
                  "randuri_despre_licenta_si_limite": randuri_termeni(text)})
    try:
        js = json.loads(text)
        if isinstance(js, dict) and "paths" in js:
            specuri.append({"url": url, **descrie_spec(js)})
    except ValueError:
        pass
    for u in legate[:MAX_SPEC]:
        if not ingaduit(rp, u):
            surse.append({"url": u, "stare": "sărită: robots.txt nu îngăduie"})
            continue
        try:
            b2, info2 = client.ia(u, accept="application/json")
        except urllib.error.HTTPError as e:
            surse.append({"url": u, "stare": f"HTTP {e.code}"})
            continue
        except (Refuzat, PreaMare) as e:
            surse.append({"url": u, "stare": f"refuzată: {e}"})
            continue
        rez = {"url": u, "stare": "citită", **info2, "octeti": len(b2), "sha256": sha256(b2)}
        try:
            js = json.loads(b2.decode("utf-8", "replace"))
            rez["e_openapi"] = isinstance(js, dict) and "paths" in js
            if rez["e_openapi"]:
                specuri.append({"url": u, **descrie_spec(js)})
        except ValueError:
            rez["e_openapi"] = False     # YAML sau altceva: doar suma; se scrie, nu se ghicește
        surse.append(rez)
        jurnal(f"descriere {u}: {rez['stare']}, {len(b2)} octeți")
    return {"surse": surse, "specuri": specuri}


# ---------- timpul 2: fișele zilelor ----------

def _regex_cale(spec_cale: str, prefix: str) -> re.Pattern:
    bucati = re.split(r"(\{[^}]+\})", spec_cale)
    return re.compile("^" + re.escape(prefix) + "".join("[^/]+" if b.startswith("{") else re.escape(b)
                                                        for b in bucati) + "$")


def verifica_cai(cai: dict, desc: dict, desc_sha: str) -> list[dict]:
    """Refuză orice cale sau parametru care nu apare în descriere. Întoarce cererile verificate."""
    if cai.get("fixat") is not True:
        raise Oprire("CAI_A2.json nu e fixat („fixat”: true) — se completează din descriere și se fixează întâi")
    if cai.get("descriere_sha256") != desc_sha:
        raise Oprire(f"suma descrierii nu se potrivește: în CAI {cai.get('descriere_sha256')}, fișierul {desc_sha}")
    cereri = cai.get("cereri") or []
    if not 1 <= len(cereri) <= MAX_CERERI_ZI:
        raise Oprire(f"CAI_A2.json: între 1 și {MAX_CERERI_ZI} cereri pe zi")
    cunoscute = []
    for sp in desc.get("specuri", []):
        servere = [urllib.parse.urlsplit(s).path.rstrip("/") for s in sp.get("servere", []) if s] or [RADACINA]
        for c, ops in sp.get("cai", {}).items():
            for pre in servere:
                cunoscute.append((_regex_cale(c, pre), (ops.get("get") or {}).get("parametri", {})))
    for cer in cereri:
        cale = cer.get("cale", "").replace("{data}", "2024-01-01")
        if not cale_ingaduita(cale) or cale == "/robots.txt":
            raise Oprire(f"cale în afara {RADACINA}: {cer.get('cale')}")
        potrivite = [p for rx, p in cunoscute if rx.match(cale)]
        if not potrivite:
            raise Oprire(f"calea {cer.get('cale')} nu apare în descriere — nu se ghicește")
        for nume, val in (cer.get("parametri") or {}).items():
            pp = potrivite[0].get(nume)
            if pp is None:
                raise Oprire(f"parametrul {nume!r} nu apare în descriere la {cer.get('cale')}")
            if pp.get("valori") and "{data}" not in str(val) and str(val) not in pp["valori"]:
                raise Oprire(f"valoarea {val!r} a parametrului {nume!r} nu e printre cele permise")
    return cereri


def _tipar(u: str) -> str:
    return re.sub(r"\d", "N", urllib.parse.urlsplit(u).path)[:120]


def descrie_raspuns(b: bytes, fel: str) -> dict:
    """Doar numere despre un răspuns: niciun șir de text nu iese de aici (în afară de valorile câmpurilor de limbă și
    de licență, scurte)."""
    rez: dict = {"e_json": False}
    try:
        js = json.loads(b.decode("utf-8", "replace"))
    except ValueError:
        t = b.decode("utf-8", "replace")
        rez["atribute_lang"] = dict(Counter(m.group(1).lower() for m in
                                            re.finditer(r"""(?:xml:)?lang\s*=\s*["']([A-Za-z-]{2,8})["']""", t))
                                    .most_common(30))
        return rez
    rez["e_json"] = True
    chei, val_lang, texte, licenta, etichete = Counter(), Counter(), Counter(), [], Counter()
    gazde, tipare = Counter(), Counter()
    obiecte = 0

    def sir(s: str, eticheta: str | None) -> None:
        if s.startswith(("http://", "https://")):
            gazde[gazda_de(s)] += 1
            tipare[_tipar(s)] += 1
            return
        if len(s) >= LUNG_TEXT:
            e = (eticheta or "fără-etichetă").lower()
            texte[f"{e}|lungi"] += 1
            texte[f"{e}|caractere"] += len(s)

    def mergi(x, cheie: str = "", eticheta: str | None = None, adanc: int = 0) -> None:
        nonlocal obiecte
        if adanc > 40:
            return
        if isinstance(x, dict):
            obiecte += 1
            et = x.get("@language") if isinstance(x.get("@language"), str) else eticheta
            if isinstance(x.get("@language"), str):
                etichete[x["@language"][:20]] += 1
            for k, v in x.items():
                chei[str(k)[:60]] += 1
                if _LANG_CHEIE.search(str(k)) and isinstance(v, (str, int)) and str(k) != "@language":
                    val_lang[f"{str(k)[:40]}={str(v)[:80]}"] += 1
                if _LICENTA_CHEIE.search(str(k)) and isinstance(v, str) and len(v) <= 200 and len(licenta) < 10 \
                        and v not in licenta:
                    licenta.append(v)
                if isinstance(v, str) and k not in ("@language",):
                    if len(v) < LUNG_TEXT and _LANG_CHEIE.search(str(k)):
                        continue
                    sir(v, et)
                elif isinstance(v, dict) and v and k != "@context" and all(str(a).lower() in LIMBI_UE for a in v):
                    # hartă limbă → text (de ex. {"ro": "…", "en": "…"})
                    for lb, t in v.items():
                        if isinstance(t, str):
                            etichete[lb.lower()] += 1
                            sir(t, lb)
                        else:
                            mergi(t, lb, et, adanc + 1)
                else:
                    mergi(v, str(k), et, adanc + 1)
        elif isinstance(x, list):
            for y in x[:100000]:
                mergi(y, cheie, eticheta, adanc + 1)
        elif isinstance(x, str):
            sir(x, eticheta)

    mergi(js)
    rez.update({"obiecte": obiecte, "chei": dict(chei.most_common(60)), "campuri_de_limba": dict(val_lang.most_common(40)),
                "etichete_de_limba": dict(etichete.most_common(30)),
                "texte_lungi_pe_eticheta": dict(sorted(texte.items())), "legaturi_gazde": dict(gazde.most_common(15)),
                "legaturi_tipare": dict(tipare.most_common(30)), "valori_licenta": licenta})
    return rez


def fise(client: Client, rp, cereri: list[dict], zile: list[date], jurnal) -> dict:
    pagini = []
    for d in zile[:MAX_ZILE]:
        for i, cer in enumerate(cereri):
            cale = cer["cale"].replace("{data}", d.isoformat())
            par = {k: str(v).replace("{data}", d.isoformat()) for k, v in (cer.get("parametri") or {}).items()}
            url = client.baza + cale + ("?" + urllib.parse.urlencode(par) if par else "")
            rez = {"data": d.isoformat(), "cererea": i, "url": url}
            if d <= DATA_LIMITA:
                rez["stare"] = "sărită: nu e după 7 apr 2024"
            elif not ingaduit(rp, url):
                rez["stare"] = "sărită: robots.txt nu îngăduie"
            else:
                try:
                    b, info = client.ia(url, accept=cer.get("accept"))
                    rez.update({"stare": "citită", **info, "octeti": len(b), "sha256": sha256(b),
                                **descrie_raspuns(b, info["fel_continut"])})
                except urllib.error.HTTPError as e:
                    rez["stare"] = f"HTTP {e.code}"
                except (Refuzat, PreaMare) as e:
                    rez["stare"] = f"refuzată: {e}"
            jurnal(f"fișa {d} / {i}: {rez['stare']}")
            pagini.append(rez)
    return {"raspunsuri": pagini}


def scrie_json(tinta: Path, obiect: dict) -> Path:
    b = json.dumps(obiect, ensure_ascii=False, indent=1).encode("utf-8")
    if len(b) > IESIRE_MAX:
        raise Oprire(f"{tinta.name} ar avea {len(b)} octeți > {IESIRE_MAX}")
    tinta.write_bytes(b)
    return tinta


def main(argv: list[str] | None = None, ceas=time.monotonic, dormi=time.sleep) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dest", type=Path, required=True)
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--descriere", action="store_true")
    g.add_argument("--fise", action="store_true")
    p.add_argument("--cai", type=Path)
    p.add_argument("--descriere-json", type=Path)
    p.add_argument("--date", nargs="+", type=date.fromisoformat, default=[])
    p.add_argument("--pauza", type=float, default=PAUZA_MINIMA)
    p.add_argument("--viteza-max-kb", type=float, default=VITEZA_KB)
    p.add_argument("--baza", default=BAZA, help=argparse.SUPPRESS)      # doar pentru teste
    a = p.parse_args(argv)
    cereri = None
    if a.fise:
        if not (a.cai and a.descriere_json and a.date):
            raise Oprire("--fise cere --cai, --descriere-json și --date")
        if len(a.date) > MAX_ZILE:
            raise Oprire(f"cel mult {MAX_ZILE} zile")
        db = a.descriere_json.read_bytes()
        cereri = verifica_cai(json.loads(a.cai.read_text(encoding="utf-8")), json.loads(db.decode("utf-8")),
                              sha256(db))
    a.dest.mkdir(parents=True, exist_ok=True)
    jurnal_l: list[str] = []

    def jurnal(t: str) -> None:
        jurnal_l.append(t)
        print(t, flush=True)

    client = Client(a.baza, a.pauza, a.viteza_max_kb, jurnal=jurnal, ceas=ceas, dormi=dormi)
    jurnal(f"harta_a2 {VERSIUNE}; pauza {client.pauza:g} s; ≤ {client.viteza / 1000:g} kB/s; doar {client.gazda}"
           f"{RADACINA}")
    rp, stare_robots = citeste_robots(client, jurnal)
    comun = {"sursa": "A′ — portalul de date deschise al Parlamentului European", "gazda": client.gazda,
             "data_rularii": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
             "program": f"harta_a2.py {VERSIUNE}", "agent": AGENT, "robots": stare_robots,
             "temei": "„da”-ul lui Adrian, DECIZII.md 29 dec 2026 21:45 (gazda; doar măsurare §9)"}
    oprit = None
    try:
        h = descriere(client, rp, jurnal) if a.descriere else fise(client, rp, cereri, a.date, jurnal)
    except PlafonTotal as e:
        h, oprit = {}, f"plafonul total atins ({e})"
    nume = DESCRIERE if a.descriere else HARTA
    rez = {**comun, "fel": ("DESCRIEREA interfeței (doar nume și numere)" if a.descriere else
                            "HARTA fișelor (doar numere; nimic din intervenții)"), **h,
           "cereri": client.cereri, "octeti_descarcati": client.descarcat,
           "pauza_minima_masurata_s": round(min(client.pauze), 3) if client.pauze else None,
           "oprit": oprit, "jurnal": jurnal_l[-100:]}
    t = scrie_json(a.dest / nume, rez)
    print(f"{nume}: {t} — {client.cereri} cereri, {t.stat().st_size} octeți, SHA-256 {sha256(t.read_bytes())}")
    return 2 if oprit else 0


if __name__ == "__main__":
    sys.exit(main())
