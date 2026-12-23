"""Scrie `EXAMEN/MANIFEST.json` și `EXAMEN/SHA256SUMS` (programele + fișierele examenului + cele desfăcute).

    python sume.py --itemi itemi/        # itemi/ = ieșirea lui construieste.py (C1 + C2)
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import CONTEXTE_C2, LUNGIMI_C1, SAMANTA, TINTA_C2, sha256_fisier  # noqa: E402

AICI = Path(__file__).resolve().parent
EXAMEN = AICI.parent / "EXAMEN"
FISIERE = ["c1_pasaje.jsonl", "c1_intrebari.jsonl", "c2_documente.json", "README.md"]
PROGRAME = ["comun.py", "aduna_belebele.py", "alege_fineweb.py", "construieste.py", "noteaza.py", "scurgeri.py",
            "aduna_lungi.py", "sume.py", "test_context.py"]


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--itemi", type=Path, required=True)
    a = p.parse_args(argv)
    fis = {n: {"sha256": sha256_fisier(EXAMEN / n), "octeti": (EXAMEN / n).stat().st_size} for n in FISIERE}
    prog = {f"../program/{n}": {"sha256": sha256_fisier(AICI / n), "octeti": (AICI / n).stat().st_size} for n in PROGRAME}
    des = {}
    for n in ("itemi_c1.jsonl", "itemi_c2.jsonl"):
        c = a.itemi / n
        with c.open("rb") as f:
            randuri = sum(1 for _ in f)
        des[n] = {"sha256": sha256_fisier(c), "octeti": c.stat().st_size, "randuri": randuri}
    m = {"nume": "CTX-1 (context lung: C1 Belebele, C2 text lung, C3 nume de departe)", "scris": "2026-12-23",
         "de": "agentul examene (pasul 2 din examene/COADA.md)", "samanta": SAMANTA,
         "fisiere": fis, "programe": prog, "desfacute": des,
         "regula": {"C1_lungimi_octeti": list(LUNGIMI_C1), "C2_contexte_octeti": list(CONTEXTE_C2),
                    "C2_tinta_octeti": TINTA_C2, "C1_alegere": "varianta cu cei mai puțini biți pe octet; egalitate → indicele mai mic",
                    "C2_C3_nota": "biți pe octet pe răspuns; castig_K = bpb(k1000) − bpb(kK)"},
         "format_prompt": {"intrebare": "Text: {context}\\nÎntrebare: {intrebare}\\nRăspuns:", "brut": "textul, fără șablon"},
         "regula_taiere": "dacă promptul + răspunsul nu încap în context, se taie din STÂNGA promptului",
         "nu_intra_in_antrenare": ["Belebele (toate limbile) și FLORES-200 ron_Latn",
                                   "FineWeb-2 ron_Latn data/ron_Latn/test/000_00000.parquet"],
         "note": "Niciun text scris de un model: întrebări, variante și texte din surse publice scrise de oameni (vezi README.md)."}
    (EXAMEN / "MANIFEST.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    randuri = [f"{v['sha256']}  {n}" for n, v in fis.items()]
    randuri.append(f"{sha256_fisier(EXAMEN / 'MANIFEST.json')}  MANIFEST.json")
    randuri += [f"{v['sha256']}  {n}" for n, v in prog.items()]
    (EXAMEN / "SHA256SUMS").write_text("\n".join(randuri) + "\n", encoding="utf-8")
    print(json.dumps(des, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
