"""Desface examenul de context lung în itemii pe care îi notează unealta Kronos (un rând = un prompt + un răspuns).

    python construieste.py --examen ../EXAMEN --parquet 000_00000.parquet --iesire itemi/
    (fără --parquet se face doar C1; C2 și C3 cer fișierul de test FineWeb-2, verificat la sumă)

Ieșire: `itemi_c1.jsonl`, `itemi_c2.jsonl` (C2 + C3). Fiecare rând: id, examen, grup, conditie, prompt, raspuns,
format ("intrebare" = Text/Întrebare/Răspuns ca la Kronos; "brut" = text curat, fără șablon), plus la C1 `varianta`
și `corect`. Sumele fișierelor desfăcute sunt în `MANIFEST.json` → `desfacute`; aceleași pe orice mașină.

Nimic de aici nu inventează text: contextele sunt pasaje Belebele (C1) sau documentele FineWeb-2 (C2/C3), tăiate
după regulile din `comun.py`. Dacă modelul nu încape în context, unealta Kronos taie din STÂNGA promptului.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Iterable

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (CONTEXTE_C2, CUVINTE_PE_TINTA, LUNGIMI_C1, PAS_C2, TINTA_C2, TINTE_PE_DOC, citeste_jsonl,  # noqa: E402
                   coada_octeti, normalizeaza, prompt_intrebare, rng, scrie_jsonl, sha256_fisier, sha256_text)

LITERE_MARI = "A-ZĂÂÎȘȚ"
_NUME = re.compile(rf"(?<=\s)[{LITERE_MARI}][a-zăâîșț]{{3,}}\b")
_SFARSIT = set('.!?…:"„«»(“”-–—')


# ---------------------------------------------------------------- C1: Belebele, dovada departe / aproape
def contexte_c1(intrebare: dict, pasaje: dict[str, dict], ordine: list[str]) -> dict[str, str]:
    p = pasaje[intrebare["pasaj"]]
    rezultat = {"scurt": p["text"]}
    for k in LUNGIMI_C1:
        straini = [pid for pid in ordine if pasaje[pid]["link_original"] != p["link_original"]]
        rng("c1", intrebare["id"], k).shuffle(straini)
        alese, marime = [], len(p["text"].encode("utf-8"))
        for pid in straini:
            if marime >= k:
                break
            alese.append(pasaje[pid]["text"])
            marime += len(pasaje[pid]["text"].encode("utf-8")) + 2
        rezultat[f"departe_{k}"] = "\n\n".join([p["text"], *alese])
        rezultat[f"aproape_{k}"] = "\n\n".join([*alese, p["text"]])
    return rezultat


def itemi_c1(examen: Path) -> Iterable[dict]:
    pasaje_lista = citeste_jsonl(examen / "c1_pasaje.jsonl")
    pasaje = {p["id"]: p for p in pasaje_lista}
    ordine = [p["id"] for p in pasaje_lista]
    for q in citeste_jsonl(examen / "c1_intrebari.jsonl"):
        for cond, ctx in contexte_c1(q, pasaje, ordine).items():
            prompt = prompt_intrebare(ctx, q["intrebare"])
            for v, var in enumerate(q["variante"]):
                yield {"id": f"{q['id']}-{cond}-{'abcd'[v]}", "examen": "C1", "grup": f"{q['id']}-{cond}",
                       "conditie": cond, "varianta": v, "corect": v == q["corect"], "format": "intrebare",
                       "prompt": prompt, "raspuns": " " + var}


# ---------------------------------------------------------------- C2 / C3: documente lungi FineWeb-2
def index_la_octet(text: str, octet: int) -> int:
    """Indicele primului caracter care începe la sau după `octet` octeți UTF-8."""
    total = 0
    for i, c in enumerate(text):
        if total >= octet:
            return i
        total += len(c.encode("utf-8"))
    return len(text)


def spatiu_dupa(text: str, i: int) -> int:
    m = re.compile(r"\s").search(text, i)
    return m.start() if m else len(text)


def tinte(text: str) -> list[tuple[int, int]]:
    """Țintele C2: (început, sfârșit) în caractere; fiecare începe la un spațiu și are ~TINTA_C2 octeți."""
    rez = []
    n = len(text.encode("utf-8"))
    for j in range(TINTE_PE_DOC):
        o = max(CONTEXTE_C2) + j * PAS_C2
        if o + TINTA_C2 + 50 > n:
            break
        a = spatiu_dupa(text, index_la_octet(text, o))
        b = spatiu_dupa(text, index_la_octet(text, len(text[:a].encode("utf-8")) + TINTA_C2))
        if b - a > 20:
            rez.append((a, b))
    return rez


def apare(text: str, cuvant: str) -> bool:
    return re.search(rf"(?<![\w]){re.escape(cuvant)}(?![\w])", text) is not None


def nume_reaparute(text: str, a: int, b: int) -> list[tuple[int, str]]:
    """C3: nume (cuvânt cu literă mare, nu la început de propoziție) din țintă, care apar doar DEPARTE în urmă:
    între 1.000 și 10.000 de octeți înainte, nu în ultimii 1.000 de octeți și nu mai devreme în țintă."""
    gasite = []
    for m in _NUME.finditer(text, a, b):
        s, w = m.start(), m.group(0)
        inainte = text[:s].rstrip()
        if not inainte or inainte[-1] in _SFARSIT or text[s - 1] == "\n":
            continue
        aproape = coada_octeti(text[:s - 1], min(CONTEXTE_C2))
        departe = coada_octeti(text[:s - 1], max(CONTEXTE_C2))
        if apare(departe, w) and not apare(aproape, w) and not apare(text[a:s], w):
            gasite.append((s - 1, w))
        if len(gasite) == CUVINTE_PE_TINTA:
            break
    return gasite


def itemi_c2(documente: list[dict], texte: dict[str, str]) -> Iterable[dict]:
    for d_i, d in enumerate(documente, 1):
        text = texte[d["id"]]
        for j, (a, b) in enumerate(tinte(text)):
            grup = f"c2-{d_i:02d}-{j}"
            for k in CONTEXTE_C2:
                yield {"id": f"{grup}-k{k}", "examen": "C2", "grup": grup, "conditie": f"k{k}", "format": "brut",
                       "prompt": coada_octeti(text[:a], k), "raspuns": text[a:b], "document": d["id"]}
            for c_i, (s, w) in enumerate(nume_reaparute(text, a, b)):
                g3 = f"c3-{d_i:02d}-{j}-{c_i}"
                for k in CONTEXTE_C2:
                    yield {"id": f"{g3}-k{k}", "examen": "C3", "grup": g3, "conditie": f"k{k}", "format": "brut",
                           "prompt": coada_octeti(text[:s], k), "raspuns": text[s] + w, "document": d["id"]}


def texte_din_parquet(cale: Path, documente: list[dict]) -> dict[str, str]:
    from alege_fineweb import SHA256_PARQUET, citeste_parquet
    if sha256_fisier(cale) != SHA256_PARQUET:
        raise SystemExit(f"REFUZ: suma lui {cale} nu e {SHA256_PARQUET}")
    vreau = {d["id"]: d for d in documente}
    texte = {r["id"]: normalizeaza(r["text"]) for r in citeste_parquet(cale) if r["id"] in vreau}
    for i, d in vreau.items():
        if i not in texte or sha256_text(texte[i]) != d["sha256"]:
            raise SystemExit(f"REFUZ: documentul {i} lipsește sau are altă sumă")
    return texte


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--parquet", type=Path)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args(argv)
    a.iesire.mkdir(parents=True, exist_ok=True)
    sume = {}
    n1 = scrie_jsonl(a.iesire / "itemi_c1.jsonl", itemi_c1(a.examen))
    sume["itemi_c1.jsonl"] = sha256_fisier(a.iesire / "itemi_c1.jsonl")
    print(f"C1: {n1} rânduri")
    if a.parquet:
        documente = json.loads((a.examen / "c2_documente.json").read_text(encoding="utf-8"))["documente"]
        n2 = scrie_jsonl(a.iesire / "itemi_c2.jsonl", itemi_c2(documente, texte_din_parquet(a.parquet, documente)))
        sume["itemi_c2.jsonl"] = sha256_fisier(a.iesire / "itemi_c2.jsonl")
        print(f"C2 + C3: {n2} rânduri")
    manifest = a.examen / "MANIFEST.json"
    if manifest.exists():
        asteptat = json.loads(manifest.read_text(encoding="utf-8")).get("desfacute", {})
        for nume, s in sume.items():
            stare = "ok" if asteptat.get(nume, {}).get("sha256") == s else "ALTĂ SUMĂ decât în MANIFEST"
            print(f"  {nume}: {s} — {stare}")
            if stare != "ok":
                return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
