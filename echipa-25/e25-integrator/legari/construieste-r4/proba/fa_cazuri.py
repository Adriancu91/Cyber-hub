"""e25-integrator: the cases of scenario `construieste-r4` (tests/disk/construieste-r4/cr4/ + tests/construieste-r4/asteptat.json).

    python3.12 -I fa_cazuri.py <hub> <OS clone> <folder of invented exams>

The folder of invented exams is written by e25-note's generator (only invented words in the shape the program cuts, PDF files
written by the generator, manifests like aduce.py's; NOTHING from the official papers):
    python3.12 -I <hub>/echipa-25/e25-note/vectori/fa_vectori_construieste.py <hub>/examene /tmp/x.jsonl.z 2424 40 B <folder>
From every case only the inputs are kept (MANIFEST_R4_SURSE.json + fisiere/); then the REAL main() of
examene/r4/program/construieste.py (unchanged) runs on a copy, and its files (SHA-256 of each), screen and exit code are
the expected result. Plus a few cases made here: a PDF with one byte changed, no manifest, the second reader `propriu`.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HUB, OS, SRC = (Path(a).resolve() for a in sys.argv[1:4])
DISK = OS / "tests/disk/construieste-r4/cr4"
WANT = OS / "tests/construieste-r4/asteptat.json"
PROG = HUB / "examene/r4/program/construieste.py"
N_CAZURI = 24


def intrari(src: Path, d: Path) -> None:
    d.mkdir(parents=True)
    if (src / "MANIFEST_R4_SURSE.json").exists():
        shutil.copy(src / "MANIFEST_R4_SURSE.json", d / "MANIFEST_R4_SURSE.json")
    if (src / "fisiere").is_dir():
        shutil.copytree(src / "fisiere", d / "fisiere")


def ruleaza(d: Path, extra: list[str]) -> dict:
    with tempfile.TemporaryDirectory() as t:
        c = Path(t) / "dest"
        shutil.copytree(d, c)
        p = subprocess.run(["python3.12", "-I", str(PROG), "--dest", str(c), *extra], capture_output=True)
        out, err = p.stdout.decode(), p.stderr.decode()
        if p.returncode == 0:
            mesaj = None
        elif "Traceback (most recent call last)" in err:
            mesaj = err.strip().splitlines()[-1].split(":")[0].split(".")[-1]
        else:
            mesaj = err.rstrip("\n")
        sume = {}
        if p.returncode == 0:
            for f in sorted(c.rglob("*")):
                rel = str(f.relative_to(c))
                if f.is_file() and not rel.startswith("fisiere/") and rel != "MANIFEST_R4_SURSE.json":
                    sume[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
    return {"cod": p.returncode, "ecran": out, "mesaj": mesaj, "sume": sume}


def main() -> None:
    if DISK.exists():
        shutil.rmtree(DISK)
    DISK.mkdir(parents=True)
    WANT.parent.mkdir(parents=True, exist_ok=True)
    cazuri, want = [], {}

    def adauga(name: str, src: Path, extra: list[str], strica=None) -> None:
        d = DISK / name
        intrari(src, d)
        if strica:
            strica(d)
        w = ruleaza(d, extra)
        cazuri.append("\t".join([name, str(w["cod"]), "--dest", f"/disk/cr4/{name}", *extra]))
        want[name] = w

    surse = sorted(p for p in SRC.iterdir() if p.is_dir())[:N_CAZURI]
    for s in surse:
        adauga(s.name, s, [])

    def un_octet(d: Path) -> None:
        f = sorted((d / "fisiere").iterdir())[0]
        b = bytearray(f.read_bytes())
        b[len(b) // 2] ^= 1
        f.write_bytes(bytes(b))

    bune = [s for s in surse if want[s.name]["cod"] == 0]
    adauga(f"{bune[0].name}-octet", bune[0], [], un_octet)
    adauga(f"{bune[1].name}-fara-manifest", bune[1], [], lambda d: (d / "MANIFEST_R4_SURSE.json").unlink())
    adauga(f"{bune[2].name}-al-doilea", bune[2], ["--al-doilea", "propriu"])
    adauga(f"{bune[3].name}-al-doilea", bune[3], ["--extractor", "propriu", "--al-doilea", "propriu"])

    (DISK / "cazuri.txt").write_text("\n".join(cazuri) + "\n", encoding="utf-8")
    WANT.write_text(json.dumps(want, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    from collections import Counter
    print("cazuri:", len(cazuri), dict(Counter(w["cod"] for w in want.values())))


main()
