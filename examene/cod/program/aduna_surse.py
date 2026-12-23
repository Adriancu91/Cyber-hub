"""Adună sursele de antrenare pentru cod (nu examenul!) și scrie manifestul: MBPP fără partea de test și Exercism
(pista Python, copia din 29 nov 2022). Totul scris de oameni, din 2021–2022, cu licență permisivă verificată la sursă.

    python aduna_surse.py --surse surse/ --examen ../EXAMEN/ --iesire date_cod/ [--manifest ../MANIFEST_SURSE.json]

Fiecare problemă de antrenare care are **măcar un 13-gram** (cu cel puțin 4 semne cu litere) comun cu **orice**
problemă din COD-1 (enunț, teste sau soluție) se aruncă, ca examenul să rămână neatins. Ieșiri (NU intră în hub):
`cod_mbpp_rest.txt`, `cod_exercism.txt` (texte despărțite de un rând gol dublu) + `aruncate_surse.json`.
Cere `git` pentru Exercism.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aduna import adu  # noqa: E402
from comun import (DATA_ACCESARII, MBPP_TEST, PROMPT_MBPP, bucati_cod, citeste_jsonl, normal_cod,  # noqa: E402
                   sha256_fisier)
from construieste import FISIERE  # noqa: E402
from scurgeri import ngrame, texte_problema  # noqa: E402

EXERCISM_URL = "https://github.com/exercism/python"
EXERCISM_REVIZIE = "9f7befe39cd81564a69f6b47980fd9d4654853fe"       # ultimul commit dinainte de 30 nov 2022
EXERCISM_LICENTA = "MIT (Copyright (c) 2021 Exercism; LICENSE din depozit la această revizie, citit 23 dec 2026)"


def toate_ngramele_examenului(dosar: Path) -> set:
    out: set = set()
    for f in FISIERE:
        for it in citeste_jsonl(dosar / f):
            for gs in texte_problema(it).values():
                out.update(gs)
    return out


def atinge(text: str, examen: set) -> bool:
    return any(g in examen for g in ngrame(bucati_cod(text.lower())))


def mbpp_rest(cale: Path) -> list[tuple[str, str]]:
    out = []
    for r in citeste_jsonl(cale):
        if r["task_id"] in MBPP_TEST:
            continue
        teste = [normal_cod(t) for t in r["test_list"]]
        t = PROMPT_MBPP.format(text=r["text"], tests="\n".join(teste)) + normal_cod(r["code"]).rstrip() + "\n[DONE]"
        out.append((f"mbpp/{r['task_id']}", t))
    return out


def exercism(dosar: Path) -> list[tuple[str, str]]:
    d = dosar / "exercism_python"
    if not d.exists():
        subprocess.run(["git", "clone", "-q", EXERCISM_URL, str(d)], check=True)
    subprocess.run(["git", "-C", str(d), "checkout", "-q", EXERCISM_REVIZIE], check=True)
    out = []
    for fel, solutie in (("practice", "example.py"), ("concept", "exemplar.py")):
        for ex in sorted((d / "exercises" / fel).iterdir()):
            parti = []
            for doc in ("introduction.md", "instructions.md", "instructions.append.md"):
                c = ex / ".docs" / doc
                if c.exists():
                    parti.append(c.read_text(encoding="utf-8").strip())
            s = ex / ".meta" / solutie
            if not s.exists():
                continue
            parti.append(normal_cod(s.read_text(encoding="utf-8")).rstrip())
            out.append((f"exercism/{fel}/{ex.name}", "\n\n".join(parti)))
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--surse", type=Path, required=True)
    p.add_argument("--examen", type=Path, required=True)
    p.add_argument("--iesire", type=Path, required=True)
    p.add_argument("--manifest", type=Path)
    a = p.parse_args()
    a.iesire.mkdir(parents=True, exist_ok=True)
    examen = toate_ngramele_examenului(a.examen)
    surse = {"cod_mbpp_rest": (mbpp_rest(adu("mbpp", a.surse)), adu("mbpp", a.surse)),
             "cod_exercism": (exercism(a.surse), None)}
    aruncate, man = {}, {}
    for nume, (texte, _) in surse.items():
        pastrate = [(i, t) for i, t in texte if not atinge(t, examen)]
        aruncate[nume] = sorted(i for i, t in texte if atinge(t, examen))
        cale = a.iesire / f"{nume}.txt"
        cale.write_text("\n\n\n".join(t for _, t in pastrate) + "\n", encoding="utf-8", newline="\n")
        man[nume] = {"texte": len(pastrate), "aruncate_atinge_examenul": len(aruncate[nume]),
                     "octeti": cale.stat().st_size, "sha256": sha256_fisier(cale)}
        print(f"{nume}: {len(pastrate)} texte păstrate, {len(aruncate[nume])} aruncate, {cale.stat().st_size} o")
    (a.iesire / "aruncate_surse.json").write_text(json.dumps(aruncate, ensure_ascii=False, indent=1) + "\n",
                                                  encoding="utf-8")
    if a.manifest:
        from comun import SURSE
        m = {"scris": DATA_ACCESARII, "de": "agentul examene (pasul 5)",
             "regula": "orice text cu măcar un 13-gram (≥ 4 semne cu litere) comun cu COD-1 se aruncă",
             "surse": {
                 "cod_mbpp_rest": {**man["cod_mbpp_rest"], "url": SURSE["mbpp"]["url"],
                                   "sha256_sursa": SURSE["mbpp"]["sha256"], "licenta": SURSE["mbpp"]["licenta"],
                                   "autor": SURSE["mbpp"]["autor"],
                                   "ce": "MBPP: problemele 1–10 și 511–974 (exemple, validare, antrenare), în formatul "
                                         "autorilor (cerința + 3 teste + [BEGIN] cod [DONE])", "data": DATA_ACCESARII},
                 "cod_exercism": {**man["cod_exercism"], "url": EXERCISM_URL, "revizie": EXERCISM_REVIZIE,
                                  "data_reviziei": "2022-11-29 10:54 -0800", "licenta": EXERCISM_LICENTA,
                                  "autor": "contribuitorii Exercism (pista Python)",
                                  "ce": "pentru fiecare exercițiu (practice + concept): introducerea și cerința "
                                        "(.docs/*.md) + soluția model a autorilor (.meta/example.py sau "
                                        "exemplar.py); fără testele generate din șabloane", "data": DATA_ACCESARII}}}
        a.manifest.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
