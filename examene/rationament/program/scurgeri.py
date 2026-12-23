"""Scurgeri examen ↔ antrenare pentru RAT-1: câte bucăți de 50 de caractere la rând din itemii examenului apar și în
datele de antrenare. Ca `examene/context/program/scurgeri.py` (și ca `unelte/scurgeri_examen.py` din Kronos: amprente
de 64 de biți, aceeași bază), pe text normalizat (litere mici, ș/ț cu virgulă, spațiile adunate într-unul).

    python scurgeri.py --examen ../EXAMEN/ --antrenare date/ws/amestec/antrenare.txt [alte .txt / .parquet]
                       --iesire scurgeri_rat.json

Pe fiecare item se verifică tot textul lui: R1 = propoziția + cele două variante; R2 = enunțul + rezolvarea scrisă de om;
R3 = întrebarea + variantele. Regula (`REGULA`) e fixată înainte de orice notare. În plus se caută șirul-santinelă al
Global PIQA. Doar citește; nu schimbă nimic. Cere numpy; la .parquet și pyarrow (coloana `text`).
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
from comun import CANARY_PIQA, SEDILA, citeste_jsonl  # noqa: E402
from construieste import FISIERE  # noqa: E402

LUNGIME = 50
BAZA = np.uint64(1_000_003)
_SPATII = re.compile(r"\s+")
REGULA = ("Un item se scoate dacă măcar o bucată de 50 de caractere la rând din textul lui (R1: propoziția + variantele; "
          "R2: enunțul + rezolvarea; R3: întrebarea + variantele), după normalizare, apare în antrenare. Itemii mai "
          "scurți de 50 de caractere nu se pot verifica așa și se numără separat (`prea_scurte`). Dacă șirul-santinelă "
          "Global PIQA apare în antrenare, R1 se scoate întreg. După scoatere, potrivirile rămase = 0.")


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


def texte_examen(dosar: Path) -> dict[str, str]:
    rez: dict[str, str] = {}
    for nume in FISIERE:
        for it in citeste_jsonl(dosar / nume):
            if it["examen"] == "R1":
                rez[it["id"]] = "\n".join([it["prompt"], *it["variante"]])
            elif it["examen"] == "R2":
                rez[it["id"]] = it["intrebare"] + "\n" + it["rezolvare"]
            else:
                rez[it["id"]] = "\n".join([it["intrebare"], *it["variante"]])
    return rez


def bucati_txt(cale: Path, caractere: int) -> Iterator[str]:
    rest = ""
    with cale.open(encoding="utf-8", errors="replace") as f:
        while True:
            nou = f.read(caractere)
            if not nou:
                return
            bucata = rest + nou
            yield bucata
            rest = bucata[-(LUNGIME - 1):]


def bucati_parquet(cale: Path, caractere: int) -> Iterator[str]:
    import pyarrow.parquet as pq
    f = pq.ParquetFile(cale, memory_map=True)
    strans, marime = [], 0
    for g in range(f.num_row_groups):
        for t in f.read_row_group(g, columns=["text"], use_threads=False).column(0).to_pylist():
            strans.append(t)
            marime += len(t)
        if marime >= caractere:
            yield "\n".join(strans)
            strans, marime = [], 0
    if strans:
        yield "\n".join(strans)


def cauta(examen: dict[str, str], antrenare: list[Path], caractere: int = 10_000_000, spune=print) -> dict:
    pe_item = {g: np.unique(amprente(normal(t))) for g, t in examen.items()}
    toate = np.unique(np.concatenate([a for a in pe_item.values() if len(a)] or [np.zeros(0, np.uint64)]))
    gasite = np.zeros(0, dtype=np.uint64)
    canary = 0
    inceput, citite = time.monotonic(), 0
    for cale in antrenare:
        sursa = bucati_parquet(cale, caractere) if cale.suffix == ".parquet" else bucati_txt(cale, caractere)
        for bucata in sursa:
            nb = normal(bucata)
            canary += nb.count(CANARY_PIQA)
            h = amprente(nb)
            gasite = np.union1d(gasite, h[np.isin(h, toate)])
            citite += len(bucata)
            if citite // 500_000_000 != (citite - len(bucata)) // 500_000_000:
                spune(f"  … {citite / 1e9:.1f} miliarde de caractere, {time.monotonic() - inceput:.0f} s", flush=True)
        spune(f"  {cale.name}: {citite / 1e9:.2f} miliarde de caractere, {time.monotonic() - inceput:.0f} s", flush=True)
    excluse, pe_examen = [], {}
    for g, a in pe_item.items():
        ex = g.split("-")[0]
        s = pe_examen.setdefault(ex, {"itemi": 0, "cu_potriviri": 0, "bucati": 0, "bucati_gasite": 0,
                                      "prea_scurte": 0})
        s["itemi"] += 1
        s["bucati"] += int(len(a))
        if len(a) == 0:
            s["prea_scurte"] += 1
            continue
        k = int(np.isin(a, gasite).sum())
        s["bucati_gasite"] += k
        if k:
            s["cu_potriviri"] += 1
            excluse.append(g)
    if canary:
        excluse += [g for g in pe_item if g.startswith("r1-") and g not in excluse]
    return {"regula": REGULA, "caractere_citite": citite, "fisiere": [str(c) for c in antrenare],
            "santinela_piqa_gasita": canary, "pe_examen": pe_examen, "excluse": sorted(excluse),
            "amprente_gasite": [int(x) for x in gasite]}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--antrenare", type=Path, nargs="+", required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    rez = cauta(texte_examen(a.examen), a.antrenare)
    a.iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in rez.items() if k not in ("amprente_gasite", "excluse")}, ensure_ascii=False,
                     indent=1))
    print(f"de scos: {len(rez['excluse'])} itemi")


if __name__ == "__main__":
    main()
