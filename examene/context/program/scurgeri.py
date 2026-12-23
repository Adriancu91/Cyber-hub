"""Scurgeri examen ↔ antrenare pentru examenul de context lung: câte bucăți de 50 de caractere la rând din textele
examenului apar și în datele de antrenare. Ca `unelte/scurgeri_examen.py` din Kronos (amprente de 64 de biți,
aceeași bază), dar pe text normalizat (litere mici, ș/ț cu virgulă, spațiile adunate într-unul) — deci mai strict.

    python scurgeri.py --itemi itemi/ --antrenare date/ws/amestec/antrenare.txt [alte fișiere .txt sau .parquet]
                       --iesire scurgeri_context.json

Ce se verifică: pasajele, întrebările și variantele C1 (prin prompturile `scurt`), documentele C2/C3 (prin prompturile
k10000 + ținte). Ieșirea: câte bucăți s-au găsit pe fiecare examen și lista grupurilor de scos (`excluse`), pe care
`noteaza.py --excluse` le lasă deoparte. Regula: un grup cu măcar o bucată găsită se scoate; după scoatere, potrivirile
rămase = 0. Doar citește; nu schimbă nimic. Cere numpy (îl are deja Kronos).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Iterator

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import SEDILA, citeste_jsonl  # noqa: E402

LUNGIME = 50
BAZA = np.uint64(1_000_003)
_SPATII = re.compile(r"\s+")


def normal(text: str) -> str:
    return _SPATII.sub(" ", text.translate(SEDILA).lower())


def amprente(text: str, lungime: int = LUNGIME) -> np.ndarray:
    x = np.frombuffer(text.encode("utf-32-le"), dtype=np.uint32).astype(np.uint64) + np.uint64(1)
    n = len(x) - lungime + 1
    if n <= 0:
        return np.zeros(0, dtype=np.uint64)
    h = np.zeros(n, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for k in range(lungime):
            h = h * BAZA + x[k: k + n]
    return h


def texte_examen(itemi_dir: Path) -> dict[str, str]:
    """grup → textul de verificat (o singură dată pe grup)."""
    rez: dict[str, str] = {}
    for nume in ("itemi_c1.jsonl", "itemi_c2.jsonl"):
        cale = itemi_dir / nume
        if not cale.exists():
            continue
        for i in citeste_jsonl(cale):
            if i["examen"] == "C1":
                if i["conditie"] != "scurt":
                    continue
                g = i["grup"].rsplit("-", 1)[0]          # c1-0001-scurt → c1-0001
                rez[g] = rez.get(g, i["prompt"]) + "\n" + i["raspuns"]
            elif i["conditie"] == f"k{10_000}":
                rez[i["grup"]] = i["prompt"] + i["raspuns"]
    return rez


def bucati_txt(cale: Path, caractere: int) -> Iterator[str]:
    rest = ""
    with cale.open(encoding="utf-8", errors="replace") as f:
        while True:
            nou = f.read(caractere)
            if not nou:
                if rest:
                    yield rest
                return
            bucata = rest + nou
            yield bucata
            rest = bucata[-(LUNGIME - 1):]


def bucati_parquet(cale: Path, caractere: int) -> Iterator[str]:
    import pyarrow.parquet as pq
    f = pq.ParquetFile(cale)
    strans, marime = [], 0
    for lot in f.iter_batches(columns=["text"], batch_size=2_000):
        for t in lot.column(0).to_pylist():
            strans.append(t)
            marime += len(t)
            if marime >= caractere:
                yield "\n".join(strans)
                strans, marime = [], 0
    if strans:
        yield "\n".join(strans)


def cauta(examen: dict[str, str], antrenare: list[Path], caractere: int = 20_000_000, spune=print) -> dict:
    pe_grup = {g: np.unique(amprente(normal(t))) for g, t in examen.items()}
    toate = np.unique(np.concatenate([a for a in pe_grup.values() if len(a)] or [np.zeros(0, np.uint64)]))
    gasite = np.zeros(0, dtype=np.uint64)
    inceput, citite = time.monotonic(), 0
    for cale in antrenare:
        sursa = bucati_parquet if cale.suffix == ".parquet" else bucati_txt
        for bucata in sursa(cale, caractere):
            h = amprente(normal(bucata))
            gasite = np.union1d(gasite, h[np.isin(h, toate)])
            citite += len(bucata)
        spune(f"  {cale.name}: {citite / 1e9:.2f} miliarde de caractere, {time.monotonic() - inceput:.0f} s", flush=True)
    rez: dict = {"lungime": LUNGIME, "antrenare": [str(c) for c in antrenare], "caractere_citite": citite,
                 "pe_examen": {}, "excluse": []}
    for g, a in sorted(pe_grup.items()):
        n = int(np.isin(a, gasite).sum()) if len(a) else 0
        ex = g.split("-")[0].upper()
        s = rez["pe_examen"].setdefault(ex, {"grupuri": 0, "bucati": 0, "bucati_gasite": 0, "grupuri_atinse": 0})
        s["grupuri"] += 1
        s["bucati"] += int(len(a))
        s["bucati_gasite"] += n
        if n:
            s["grupuri_atinse"] += 1
            rez["excluse"].append(g)
    return rez


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--itemi", type=Path, required=True)
    p.add_argument("--antrenare", type=Path, nargs="+", required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args(argv)
    rez = cauta(texte_examen(a.itemi), a.antrenare)
    a.iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for ex, s in rez["pe_examen"].items():
        print(f"{ex}: {s['bucati_gasite']} bucăți găsite din {s['bucati']}; {s['grupuri_atinse']} din {s['grupuri']} grupuri de scos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
