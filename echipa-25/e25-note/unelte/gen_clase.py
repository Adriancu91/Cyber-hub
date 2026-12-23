"""e25-note: scrie desface_examene/src/clase.rs — clasele `\\d`, `\\s`, `\\w` ale modulului `re` (doar caracterele ne-ASCII),
măsurate caracter cu caracter cu Python 3.12 (Unicode 15.0, versiunea lui Kronos). Date ale standardului Unicode, nu cod.

    python3.12 -I unelte/gen_clase.py desface_examene/src/clase.rs
"""
import re
import sys
import unicodedata


def intervale(pred):
    r, start, prev = [], None, None
    for cp in range(128, 0x110000):
        if 0xD800 <= cp < 0xE000:
            continue
        if pred(chr(cp)):
            if start is not None and cp == prev + 1:
                prev = cp
            else:
                if start is not None:
                    r.append((start, prev))
                start = prev = cp
    if start is not None:
        r.append((start, prev))
    return r


def main() -> int:
    assert sys.version_info[:2] == (3, 12), "tabelele se scriu cu Python 3.12 (Unicode 15.0)"
    for cp in range(128):        # ASCII-ul îl tratează codul: verific că regula din cod e cea a lui `re`
        ch = chr(cp)
        assert bool(re.match(r"\d", ch)) == ch.isdigit() == ("0" <= ch <= "9")
        assert bool(re.match(r"\s", ch)) == (ch in " \t\n\r\x0b\x0c\x1c\x1d\x1e\x1f") == ch.isspace()
        assert bool(re.match(r"\w", ch)) == (ch.isalnum() or ch == "_")
        assert ch.isprintable() == (0x20 <= cp < 0x7F)
    clase = {"CIFRE": lambda c: re.match(r"\d", c), "SPATII": lambda c: re.match(r"\s", c),
             "CUVANT": lambda c: re.match(r"\w", c), "NEPRINTABILE": lambda c: not c.isprintable()}
    r = [f"// GENERAT de echipa-25/e25-note/unelte/gen_clase.py cu Python {sys.version.split()[0]} "
         f"(Unicode {unicodedata.unidata_version}). Nu se scrie de mână.",
         "// Clasele `\\d`, `\\s`, `\\w` ale modulului `re` pentru caracterele ne-ASCII (`\\s` = `str.isspace()`); "
         "`NEPRINTABILE` = ne-ASCII cu `str.isprintable()` fals (pentru `repr`).", "",
         f'pub const VERSIUNE_UNICODE: &str = "{unicodedata.unidata_version}";', ""]
    for nume, pred in clase.items():
        lista = intervale(pred)
        r.append(f"pub static {nume}: &[(u32, u32)] = &[")
        for i in range(0, len(lista), 6):
            r.append("    " + " ".join(f"(0x{a:X}, 0x{b:X})," for a, b in lista[i:i + 6]))
        r += ["];", ""]
    open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
