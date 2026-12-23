"""Notează codul **scris de Kronos**: testele autorilor trec sau nu (pass@1). Determinist, fără alt AI.

    python ruleaza_teste.py --examen ../EXAMEN/ --itemi itemi/ --completari scris.jsonl [--excluse scurgeri.json]
                            --iesire nota_scris.json

`scris.jsonl`: un rând pe fiecare sarcină din `generare_cod.jsonl`: {"id": …, "completare": <textul scris de model
după prompt>}. Textul se taie la prima „oprire” a sarcinii (ca în articolele HumanEval și MBPP), apoi:
CD1 = enunțul + completarea + testele; CD2 = setup + completarea + testele. O problemă e rezolvată dacă programul
se termină fără eroare în cel mult 10 s. Refuză dacă suma lui `generare_cod.jsonl` nu e cea din manifest sau dacă
lipsește / prisosește un id.

ATENȚIE: rulează cod scris de model. Fiecare rulare e un proces separat, într-un dosar gol șters la capăt, cu
mediul golit și limită de timp — dar **nu e o cușcă**: rulați-l doar într-un cont fără drepturi, fără fișiere
de valoare la îndemână și, dacă se poate, fără rețea (`RISCURI.md`).
"""

from __future__ import annotations

import argparse
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import citeste_jsonl, program_humaneval, program_mbpp, ruleaza, sha256_fisier  # noqa: E402
from construieste import FISIERE, GENERARE  # noqa: E402
from noteaza import wilson  # noqa: E402


def taie(text: str, opriri: list[str]) -> str:
    poz = [text.find(o) for o in opriri if o in text]
    return text[:min(poz)] if poz else text


def program_scris(it: dict, completare: str) -> str:
    if it["examen"] == "CD1":
        return program_humaneval(it["prompt"], completare, it["test"], it["entry_point"])
    return program_mbpp(it["setup"], completare, it["teste"])


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--itemi", type=Path, required=True)
    p.add_argument("--completari", type=Path, required=True)
    p.add_argument("--excluse", type=Path)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--fire", type=int, default=4)
    a = p.parse_args()
    man = json.loads((a.examen / "MANIFEST.json").read_text(encoding="utf-8"))
    if sha256_fisier(a.itemi / GENERARE) != man["desfacute"][GENERARE]["sha256"]:
        raise SystemExit(f"REFUZ: {GENERARE} nu are suma din MANIFEST.json (rulați întâi construieste.py)")
    sarcini = {s["id"]: s for s in citeste_jsonl(a.itemi / GENERARE)}
    itemi = {it["id"]: it for f in FISIERE for it in citeste_jsonl(a.examen / f)}
    scris = {}
    for r in citeste_jsonl(a.completari):
        if r["id"] in scris:
            raise SystemExit(f"REFUZ: id dublu: {r['id']}")
        scris[r["id"]] = r["completare"]
    if set(scris) != set(sarcini):
        raise SystemExit(f"REFUZ: id-urile nu se potrivesc ({len(set(sarcini) - set(scris))} lipsă, "
                         f"{len(set(scris) - set(sarcini))} în plus)")
    excluse = set(json.loads(a.excluse.read_text(encoding="utf-8"))["excluse"]) if a.excluse else set()
    ids = sorted(i for i in sarcini if i not in excluse)

    def una(i: str) -> tuple[str, str]:
        return i, ruleaza(program_scris(itemi[i], taie(scris[i], sarcini[i]["opriri"])))

    with ThreadPoolExecutor(a.fire) as ex:
        rez = dict(ex.map(una, ids))
    nota: dict = {}
    for parte, pref in (("CD", "cd"), ("CD1", "cd1-"), ("CD2", "cd2-")):
        x = [rez[i] for i in ids if i.startswith(pref)]
        k = sum(1 for r in x if r == "trece")
        nota[f"{parte}-scris"] = {"n": len(x), "pass@1": round(k / len(x), 4) if x else None, "rezolvate": k,
                                  "timp_depasit": sum(1 for r in x if r == "timp"),
                                  "interval_95": wilson(k, len(x)), "principala": "pass@1"}
    nota["_"] = {"examen": man["nume"], "sha256_sarcini": man["desfacute"][GENERARE]["sha256"],
                 "excluse": len(excluse), "completari": a.completari.name,
                 "rezolvate": sorted(i for i in ids if rez[i] == "trece")}
    a.iesire.write_text(json.dumps(nota, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in nota.items() if k != "_"}, ensure_ascii=False, indent=1, sort_keys=True))


if __name__ == "__main__":
    main()
