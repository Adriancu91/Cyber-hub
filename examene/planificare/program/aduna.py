"""Adună itemii examenului de planificare PLAN-1 din sursele publice fixate în `comun.SURSE` și îi scrie în `EXAMEN/`.

    python aduna.py --dosar descarcari/ --iesire ../EXAMEN/      # descarcă (dacă lipsesc) și verifică sumele

Nu scrie niciun item. PL1: citește copia Wikibooks din 1 mai 2022, păstrează rețetele „curate” (regula din
`comun.reteta`), scoate marcajul wiki și alege 500 după o ordine fixă (SHA-256 al titlului cu sămânța); variantele
greșite sunt **pașii aceleiași rețete**, doar mutați (ordinea) sau luați de mai încolo (pasul următor). PL2: citește
cele 500 de enunțuri PlanBench (Blocksworld), le verifică (stare întreagă și coerentă) și cere simulatorului din
`comun` acțiunile posibile și distanța până la țintă: corecte = acțiunile după care ținta e cu un pas mai aproape.
Scrie și `descarcari/retete_toate.jsonl` (toate rețetele curate, pentru `aduna_surse.py`; nu intră în hub).
"""

from __future__ import annotations

import bz2
import json
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (ACTIUNI, DATA_ACCESARII, DATA_MODELE, RETETE_EXAMEN, SURSE, aplica, actiuni,  # noqa: E402
                   cheie_ordine, cheie_stare, citeste_enunt, distante, reteta, rng, scrie_jsonl, sha256_fisier,
                   text_actiune)

VARIANTE = 4            # PL1: corectul + cel mult 3 (ordinea și pasul următor)


def adu(nume: str, dosar: Path) -> Path:
    s = SURSE[nume]
    cale = dosar / f"{nume}__{Path(s['url']).name}"
    if not cale.exists():
        print(f"descarc {nume} …", flush=True)
        urllib.request.urlretrieve(s["url"], cale)
    suma = sha256_fisier(cale)
    if suma != s["sha256"] or cale.stat().st_size != s["octeti"]:
        raise SystemExit(f"REFUZ: {cale.name} are suma {suma} / {cale.stat().st_size} o, aștept {s['sha256']}")
    return cale


