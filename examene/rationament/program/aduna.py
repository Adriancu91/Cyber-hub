"""Adună itemii examenului de raționament RAT-1 din sursele publice fixate în `comun.SURSE` și îi scrie în `EXAMEN/`.

    python aduna.py --dosar descarcari/ --iesire ../EXAMEN/            # descarcă (dacă lipsesc) și verifică sumele

Nu scrie niciun item: doar citește fișierele surselor (verificate la SHA-256), schimbă ș/ț cu sedilă în ș/ț cu virgulă,
scoate adnotările de calculator din GSM8K și alege, după o regulă fixă, variantele greșite ale lui R2 dintre numerele
care apar deja în aceeași problemă (rezultatele intermediare din rezolvarea scrisă de om, apoi numerele din enunț,
apoi răspunsurile altor probleme). Cere pyarrow (doar aici, pentru fișierele .parquet).
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (DATA_ACCESARII, SURSE, calcule, fara_calculator, normalizeaza, numar_canonic,  # noqa: E402
                   numere_din, rng, scrie_jsonl, sha256_fisier)

VARIANTE_R2 = 4


def adu(nume: str, dosar: Path) -> Path:
    s = SURSE[nume]
    cale = dosar / Path(s["url"]).name.replace("test-00000-of-00001", nume)
    if not cale.exists():
        print(f"descarc {nume} …", flush=True)
        urllib.request.urlretrieve(s["url"], cale)
    suma = sha256_fisier(cale)
    if suma != s["sha256"] or cale.stat().st_size != s["octeti"]:
        raise SystemExit(f"REFUZ: {cale.name} are suma {suma} / {cale.stat().st_size} o, aștept {s['sha256']}")
    return cale


def provenienta(nume: str) -> dict:
    """Pe fiecare item doar cheia sursei; adresa, licența, autorul și data stau o dată în `PROVENIENTA.json`."""
    return {"sursa": nume}


def scrie_provenienta(cale: Path) -> None:
    rez = {n: {"url": s["url"], "sha256": s["sha256"], "octeti": s["octeti"], "licenta": s["licenta"],
               "autor": s["autor"], "data_accesarii": DATA_ACCESARII} for n, s in SURSE.items()}
    cale.write_text(json.dumps(rez, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def r1(cale: Path) -> list[dict]:
    with cale.open(encoding="utf-8", newline="") as f:
        randuri = list(csv.DictReader(f, delimiter="\t"))
    rez = []
    for k, r in enumerate(randuri, 1):
        if r["llm_used"] != "0":                      # legea: nimic scris cu ajutorul unui model
            continue
        rez.append({"id": f"r1-{k:04d}", "examen": "R1", "prompt": normalizeaza(r["prompt"]),
                    "variante": [normalizeaza(r["solution0"]), normalizeaza(r["solution1"])],
                    "corect": int(r["label"]), "id_sursa": r["example_id"], **provenienta("piqa_ron")})
    return rez


def r2(cale: Path) -> list[dict]:
    import pyarrow.parquet as pq
    randuri = pq.read_table(cale).to_pylist()
    finale = []
    for r in randuri:
        fin = numar_canonic(r["answer"].rsplit("####", 1)[1])
        if fin is None:
            raise SystemExit(f"REFUZ: răspuns final necitibil: {r['answer'][-40:]!r}")
        finale.append(fin)
    rez = []
    for k, (r, fin) in enumerate(zip(randuri, finale), 1):
        iid = f"r2-{k:04d}"
        intrebare = normalizeaza(r["question"])
        rezolvare = normalizeaza(fara_calculator(r["answer"]))
        g = rng("r2", iid)
        straturi = [
            ("intermediar", [c for c in dict.fromkeys(numar_canonic(x) for x in calcule(r["answer"])) if c]),
            ("din_enunt", list(dict.fromkeys(numere_din(intrebare)))),
            ("alta_problema", list(dict.fromkeys(finale))),
        ]
        alese: list[tuple[str, str]] = []
        for fel, lista in straturi:
            lista = [x for x in lista if x != fin and x not in {a for _, a in alese}]
            g.shuffle(lista)
            for x in lista[: VARIANTE_R2 - 1 - len(alese)]:
                alese.append((fel, x))
        variante = [("corect", fin), *alese]
        g.shuffle(variante)
        rez.append({"id": iid, "examen": "R2", "intrebare": intrebare, "rezolvare": rezolvare,
                    "raspuns_final": fin, "variante": [v for _, v in variante],
                    "fel_variante": [f for f, _ in variante],
                    "corect": [f for f, _ in variante].index("corect"),
                    "rand_sursa": k - 1, **provenienta("gsm8k_test")})
    return rez


def r3(cale: Path, nume: str, prefix: str) -> list[dict]:
    import pyarrow.parquet as pq
    rez = []
    for k, r in enumerate(pq.read_table(cale).to_pylist(), 1):
        etichete = list(r["choices"]["label"])
        rez.append({"id": f"{prefix}-{k:04d}", "examen": "R3", "parte": nume.split("_")[1],
                    "intrebare": normalizeaza(r["question"]),
                    "variante": [normalizeaza(t) for t in r["choices"]["text"]],
                    "corect": etichete.index(r["answerKey"]), "id_sursa": r["id"], **provenienta(nume)})
    return rez


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--dosar", type=Path, required=True, help="unde stau (sau unde se descarcă) fișierele surselor")
    p.add_argument("--iesire", type=Path, required=True)
    a = p.parse_args()
    a.dosar.mkdir(parents=True, exist_ok=True)
    a.iesire.mkdir(parents=True, exist_ok=True)
    n1 = scrie_jsonl(a.iesire / "r1_piqa_ron.jsonl", r1(adu("piqa_ron", a.dosar)))
    n2 = scrie_jsonl(a.iesire / "r2_gsm8k.jsonl", r2(adu("gsm8k_test", a.dosar)))
    n3 = scrie_jsonl(a.iesire / "r3_arc_easy.jsonl", r3(adu("arc_easy_test", a.dosar), "arc_easy_test", "r3e"))
    n4 = scrie_jsonl(a.iesire / "r3_arc_challenge.jsonl",
                     r3(adu("arc_challenge_test", a.dosar), "arc_challenge_test", "r3c"))
    scrie_provenienta(a.iesire / "PROVENIENTA.json")
    print(f"ok: R1 {n1} itemi, R2 {n2}, R3 {n3} + {n4}")


if __name__ == "__main__":
    main()
