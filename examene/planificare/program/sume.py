"""Scrie `EXAMEN/MANIFEST.json` și `EXAMEN/SHA256SUMS` (fișierele examenului + programele + fișierul desfăcut).

    python sume.py --itemi itemi/        # itemi/ = ieșirea lui `construieste.py --fara-verificare`
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import DATA_MODELE, RETETE_EXAMEN, SAMANTA, sha256_fisier  # noqa: E402
from construieste import DESFACUT, FISIERE  # noqa: E402
from noteaza import PRINCIPALA  # noqa: E402

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
ALTE = ["PROVENIENTA.json", "README.md", "LICENTE.md"]
PROGRAME = ["comun.py", "aduna.py", "construieste.py", "noteaza.py", "scurgeri.py", "aduna_surse.py", "sume.py",
            "test_planificare.py"]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--itemi", type=Path, required=True)
    a = p.parse_args(argv)
    fis = {n: {"sha256": sha256_fisier(EXAMEN / n), "octeti": (EXAMEN / n).stat().st_size}
           for n in [*FISIERE, *ALTE]}
    prog = {f"../program/{n}": {"sha256": sha256_fisier(AICI / n), "octeti": (AICI / n).stat().st_size}
            for n in PROGRAME}
    c = a.itemi / DESFACUT
    with c.open("rb") as f:
        randuri = sum(1 for _ in f)
    des = {DESFACUT: {"sha256": sha256_fisier(c), "octeti": c.stat().st_size, "randuri": randuri}}
    m = {"nume": "PLAN-1 (planificare: PL1 pașii rețetelor Wikibooks, PL2 lumea cu blocuri din PlanBench)",
         "scris": "2026-12-23", "de": "agentul examene (pasul 4 din examene/COADA.md)", "samanta": SAMANTA,
         "fisiere": fis, "programe": prog, "desfacute": des,
         "regula": {"alegere": "varianta cu cei mai puțini biți pe octet (acc_norm) sau în total (acc_brut); la "
                               "egalitate creditul = partea corectă dintre variantele la egalitate",
                    "principala": PRINCIPALA,
                    "PL1_retete": f"{RETETE_EXAMEN} rețete curate din copia Wikibooks din 1 mai 2022 (revizii "
                                  f"dinainte de {DATA_MODELE}), alese după SHA-256(sămânță|titlu); doar rețete ale "
                                  "căror pași nu se repetă în altă rețetă",
                    "PL1_urmator": "pasul K al omului + până la 3 pași de mai încolo din aceeași rețetă",
                    "PL1_ordine": "ordinea omului + până la 3 ordini cu doi pași vecini inversați",
                    "PL2_actiune": "acțiunile posibile acum (simulatorul, domeniul PDDL PlanBench cu 4 acțiuni); "
                                   "corecte = cele după care distanța cea mai scurtă până la țintă scade cu 1; "
                                   "drumul din prompt = la fiecare pas prima acțiune corectă în ordinea fixă; doar "
                                   "deciziile cu măcar o variantă corectă și una greșită"},
         "format_prompt": {"PL1": "{titlu}\\n\\nIngredients\\n* …\\n\\nProcedure\\n1. …\\nK. ",
                           "PL2": "[STATEMENT]\\n{enunț PlanBench}\\n\\nMy plan is as follows:\\n\\n[PLAN]\\n{pașii}"},
         "regula_taiere": "dacă promptul + răspunsul nu încap în context, se taie din STÂNGA promptului",
         "nu_intra_in_antrenare": ["paginile Wikibooks Cookbook din pl1_retete.jsonl (orice revizie)",
                                   "PlanBench: tot dosarul plan-bench/ (prompts, instances, responses, results) și "
                                   "orice text Blocksworld din alt set (IPC, PDDL)"],
         "note": "Niciun text scris de un model: itemi din surse publice scrise de oameni (vezi README.md); "
                 "acțiunile corecte la PL2 le spune simulatorul, determinist."}
    (EXAMEN / "MANIFEST.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    linii = [f"{v['sha256']}  {n}" for n, v in fis.items()]
    linii.append(f"{sha256_fisier(EXAMEN / 'MANIFEST.json')}  MANIFEST.json")
    linii += [f"{v['sha256']}  {n}" for n, v in prog.items()]
    (EXAMEN / "SHA256SUMS").write_text("\n".join(linii) + "\n", encoding="utf-8")
    print(json.dumps(des, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
