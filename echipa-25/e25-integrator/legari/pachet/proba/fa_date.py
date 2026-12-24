#!/usr/bin/env python3
"""The test files of the scenario `antrenare-pachet-refa`, from the gold packages of e25-pachete (written by Kronos's own
`unelte/pachet_os.py`, hub `echipa-25/e25-pachete/pachet_kronos/tests/aur/pachete/`). Standard library only.
  python3 -I fa_date.py <clone of the hub> <folder to fill: cyber-universe/tests/disk/pachet-refa>
Writes: pachete/amestec, pachete/uniform (the gold packages as they are), pachete/alta-samanta (the recipe's seed + 1, its
sums made again: only drawing the windows can tell), pachete/octet (one byte of ferestre.bin changed, the sums not), and
the maps harta-amestec.json, harta-uniform.json, harta-alta.json (the first with the group `cod` ending 1 token earlier).
"""
import hashlib
import json
import os
import shutil
import sys

hub, out = sys.argv[1:3]
gold = os.path.join(hub, "echipa-25/e25-pachete/pachet_kronos/tests/aur/pachete")
GROUPS = ["en", "wiki", "web", "carti", "ro_alt", "cod", "numere"]


def case(name):
    v, groups = {}, {}
    for row in open(os.path.join(gold, name, "caz.txt"), encoding="utf-8"):
        key, _, rest = row.rstrip("\n").partition(" ")
        if key == "grupa":
            g, *iv = rest.split(" ")
            groups[g] = [[int(a), int(b)] for a, b in (x.split(":") for x in iv if x)]
        else:
            v[key] = rest
    return v, groups


def write_map(path, v, groups, shift=None):
    natural = [float.fromhex(x) for x in v["naturale"].split(",")]
    g = {n: {"intervale": [list(i) for i in groups[n]], "parte_reala": natural[k]} for k, n in enumerate(GROUPS)}
    if shift:
        g[shift]["intervale"][-1][1] -= 1
    m = {"simboluri_total": int(v["simboluri_total"]), "grupe": g, "verificari": {"toate_ok": True}}
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)
        f.write("\n")


def sums(folder, crlf):
    rows = ""
    for n in sorted(x for x in os.listdir(folder) if x != "SHA256SUMS"):
        rows += hashlib.sha256(open(os.path.join(folder, n), "rb").read()).hexdigest() + "  " + n + ("\r\n" if crlf else "\n")
    open(os.path.join(folder, "SHA256SUMS"), "wb").write(rows.encode())


os.makedirs(os.path.join(out, "pachete"), exist_ok=True)
for name, to in (("amestec_mic_r1", "amestec"), ("uniform_mic_r1", "uniform")):
    dst = os.path.join(out, "pachete", to)
    shutil.rmtree(dst, ignore_errors=True)
    os.makedirs(dst)
    for f in ("FORMAT.md", "SHA256SUMS", "ferestre.bin", "reteta.json"):
        shutil.copy(os.path.join(gold, name, f), dst)
    v, groups = case(name)
    write_map(os.path.join(out, f"harta-{to}.json"), v, groups)
v, groups = case("amestec_mic_r1")
write_map(os.path.join(out, "harta-alta.json"), v, groups, shift="cod")

src = os.path.join(out, "pachete", "amestec")
crlf = b"\r\n" in open(os.path.join(src, "SHA256SUMS"), "rb").read()
dst = os.path.join(out, "pachete", "alta-samanta")
shutil.rmtree(dst, ignore_errors=True)
shutil.copytree(src, dst)
r = open(os.path.join(dst, "reteta.json"), encoding="utf-8").read()
# Only `argumente.samanta`, the one the windows are drawn with; the text stays as the tool wrote it.
at = r.index('"samanta": 1163,', r.index('"argumente": {'))
r = r[:at] + '"samanta": 1164,' + r[at + len('"samanta": 1163,'):]
open(os.path.join(dst, "reteta.json"), "w", encoding="utf-8", newline="").write(r)
sums(dst, crlf)
dst = os.path.join(out, "pachete", "octet")
shutil.rmtree(dst, ignore_errors=True)
shutil.copytree(src, dst)
b = bytearray(open(os.path.join(dst, "ferestre.bin"), "rb").read())
b[-2000] ^= 1
open(os.path.join(dst, "ferestre.bin"), "wb").write(bytes(b))
print("fa_date.py: gata:", sorted(os.listdir(os.path.join(out, "pachete"))))
