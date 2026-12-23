"""Scurgeri examen ↔ antrenare pentru PLAN-1: câte bucăți de 50 de caractere la rând din itemii examenului apar și în
datele de antrenare. Ca la CTX-1 și RAT-1 (și ca `unelte/scurgeri_examen.py` din Kronos: amprente de 64 de biți,
aceeași bază), pe text normalizat (litere mici, ș/ț cu virgulă, spațiile adunate într-unul).

    python scurgeri.py --examen ../EXAMEN/ --antrenare date/ws/amestec/antrenare.txt [alte .txt / .parquet]
                       --iesire scurgeri_plan.json

Textul unui item: PL1 = titlul + ingredientele + pașii; PL2 = enunțul PlanBench. Enunțurile PL2 sunt făcute din
aceleași șabloane, deci multe bucăți se repetă între itemi: **o bucată care apare în doi sau mai mulți itemi ai
examenului e „de șablon”** și nu scoate pe nimeni; se raportează separat (`sablon_gasit`), ca semn că antrenarea a
văzut forma problemelor. Regula (`REGULA`) e fixată înainte de orice notare. Doar citește; nu schimbă nimic.
Cere numpy; la .parquet și pyarrow (coloana `text`).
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
from comun import citeste_jsonl  # noqa: E402
from construieste import FISIERE  # noqa: E402

LUNGIME = 50
BAZA = np.uint64(1_000_003)
_SPATII = re.compile(r"\s+")
SEDILA = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "Ș", "Ţ": "Ț"})
REGULA = ("Un item se scoate dacă măcar o bucată de 50 de caractere la rând din textul lui (PL1: titlul + "
          "ingredientele + pașii; PL2: enunțul), după normalizare, apare în antrenare — numărând doar bucățile care "
          "apar într-un singur item al examenului. Bucățile din doi sau mai mulți itemi ai aceleiași părți sunt de "
          "șablon: nu scot pe nimeni, se raportează pe parte (`sablon_gasit`: PL1 = fraze comune de bucătărie, PL2 = "
          "propoziții Blocksworld), cu exemple (`sablon_exemple`). Itemii fără nicio bucată proprie se numără separat "
          "(`fara_bucati_proprii`). După scoatere, potrivirile proprii rămase = 0.")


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
            if it["examen"] == "PL1":
                rez[it["id"]] = "\n".join([it["titlu"], *it["ingrediente"], *it["pasi"]])
            else:
                rez[it["id"]] = it["enunt"]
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


def bucati_text(texte: list[str]) -> Iterator[str]:
    yield "\n".join(texte)


def proprii_si_sablon(examen: dict[str, str]) -> tuple[dict[str, np.ndarray], np.ndarray]:
    """Pe fiecare parte (PL1, PL2): bucățile proprii ale fiecărui item și bucățile de șablon (în ≥ 2 itemi)."""
    pe_item = {g: np.unique(amprente(normal(t))) for g, t in examen.items()}
    proprii, sabloane = {}, []
    for parte in sorted({g.split("-")[0] for g in pe_item}):
        ai = {g: a for g, a in pe_item.items() if g.split("-")[0] == parte}
        toate = np.concatenate([a for a in ai.values() if len(a)] or [np.zeros(0, np.uint64)])
        val, cate = np.unique(toate, return_counts=True)
        sablon = val[cate > 1]
        sabloane.append(sablon)
        proprii.update({g: a[~np.isin(a, sablon)] for g, a in ai.items()})
    return proprii, np.unique(np.concatenate(sabloane))


def cauta(examen: dict[str, str], antrenare: list, caractere: int = 10_000_000, spune=print) -> dict:
    """`antrenare`: căi (.txt / .parquet) sau, pentru teste și pentru `aduna_surse.py`, o listă de texte."""
    proprii, sablon = proprii_si_sablon(examen)
    toate = np.unique(np.concatenate([*proprii.values(), sablon]))
    gasite = np.zeros(0, dtype=np.uint64)
    inceput, citite = time.monotonic(), 0
    surse = [(c, bucati_text(c) if isinstance(c, list) else
              bucati_parquet(c, caractere) if c.suffix == ".parquet" else bucati_txt(c, caractere)) for c in antrenare]
    for cale, sursa in surse:
        for bucata in sursa:
            h = amprente(normal(bucata))
            gasite = np.union1d(gasite, h[np.isin(h, toate)])
            citite += len(bucata)
            if citite // 500_000_000 != (citite - len(bucata)) // 500_000_000:
                spune(f"  … {citite / 1e9:.1f} miliarde de caractere, {time.monotonic() - inceput:.0f} s", flush=True)
        if not isinstance(cale, list):
            spune(f"  {cale.name}: {citite / 1e9:.2f} miliarde de caractere, {time.monotonic() - inceput:.0f} s",
                  flush=True)
    return rezumat(examen, gasite, citite, [("<texte>" if isinstance(c, list) else str(c)) for c in antrenare])


def rezumat(examen: dict[str, str], gasite: np.ndarray, citite: int, fisiere: list[str]) -> dict:
    """Din amprentele găsite → ce se scoate și ce s-a văzut din șabloane (se poate reface din `amprente_gasite`)."""
    gasite = np.asarray(gasite, dtype=np.uint64)
    proprii, _ = proprii_si_sablon(examen)
    excluse, pe_examen = [], {}
    for g, a in proprii.items():
        ex = g.split("-")[0].upper()
        s = pe_examen.setdefault(ex, {"itemi": 0, "cu_potriviri": 0, "bucati_proprii": 0, "bucati_gasite": 0,
                                      "fara_bucati_proprii": 0, "sablon_bucati": 0, "sablon_gasit": 0,
                                      "sablon_exemple": []})
        s["itemi"] += 1
        s["bucati_proprii"] += int(len(a))
        if len(a) == 0:
            s["fara_bucati_proprii"] += 1
            continue
        k = int(np.isin(a, gasite).sum())
        s["bucati_gasite"] += k
        if k:
            s["cu_potriviri"] += 1
            excluse.append(g)
    for parte in sorted({g.split("-")[0] for g in examen}):
        ai = {g: t for g, t in examen.items() if g.split("-")[0] == parte}
        _, sablon = proprii_si_sablon(ai)
        vazut = set(int(x) for x in sablon[np.isin(sablon, gasite)])
        s = pe_examen[parte.upper()]
        s["sablon_bucati"], s["sablon_gasit"] = int(len(sablon)), len(vazut)
        for t in ai.values():                              # exemple de text, ca să le vadă un om
            tn = normal(t)
            for i, x in enumerate(amprente(tn)):
                if int(x) in vazut and len(s["sablon_exemple"]) < 10 and tn[i:i + LUNGIME] not in s["sablon_exemple"]:
                    s["sablon_exemple"].append(tn[i:i + LUNGIME])
                    vazut.discard(int(x))
    return {"regula": REGULA, "caractere_citite": citite, "fisiere": fisiere, "pe_examen": pe_examen,
            "excluse": sorted(excluse), "amprente_gasite": [int(x) for x in gasite]}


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
