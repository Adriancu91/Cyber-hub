"""e25-note: scrie note_r4/src/tabele_comun.rs — ce le trebuie funcțiilor din `examene/r4/program/comun.py`, măsurat cu
Python 3.12 (Unicode 15.0): forma NFC (`unicodedata.normalize`: clasele de combinare, descompunerile canonice, perechile
care se recompun — măsurate: o descompunere de 2 caractere se recompune dacă NFC(c) == c), `str.upper()` (cu formele de
mai multe caractere) și literele ne-ASCII pe care `re` cu `(?i)` le potrivește cu o literă ASCII. Date ale standardului.

    python3.12 -I unelte/gen_comun.py note_r4/src/tabele_comun.rs
"""
import re
import string
import sys
import unicodedata


def toate():
    for cp in range(0x110000):
        if not 0xD800 <= cp < 0xE000:
            yield cp, chr(cp)


def main() -> int:
    assert sys.version_info[:2] == (3, 12), "tabelele se scriu cu Python 3.12 (Unicode 15.0)"
    ccc, desc, comp, mari, ci = [], [], [], [], []
    for cp, c in toate():
        k = unicodedata.combining(c)
        if k:
            ccc.append((cp, k))
        d = unicodedata.decomposition(c)
        if d and not d.startswith("<"):
            p = [int(x, 16) for x in d.split()]
            assert len(p) in (1, 2)
            desc.append((cp, p[0], p[1] if len(p) == 2 else 0))
            if len(p) == 2 and unicodedata.normalize("NFC", c) == c:
                comp.append((p[0], p[1], cp))
        u = c.upper()
        if u != c:
            mari.append((cp, u))
        if cp >= 128:
            for lit in string.ascii_lowercase:
                if re.fullmatch("(?i)" + lit, c):
                    ci.append((cp, ord(lit)))
            assert bool(re.fullmatch("(?i)[a-z]", c)) == any(x[0] == cp for x in ci[-1:]), hex(cp)
            for semn in "_-.0123456789":
                assert not re.fullmatch("(?i)" + re.escape(semn), c)
    for cp in range(128):                    # în ASCII, (?i) leagă doar litera mare de cea mică
        for lit in string.ascii_lowercase:
            assert bool(re.fullmatch("(?i)" + lit, chr(cp))) == (chr(cp).lower() == lit)
    comp.sort()
    r = [f"// GENERAT de echipa-25/e25-note/unelte/gen_comun.py cu Python {sys.version.split()[0]} "
         f"(Unicode {unicodedata.unidata_version}). Nu se scrie de mână.", ""]
    r.append("/// (caracter, clasa de combinare ≠ 0)")
    r.append("pub static CCC: &[(u32, u8)] = &[")
    r += ["    " + " ".join(f"(0x{a:X}, {b})," for a, b in ccc[i:i + 8]) for i in range(0, len(ccc), 8)]
    r += ["];", "", "/// (caracter, prima parte, a doua parte sau 0): descompunerea canonică pe un nivel",
          "pub static DESC: &[(u32, u32, u32)] = &["]
    r += ["    " + " ".join(f"(0x{a:X}, 0x{b:X}, 0x{c:X})," for a, b, c in desc[i:i + 5]) for i in range(0, len(desc), 5)]
    r += ["];", "", "/// (prima, a doua, compusul), sortat: perechile care se recompun la NFC",
          "pub static COMP: &[(u32, u32, u32)] = &["]
    r += ["    " + " ".join(f"(0x{a:X}, 0x{b:X}, 0x{c:X})," for a, b, c in comp[i:i + 5]) for i in range(0, len(comp), 5)]
    r += ["];", "", "/// (caracter, `str.upper()` al lui)", "pub static MARI: &[(u32, &str)] = &["]
    esc = lambda s: "".join(f"\\u{{{ord(x):x}}}" for x in s)
    r += ["    " + " ".join(f'(0x{a:X}, "{esc(b)}"),' for a, b in mari[i:i + 6]) for i in range(0, len(mari), 6)]
    r += ["];", "", "/// (caracter ne-ASCII, litera ASCII mică pe care o potrivește `re` cu `(?i)`)",
          "pub static CI: &[(u32, u8)] = &["]
    r += ["    " + " ".join(f"(0x{a:X}, b'{chr(b)}')," for a, b in ci)]
    r += ["];"]
    open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(r) + "\n")
    print(f"ccc {len(ccc)}, desc {len(desc)}, comp {len(comp)}, mari {len(mari)}, ci {ci}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
