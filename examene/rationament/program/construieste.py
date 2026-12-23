"""Desface examenul RAT-1 în rânduri de măsurat: fiecare rând = un `prompt` + un `raspuns` ale cărui biți îi dă Kronos.

    python construieste.py --examen ../EXAMEN/ --iesire itemi/

Refuză dacă un fișier din `EXAMEN/` nu are suma din `MANIFEST.json`; la capăt spune „ok” doar dacă și fișierul
desfăcut (`itemi_rat.jsonl`) are suma scrisă în manifest. Nu scrie text nou: doar pune laolaltă enunțul și varianta,
în formatul Kronos (Întrebare / Răspuns) sau brut (R1, unde varianta continuă propoziția).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import citeste_jsonl, prompt_intrebare, scrie_jsonl, sha256_fisier  # noqa: E402

FISIERE = ("r1_piqa_ron.jsonl", "r2_gsm8k.jsonl", "r3_arc_easy.jsonl", "r3_arc_challenge.jsonl")
DESFACUT = "itemi_rat.jsonl"
# R2 „calcule”: fiecare rezultat scris după „=” în rezolvarea omului; promptul se oprește chiar după „=”.
_REZULTAT = re.compile(r"=(\s*\$?)(-?\d[\d,]*(?:\.\d+)?)")


def calcule_din(rezolvare: str) -> list[tuple[int, str]]:
    """(unde se termină „=”, răspunsul de măsurat = spațiul / „$” + numărul, cum e scris de om)."""
    return [(m.start() + 1, m.group(1) + m.group(2)) for m in _REZULTAT.finditer(rezolvare)]


def verifica_examen(dosar: Path) -> dict:
    man = json.loads((dosar / "MANIFEST.json").read_text(encoding="utf-8"))
    for nume, s in man["fisiere"].items():
        cale = dosar / nume
        if not cale.exists() or sha256_fisier(cale) != s["sha256"] or cale.stat().st_size != s["octeti"]:
            raise SystemExit(f"REFUZ: {nume} lipsește sau nu are suma din MANIFEST.json")
    return man


def randuri(dosar: Path):
    for nume in FISIERE:
        for it in citeste_jsonl(dosar / nume):
            g, ex = it["id"], it["examen"]
            if ex == "R1":
                for k, v in enumerate(it["variante"]):
                    yield {"id": f"{g}-v{k}", "grup": g, "examen": "R1", "conditie": "varianta", "format": "brut",
                           "prompt": it["prompt"], "raspuns": " " + v, "corect": k == it["corect"]}
            elif ex == "R2":
                p = prompt_intrebare(it["intrebare"])
                yield {"id": f"{g}-rez", "grup": g, "examen": "R2", "conditie": "rezolvare", "format": "intrebare",
                       "prompt": p, "raspuns": " " + it["rezolvare"], "corect": True}
                for k, v in enumerate(it["variante"]):
                    yield {"id": f"{g}-v{k}", "grup": g, "examen": "R2", "conditie": "varianta",
                           "format": "intrebare", "prompt": p, "raspuns": " " + v, "corect": k == it["corect"]}
                for k, (unde, rezultat) in enumerate(calcule_din(it["rezolvare"])):
                    yield {"id": f"{g}-c{k}", "grup": g, "examen": "R2", "conditie": "calcul", "format": "intrebare",
                           "prompt": p + " " + it["rezolvare"][:unde], "raspuns": rezultat, "corect": True}
            elif ex == "R3":
                p = prompt_intrebare(it["intrebare"])
                for k, v in enumerate(it["variante"]):
                    yield {"id": f"{g}-v{k}", "grup": g, "examen": f"R3-{it['parte']}", "conditie": "varianta",
                           "format": "intrebare", "prompt": p, "raspuns": " " + v, "corect": k == it["corect"]}
            else:
                raise SystemExit(f"REFUZ: examen necunoscut {ex!r} în {nume}")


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
