"""Scrie `EXAMEN/MANIFEST.json` și `EXAMEN/SHA256SUMS` (fișierele examenului + programele + fișierul desfăcut).

    python sume.py --itemi itemi/        # itemi/ = ieșirea lui `construieste.py --fara-verificare`
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import CANARY_PIQA, SAMANTA, sha256_fisier  # noqa: E402
from construieste import DESFACUT, FISIERE  # noqa: E402
from noteaza import PRINCIPALA  # noqa: E402

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
ALTE = ["PROVENIENTA.json", "README.md", "LICENTE.md"]
PROGRAME = ["comun.py", "aduna.py", "construieste.py", "noteaza.py", "scurgeri.py", "aduna_surse.py", "sume.py",
            "test_rationament.py"]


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
    m = {"nume": "RAT-1 (raționament: R1 bun-simț în română, R2 aritmetică în pași, R3 întrebări de știință)",
         "scris": "2026-12-23", "de": "agentul examene (pasul 3 din examene/COADA.md)", "samanta": SAMANTA,
         "fisiere": fis, "programe": prog, "desfacute": des,
         "regula": {"alegere": "varianta cu cei mai puțini biți pe octet (acc_norm) sau în total (acc_brut); "
                               "la egalitate creditul se împarte",
                    "principala": PRINCIPALA,
                    "R2_variante": "răspunsul corect + 3 numere din aceeași problemă: întâi rezultate intermediare "
                                   "din rezolvarea omului, apoi numere din enunț, apoi răspunsurile altor probleme",
                    "R2_calcule": "fiecare număr scris imediat după „=” în rezolvarea omului; promptul = enunțul + "
                                  "rezolvarea până la „=” inclusiv"},
         "format_prompt": {"intrebare": "Întrebare: {intrebare}\\nRăspuns:", "brut": "propoziția R1, fără șablon"},
         "regula_taiere": "dacă promptul + răspunsul nu încap în context, se taie din STÂNGA promptului",
         "nu_intra_in_antrenare": ["Global PIQA (toate limbile, ambele părți; santinela " + CANARY_PIQA + ")",
                                   "GSM8K test (main și socratic)", "ARC-Easy și ARC-Challenge test"],
         "note": "Niciun text scris de un model: itemi din surse publice scrise de oameni (vezi README.md)."}
    (EXAMEN / "MANIFEST.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    linii = [f"{v['sha256']}  {n}" for n, v in fis.items()]
    linii.append(f"{sha256_fisier(EXAMEN / 'MANIFEST.json')}  MANIFEST.json")
    linii += [f"{v['sha256']}  {n}" for n, v in prog.items()]
    (EXAMEN / "SHA256SUMS").write_text("\n".join(linii) + "\n", encoding="utf-8")
    print(json.dumps(des, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
