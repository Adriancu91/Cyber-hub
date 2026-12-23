"""C1: aduce Belebele ron_Latn (CC BY-SA 4.0, scris și tradus de oameni, fără traducere automată) și îl împarte în
pasaje + întrebări, fără să schimbe vreun cuvânt (doar ș/ț cu sedilă → cu virgulă, ca la W2).

    python aduna_belebele.py --iesire ../EXAMEN            # descarcă (o singură dată, 1,07 MB)
    python aduna_belebele.py --sursa ron_Latn.jsonl --iesire ../EXAMEN   # din fișierul deja adus

Refuză dacă suma SHA-256 a fișierului sursă nu e cea notată mai jos (revizia fixată).
"""

from __future__ import annotations

import argparse
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import citeste_jsonl, normalizeaza, scrie_jsonl, sha256_fisier, sha256_text  # noqa: E402

REVIZIA = "c8e56b6fb6e58e7000e648ffb8828375ac7c059b"
URL = f"https://huggingface.co/datasets/facebook/belebele/resolve/{REVIZIA}/data/ron_Latn.jsonl"
SHA256 = "9b3ad5203ed2c88f01aeb0e2cbb123a4c13719f3e28b1cbdf8e542ddb9d1a1bf"
LICENTA = "CC BY-SA 4.0"
AUTOR = "Bandarkar et al. 2024 (Meta), Belebele; pasajele din FLORES-200 (NLLB Team)"


def imparte(randuri: list[dict], data_accesarii: str) -> tuple[list[dict], list[dict]]:
    pasaje: dict[str, dict] = {}
    intrebari = []
    for r in randuri:
        text = normalizeaza(r["flores_passage"])
        pid = "p" + sha256_text(text)[:12]
        if pid not in pasaje:
            pasaje[pid] = {"id": pid, "text": text, "sha256": sha256_text(text), "link_original": r["link"],
                           "sursa": "Belebele ron_Latn (FLORES-200)", "url": URL, "licenta": LICENTA,
                           "autor": AUTOR, "data_accesarii": data_accesarii}
        variante = [normalizeaza(r[f"mc_answer{i}"]) for i in range(1, 5)]
        corect = int(r["correct_answer_num"]) - 1
        intrebari.append({"id": f"c1-{len(intrebari) + 1:04d}", "pasaj": pid, "intrebare": normalizeaza(r["question"]),
                          "variante": variante, "corect": corect, "link_original": r["link"],
                          "numar_in_sursa": int(r["question_number"]), "sursa": "Belebele ron_Latn",
                          "url": URL, "licenta": LICENTA, "autor": AUTOR, "data_accesarii": data_accesarii})
    return list(pasaje.values()), intrebari


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--sursa", type=Path, help="ron_Latn.jsonl deja adus (altfel se descarcă)")
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--data", default="2026-12-23", help="data accesării, scrisă în fiecare item")
    a = p.parse_args(argv)
    sursa = a.sursa
    if sursa is None:
        sursa = a.iesire / "_ron_Latn.jsonl"
        urllib.request.urlretrieve(URL, sursa)
    if sha256_fisier(sursa) != SHA256:
        print(f"REFUZ: suma lui {sursa} nu e {SHA256}", file=sys.stderr)
        return 2
    pasaje, intrebari = imparte(citeste_jsonl(sursa), a.data)
    a.iesire.mkdir(parents=True, exist_ok=True)
    scrie_jsonl(a.iesire / "c1_pasaje.jsonl", pasaje)
    scrie_jsonl(a.iesire / "c1_intrebari.jsonl", intrebari)
    print(f"{len(pasaje)} pasaje, {len(intrebari)} întrebări")
    return 0


if __name__ == "__main__":
    sys.exit(main())
