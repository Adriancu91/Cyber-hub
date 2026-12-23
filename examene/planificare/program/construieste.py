"""Desface examenul PLAN-1 în rânduri de măsurat: fiecare rând = un `prompt` + un `raspuns` ale cărui biți îi dă Kronos.

    python construieste.py --examen ../EXAMEN/ --iesire itemi/

Refuză dacă un fișier din `EXAMEN/` nu are suma din `MANIFEST.json`. Pentru PL2 refăce cu simulatorul din `comun`
toate deciziile (acțiunile posibile, cele corecte, distanța) din enunț și refuză dacă nu ies la fel. La capăt spune
„ok” doar dacă fișierul desfăcut (`itemi_plan.jsonl`) are suma scrisă în manifest. Nu scrie text nou: pune laolaltă
pașii rețetei (în ordinea omului sau mutați) și acțiunile din șabloanele PlanBench.

Rândurile (`conditie`):
- PL1 `pas` (`pl1-NNNN-pK`): titlul + ingredientele + pașii 1…K−1, apoi „K. ”; răspunsul = pasul K al omului.
- PL1 `urmator` (`pl1-NNNN-uK-vJ`): același prompt; răspunsul = pasul K (v0, corect) sau un pas de mai încolo.
- PL1 `ordine` (`pl1-NNNN-o-vJ`): titlul + ingredientele; răspunsul = toți pașii, în ordinea omului (v0) sau cu doi
  pași vecini inversați. Toate variantele au aceiași octeți.
- PL2 `actiune` (`pl2-NNNN-dT-vJ`): enunțul PlanBench + „[PLAN]” + acțiunile deja făcute pe drumul cel mai scurt;
  răspunsul = o acțiune posibilă acum. Corecte = cele după care ținta e cu un pas mai aproape (pot fi mai multe).
  Doar deciziile cu măcar o variantă corectă și una greșită. `start` = decizia de la început (fără pași în prompt).
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aduna import decizii  # noqa: E402
from comun import antet_reteta, citeste_jsonl, pasi_numerotati, prompt_blocuri, scrie_jsonl, sha256_fisier  # noqa: E402

FISIERE = ("pl1_retete.jsonl", "pl2_blocuri.jsonl")
DESFACUT = "itemi_plan.jsonl"


def verifica_examen(dosar: Path) -> dict:
    man = json.loads((dosar / "MANIFEST.json").read_text(encoding="utf-8"))
    for nume, s in man["fisiere"].items():
        cale = dosar / nume
        if not cale.exists() or sha256_fisier(cale) != s["sha256"] or cale.stat().st_size != s["octeti"]:
            raise SystemExit(f"REFUZ: {nume} lipsește sau nu are suma din MANIFEST.json")
    return man


def randuri_pl1(it: dict):
    g, pasi, antet = it["id"], it["pasi"], antet_reteta(it)
    n = len(pasi)
    for k in range(n):
        p = antet + pasi_numerotati(pasi[:k]) + f"{k + 1}. "
        yield {"id": f"{g}-p{k + 1}", "grup": f"{g}-p{k + 1}", "examen": "PL1", "conditie": "pas", "format": "brut",
               "prompt": p, "raspuns": pasi[k] + "\n", "corect": True}
        if k < n - 1:
            var = it["urmator"][k]
            if var[0] != k or len(set(var)) != len(var) or any(not (k < j < n) for j in var[1:]):
                raise SystemExit(f"REFUZ: {g} are variante greșite la pasul {k + 1}")
            for j, idx in enumerate(var):
                yield {"id": f"{g}-u{k + 1}-v{j}", "grup": f"{g}-u{k + 1}", "examen": "PL1", "conditie": "urmator",
                       "format": "brut", "prompt": p, "raspuns": pasi[idx] + "\n", "corect": j == 0}
    if it["ordine"][0] != list(range(n)):
        raise SystemExit(f"REFUZ: {g}: prima ordine nu e a omului")
    for j, o in enumerate(it["ordine"]):
        if sorted(o) != list(range(n)):
            raise SystemExit(f"REFUZ: {g}: ordinea {j} nu e o permutare")
        yield {"id": f"{g}-o-v{j}", "grup": f"{g}-o", "examen": "PL1", "conditie": "ordine", "format": "brut",
               "prompt": antet, "raspuns": pasi_numerotati([pasi[i] for i in o]), "corect": j == 0}


def randuri_pl2(it: dict):
    g = it["id"]
    refacut, d0 = decizii(it["enunt"])
    if refacut != it["decizii"] or d0 != it["lungime_optima"]:
        raise SystemExit(f"REFUZ: {g}: simulatorul nu dă aceleași decizii ca în examen")
    facute: list[str] = []
    for t, d in enumerate(it["decizii"]):
        if 0 < len(d["corecte"]) < len(d["variante"]):
            p = prompt_blocuri(it["enunt"], facute)
            for j, v in enumerate(d["variante"]):
                yield {"id": f"{g}-d{t}-v{j}", "grup": f"{g}-d{t}", "examen": "PL2", "conditie": "actiune",
                       "format": "brut", "prompt": p, "raspuns": v + "\n", "corect": j in d["corecte"],
                       "start": t == 0}
        facute.append(d["variante"][d["corecte"][0]])


def randuri(dosar: Path):
    for nume in FISIERE:
        for it in citeste_jsonl(dosar / nume):
            if it["examen"] == "PL1":
                yield from randuri_pl1(it)
            elif it["examen"] == "PL2":
                yield from randuri_pl2(it)
            else:
                raise SystemExit(f"REFUZ: examen necunoscut {it['examen']!r} în {nume}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--fara-verificare", action="store_true", help="doar la scrierea manifestului (sume.py)")
    a = p.parse_args()
    man = None if a.fara_verificare else verifica_examen(a.examen)
    a.iesire.mkdir(parents=True, exist_ok=True)
    n = scrie_jsonl(a.iesire / DESFACUT, randuri(a.examen))
    suma = sha256_fisier(a.iesire / DESFACUT)
    print(f"{DESFACUT}: {n} rânduri, sha256 {suma}")
    if man is not None:
        astept = man["desfacute"][DESFACUT]
        if suma != astept["sha256"] or n != astept["randuri"]:
            raise SystemExit(f"REFUZ: {DESFACUT} nu are suma din MANIFEST.json ({astept['sha256']})")
        print("ok")


if __name__ == "__main__":
    main()
