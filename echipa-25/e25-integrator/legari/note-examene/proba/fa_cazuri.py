"""e25-integrator: the cases of scenario `note-examene` (tests/disk/note-examene/ne/ + tests/note-examene/asteptat.json).

    python3.12 -I fa_cazuri.py <hub> <OS clone>

Every case is a folder made here from one probe of e25-note's vectors (`vectori/examen_<exam>.json`: only the structure of
the items, ids, lengths and invented bits; NO exam text), with an invented answer of the right UTF-8 length, a MANIFEST.json
with the sums of these files, and `biti.jsonl` / `scurgeri.json`. Then the REAL `examene/<exam>/program/noteaza.py` of the
hub (unchanged) runs on it, with the case folder as working folder and relative paths; what it wrote, printed and returned
is the expected result. Plus a few context cases for the rules of 24 Dec (`--doar-c1`, no `itemi_c2.jsonl`, sums).
These are test cases for matching, not training data and not an exam.
"""
from __future__ import annotations

import hashlib
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path

HUB = Path(sys.argv[1]).resolve()
OS = Path(sys.argv[2]).resolve()
VECT = HUB / "echipa-25/e25-note/vectori"
DISK = OS / "tests/disk/note-examene/ne"
WANT = OS / "tests/note-examene/asteptat.json"
DESFACUT = {"rationament": "itemi_rat.jsonl", "planificare": "itemi_plan.jsonl", "cod": "itemi_cod.jsonl"}
LITERE = "abcdefghijklmnoprstuvz ăîâșț.,"
R = random.Random(2412)


def raspuns(n: int) -> str:
    """An invented text of exactly n UTF-8 bytes."""
    s = []
    while n > 0:
        c = R.choice(LITERE)
        if len(c.encode()) > n:
            c = "a"
        s.append(c)
        n -= len(c.encode())
    return "".join(s)


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def rand_item(l: list) -> dict:
    i_d, grup, examen, conditie, corect, start, varianta, octeti = l
    r = {"id": i_d, "grup": grup, "examen": examen, "conditie": conditie, "corect": corect}
    if examen == "PL2":
        r["start"] = start
    if examen == "C1":
        r["varianta"] = varianta
    r["prompt"] = "Întrebare inventată pentru probă.\nRăspuns:"
    r["raspuns"] = raspuns(octeti)
    return r


def jsonl(rows: list[dict]) -> bytes:
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows).encode("utf-8")


def biti_jsonl(rasp: list) -> bytes:
    out = []
    for i_d, b, o in rasp:
        out.append(json.dumps({"id": i_d, "biti": float(b), "octeti": o}, ensure_ascii=False))
    return ("\n".join(out) + "\n").encode("utf-8")


def ruleaza(exam: str, d: Path, args: list[str]) -> dict:
    prog = HUB / "examene" / exam / "program" / "noteaza.py"
    p = subprocess.run(["python3.12", "-I", str(prog), *args], cwd=d, capture_output=True)
    out, err = p.stdout.decode(), p.stderr.decode()
    if p.returncode == 0:
        mesaj = None
    elif "Traceback (most recent call last)" in err:
        mesaj = err.strip().splitlines()[-1].split(":")[0].split(".")[-1]
    else:
        mesaj = err.rstrip("\n")
    fisier = (d / "nota.json").read_text(encoding="utf-8") if (d / "nota.json").exists() else None
    if fisier is not None:
        (d / "nota.json").unlink()
    return {"cod": p.returncode, "ecran": out, "mesaj": mesaj, "fisier": fisier, "iesire": "nota.json"}


