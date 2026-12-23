"""Scrie ../pachet_kronos/src/unicode_clase.rs: intervalele de caractere pentru care Python dă adevărat la str.isalnum(),
str.isdecimal(), str.isspace() (pe tot Unicode-ul). Sunt clasele pe care le folosește tăierea în bucăți a tokenizerului
Kronos (`\\w`, `\\d`, `\\s` din `re`, FORMAT.md §10). Date scoase din Python, nu cod. Rulat: python3.12 -I tabel_unicode.py (Python 3.12 = Unicode 15.0, versiunea lui Kronos)"""
import sys
import unicodedata


def intervale(f):
    out, st = [], None
    for c in range(0x110000):
        if 0xD800 <= c <= 0xDFFF:  # jumătățile de pereche nu pot fi într-un text Rust (și nu sunt în nicio clasă)
            ok = False
        else:
            ok = f(chr(c))
        if ok and st is None:
            st = c
        elif not ok and st is not None:
            out.append((st, c - 1))
            st = None
    if st is not None:
        out.append((st, 0x10FFFF))
    return out


def tabel(nume, iv):
    linii = [f"pub(crate) static {nume}: [(u32, u32); {len(iv)}] = ["]
    rand = []
    for a, b in iv:
        rand.append(f"(0x{a:x}, 0x{b:x}),")
        if len(rand) == 8:
            linii.append("    " + " ".join(rand))
            rand = []
    if rand:
        linii.append("    " + " ".join(rand))
    linii.append("];")
    return "\n".join(linii)


cap = (f"//! Generat de `../../proba/tabel_unicode.py` cu Python {sys.version.split()[0]}, Unicode "
       f"{unicodedata.unidata_version}. Nu se scrie de mână.\n\n")
corp = "\n\n".join([tabel("ALNUM", intervale(str.isalnum)), tabel("DECIMAL", intervale(str.isdecimal)),
                    tabel("SPATIU", intervale(str.isspace))])
open("../pachet_kronos/src/unicode_clase.rs", "w").write(cap + f'pub const VERSIUNE_UNICODE: &str = "{unicodedata.unidata_version}";\n\n' + corp + "\n")