def scrie_provenienta(cale: Path) -> None:
    rez = {n: {"url": s["url"], "sha256": s["sha256"], "octeti": s["octeti"], "licenta": s["licenta"],
               "autor": s["autor"], "data_accesarii": DATA_ACCESARII} for n, s in SURSE.items()}
    cale.write_text(json.dumps(rez, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- PL1: rețetele

def pagini_cookbook(cale: Path):
    for _ev, el in ET.iterparse(bz2.open(cale), events=("end",)):
        if not el.tag.endswith("}page"):
            continue
        p = el.tag[:-4]
        titlu = el.find(p + "title").text or ""
        if titlu.startswith("Cookbook:") and el.find(p + "ns").text == "102" and el.find(p + "redirect") is None:
            rev = el.find(p + "revision")
            yield {"titlu_pagina": titlu, "page_id": int(el.find(p + "id").text), "rev": int(rev.find(p + "id").text),
                   "ts": rev.find(p + "timestamp").text, "text": rev.find(p + "text").text or ""}
        el.clear()


def toate_retetele(cale: Path) -> list[dict]:
    rez = []
    for pg in pagini_cookbook(cale):
        if pg["ts"] >= DATA_MODELE:
            continue
        r = reteta(pg["titlu_pagina"], pg["text"])
        if r:
            rez.append({**r, "titlu_pagina": pg["titlu_pagina"], "page_id": pg["page_id"], "rev": pg["rev"],
                        "ts": pg["ts"]})
    rez.sort(key=lambda r: cheie_ordine(r["titlu_pagina"]))
    return rez


def _norm(t: str) -> str:
    return re.sub(r"\s+", " ", t.lower()).strip()


def alege_examen(toate: list[dict]) -> list[dict]:
    """Primele RETETE_EXAMEN în ordinea fixă, dar doar rețete ale căror pași nu apar (la fel) în nicio altă rețetă
    și al căror titlu nu e repetat (variante ale aceleiași pagini)."""
    cati: dict[str, int] = {}
    for r in toate:
        for p in set(map(_norm, r["pasi"])):
            cati[p] = cati.get(p, 0) + 1
    titluri: dict[str, int] = {}
    for r in toate:
        titluri[_norm(r["titlu"])] = titluri.get(_norm(r["titlu"]), 0) + 1
    rez = []
    for r in toate:
        if all(cati[_norm(p)] == 1 for p in r["pasi"]) and titluri[_norm(r["titlu"])] == 1:
            rez.append(r)
        if len(rez) == RETETE_EXAMEN:
            break
    return rez


def variante_ordine(id_: str, n: int) -> list[list[int]]:
    """Ordinea omului + până la 3 ordini cu doi pași vecini inversați (poziții diferite, alese fix)."""
    poz = list(range(n - 1))
    rng(id_, "ordine").shuffle(poz)
    rez = [list(range(n))]
    for i in poz[: VARIANTE - 1]:
        o = list(range(n))
        o[i], o[i + 1] = o[i + 1], o[i]
        rez.append(o)
    return rez


def variante_urmator(id_: str, k: int, n: int) -> list[int]:
    """Pentru pasul k (0 = primul): pasul k + până la 3 pași de mai încolo din aceeași rețetă (aleși fix)."""
    mai_incolo = list(range(k + 1, n))
    rng(id_, "urmator", k).shuffle(mai_incolo)
    return [k, *sorted(mai_incolo[: VARIANTE - 1])]


def itemi_pl1(alese: list[dict]) -> list[dict]:
    rez = []
    for k, r in enumerate(alese, 1):
        id_ = f"pl1-{k:04d}"
        n = len(r["pasi"])
        rez.append({"id": id_, "examen": "PL1", "titlu": r["titlu"], "ingrediente": r["ingrediente"],
                    "pasi": r["pasi"], "ordine": variante_ordine(id_, n),
                    "urmator": [variante_urmator(id_, j, n) for j in range(n - 1)],
                    "sursa": "wikibooks_2022", "id_sursa": r["titlu_pagina"], "page_id": r["page_id"],
                    "rev": r["rev"], "data_revizie": r["ts"]})
    return rez


# ---------------------------------------------------------------- PL2: lumea cu blocuri

def enunt_din(query: str) -> str:
    i = query.rfind("[STATEMENT]")
    j = query.find("My plan is as follows:", i)
    if i < 0 or j < 0:
        raise SystemExit("REFUZ: întrebare PlanBench în alt format")
    return query[i + len("[STATEMENT]"): j].strip()


def decizii(enunt: str) -> tuple[list[dict], int]:
    """Pe drumul cel mai scurt (la egalitate: prima acțiune în ordinea fixă din `comun.actiuni`), la fiecare pas:
    acțiunile posibile și care dintre ele apropie ținta cu un pas. Totul calculat de simulator, nimic scris.
    Pașii deja făcuți la decizia t = varianta `corecte[0]` a fiecărei decizii de dinainte (se refac în construieste)."""
    s, tinta = citeste_enunt(enunt)
    dist = distante(s, tinta)
    d0 = dist.get(cheie_stare(s))
    if not d0:
        raise SystemExit(f"REFUZ: ținta nu se poate atinge sau e deja atinsă: {enunt[:80]!r}")
    rez, facute = [], []
    while dist[cheie_stare(s)] > 0:
        posibile = actiuni(s)
        d = dist[cheie_stare(s)]
        corecte = [i for i, a in enumerate(posibile) if dist.get(cheie_stare(aplica(s, a)), 10 ** 9) == d - 1]
        rez.append({"variante": [text_actiune(a) for a in posibile], "corecte": corecte, "ramas": d})
        a = posibile[corecte[0]]
        facute.append(text_actiune(a))
        s = aplica(s, a)
    return rez, d0


def itemi_pl2(cale_json: Path, cale_yaml: Path) -> list[dict]:
    yaml = cale_yaml.read_text(encoding="utf-8")
    for t in ACTIUNI.values():
        if f'"{t}"' not in yaml:
            raise SystemExit(f"REFUZ: șablonul {t!r} nu e în configs/blocksworld.yaml")
    inst = sorted(json.loads(cale_json.read_text(encoding="utf-8"))["instances"], key=lambda e: e["instance_id"])
    rez = []
    for k, e in enumerate(inst, 1):
        enunt = enunt_din(e["query"])
        dec, d0 = decizii(enunt)
        rez.append({"id": f"pl2-{k:04d}", "examen": "PL2", "enunt": enunt, "lungime_optima": d0, "decizii": dec,
                    "sursa": "planbench_bw", "id_sursa": f"instance-{e['instance_id']}"})
    return rez


def main() -> None:
    import argparse
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dosar", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    a.dosar.mkdir(parents=True, exist_ok=True)
    a.iesire.mkdir(parents=True, exist_ok=True)
    cai = {n: adu(n, a.dosar) for n in SURSE}
    toate = toate_retetele(cai["wikibooks_2022"])
    print(f"rețete curate în copia din 2022: {len(toate)}")
    scrie_jsonl(a.dosar / "retete_toate.jsonl", toate)
    pl1 = itemi_pl1(alege_examen(toate))
    pl2 = itemi_pl2(cai["planbench_bw"], cai["planbench_config"])
    print(f"PL1: {scrie_jsonl(a.iesire / 'pl1_retete.jsonl', pl1)} rețete; "
          f"PL2: {scrie_jsonl(a.iesire / 'pl2_blocuri.jsonl', pl2)} probleme")
    scrie_provenienta(a.iesire / "PROVENIENTA.json")
    lic = cai["planbench_licenta"].read_text(encoding="utf-8")
    (a.iesire / "LICENTE.md").write_text(
        "# Licențele și atribuirile examenului PLAN-1\n\n"
        "## PL1 — Wikibooks, cartea „Cookbook” (CC BY-SA 3.0)\n"
        "Rețetele sunt scrise de contribuitorii Wikibooks (https://en.wikibooks.org/wiki/Cookbook:Table_of_Contents), "
        "din copia Wikimedia din 1 mai 2022 (păstrată de Internet Archive). Licența textului la acea dată: Creative "
        "Commons Attribution-ShareAlike 3.0 (https://creativecommons.org/licenses/by-sa/3.0/), și GFDL. Fiecare item "
        "are `id_sursa` (titlul paginii) și `rev` (revizia): autorii sunt în istoria paginii, "
        "https://en.wikibooks.org/w/index.php?oldid=<rev>. Schimbările noastre: am scos doar marcajul wiki "
        "(legături, șabloane, note) și am numerotat pașii. Fișierul `pl1_retete.jsonl` se distribuie tot sub "
        "CC BY-SA 3.0.\n\n"
        "## PL2 — PlanBench, Blocksworld (MIT)\n"
        "Enunțurile vin din `plan-bench/prompts/blocksworld/task_1_plan_generation.json` (repo-ul "
        "karthikv792/LLMs-Planning, revizia " + SURSE["planbench_bw"]["url"].split("/")[5] + "). Acțiunile posibile "
        "și distanțele sunt calculate de simulatorul nostru (`program/comun.py`). Textul licenței:\n\n```\n"
        + lic.strip() + "\n```\n", encoding="utf-8")


if __name__ == "__main__":
    main()