def caz_sortat(exam: str, name: str, p: dict, strica_suma: bool = False) -> tuple[list[str], dict]:
    d = DISK / name
    (d / "examen").mkdir(parents=True)
    (d / "itemi").mkdir()
    itemi = jsonl([rand_item(l) for l in p["itemi"]])
    (d / "itemi" / DESFACUT[exam]).write_bytes(itemi)
    suma = sha(itemi) if not strica_suma else sha(itemi + b"\n")
    man = {"nume": p["antet"]["examen"], "desfacute": {DESFACUT[exam]: {"sha256": suma, "randuri": len(p["itemi"])}}}
    (d / "examen" / "MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    bn = p["antet"]["raspunsuri"]
    (d / bn).write_bytes(biti_jsonl(p["raspunsuri"]))
    args = ["--examen", "examen", "--itemi", "itemi", "--raspunsuri", bn]
    if p.get("excluse") is not None:
        (d / "scurgeri.json").write_text(json.dumps({"excluse": p["excluse"]}, ensure_ascii=False) + "\n", encoding="utf-8")
        args += ["--excluse", "scurgeri.json"]
    args += ["--iesire", "nota.json"]
    return args, ruleaza(exam, d, args)


def caz_context(name: str, p: dict, fel: str = "") -> tuple[list[str], dict]:
    d = DISK / name
    (d / "examen").mkdir(parents=True)
    (d / "itemi").mkdir()
    c1 = [rand_item(l) for l in p["itemi"] if l[2] == "C1"]
    c2 = [rand_item(l) for l in p["itemi"] if l[2] != "C1"]
    files = {"itemi_c1.jsonl": jsonl(c1)}
    if fel == "c1-gol":
        files["itemi_c1.jsonl"] = b"\n"
    if c2 and fel not in ("fara-c2", "doar-c1-fara-c2"):
        files["itemi_c2.jsonl"] = jsonl(c2)
    if fel == "c2-fara-c2c3":
        files["itemi_c2.jsonl"] = jsonl(c1[:2])
    for n, b in files.items():
        (d / "itemi" / n).write_bytes(b)
    readme = "Examen inventat pentru proba OS-ului (nu e examenul adevărat).\n".encode()
    (d / "examen" / "README.md").write_bytes(readme)
    man = {"nume": "CTX-1 (probă)",
           "fisiere": {"README.md": {"sha256": sha(readme) if fel != "suma-fisier" else sha(b"alt")}},
           "desfacute": {n: {"sha256": sha(b) if not (fel == "suma-desfacut" and n == "itemi_c1.jsonl") else sha(b"x")}
                         for n, b in files.items()}}
    if "itemi_c2.jsonl" not in files:
        man["desfacute"]["itemi_c2.jsonl"] = {"sha256": sha(b"nu e aici")}
    (d / "examen" / "MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    rasp = p["raspunsuri"]
    if fel == "doar-c1":
        ids_c1 = {l[0] for l in p["itemi"] if l[2] == "C1"}
        rasp = [r for r in rasp if r[0] in ids_c1]
    (d / "biti_context.jsonl").write_bytes(biti_jsonl(rasp))
    args = ["--itemi", "itemi", "--raspunsuri", "biti_context.jsonl", "--examen", "examen"]
    if p.get("excluse") is not None:
        (d / "scurgeri.json").write_text(json.dumps({"excluse": p["excluse"]}, ensure_ascii=False) + "\n", encoding="utf-8")
        args += ["--excluse", "scurgeri.json"]
    if fel != "fara-iesire":
        args += ["--iesire", "nota.json"]
    if fel.startswith("doar-c1"):
        args += ["--doar-c1"]
    return args, ruleaza("context", d, args)


def alege(probe: list[dict], n_bune: int, n_rele: int) -> list[int]:
    """The first n_bune probes with a mark, then the first probe of each kind of refusal / exception (up to n_rele)."""
    bune, rele, felurile = [], [], set()
    for k, p in enumerate(probe):
        e = p.get("refuz") or p.get("exceptie")
        if not e:
            if len(bune) < n_bune:
                bune.append(k)
        else:
            fel = str(e)[:20]
            if fel not in felurile and len(rele) < n_rele:
                felurile.add(fel)
                rele.append(k)
    return bune + rele


def main() -> None:
    if DISK.exists():
        shutil.rmtree(DISK)
    DISK.mkdir(parents=True)
    WANT.parent.mkdir(parents=True, exist_ok=True)
    cazuri, want = [], {}

    def adauga(name: str, exam: str, args: list[str], w: dict) -> None:
        rel = {"examen", "itemi", "scurgeri.json", "nota.json", "biti_context.jsonl"}
        abs_args = [f"/disk/ne/{name}/{a}" if (a in rel or a.startswith("biti_")) else a for a in args]
        cazuri.append("\t".join([name, str(w["cod"]), exam, *abs_args]))
        want[name] = w

    for exam in ("rationament", "planificare", "cod"):
        probe = json.load(open(VECT / f"examen_{exam}.json", encoding="utf-8"))["probe"]
        for k in alege(probe, 7, 5):
            name = f"{exam[:3]}-{k:03d}"
            args, w = caz_sortat(exam, name, probe[k])
            adauga(name, exam, args, w)
        k = alege(probe, 1, 0)[0]
        name = f"{exam[:3]}-{k:03d}-suma"
        args, w = caz_sortat(exam, name, probe[k], strica_suma=True)
        adauga(name, exam, args, w)

    probe = json.load(open(VECT / "examen_context.json", encoding="utf-8"))["probe"]
    cu_c2 = [k for k, p in enumerate(probe) if not (p.get("refuz") or p.get("exceptie"))
             and any(l[2] != "C1" for l in p["itemi"]) and any(l[2] == "C1" for l in p["itemi"])]
    for k in alege(probe, 8, 5):
        name = f"ctx-{k:03d}"
        args, w = caz_context(name, probe[k])
        adauga(name, "context", args, w)
    for j, fel in enumerate(("doar-c1", "doar-c1-fara-c2", "fara-c2", "c1-gol", "c2-fara-c2c3", "suma-fisier",
                             "suma-desfacut", "fara-iesire")):
        k = cu_c2[j % len(cu_c2)]
        name = f"ctx-{k:03d}-{fel}"
        args, w = caz_context(name, probe[k], fel)
        adauga(name, "context", args, w)

    (DISK / "cazuri.txt").write_text("\n".join(cazuri) + "\n", encoding="utf-8")
    WANT.write_text(json.dumps(want, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    from collections import Counter
    print("cazuri:", len(cazuri), dict(Counter(w["cod"] for w in want.values())))


main()
