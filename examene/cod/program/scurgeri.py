"""Scurgeri examen ↔ antrenare pentru COD-1: câte bucăți de 13 semne de cod la rând („13-grame”, ca în
`docs/kronos_cod/SURSE.md` din Kronos) din problemele examenului apar și în datele de antrenare.

    python scurgeri.py --examen ../EXAMEN/ --antrenare date/ws/amestec/antrenare.txt [alte .txt / .parquet / .jsonl]
                       --iesire scurgeri_cod.json

Semnele: cuvinte (litere, cifre, `_`) și fiecare semn de punctuație, pe text cu litere mici; spațiile nu contează.
Pentru fiecare problemă se iau trei texte: **enunțul** (HumanEval: docstring-ul; MBPP: cerința), **testele** (doar
13-gramele care conțin numele funcției sau `candidate`) și **soluția omului**. Un 13-gram care apare în două sau mai
multe probleme ale examenului e „de șablon” (de ex. „Write a function to find the … of the given”) și nu scoate pe
nimeni. Regula (`REGULA`) e fixată înainte de orice notare. Doar citește; nu schimbă nimic. Doar Python standard
(la .parquet: pyarrow, toate coloanele de text ale unui rând puse laolaltă).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Iterator

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import bucati_cod, citeste_jsonl, docstring_humaneval  # noqa: E402
from construieste import FISIERE, prompt_de  # noqa: E402

N = 13
CUVINTE_MIN = 4
PRAG_SOLUTIE = 0.5
GASITE_SOLUTIE_MIN = 3
REGULA = ("O problemă se scoate dacă (a) măcar un 13-gram propriu al enunțului ei apare în antrenare, sau (b) măcar "
          "un 13-gram propriu al testelor care conține numele funcției sau `candidate`, sau (c) cel puțin jumătate "
          "din 13-gramele proprii ale soluției omului, și cel puțin 3. Contează doar 13-gramele cu cel puțin 4 semne "
          "care au litere (cele doar din cifre și punctuație, ca „1 , 2 , 3 , 3 , 3 , 4”, se potrivesc din "
          "întâmplare și nu contează). „Propriu” = nu apare în altă problemă a examenului (cele din două sau mai "
          "multe probleme sunt de șablon și se raportează separat). Semnele: cuvinte și punctuație, litere mici. "
          "După scoatere, potrivirile proprii rămase = 0.")


_LITERA = re.compile(r"[^\W\d_]")


def informativ(g: tuple[str, ...]) -> bool:
    """Un 13-gram contează doar dacă are cel puțin `CUVINTE_MIN` semne cu litere (nu doar cifre și punctuație)."""
    return sum(1 for s in g if _LITERA.search(s)) >= CUVINTE_MIN


def ngrame(semne: list[str]) -> list[tuple[str, ...]]:
    gs = (tuple(semne[i:i + N]) for i in range(len(semne) - N + 1))
    return [g for g in gs if informativ(g)]


def texte_problema(it: dict) -> dict[str, list[tuple[str, ...]]]:
    if it["examen"] == "CD1":
        enunt, teste, nume = docstring_humaneval(it["prompt"]), it["test"], it["entry_point"]
    else:
        enunt, teste = it["text"], "\n".join(it["teste"])
        nume = it["teste"][0].split("assert", 1)[-1].strip().split("(", 1)[0].strip()
    nume = {nume.lower(), "candidate"}
    t = [g for g in ngrame(bucati_cod(teste.lower())) if nume & set(g)]
    return {"enunt": ngrame(bucati_cod(enunt.lower())), "teste": t,
            "solutie": ngrame(bucati_cod(it["solutie"].lower()))}


def index_examen(dosar: Path) -> tuple[dict, dict, set]:
    itemi = [it for f in FISIERE for it in citeste_jsonl(dosar / f)]
    texte = {it["id"]: texte_problema(it) for it in itemi}
    unde: dict[tuple, set] = defaultdict(set)
    for i, t in texte.items():
        for parte, gs in t.items():
            for g in gs:
                unde[g].add(i)
    sablon = {g for g, s in unde.items() if len(s) > 1}
    proprii = {i: {p: set(gs) - sablon for p, gs in t.items()} for i, t in texte.items()}
    return proprii, {i: prompt_de(it) for i, it in zip([x["id"] for x in itemi], itemi)}, sablon


def bucati_txt(cale: Path, caractere: int) -> Iterator[str]:
    with cale.open(encoding="utf-8", errors="replace") as f:
        while True:
            b = f.read(caractere)
            if not b:
                return
            rest = f.readline()
            yield b + rest


def bucati_jsonl(cale: Path, caractere: int) -> Iterator[str]:
    acum, n = [], 0
    with cale.open(encoding="utf-8") as f:
        for r in f:
            if r.strip():
                d = json.loads(r)
                t = "\n".join(str(v) for v in (d.values() if isinstance(d, dict) else [d]) if isinstance(v, str))
                acum.append(t)
                n += len(t)
                if n >= caractere:
                    yield "\n\n".join(acum)
                    acum, n = [], 0
    if acum:
        yield "\n\n".join(acum)


def bucati_parquet(cale: Path, caractere: int) -> Iterator[str]:
    import pyarrow.parquet as pq
    f = pq.ParquetFile(cale)
    for grup in range(f.num_row_groups):
        t = f.read_row_group(grup)
        col = [c for c in t.column_names if str(t.schema.field(c).type) in ("string", "large_string")]
        randuri = zip(*(t.column(c).to_pylist() for c in col))
        acum, n = [], 0
        for r in randuri:
            s = "\n".join(x for x in r if x)
            acum.append(s)
            n += len(s)
            if n >= caractere:
                yield "\n\n".join(acum)
                acum, n = [], 0
        if acum:
            yield "\n\n".join(acum)


def cauta(proprii: dict, sablon: set, antrenare: list[Path], caractere: int = 8_000_000, spune=print) -> dict:
    toate = set().union(*(g for t in proprii.values() for g in t.values()))
    perechi = {g[:2] for g in toate | sablon}
    gasite, sablon_gasit, citite = set(), set(), 0
    t0 = time.time()
    for cale in antrenare:
        fel = {".parquet": bucati_parquet, ".jsonl": bucati_jsonl}.get(cale.suffix, bucati_txt)
        coada: list[str] = []
        for b in fel(cale, caractere):
            citite += len(b)
            s = coada + bucati_cod(b.lower())
            for i in range(len(s) - N + 1):
                if (s[i], s[i + 1]) in perechi:
                    g = tuple(s[i:i + N])
                    if g in toate:
                        gasite.add(g)
                    elif g in sablon:
                        sablon_gasit.add(g)
            coada = s[-(N - 1):]
            spune(f"  {cale.name}: {citite / 1e6:.0f} M caractere, {len(gasite)} 13-grame găsite, "
                  f"{time.time() - t0:.0f} s")
    return {"gasite": gasite, "sablon_gasit": sablon_gasit, "caractere": citite}


def rezumat(proprii: dict, r: dict, fisiere: list[str]) -> dict:
    gas = r["gasite"]
    motive: dict[str, list[str]] = {"enunt": [], "teste": [], "solutie": []}
    for i, t in sorted(proprii.items()):
        if t["enunt"] & gas:
            motive["enunt"].append(i)
        if t["teste"] & gas:
            motive["teste"].append(i)
        if len(t["solutie"] & gas) >= max(GASITE_SOLUTIE_MIN, PRAG_SOLUTIE * len(t["solutie"])):
            motive["solutie"].append(i)
    excluse = sorted(set().union(*map(set, motive.values())))
    pe_examen = defaultdict(lambda: [0, 0])
    for i in proprii:
        pe_examen[i[:3].upper()][0] += 1
        pe_examen[i[:3].upper()][1] += i in excluse
    atinse = sorted(i for i, t in proprii.items() if any(g & gas for g in t.values()))
    return {"regula": REGULA, "fisiere": fisiere, "caractere_citite": r["caractere"],
            "excluse": excluse, "motive": {k: len(v) for k, v in motive.items()}, "motive_id": motive,
            "pe_examen": {k: {"probleme": v[0], "scoase": v[1], "raman": v[0] - v[1]} for k, v in pe_examen.items()},
            "atinse_dar_ramase": [i for i in atinse if i not in excluse],
            "sablon_gasit": len(r["sablon_gasit"]),
            "sablon_exemple": [" ".join(g) for g in sorted(r["sablon_gasit"])[:10]]}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--antrenare", type=Path, nargs="+", required=True)
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    proprii, _, sablon = index_examen(a.examen)
    r = cauta(proprii, sablon, a.antrenare)
    rez = rezumat(proprii, r, [c.name for c in a.antrenare])
    a.iesire.write_text(json.dumps(rez, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: rez[k] for k in ("motive", "pe_examen", "sablon_gasit")}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
