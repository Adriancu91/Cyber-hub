"""Sursa de antrenare pentru planificare: rețetele Wikibooks (copia din 1 mai 2022) care NU sunt în examen.

    python aduna_surse.py --dosar descarcari/ --examen ../EXAMEN/ --iesire surse/

Cere întâi `aduna.py` (care scrie `descarcari/retete_toate.jsonl`). Scoate rețetele examenului și orice rețetă care
are măcar o bucată proprie de 50 de caractere comună cu un item PL1 (regula din `scurgeri.py`), apoi scrie
`cookbook_train.txt` (fiecare rețetă în aceeași formă ca în examen, despărțite de un rând gol) și
`cookbook_train.manifest.json` (adresa, licența, mărimea, SHA-256, data, câte rețete). Datele NU intră în hub.
Nimic despre lumea cu blocuri: probleme făcute de un program nu sunt text scris de oameni (legea lui Kronos).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA_ACCESARII, SURSE, antet_reteta, citeste_jsonl, pasi_numerotati, sha256_fisier  # noqa: E402
from scurgeri import amprente, normal, proprii_si_sablon, texte_examen  # noqa: E402


def text_reteta(r: dict) -> str:
    return antet_reteta(r) + pasi_numerotati(r["pasi"])


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dosar", type=Path, required=True)
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    toate = citeste_jsonl(a.dosar / "retete_toate.jsonl")
    examen = texte_examen(a.examen)
    in_examen = {it["id_sursa"] for it in citeste_jsonl(a.examen / "pl1_retete.jsonl")}
    proprii, _ = proprii_si_sablon({g: t for g, t in examen.items() if g.startswith("pl1-")})
    interzise = np.unique(np.concatenate(list(proprii.values())))
    pastrate, scoase_examen, scoase_scurgeri = [], 0, 0
    for r in toate:
        if r["titlu_pagina"] in in_examen:
            scoase_examen += 1
            continue
        h = amprente(normal("\n".join([r["titlu"], *r["ingrediente"], *r["pasi"]])))
        if np.isin(h, interzise).any():
            scoase_scurgeri += 1
            continue
        pastrate.append(r)
    a.iesire.mkdir(parents=True, exist_ok=True)
    cale = a.iesire / "cookbook_train.txt"
    cale.write_text("\n".join(text_reteta(r) for r in pastrate), encoding="utf-8", newline="\n")
    s = SURSE["wikibooks_2022"]
    man = {"fisier": cale.name, "sha256": sha256_fisier(cale), "octeti": cale.stat().st_size,
           "retete": len(pastrate), "scoase_fiind_in_examen": scoase_examen,
           "scoase_la_scurgeri": scoase_scurgeri, "din": s["url"], "sha256_sursa": s["sha256"],
           "licenta": s["licenta"], "data": DATA_ACCESARII,
           "regula": "rețetele curate (comun.reteta), fără cele din PL1 și fără cele cu o bucată proprie de 50 de "
                     "caractere comună cu PL1",
           "pagini": [r["titlu_pagina"] for r in pastrate]}
    (a.iesire / "cookbook_train.manifest.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n",
                                                           encoding="utf-8")
    print(json.dumps({k: v for k, v in man.items() if k != "pagini"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
