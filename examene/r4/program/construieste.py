"""Face itemii R4 din fișierele aduse de `aduce.py` (pe mașina unde stau fișierele; nimic nu intră în hub).

    python construieste.py --dest D:/kronos/examene_r4 [--extractor propriu] [--al-doilea pdftotext]

Intră: `MANIFEST_R4_SURSE.json` + PDF-urile din `--dest/fisiere/`. Iese, tot în `--dest`:
- `text/<sha256>.txt` — textul fiecărui PDF (cu numele extractorului în `raport_construire.json`);
- `itemi_r4.jsonl` — itemii, câte un rând pe variantă (la alegere) sau pe document (la biți);
- `raport_construire.json` — pe fiecare fișier: câți itemi au intrat, câți nu și de ce;
- `previzualizare.txt` — primii itemi, ca un om să vadă dacă tăierea e bună;
- `MANIFEST.json` + `SHA256SUMS` — sumele, ca `noteaza.py` să refuze orice fișier schimbat.

Părțile (fixate în `PREINREGISTRARE.md`, înainte de orice cifră):
- **R4-EN-MAT**: EN VIII matematică, Subiectele I și II — itemi cu variantele a)–d) din subiect; varianta corectă =
  litera din barem. Se notează alegerea (biți pe variantă, ca la RAT-1).
- **R4-EN-RO**: EN VIII română — doar itemii cu variantele a)–d) din subiect și o singură literă la acel item în barem;
  promptul are în față textul (textele) de la începutul subiectului.
- **R4-BAC-MAT** (informativ): Bac E.c, Subiectul I — biți pe octet pe rezolvarea din barem (fără punctaje),
  cu enunțul în față.
- **R4-BAC-RO** (informativ): Bac E.a, Subiectul I — biți pe octet pe textul dat spre citire.
Un item intră **doar dacă** tăierea e curată (regulile din `taie_variante` și `litera_din_barem`); altfel se scrie de ce
nu a intrat. Nimic nu e completat, ghicit sau rescris: textul e cel din PDF, normalizat (ș/ț, spații).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (DATA_REGULII, TEMEI, cheie_pereche, normalizeaza, prompt_alegere, scrie_jsonl,  # noqa: E402
                   sha256_fisier)
from pdftext import PdfNecitit, text_pdf  # noqa: E402

ITEMI = "itemi_r4.jsonl"
MANIFEST_SURSE = "MANIFEST_R4_SURSE.json"
LITERE = "abcd"

# ---------------------------------------------------------------- tăierea textului
_SUBIECT = re.compile(r"(?im)^\s*SUBIECTUL\s+(?:(?:al\s+)?(I{1,3})(?:-lea)?|(I))\b\.?")
_SUBSOL = re.compile(r"(?i)^(?:pagina\s+\d+\s+din\s+\d+|probă\s+scrisă.*|evaluarea\s+națională.*|examenul\s+de\s+"
                     r"bacalaureat.*|ministerul\s+educației.*|centrul\s+național.*|test(?:ul)?\s+\d+|varianta\s+\d+|"
                     r"model|\d+\s*/\s*\d+|•\s*toate\s+subiectele.*|•\s*timpul\s+de\s+lucru.*|•\s*se\s+acordă.*)$")
_ITEM = re.compile(r"(?m)^\s*(?:\(?\d+\s*p(?:uncte)?\)?\s+)?(\d{1,2})\.\s+(?=\S)")
_VARIANTA = re.compile(r"(?<![0-9A-Za-zĂÂÎȘȚăâîșț])([a-d])\)\s*")
_PUNCTAJ = re.compile(r"(?<![0-9A-Za-z])\d+\s*p(?:uncte)?\b\.?")


def curata(text: str) -> str:
    rand = [r for r in normalizeaza(text).split("\n") if r != "\f" and not _SUBSOL.match(r)]
    return "\n".join(rand)


def sectiuni(text: str) -> dict[str, str]:
    """„I” / „II” / „III” → textul acelei secțiuni (de la titlu până la titlul următor)."""
    poz = [(m.start(), m.end(), (m.group(1) or m.group(2)).upper()) for m in _SUBIECT.finditer(text)]
    rez: dict[str, str] = {}
    for k, (a, b, nume) in enumerate(poz):
        sf = poz[k + 1][0] if k + 1 < len(poz) else len(text)
        if nume not in rez:                 # prima apariție (titlurile se repetă uneori în subsol)
            rez[nume] = text[b:sf]
    return rez


def itemi_numerotati(sect: str) -> tuple[str, list[tuple[int, str]]]:
    """(textul de dinaintea primului item, [(număr, textul itemului)]), doar dacă numerele cresc din 1 câte 1."""
    m = list(_ITEM.finditer(sect))
    ales, astept = [], 1
    for x in m:
        if int(x.group(1)) == astept:
            ales.append(x)
            astept += 1
    if not ales:
        return sect, []
    inainte = sect[: ales[0].start()]
    rez = []
    for k, x in enumerate(ales):
        sf = ales[k + 1].start() if k + 1 < len(ales) else len(sect)
        rez.append((int(x.group(1)), sect[x.end(): sf]))
    return inainte, rez


def _un_rand(t: str) -> str:
    return " ".join(_PUNCTAJ.sub(" ", t).split())


def taie_variante(item: str) -> tuple[str, list[str]] | str:
    """(enunț, [a, b, c, d]) sau motivul pentru care itemul nu intră."""
    m = list(_VARIANTA.finditer(item))
    if not m:
        return "fără variante a)–d)"
    # ultima apariție a fiecărei litere, în ordine a < b < c < d
    ultima = {}
    for x in m:
        ultima[x.group(1)] = x
    if set(ultima) != set(LITERE):
        return "nu are toate cele patru variante"
    poz = [ultima[c] for c in LITERE]
    if any(poz[k].start() >= poz[k + 1].start() for k in range(3)):
        return "variantele nu sunt în ordine"
    if sum(1 for x in m if x.start() < poz[0].start() and x.group(1) in LITERE) > 0:
        return "litere a)–d) și în enunț (tăiere nesigură)"
    enunt = _un_rand(item[: poz[0].start()])
    var = [_un_rand(item[poz[k].end(): poz[k + 1].start() if k < 3 else len(item)]) for k in range(4)]
    if len(enunt) < 10:
        return "enunț prea scurt (probabil formulă sau desen)"
    for v in var:
        if not v or not re.search(r"[0-9A-Za-zĂÂÎȘȚăâîșț]", v):
            return "variantă goală (probabil formulă sau desen)"
        if len(v) > 300:
            return "variantă prea lungă (tăiere nesigură)"
        if "\ufffd" in v or re.search(r"[\ue000-\uf8ff]", v):
            return "semne necitite în variantă"
    if "\ufffd" in enunt or re.search(r"[\ue000-\uf8ff]", enunt):
        return "semne necitite în enunț"
    if len({v.lower() for v in var}) < 4:
        return "variante identice după tăiere"
    return enunt, var


def litera_din_barem(sect_barem: str, numar: int) -> str | None:
    """Litera de la itemul `numar` din barem, doar dacă e una singură (altfel None)."""
    _ina, itemi = itemi_numerotati(sect_barem)
    for n, t in itemi:
        if n == numar:
            litere = {x.group(1) for x in _VARIANTA.finditer(t)}
            return litere.pop() if len(litere) == 1 else None
    return None


def pasaj_romana(inainte: str) -> str:
    """Textul de citit din fața itemilor (fără rândurile de instrucțiuni și fără titlul părții A)."""
    rand = []
    for r in inainte.split("\n"):
        if re.match(r"(?i)^\s*(?:\(?\d+\s*(?:de\s+)?puncte\)?|citește|citiți|răspunde|scrie|notează|A\.|B\.)\s*",
                    r) and len(r) < 120:
            continue
        rand.append(r)
    return " ".join(" ".join(rand).split())


# ---------------------------------------------------------------- itemii
def itemi_alegere(doc_id: str, examen: str, subiect: str, barem: str, meta: dict, raport: dict) -> list[dict]:
    s_sub, s_bar = sectiuni(subiect), sectiuni(barem)
    ales_sect = ("I", "II") if examen == "R4-EN-MAT" else ("I", "II")
    rez = []
    for sect in ales_sect:
        if sect not in s_sub:
            raport["motive"][f"lipsește Subiectul {sect} în subiect"] += 1
            continue
        if sect not in s_bar:
            raport["motive"][f"lipsește Subiectul {sect} în barem"] += 1
            continue
        inainte, itemi = itemi_numerotati(s_sub[sect])
        pasaj = pasaj_romana(inainte) if examen == "R4-EN-RO" else ""
        for n, t in itemi:
            tv = taie_variante(t)
            if isinstance(tv, str):
                if examen == "R4-EN-MAT" or tv != "fără variante a)–d)":
                    raport["motive"][tv] += 1
                continue
            lit = litera_din_barem(s_bar[sect], n)
            if lit is None:
                raport["motive"]["litera din barem lipsește sau nu e una singură"] += 1
                continue
            enunt, var = tv
            grup = f"{doc_id}-s{sect}-{n:02d}"
            prompt = prompt_alegere(pasaj, enunt)
            for k, v in enumerate(var):
                rez.append({"id": f"{grup}-v{k}", "examen": examen, "grup": grup, "conditie": "alegere",
                            "prompt": prompt, "raspuns": " " + v, "corect": LITERE[k] == lit,
                            "pasaj": bool(pasaj), **meta})
            raport["intrati"] += 1
    return rez


def _fara_punctaje(t: str) -> str:
    t = re.sub(r"(?im)^\s*\d+\s*p\s*$", "", t)
    t = _PUNCTAJ.sub(" ", t)
    return "\n".join(" ".join(r.split()) for r in t.split("\n") if r.strip())


def itemi_biti(doc_id: str, examen: str, subiect: str, barem: str, meta: dict, raport: dict) -> list[dict]:
    s_sub, s_bar = sectiuni(subiect), sectiuni(barem)
    if "I" not in s_sub:
        raport["motive"]["lipsește Subiectul I în subiect"] += 1
        return []
    if examen == "R4-BAC-MAT":
        if "I" not in s_bar:
            raport["motive"]["lipsește Subiectul I în barem"] += 1
            return []
        prompt = "Enunț:\n" + _fara_punctaje(s_sub["I"]) + "\nRezolvare:\n"
        raspuns = _fara_punctaje(s_bar["I"])
    else:
        inainte, _it = itemi_numerotati(s_sub["I"])
        prompt, raspuns = "Text:\n", pasaj_romana(inainte)
    if len(raspuns) < 200:
        raport["motive"]["text prea scurt după tăiere"] += 1
        return []
    raport["intrati"] += 1
    return [{"id": f"{doc_id}-sI-doc", "examen": examen, "grup": f"{doc_id}-sI", "conditie": "biti",
             "prompt": prompt, "raspuns": raspuns, "corect": None, "pasaj": examen == "R4-BAC-RO", **meta}]


def perechi(fisiere: list[dict]) -> tuple[list[tuple[dict, dict]], list[dict]]:
    grup: dict[tuple, dict] = defaultdict(dict)
    for f in fisiere:
        k = (f["examen"], f["proba"], f["sesiune"], f["an"], cheie_pereche(f["nume"]))
        if f["fel"] in grup[k]:
            grup[k][f["fel"] + "_dublu"] = f
        grup[k][f["fel"]] = f
    bune, singure = [], []
    for k, v in sorted(grup.items(), key=lambda x: str(x[0])):
        if "subiect" in v and "barem" in v:
            bune.append((v["subiect"], v["barem"]))
        else:
            singure.extend(x for x in v.values())
    return bune, singure


def examen_de(f: dict) -> str:
    return {("EN", "matematica"): "R4-EN-MAT", ("EN", "romana"): "R4-EN-RO",
            ("BAC", "matematica"): "R4-BAC-MAT", ("BAC", "romana"): "R4-BAC-RO"}[(f["examen"], f["proba"])]


def _itemi(dest: Path, man: dict, extractor: str, scrie_text: bool) -> tuple[list, list, list, list]:
    texte: dict[str, str] = {}
    folosit: dict[str, str] = {}
    rapoarte: list[dict] = []
    for f in man["fisiere"]:
        cale = dest / f["fisier_local"]
        if sha256_fisier(cale) != f["sha256"]:
            raise SystemExit(f"REFUZ: {f['fisier_local']} nu are suma din manifest")
        try:
            t, cine = text_pdf(cale, extractor)
        except PdfNecitit as e:
            rapoarte.append({"fisier": f["nume"], "sha256": f["sha256"], "necitit": str(e)})
            continue
        if scrie_text:
            (dest / "text" / f"{f['sha256']}.txt").write_text(t, encoding="utf-8", newline="\n")
        texte[f["sha256"]] = curata(t)
        folosit[f["sha256"]] = cine
    bune, singure = perechi([f for f in man["fisiere"] if f["sha256"] in texte])
    itemi: list[dict] = []
    for sub, bar in bune:
        ex = examen_de(sub)
        doc_id = "r4-" + re.sub(r"[^a-z0-9]+", "-", f"{sub['examen']}-{sub['an']}-{sub['sesiune']}-"
                                                    f"{cheie_pereche(sub['nume'])}".lower()).strip("-")
        meta = {"an": sub["an"], "sesiune": sub["sesiune"], "url_subiect": sub["url"], "url_barem": bar["url"],
                "sha256_subiect": sub["sha256"], "sha256_barem": bar["sha256"], "temei": TEMEI}
        raport = {"subiect": sub["nume"], "barem": bar["nume"], "examen": ex, "intrati": 0, "motive": Counter(),
                  "extractor": folosit[sub["sha256"]]}
        fn = itemi_alegere if ex in ("R4-EN-MAT", "R4-EN-RO") else itemi_biti
        itemi += fn(doc_id, ex, texte[sub["sha256"]], texte[bar["sha256"]], meta, raport)
        raport["motive"] = dict(raport["motive"])
        rapoarte.append(raport)
    return itemi, rapoarte, bune, singure


def _amprenta_item(r: dict) -> str:
    """Ce trebuie să iasă la fel cu ambii cititori: textul fără spații, litere mici, și varianta corectă."""
    return re.sub(r"\s+", "", (r["prompt"] + "|" + r["raspuns"]).lower()) + f"|{r['corect']}"


def construieste(dest: Path, extractor: str, al_doilea: str | None = None) -> dict:
    """`al_doilea`: un al doilea cititor PDF (pdftotext / pypdf). Dacă e dat, rămân doar grupurile la care ambii
    cititori dau același text (fără spații) și aceeași variantă corectă — paza împotriva tăierilor greșite."""
    man = json.loads((dest / MANIFEST_SURSE).read_text(encoding="utf-8"))
    (dest / "text").mkdir(exist_ok=True)
    itemi, rapoarte, bune, singure = _itemi(dest, man, extractor, True)
    verificare = None
    if al_doilea:
        itemi2, _r2, _b2, _s2 = _itemi(dest, man, al_doilea, False)
        a2 = {r["id"]: _amprenta_item(r) for r in itemi2}
        rau = {r["grup"] for r in itemi if a2.get(r["id"]) != _amprenta_item(r)}
        grupuri = {r["grup"] for r in itemi}
        verificare = {"al_doilea_cititor": al_doilea, "grupuri": len(grupuri), "la_fel": len(grupuri - rau),
                      "scoase_nepotrivire": sorted(rau)}
        itemi = [r for r in itemi if r["grup"] not in rau]
    vazute = set()
    unice = []
    for r in itemi:                     # același item în două fișiere (de ex. și în .zip, și separat): o dată
        if r["id"] in vazute:
            continue
        vazute.add(r["id"])
        unice.append(r)
    scrie_jsonl(dest / ITEMI, unice)
    pe = Counter()
    for r in unice:
        pe[r["examen"]] += 1 if r["conditie"] == "biti" or r["id"].endswith("-v0") else 0
    with (dest / "previzualizare.txt").open("w", encoding="utf-8", newline="\n") as f:
        for r in unice[:200]:
            f.write(f"{r['id']}  corect={r['corect']}\n  PROMPT: {r['prompt'][-400:]}\n  RĂSPUNS: {r['raspuns'][:300]}\n\n")
    sume = {ITEMI: {"sha256": sha256_fisier(dest / ITEMI), "octeti": (dest / ITEMI).stat().st_size}}
    raport_tot = {"extractor_cerut": extractor, "perechi": len(bune), "fara_pereche": [x["nume"] for x in singure],
                  "itemi_pe_parte": dict(pe), "verificare_al_doilea_cititor": verificare, "fisiere": rapoarte}
    (dest / "raport_construire.json").write_text(json.dumps(raport_tot, ensure_ascii=False, indent=1) + "\n",
                                                 encoding="utf-8")
    manifest = {"nume": "R4", "data_regulii": DATA_REGULII, "sha256_manifest_surse": sha256_fisier(dest / MANIFEST_SURSE),
                "desfacute": sume, "extractor": extractor, "al_doilea_cititor": al_doilea,
                "itemi_pe_parte": dict(pe),
                "format_prompt": "alegere: «Text: …\\nÎntrebare: …\\nRăspuns:» (fără Text la matematică) + « varianta»; "
                                 "biți: prompt + text, biți doar pe răspuns",
                "regula_taiere": "promptul lung se taie din STÂNGA până încape în context; răspunsul întreg",
                "nu_intra_in_antrenare": ["tot ce e pe subiecte.edu.ro (EN, Bac, simulări, modele) și copiile lor "
                                          "(edupedu.ro, site-urile de știri, culegeri)", ITEMI],
                "regula": "doar examen (Adrian, 23 dec 2026 10:48)"}
    (dest / "MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with (dest / "SHA256SUMS").open("w", encoding="utf-8", newline="\n") as f:
        for nume in (ITEMI, MANIFEST_SURSE, "MANIFEST.json"):
            f.write(f"{sha256_fisier(dest / nume)}  {nume}\n")
    return raport_tot


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dest", type=Path, required=True)
    p.add_argument("--extractor", default="propriu", choices=["propriu", "pdftotext", "pypdf", "auto"],
                   help="implicit «propriu» (doar Python standard, același text pe orice mașină)")
    p.add_argument("--al-doilea", choices=["pdftotext", "pypdf", "propriu"],
                   help="al doilea cititor, pentru paza tăierii (vezi PREINREGISTRARE.md §3)")
    a = p.parse_args()
    r = construieste(a.dest, a.extractor, a.al_doilea)
    print(json.dumps({k: r[k] for k in ("perechi", "itemi_pe_parte")}, ensure_ascii=False))
    print(f"fără pereche: {len(r['fara_pereche'])}; detalii în raport_construire.json; uitați-vă în previzualizare.txt")
    print(open(a.dest / "SHA256SUMS", encoding="utf-8").read())


if __name__ == "__main__":
    main()
