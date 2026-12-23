"""Scrie ../pachet_kronos/src/unicode_nfc.rs: datele Unicode de care are nevoie curățarea textului brut a lui Kronos
(`unelte/curata_date_ws.py`), scoase din Python 3.12 (Unicode 15.0, versiunea lui Kronos). Date, nu cod:
- clasa de combinare (CCC) și descompunerea canonică întreagă, plus perechile care se compun la loc (pentru NFC);
- litera mică a fiecărui caracter, ca `str.lower()` (cu cele de două caractere, ex. „İ”);
- caracterele „case-ignorable” și „cased” așa cum le folosește `str.lower()` la sigma finală (măsurate pe Python);
- intervalele `str.isalpha()`.
Rulat: python3.12 -I tabel_curatare.py (din dosarul `proba/`)."""
import sys
import unicodedata

assert unicodedata.unidata_version == "15.0.0", unicodedata.unidata_version
TOATE = [c for c in range(0x110000) if not 0xD800 <= c <= 0xDFFF]


def intervale(f):
    out, st, prev = [], None, None
    for c in TOATE:
        ok = f(c)
        if ok and st is None:
            st = c
        elif not ok and st is not None:
            out.append((st, prev))
            st = None
        prev = c
    if st is not None:
        out.append((st, 0x10FFFF))
    return out


def canonica(c):
    d = unicodedata.decomposition(chr(c))
    if not d or d.startswith("<"):
        return None
    return [int(x, 16) for x in d.split()]


def intreaga(c):
    d = canonica(c)
    if d is None:
        return [c]
    out = []
    for x in d:
        out += intreaga(x)
    return out


ccc = [(c, unicodedata.combining(chr(c))) for c in TOATE if unicodedata.combining(chr(c))]
descompuse = {c: intreaga(c) for c in TOATE if canonica(c) is not None}
perechi = []
for c, d in ((c, canonica(c)) for c in TOATE):
    if d is not None and len(d) == 2 and unicodedata.normalize("NFC", chr(c)) == chr(c):
        perechi.append((d[0], d[1], c))
perechi.sort()
secunde = {b for _, b, _ in perechi}
# drumul scurt: un text doar cu caractere sub U+0300 e deja NFC (se verifică aici, nu se presupune)
for c in range(0x300):
    s = chr(c)
    assert unicodedata.normalize("NFC", s) == s and unicodedata.combining(s) == 0 and c not in secunde, hex(c)
# verificare: descompunerea mea întreagă = NFD al lui Python
for c, d in descompuse.items():
    assert unicodedata.normalize("NFD", chr(c)) == "".join(map(chr, d)) or 0xAC00 <= c <= 0xD7A3, hex(c)

mici = []
for c in TOATE:
    l = chr(c).lower()
    if l != chr(c):
        assert len(l) <= 3
        mici.append((c, [ord(x) for x in l] + [0] * (3 - len(l))))
# sigma finală: X = (c + "Σ").lower() se termină în „ς” <=> c nu e „case-ignorable” și e „cased";
# Y = ("A" + c + "Σ").lower() se termină în „ς” <=> c e „case-ignorable” sau „cased”.
X = {c for c in TOATE if (chr(c) + "Σ").lower()[-1] == "ς"}
Y = {c for c in TOATE if ("A" + chr(c) + "Σ").lower()[-1] == "ς"}
ignorabile = intervale(lambda c: c in Y and c not in X)
cased = intervale(lambda c: c in X)
litere = intervale(lambda c: chr(c).isalpha())


def tabel(nume, tip, randuri, pe_rand=8):
    linii = [f"pub(crate) static {nume}: [{tip}; {len(randuri)}] = ["]
    for i in range(0, len(randuri), pe_rand):
        linii.append("    " + " ".join(randuri[i:i + pe_rand]))
    linii.append("];")
    return "\n".join(linii)


bazin, idx = [], []
for c in sorted(descompuse):
    idx.append(f"(0x{c:x}, {len(bazin)}, {len(descompuse[c])}),")
    bazin += descompuse[c]

corp = [
    tabel("CCC", "(u32, u8)", [f"(0x{c:x}, {k})," for c, k in ccc]),
    tabel("DESC_IDX", "(u32, u16, u8)", idx),
    tabel("DESC_BAZIN", "u32", [f"0x{x:x}," for x in bazin], 12),
    tabel("COMPUNE", "(u32, u32, u32)", [f"(0x{a:x}, 0x{b:x}, 0x{c:x})," for a, b, c in perechi], 6),
    tabel("MICI", "(u32, [u32; 3])", [f"(0x{c:x}, [0x{l[0]:x}, 0x{l[1]:x}, 0x{l[2]:x}])," for c, l in mici], 4),
    tabel("IGNORABILE", "(u32, u32)", [f"(0x{a:x}, 0x{b:x})," for a, b in ignorabile]),
    tabel("CASED", "(u32, u32)", [f"(0x{a:x}, 0x{b:x})," for a, b in cased]),
    tabel("LITERE", "(u32, u32)", [f"(0x{a:x}, 0x{b:x})," for a, b in litere]),
]
cap = (f"//! Generat de `../../proba/tabel_curatare.py` cu Python {sys.version.split()[0]}, Unicode "
       f"{unicodedata.unidata_version}. Nu se scrie de mână.\n\n")
open("../pachet_kronos/src/unicode_nfc.rs", "w", encoding="utf-8").write(cap + "\n\n".join(corp) + "\n")
print(len(ccc), len(descompuse), len(bazin), len(perechi), len(mici), len(ignorabile), len(cased), len(litere))
