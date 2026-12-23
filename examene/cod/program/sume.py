"""Scrie `EXAMEN/MANIFEST.json` și `EXAMEN/SHA256SUMS` (fișierele examenului + programele + fișierele desfăcute).

    python sume.py --itemi itemi/        # itemi/ = ieșirea lui `construieste.py --fara-teste`
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (DATA_MODELE, MUTANTI_MAX, OPRIRI_HUMANEVAL, OPRIRI_MBPP, PROMPT_MBPP, SAMANTA,  # noqa: E402
                   SCHIMBARI_NUME, SCHIMBARI_OP, TIMP_TEST, sha256_fisier)
from construieste import DESFACUT, FISIERE, GENERARE  # noqa: E402
from noteaza import PRINCIPALA  # noqa: E402

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
ALTE = ["PROVENIENTA.json", "README.md", "LICENTE.md"]
PROGRAME = ["comun.py", "aduna.py", "construieste.py", "noteaza.py", "ruleaza_teste.py", "scurgeri.py",
            "aduna_surse.py", "sume.py", "test_cod.py"]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--itemi", type=Path, required=True)
    a = p.parse_args(argv)
    fis = {n: {"sha256": sha256_fisier(EXAMEN / n), "octeti": (EXAMEN / n).stat().st_size}
           for n in [*FISIERE, *ALTE]}
    prog = {f"../program/{n}": {"sha256": sha256_fisier(AICI / n), "octeti": (AICI / n).stat().st_size}
            for n in PROGRAME}
    des = {}
    for n in (DESFACUT, GENERARE):
        c = a.itemi / n
        with c.open("rb") as f:
            randuri = sum(1 for _ in f)
        des[n] = {"sha256": sha256_fisier(c), "octeti": c.stat().st_size, "randuri": randuri}
    m = {"nume": "COD-1 (cod: CD1 HumanEval, CD2 MBPP partea de test)",
         "scris": "2026-12-23", "de": "agentul examene (pasul 5 din examene/COADA.md)", "samanta": SAMANTA,
         "fisiere": fis, "programe": prog, "desfacute": des,
         "regula": {"alegere": "varianta cu cei mai puțini biți pe octet (acc_norm) sau în total (acc_brut); la "
                               "egalitate creditul = partea corectă dintre variantele la egalitate",
                    "principala": PRINCIPALA,
                    "corect": "soluția omului (v0), care trece testele autorilor",
                    "gresit": f"până la {MUTANTI_MAX} mutanți: o singură schimbare de semn în soluția omului "
                              f"(operatori {sorted(SCHIMBARI_OP.items())}, nume {sorted(SCHIMBARI_NUME.items())}, "
                              "`not` scos, un număr întreg n → n + 1), aleși în ordine fixă (sămânța + id), câte unul "
                              f"din fiecare fel întâi; intră doar dacă testele autorilor PICĂ în cel mult {TIMP_TEST} s",
                    "scris": "pass@1: completarea modelului, tăiată la prima oprire, trece testele autorilor",
                    "surse": f"HumanEval (2021) și MBPP 11–510 (2021), dinainte de {DATA_MODELE}"},
         "format_prompt": {"CD1": "enunțul HumanEval (importurile + semnătura + docstring-ul), neschimbat",
                           "CD2": PROMPT_MBPP},
         "opriri": {"CD1": OPRIRI_HUMANEVAL, "CD2": OPRIRI_MBPP},
         "regula_taiere": "dacă promptul + răspunsul nu încap în context, se taie din STÂNGA promptului",
         "nu_intra_in_antrenare": ["HumanEval: toate cele 164 de probleme (orice copie, inclusiv traduceri ca "
                                   "HumanEval-X / MultiPL-E / HumanEval+)",
                                   "MBPP: problemele 11–510 (orice copie, inclusiv „sanitized” și MBPP+)"],
         "note": "Niciun text scris de un model: enunțurile, soluțiile și testele sunt ale autorilor (README.md); "
                 "variantele greșite sunt soluția omului cu un semn schimbat de program, iar „greșit” îl spun testele "
                 "autorilor."}
    (EXAMEN / "MANIFEST.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    linii = [f"{s['sha256']}  {n}" for n, s in fis.items()]
    linii += [f"{s['sha256']}  {n}" for n, s in prog.items()]
    linii += [f"{s['sha256']}  itemi/{n}" for n, s in des.items()]
    linii.append(f"{sha256_fisier(EXAMEN / 'MANIFEST.json')}  MANIFEST.json")
    (EXAMEN / "SHA256SUMS").write_text("\n".join(linii) + "\n", encoding="utf-8", newline="\n")
    print(f"MANIFEST.json {sha256_fisier(EXAMEN / 'MANIFEST.json')}")
    print(f"SHA256SUMS {sha256_fisier(EXAMEN / 'SHA256SUMS')}")
    for n, s in des.items():
        print(f"{n} {s['sha256']} ({s['randuri']} rânduri)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
