"""Scrie ../pachet_kronos/src/unicode_sus.rs: intervalele de caractere pentru care Python dă adevărat la str.isupper()
(un singur caracter), folosit de filtrul articolelor Wikipedia (`paragraf[0].isupper()`, `pachet_kronos::wiki`).
Verifică și că fiecare cifră zecimală (str.isdecimal) are valoarea (c - începutul intervalului) % 10, regula pe care
crate-ul o folosește pentru int() pe cifre din alte alfabete. Date scoase din Python, nu cod.
Rulat: python3.12 -I tabel_sus.py (Python 3.12 = Unicode 15.0, versiunea lui Kronos)"""
import sys
import unicodedata

sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tabel_unicode_util import intervale, tabel

for a, b in intervale(str.isdecimal):
    for c in range(a, b + 1):
        assert int(chr(c)) == (c - a) % 10, hex(c)
cap = (f"//! Generat de `../../proba/tabel_sus.py` cu Python {sys.version.split()[0]}, Unicode "
       f"{unicodedata.unidata_version}. Nu se scrie de mână.\n\n")
open("../pachet_kronos/src/unicode_sus.rs", "w").write(cap + tabel("SUS", intervale(str.isupper)) + "\n")
