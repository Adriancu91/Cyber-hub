"""Adună examenul COD-1 din surse publice: HumanEval (164) și MBPP, partea de test a autorilor (500).

    python aduna.py --surse surse/ --examen ../EXAMEN/

Descarcă fiecare sursă la adresa fixată din `comun.SURSE` și refuză dacă suma SHA-256 nu se potrivește. Pentru fiecare
problemă: rulează testele autorilor pe soluția omului (trebuie să treacă; altfel problema nu intră) și alege până la 3
mutanți (o singură schimbare de semn în soluția omului) pe care **testele autorilor pică**. Ordinea de încercare e fixă
(sămânța + id-ul problemei); întâi câte unul din fiecare fel (comparație, aritmetică, logică, număr, nume), apoi restul.
Mutanții care trec testele, care nu se compilează sau care nu se termină în timp nu intră (se numără în `statistici`).
Nu scrie text nou: tot ce e în examen e codul și testele autorilor, cu un semn schimbat la variantele greșite.
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comun import (DATA_ACCESARII, INCERCARI_MAX, MBPP_TEST, MUTANTI_MAX, SURSE, aplica,  # noqa: E402
                   candidati_mutanti, citeste_jsonl, normal_cod, program_humaneval, program_mbpp, rng, ruleaza,
                   scrie_jsonl, se_compileaza, sha256_fisier)


def adu(nume: str, dosar: Path) -> Path:
    s = SURSE[nume]
    cale = dosar / s["url"].rsplit("/", 1)[1]
    if cale.name == "LICENSE":
        cale = dosar / f"{nume}_LICENSE"
    if not cale.exists() or sha256_fisier(cale) != s["sha256"]:
        dosar.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(s["url"], cale)
    if sha256_fisier(cale) != s["sha256"] or cale.stat().st_size != s["octeti"]:
        raise SystemExit(f"REFUZ: {nume} nu are suma fixată ({s['url']})")
    return cale


def alege_mutanti(id_: str, text: str, de_la: int, program_de) -> tuple[list[dict], dict]:
    """`program_de(text_nou)` = programul de test pentru soluția schimbată. Întoarce mutanții aleși + statistici."""
    cand = candidati_mutanti(text, de_la)
    rng(id_).shuffle(cand)
    st = {"candidati": len(cand), "incercati": 0, "trece": 0, "dublu": 0, "nu_compileaza": 0, "timp": 0, "pica": 0}
    vazute, alesi, feluri = set(), [], set()
    rezultat: dict[int, str] = {}

    def incearca(i: int) -> str:
        if i not in rezultat:
            m = cand[i]
            nou = aplica(text, m)
            if nou in vazute or nou == text:
                rezultat[i] = "dublu"
            elif not se_compileaza(nou):
                rezultat[i] = "nu_compileaza"
            else:
                st["incercati"] += 1
                rezultat[i] = ruleaza(program_de(nou))
            if rezultat[i] in st:
                st[rezultat[i]] += 1
        return rezultat[i]

    for runda in (0, 1):
        for i, m in enumerate(cand):
            if len(alesi) >= MUTANTI_MAX or st["incercati"] >= INCERCARI_MAX:
                break
            if runda == 0 and m["fel"] in feluri:
                continue
            if any(a is m for a in alesi):
                continue
            if incearca(i) == "pica":
                alesi.append(m)
                feluri.add(m["fel"])
                vazute.add(aplica(text, m))
    alesi.sort(key=lambda m: (m["poz"], m["nou"]))
    return [dict(m) for m in alesi], st


def item_humaneval(p: dict) -> dict | None:
    prompt, sol = p["prompt"], p["canonical_solution"]
    if ruleaza(program_humaneval(prompt, sol, p["test"], p["entry_point"])) != "trece":
        return {"id_sursa": p["task_id"], "respins": "soluția omului nu trece testele"}
    text = prompt + sol
    nr = int(p["task_id"].split("/")[1])
    id_ = f"cd1-{nr:03d}"
    mut, st = alege_mutanti(id_, text, len(prompt),
                            lambda t: program_humaneval("", t, p["test"], p["entry_point"]))
    for m in mut:
        m["poz"] -= len(prompt)                                    # pozițiile în soluție, nu în prompt + soluție
    return {"id": id_, "examen": "CD1", "sursa": "humaneval", "id_sursa": p["task_id"], "prompt": prompt,
            "solutie": sol, "test": p["test"], "entry_point": p["entry_point"], "mutanti": mut, "statistici": st}


def item_mbpp(p: dict) -> dict | None:
    cod = normal_cod(p["code"])
    setup = normal_cod(p["test_setup_code"])
    teste = [normal_cod(t) for t in p["test_list"]]
    if ruleaza(program_mbpp(setup, cod, teste)) != "trece":
        return {"id_sursa": p["task_id"], "respins": "soluția omului nu trece testele"}
    id_ = f"cd2-{p['task_id']:03d}"
    mut, st = alege_mutanti(id_, cod, 0, lambda t: program_mbpp(setup, t, teste))
    return {"id": id_, "examen": "CD2", "sursa": "mbpp", "id_sursa": p["task_id"], "text": p["text"],
            "solutie": cod, "setup": setup, "teste": teste, "mutanti": mut, "statistici": st}


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--surse", type=Path, required=True)
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--fire", type=int, default=8)
    a = p.parse_args()
    for n in SURSE:
        adu(n, a.surse)
    he = [json.loads(r) for r in gzip.open(a.surse / "HumanEval.jsonl.gz", "rt", encoding="utf-8")]
    mb = [r for r in citeste_jsonl(a.surse / "mbpp.jsonl") if r["task_id"] in MBPP_TEST]
    with ThreadPoolExecutor(a.fire) as ex:
        cd1 = list(ex.map(item_humaneval, he))
        cd2 = list(ex.map(item_mbpp, mb))
    respinse = [r for r in cd1 + cd2 if "respins" in r]
    cd1 = [r for r in cd1 if "respins" not in r]
    cd2 = [r for r in cd2 if "respins" not in r]
    a.examen.mkdir(parents=True, exist_ok=True)
    scrie_jsonl(a.examen / "cd1_humaneval.jsonl", cd1)
    scrie_jsonl(a.examen / "cd2_mbpp.jsonl", cd2)
    prov = {"data_accesarii": DATA_ACCESARII, "surse": SURSE, "respinse": respinse}
    (a.examen / "PROVENIENTA.json").write_text(json.dumps(prov, ensure_ascii=False, indent=1) + "\n",
                                               encoding="utf-8")
    for nume, x in (("CD1", cd1), ("CD2", cd2)):
        cu = [r for r in x if r["mutanti"]]
        print(f"{nume}: {len(x)} probleme, {len(cu)} cu mutanți, {sum(len(r['mutanti']) for r in x)} mutanți")
    print(f"respinse: {len(respinse)}")


if __name__ == "__main__":
    main()
