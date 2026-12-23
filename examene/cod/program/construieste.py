"""Desface examenul COD-1 în rânduri de măsurat (biți) și în sarcini de scris cod (teste).

    python construieste.py --examen ../EXAMEN/ --iesire itemi/ [--fara-teste]

Refuză dacă un fișier din `EXAMEN/` nu are suma din `MANIFEST.json`. Aplică fiecare mutant pe soluția omului (refuză
dacă semnul vechi nu e la poziția scrisă) și, fără `--fara-teste`, **rulează testele autorilor**: soluția omului
trebuie să treacă, fiecare mutant trebuie să pice (~2–4 minute pe procesor). La capăt spune „ok” doar dacă fișierele
desfăcute au sumele din manifest. Nu scrie text nou.

Ieșiri:
- `itemi_cod.jsonl` — rândurile pentru biți: `cdX-NNN-v0` = soluția omului (corectă), `cdX-NNN-vJ` = mutantul J
  (greșit după teste). Promptul e enunțul autorilor (HumanEval: semnătura + docstring-ul; MBPP: formatul din articol,
  cu cele 3 teste); răspunsul e codul. Toate variantele unei probleme au același prompt (`grup`).
- `generare_cod.jsonl` — pentru scrierea de cod (mai târziu): `id`, `prompt`, `opriri` (unde se taie textul scris
  de model); notarea o face `ruleaza_teste.py` (testele autorilor trec / nu trec).
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (OPRIRI_HUMANEVAL, OPRIRI_MBPP, PROMPT_MBPP, aplica, citeste_jsonl, program_humaneval,  # noqa: E402
                   program_mbpp, ruleaza, scrie_jsonl, sha256_fisier)

FISIERE = ("cd1_humaneval.jsonl", "cd2_mbpp.jsonl")
DESFACUT = "itemi_cod.jsonl"
GENERARE = "generare_cod.jsonl"


def verifica_examen(dosar: Path) -> dict:
    man = json.loads((dosar / "MANIFEST.json").read_text(encoding="utf-8"))
    for nume, s in man["fisiere"].items():
        cale = dosar / nume
        if not cale.exists() or sha256_fisier(cale) != s["sha256"] or cale.stat().st_size != s["octeti"]:
            raise SystemExit(f"REFUZ: {nume} lipsește sau nu are suma din MANIFEST.json")
    return man


def prompt_de(it: dict) -> str:
    if it["examen"] == "CD1":
        return it["prompt"]
    return PROMPT_MBPP.format(text=it["text"], tests="\n".join(it["teste"]))


def program_de(it: dict, solutie: str) -> str:
    if it["examen"] == "CD1":
        return program_humaneval(it["prompt"], solutie, it["test"], it["entry_point"])
    return program_mbpp(it["setup"], solutie, it["teste"])


def variante(it: dict) -> list[str]:
    return [it["solutie"]] + [aplica(it["solutie"], m) for m in it["mutanti"]]


def randuri(it: dict):
    p = prompt_de(it)
    for j, s in enumerate(variante(it)):
        yield {"id": f"{it['id']}-v{j}", "grup": it["id"], "examen": it["examen"], "format": "brut",
               "conditie": "alegere" if it["mutanti"] else "solutie", "prompt": p, "raspuns": s, "corect": j == 0}


def sarcina(it: dict) -> dict:
    return {"id": it["id"], "examen": it["examen"], "prompt": prompt_de(it),
            "opriri": OPRIRI_HUMANEVAL if it["examen"] == "CD1" else OPRIRI_MBPP}


def verifica_teste(it: dict) -> str | None:
    v = variante(it)
    if ruleaza(program_de(it, v[0])) != "trece":
        return f"{it['id']}: soluția omului nu trece testele"
    for j, s in enumerate(v[1:], 1):
        r = ruleaza(program_de(it, s))
        if r != "pica":
            return f"{it['id']}: mutantul {j} nu pică testele ({r})"
    return None


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--fara-teste", action="store_true", help="nu rula testele (doar pentru sume.py)")
    p.add_argument("--fire", type=int, default=4)
    a = p.parse_args()
    man = verifica_examen(a.examen) if (a.examen / "MANIFEST.json").exists() and not a.fara_teste else None
    itemi = [it for f in FISIERE for it in citeste_jsonl(a.examen / f)]
    if not a.fara_teste:
        with ThreadPoolExecutor(a.fire) as ex:
            erori = [e for e in ex.map(verifica_teste, itemi) if e]
        if erori:
            raise SystemExit("REFUZ: " + "; ".join(erori[:5]))
        print(f"teste: {len(itemi)} soluții ale omului trec, "
              f"{sum(len(it['mutanti']) for it in itemi)} mutanți pică")
    a.iesire.mkdir(parents=True, exist_ok=True)
    n = scrie_jsonl(a.iesire / DESFACUT, (r for it in itemi for r in randuri(it)))
    g = scrie_jsonl(a.iesire / GENERARE, (sarcina(it) for it in itemi))
    print(f"{DESFACUT}: {n} rânduri; {GENERARE}: {g} sarcini")
    if man:
        for nume in (DESFACUT, GENERARE):
            if sha256_fisier(a.iesire / nume) != man["desfacute"][nume]["sha256"]:
                raise SystemExit(f"REFUZ: {nume} nu are suma din MANIFEST.json")
        print("ok")


if __name__ == "__main__":
    main()
