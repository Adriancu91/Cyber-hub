"""Scrie ../pachet_kronos/src/unicode_ascii.rs: pentru fiecare caracter c, ce rămâne din el în `normalizat` al lui Kronos
(`unelte/genereaza_conversatie.py`: NFKD, fără semnele combinante, apoi tot ce nu e [a-z0-9 ] devine spațiu), luat după
`lower()`. Implicit: c rămâne dacă e în [a-z0-9 ], altfel devine spațiu; tabelele țin doar excepțiile:
GOL = intervalele care dispar de tot (semne combinante), ASCII = caracterele care lasă alt șir. Date scoase din Python.
Rulat: python3.12 -I tabel_ascii.py"""
import re
import sys
import unicodedata

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tabel_unicode_util import tabel

BUN = re.compile(r"[a-z0-9 ]")


def rest(c):
    r = "".join(ch if BUN.match(ch) else " " for ch in unicodedata.normalize("NFKD", c) if not unicodedata.combining(ch))
    return re.sub(" +", " ", r)  # la capăt se face " ".join(split()): un șir de spații = un spațiu


gol, mapa = [], []
for c in range(0x110000):
    if 0xD800 <= c <= 0xDFFF:
        continue
    r, implicit = rest(chr(c)), (chr(c) if BUN.match(chr(c)) else " ")
    if r == implicit:
        continue
    if r == "":
        if gol and gol[-1][1] == c - 1:
            gol[-1] = (gol[-1][0], c)
        else:
            gol.append((c, c))
    else:
        mapa.append((c, r))
linii = [f"pub(crate) static ASCII: [(u32, &str); {len(mapa)}] = ["]
rand = []
for c, r in mapa:
    rand.append(f'(0x{c:x}, "{r}"),')
    if len(rand) == 8:
        linii.append("    " + " ".join(rand)); rand = []
if rand:
    linii.append("    " + " ".join(rand))
linii.append("];")
cap = (f"//! Generat de `../../proba/tabel_ascii.py` cu Python {sys.version.split()[0]}, Unicode "
       f"{unicodedata.unidata_version}. Nu se scrie de mână.\n\n")
open("../pachet_kronos/src/unicode_ascii.rs", "w").write(cap + tabel("GOL", gol) + "\n\n" + "\n".join(linii) + "\n")
print(len(gol), len(mapa))
