"""§9, sursa A — din paginile aduse de `aduce_a.py`, construiește `proba_a.jsonl` după regula din `PROPUNERE_TEXT.md` §3 / §6.

    python construieste_a.py --dest D:/kronos/masurare_a --regula REGULA_A.json [--scoate lista_de_scos.txt]
                             [--iesire proba_a.jsonl]

Scris de agentul `examene`, 29 dec 2026 (versiunea 0.1). Programul nu scrie niciun cuvânt al lui: doar taie din pagini
intervențiile ținute **în română, în original**, și le pune pe rânduri. Nimic rescris; NFC și ș / ț le face `bpo.py`.

**Regula de citire a paginii** (care element e o intervenție, care e numele vorbitorului, care e un rând de procedură,
cum e marcată limba) stă în `REGULA_A.json` și **se fixează după harta de pe TUF** (`aduce_a.py --harta`), nu din
memorie. Cât timp `"fixat": false`, programul se oprește (cod 1) fără să scrie nimic.

Pașii (din `PROPUNERE_TEXT.md`, scriși înainte de orice cifră):
1. fiecare pagină din `MANIFEST_A.json`, cu suma verificată; data = data din adresă, **și** titlul trebuie să spună
   aceeași zi (altfel pagina iese: `data_nedovedita`); doar zilele după 7 apr 2024;
2. o intervenție = un element `bloc` din regulă; din ea se scot: elementele `vorbitor` (numele) și `procedura`;
   limba = semnul din regulă (de ex. „(RO)” la început, sau atributul `lang`); **intră doar cele marcate „RO”**;
   dacă regula spune că pagina română nu marchează intervențiile ținute în română (`"fara_semn_inseamna": "RO"`),
   atunci intră cele fără niciun semn — doar dacă harta a arătat asta și centrul a fixat regula;
3. mărimea: 1.000–30.000 de octeți (UTF-8), nimic tăiat la mijloc;
4. id-ul: `ep-AAAA-LL-ZZ-NNNN` (al câtelea bloc din zi), fără nume de persoane; id-urile din `--scoate` ies;
5. alegerea fără gust: ordinea după SHA-256 al id-ului; se iau până când sunt **≥ 200 de documente și ≥ 600.000 de
   octeți** (cel mult 1.000 de documente); verdictul §9 cere apoi ≥ 200 și ≥ 500.000 (altfel „DOAR SE SCRIE”);
6. ieșirea: `proba_a.jsonl` (`{id, text, data, sursa}`), `proba_a.raport.json` (doar numere, sume și lista id-urilor).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aduce_a import DATA_LIMITA, MANIFEST, Oprire, data_din_adresa, data_din_titlu, sha256  # noqa: E402

VERSIUNE = "0.1"
SURSA = "A-europarl-cre10-ro"
MIN_OCTETI, MAX_OCTETI = 1_000, 30_000
TINTA_DOC, TINTA_OCTETI, MAX_DOC = 200, 600_000, 1_000
VERDICT_DOC, VERDICT_OCTETI = 200, 500_000
CHEI_REGULA = ("bloc", "vorbitor", "procedura", "semn_limba")
_GOALE = {"br", "img", "hr", "meta", "link", "input", "col", "area", "base", "wbr", "source"}


def potriveste(sel: dict | None, tag: str, attrs: dict) -> bool:
    """`sel` = {"tag": "td", "clasa": "contents"} — clasa trebuie să fie printre clasele elementului."""
    if not sel:
        return False
    if sel.get("tag") and sel["tag"] != tag:
        return False
    if sel.get("clasa") and sel["clasa"] not in (attrs.get("class") or "").split():
        return False
    return True


class Taietor(HTMLParser):
    """Taie blocurile-intervenții. Pentru fiecare: paragrafele de text (fără vorbitor și procedură) și limba găsită."""

    def __init__(self, regula: dict) -> None:
        super().__init__(convert_charrefs=True)
        self.r = regula
        self.blocuri: list[dict] = []
        self._stiva: list[tuple[str, str | None]] = []   # (tag, rol) — rolul: bloc / scos / None
        self._cur: dict | None = None
        self._par: list[str] = []
        self._ignor = 0

    def _in(self, rol: str) -> bool:
        return any(r == rol for _, r in self._stiva)

    def _paragraf(self) -> None:
        t = " ".join("".join(self._par).split())
        self._par = []
        if t and self._cur is not None:
            self._cur["paragrafe"].append(t)

    def handle_starttag(self, tag, attrs):
        t, d = tag.lower(), dict(attrs)
        if t in ("script", "style"):
            self._ignor += 1
            return
        if t in _GOALE:
            if t == "br":
                self._paragraf()
            return
        rol = None
        if self._cur is None and potriveste(self.r["bloc"], t, d):
            rol = "bloc"
            self._cur = {"paragrafe": [], "lang": d.get("lang")}
        elif self._cur is not None and (potriveste(self.r.get("vorbitor"), t, d)
                                        or potriveste(self.r.get("procedura"), t, d)):
            rol = "scos"
        elif self._cur is not None and self._cur["lang"] is None and d.get("lang") and not self._in("scos"):
            self._cur["lang"] = d["lang"]
        if t in ("p", "div", "li", "td", "tr", "h1", "h2", "h3", "h4"):
            self._paragraf()
        self._stiva.append((t, rol))

    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("script", "style"):
            self._ignor = max(0, self._ignor - 1)
            return
        if t in _GOALE:
            return
        # închide până la eticheta potrivită (HTML-ul real nu e mereu bine închis)
        for i in range(len(self._stiva) - 1, -1, -1):
            if self._stiva[i][0] == t:
                scoase = self._stiva[i:]
                del self._stiva[i:]
                if t in ("p", "div", "li", "td", "tr", "h1", "h2", "h3", "h4") or any(r == "bloc" for _, r in scoase):
                    self._paragraf()
                if any(r == "bloc" for _, r in scoase) and self._cur is not None:
                    self.blocuri.append(self._cur)
                    self._cur = None
                return

    def handle_data(self, data):
        if self._ignor or self._cur is None or self._in("scos"):
            return
        self._par.append(data)

    def close(self):
        super().close()
        self._paragraf()
        if self._cur is not None:
            self.blocuri.append(self._cur)
            self._cur = None


def limba_si_text(bloc: dict, regula: dict) -> tuple[str | None, str]:
    sl = regula["semn_limba"]
    par = list(bloc["paragrafe"])
    if sl["fel"] == "paranteza_la_inceput":
        rx = re.compile(sl.get("regex", r"^\(([A-Z]{2})\)\s*"))
        for i, p in enumerate(par):
            m = rx.match(p)
            if m:
                rest = p[m.end():].strip()
                par[i] = rest
                return m.group(1).upper(), "\n".join(x for x in par if x)
            if p:
                break                       # semnul trebuie să fie la începutul primului paragraf cu text
        return regula.get("fara_semn_inseamna"), "\n".join(x for x in par if x)
    if sl["fel"] == "atribut_lang":
        lang = (bloc.get("lang") or "").split("-")[0].upper() or regula.get("fara_semn_inseamna")
        return lang, "\n".join(x for x in par if x)
    raise Oprire(f"semn_limba.fel necunoscut: {sl['fel']}")


def citeste_regula(cale: Path) -> tuple[dict, str]:
    b = cale.read_bytes()
    r = json.loads(b.decode("utf-8"))
    if r.get("fixat") is not True:
        raise Oprire(f"{cale.name}: regula nu e fixată (\"fixat\": false) — se fixează după harta de pe TUF; nu scriu nimic")
    for k in CHEI_REGULA:
        if k not in r:
            raise Oprire(f"{cale.name}: lipsește cheia „{k}”")
    if not isinstance(r["bloc"], dict) or not (r["bloc"].get("tag") or r["bloc"].get("clasa")):
        raise Oprire(f"{cale.name}: „bloc” trebuie să aibă tag sau clasă (altfel ar fi tot documentul)")
    if r.get("fara_semn_inseamna") not in (None, "RO"):
        raise Oprire(f"{cale.name}: fara_semn_inseamna poate fi doar null sau \"RO\"")
    return r, sha256(b)


def construieste(dest: Path, regula: dict, scoate: set[str]) -> tuple[list[dict], dict]:
    man = json.loads((dest / MANIFEST).read_text(encoding="utf-8"))
    n = Counter()
    toate: list[dict] = []
    for f in man["fisiere"]:
        cale = dest / f["fisier_local"]
        b = cale.read_bytes() if cale.exists() else None
        if b is None or sha256(b) != f["sha256"]:
            raise Oprire(f"suma nu se potrivește (sau lipsește): {f['fisier_local']} — rulează întâi aduce_a.py --verifica")
        n["pagini"] += 1
        d = data_din_adresa(f["url"])
        html = b.decode("utf-8", "replace")
        m = re.search(r"(?is)<title[^>]*>(.*?)</title>", html)
        dt = data_din_titlu(" ".join(m.group(1).split())) if m else None
        if d is None or dt != d:
            n["pagini_scoase_data_nedovedita"] += 1
            continue
        if d <= DATA_LIMITA:
            n["pagini_scoase_inainte_de_limita"] += 1
            continue
        tai = Taietor(regula)
        tai.feed(html)
        tai.close()
        for k, bloc in enumerate(tai.blocuri, 1):
            n["blocuri"] += 1
            limba, text = limba_si_text(bloc, regula)
            n[f"limba_{limba or 'fara_semn'}"] += 1
            if limba != "RO":
                continue
            id_ = f"ep-{d.isoformat()}-{k:04d}"
            o = len(text.encode("utf-8"))
            if o < MIN_OCTETI:
                n["ro_scoase_sub_1000_octeti"] += 1
                continue
            if o > MAX_OCTETI:
                n["ro_scoase_peste_30000_octeti"] += 1
                continue
            if id_ in scoate:
                n["ro_scoase_lista_de_scos"] += 1
                continue
            toate.append({"id": id_, "text": text, "data": d.isoformat(), "sursa": SURSA, "_o": o})
    n["ro_care_trec"] = len(toate)
    toate.sort(key=lambda x: hashlib.sha256(x["id"].encode("utf-8")).hexdigest())
    ales, octeti = [], 0
    for x in toate:
        if (len(ales) >= TINTA_DOC and octeti >= TINTA_OCTETI) or len(ales) >= MAX_DOC:
            break
        ales.append(x)
        octeti += x["_o"]
    for x in ales:
        x.pop("_o")
    verdict = ("SE POATE DA VERDICTUL (≥ 200 de documente și ≥ 500.000 de octeți)"
               if len(ales) >= VERDICT_DOC and octeti >= VERDICT_OCTETI else
               "DOAR SE SCRIE (sub 200 de documente sau sub 500.000 de octeți) → intră C, după PROPUNERE_TEXT.md §6")
    rap = {"numaratori": dict(sorted(n.items())), "documente": len(ales), "octeti": octeti, "verdict_posibil": verdict,
           "zile": sorted({x["data"] for x in ales}), "id_uri": [x["id"] for x in ales]}
    return ales, rap


def main(argv: list[str] | None = None) -> int:
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:  # noqa: BLE001
            pass
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dest", type=Path, required=True, help="dosarul lui aduce_a.py (cu MANIFEST_A.json)")
    p.add_argument("--regula", type=Path, required=True)
    p.add_argument("--scoate", type=Path, default=None, help="un id pe rând (lista de scos după scurgeri)")
    p.add_argument("--iesire", type=Path, default=None)
    a = p.parse_args(argv)
    regula, suma_regula = citeste_regula(a.regula)
    iesire = a.iesire or (a.dest / "proba_a.jsonl")
    raport = iesire.with_suffix(".raport.json")
    if iesire.exists() or raport.exists():
        raise Oprire(f"ieșirea există deja: {iesire} — nu suprascriu")
    scoate = set()
    if a.scoate:
        scoate = {r.strip() for r in a.scoate.read_text(encoding="utf-8").splitlines() if r.strip()}
    ales, rap = construieste(a.dest, regula, scoate)
    b = "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in ales).encode("utf-8")
    iesire.write_bytes(b)
    rap = {"program": f"construieste_a.py {VERSIUNE}", "regula_sha256": suma_regula, "scoase_cerute": len(scoate),
           "iesire": iesire.name, "iesire_octeti": len(b), "iesire_sha256": sha256(b), **rap}
    raport.write_text(json.dumps(rap, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{iesire.name}: {rap['documente']} documente, {rap['octeti']} octeți de text, SHA-256 {rap['iesire_sha256']}")
    print(f"  {rap['verdict_posibil']}")
    print(f"  numărători: {rap['numaratori']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
