"""Surse de antrenare pentru context lung: scoate documentele LUNGI din fișierele de antrenare FineWeb-2 ron_Latn
(nu din cel de test, care e al examenului). Nu schimbă textul (doar normalizarea ca la W2) și nu adaugă nimic.

    python aduna_lungi.py --parquet train/000_00001.parquet --iesire lungi_00001.jsonl [--manifest manifest.json]

Regula (aceeași ca la examen, fără lista de domenii, care ar fi prea strâmtă pentru antrenare):
  adunat cel târziu în CC-MAIN-2022-40; cel puțin 8.000 de octeți după normalizare; fără e-mail și telefon;
  ≥ 2 % litere românești; ≤ 1 % cuvinte englezești uzuale; rânduri de cel puțin 80 de caractere în medie;
  language_score ≥ 0,90; scoase Wikipedia și copiile ei (sunt deja în W2) și depozitele de documente.
Fiecare fișier de intrare se verifică la SHA-256 din `MANIFEST_SURSE.json` (lista celor 20 de fișiere, cu sume).
Ieșirea: JSONL {id, url, dump, octeti, sha256, text}; plus manifestul ieșirii (câte, câți octeți, SHA-256).
Pornirea pe workstation (descărcarea) e treaba Kronos, cu acordul C-127; acest program doar filtrează.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import alege_fineweb as af  # noqa: E402
from comun import normalizeaza, sha256_fisier, sha256_text  # noqa: E402

MINIM = 8_000
SCOASE = re.compile(r"(^|\.)(wikipedia\.org|unionpedia\.org|wikiwand\.com|scribd\.com|issuu\.com|muhaz\.org|"
                    r"scrigroup\.com|scritub\.com|docplayer\.\w+|slideshare\.net)$")


def potrivit_lung(r: dict) -> bool:
    m = af._DUMP.match(r["dump"])
    if not m or (int(m[1]), int(m[2])) > af.ULTIMUL_DUMP or float(r.get("language_score") or 0) < 0.90:
        return False
    if SCOASE.search(af.domeniu(r["url"])):
        return False
    t = normalizeaza(r["text"])
    if len(t.encode("utf-8")) < MINIM or af._EMAIL_TEL.search(t):
        return False
    litere = [c for c in t if c.isalpha()]
    if not litere or sum(c in "ăâîșțĂÂÎȘȚ" for c in litere) / len(litere) < 0.02:
        return False
    cuv = re.findall(r"[a-z]+", t.lower())
    if sum(w in af._ENGLEZA for w in cuv) > 0.01 * max(1, len(cuv)):
        return False
    randuri = [x for x in t.split("\n") if x.strip()]
    return sum(len(x) for x in randuri) / max(1, len(randuri)) >= 80


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--parquet", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--manifest", type=Path)
    p.add_argument("--fara-suma", action="store_true", help="doar pentru probe: nu verifica suma intrării")
    a = p.parse_args(argv)
    lista = json.loads((Path(__file__).resolve().parent.parent / "MANIFEST_SURSE.json").read_text(encoding="utf-8"))
    sume = {Path(f["cale"]).name: f["sha256"] for f in lista["fineweb2_ron_train"]["fisiere"]}
    if not a.fara_suma and sume.get(a.parquet.name) != sha256_fisier(a.parquet):
        print(f"REFUZ: {a.parquet.name} nu e în listă sau are altă sumă", file=sys.stderr)
        return 2
    import pyarrow.parquet as pq
    n = octeti = total = 0
    with a.iesire.open("w", encoding="utf-8", newline="\n") as f:
        for lot in pq.ParquetFile(a.parquet).iter_batches(batch_size=5_000):
            for r in lot.to_pylist():
                total += 1
                if potrivit_lung(r):
                    t = normalizeaza(r["text"])
                    b = len(t.encode("utf-8"))
                    f.write(json.dumps({"id": r["id"], "url": r["url"], "dump": r["dump"], "octeti": b,
                                        "sha256": sha256_text(t), "text": t}, ensure_ascii=False) + "\n")
                    n, octeti = n + 1, octeti + b
    rez = {"intrare": a.parquet.name, "documente_citite": total, "documente_lungi": n, "octeti_text": octeti,
           "iesire": a.iesire.name, "sha256_iesire": sha256_fisier(a.iesire)}
    if a.manifest:
        a.manifest.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(rez, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
