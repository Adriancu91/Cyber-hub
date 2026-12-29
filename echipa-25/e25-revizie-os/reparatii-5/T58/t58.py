#!/usr/bin/env python3
# T58 (e25-revizie-os, trecerea 58): verificare pe procesor, pe textul codului (citire, nu rulare a nucleului).
# In `train_513_resident` (kernel/src/drivers/gpu_i14.rs), fiecare zona sau program urcat in VRAM si tinut intr-o
# variabila `let NUME: Option<…Mapping…>` trebuie sa ajunga in lista `maps` a trimiterilor (`maps.extend(...)` /
# `maps.push(...)`), altfel placa nu vede adresa (in SIMULARE: „program necunoscut la adresa din QMD”, P6-231 / P6-275).
# Folosire: python3 -I t58.py <gpu_i14.rs> [<gpu_i14.rs> ...]   -> pentru fiecare fisier: numele care lipsesc.
# Scris de noi; nu foloseste nimic din afara bibliotecii standard.
import re
import sys

OPT_MAP = re.compile(r"^\s*let\s+(?:mut\s+)?([a-z0-9_]+)\s*:\s*Option<[^=]*Mapping[^=]*>\s*=")


def function_body(lines, name):
    start = next(i for i, l in enumerate(lines) if l.startswith("fn " + name + "<") or l.startswith("fn " + name + "("))
    end = next(i for i in range(start + 1, len(lines)) if lines[i].startswith("}"))
    return lines[start:end + 1]


def check(path):
    lines = open(path, encoding="utf-8").read().split("\n")
    body = function_body(lines, "train_513_resident")
    declared = []
    for l in body:
        m = OPT_MAP.match(l)
        if m:
            declared.append(m.group(1))
    into_maps = "\n".join(l for l in body if re.search(r"\bmaps\.(extend|push)\(", l))
    # destructured pushes, e.g. `if let Some((a, b)) = v8_maps { maps.push(a); ... }`: take the `if let` lines just above.
    for i, l in enumerate(body):
        if re.search(r"\bmaps\.(extend|push)\(", l):
            for j in range(max(0, i - 3), i):
                if "if let" in body[j] or "for " in body[j]:
                    into_maps += "\n" + body[j]
    missing = [n for n in declared if not re.search(r"\b" + re.escape(n) + r"\b", into_maps)]
    return declared, missing


def main():
    ok = True
    for path in sys.argv[1:]:
        declared, missing = check(path)
        print(f"{path}: {len(declared)} zone / programe Option<Mapping> declarate; lipsesc din maps: {len(missing)}")
        for n in missing:
            print(f"  LIPSA din maps: {n}")
        ok = ok and not missing
    print("TOATE IN maps" if ok else "LIPSESC")


if __name__ == "__main__":
    main()
