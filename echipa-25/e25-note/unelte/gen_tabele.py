"""e25-note: scrie note_ec1/src/tabele.rs din baza de date Unicode a lui Python (rulat cu Python 3.12.10 = Unicode 15.0,
versiunea lui Kronos). Tabelele sunt date ale standardului Unicode, nu cod: clasele `\\d`, `\\s`, `\\w` ale modulului `re`
(măsurate caracter cu caracter), valoarea cifrelor zecimale și, pentru fiecare caracter, ce rămâne din el după
`lower()` + NFKD + scoaterea semnelor combinante (pasul 1–2 din `norm`), scris ca „jetoane”: un octet ASCII rămâne el
însuși, iar un caracter ne-ASCII devine clasa lui (0x80 cifră, 0x81 spațiu, 0x82 literă, 0x83 altceva).

    python3.12 -I unelte/gen_tabele.py note_ec1/src/tabele.rs
"""
import re
import sys
import unicodedata

CIFRA, SPATIU, LITERA, ALT = 0x80, 0x81, 0x82, 0x83


def clasa(ch: str) -> int:
    if re.match(r"\d", ch):
        return CIFRA
    if re.match(r"\s", ch):
        return SPATIU
    if re.match(r"\w", ch):
        return LITERA
    return ALT


def jetoane(s: str) -> bytes:
    return bytes(ord(c) if ord(c) < 128 else clasa(c) for c in s)


def fara_diacritice(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def toate():
    for cp in range(0x110000):
        if 0xD800 <= cp < 0xE000:
            continue
        yield cp, chr(cp)


def intervale(pred):
    r, start, prev = [], None, None
    for cp, ch in toate():
        if pred(ch):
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
    assert sys.version_info[:2] == (3, 12), "tabelele se scriu cu Python 3.12 (Unicode 15.0, ca la Kronos)"
    iesire = sys.argv[1]
    # clasele, pe intervale (doar ne-ASCII; ASCII-ul îl tratează codul)
    cls = {c: intervale(lambda ch, c=c: ord(ch) >= 128 and clasa(ch) == c) for c in (CIFRA, SPATIU, LITERA)}
    # cifrele zecimale: grupe de câte 10, de la „zero”
    zerouri = []
    for a, b in cls[CIFRA]:
        assert (b - a + 1) % 10 == 0, (a, b)
        for z in range(a, b + 1, 10):
            for k in range(10):
                assert unicodedata.decimal(chr(z + k)) == k and int(chr(z + k)) == k
            zerouri.append(z)
    for ch in "0123456789":
        assert clasa(ch) == CIFRA
    # isspace == \s pe tot
    assert all(ch.isspace() == bool(re.match(r"\s", ch)) for _, ch in toate())
    # excepțiile lui norm (pașii 1–2): caracterele la care rezultatul nu e chiar jetonul lor; Hangul se face în cod
    exc = []
    for cp, ch in toate():
        if 0xAC00 <= cp <= 0xD7A3:
            j = jetoane(fara_diacritice(ch.lower()))
            assert j == bytes([LITERA]) * len(j) and len(j) in (2, 3)
            assert (len(j) == 3) == ((cp - 0xAC00) % 28 != 0)
            continue
        f = fara_diacritice(ch.lower())
        j = jetoane(f)
        ident = bytes([cp]) if cp < 128 else bytes([clasa(ch)])
        if j != ident:
            assert all(b >= 0x20 or b in (9, 10, 11, 12, 13) for b in j if b < 128), (cp, f)
            exc.append((cp, j))

    def rs_intervale(nume, lista):
        r = [f"pub static {nume}: &[(u32, u32)] = &["]
        for i in range(0, len(lista), 6):
            r.append("    " + " ".join(f"(0x{a:X}, 0x{b:X})," for a, b in lista[i:i + 6]))
        r.append("];")
        return r

    def lit(j: bytes) -> str:
        return 'b"' + "".join(chr(b) if 0x20 <= b < 0x7F and chr(b) not in '"\\' else f"\\x{b:02X}" for b in j) + '"'

    r = ["// GENERAT de echipa-25/e25-note/unelte/gen_tabele.py cu Python "
         f"{sys.version.split()[0]} (Unicode {unicodedata.unidata_version}). Nu se scrie de mână.",
         "// Date ale standardului Unicode, măsurate prin modulele `re` și `unicodedata`.", "",
         f'pub const VERSIUNE_UNICODE: &str = "{unicodedata.unidata_version}";', ""]
    r += ["/// `\\d` ne-ASCII (cifre zecimale)."] + rs_intervale("CIFRE", cls[CIFRA]) + [""]
    r += ["/// `\\s` ne-ASCII (= `str.isspace()`)."] + rs_intervale("SPATII", cls[SPATIU]) + [""]
    r += ["/// `\\w` ne-ASCII care nu e cifră."] + rs_intervale("LITERE", cls[LITERA]) + [""]
    r.append("/// Începutul fiecărei grupe de 10 cifre zecimale ne-ASCII (valoarea = cod − început).")
    r.append("pub static ZEROURI: &[u32] = &[")
    for i in range(0, len(zerouri), 10):
        r.append("    " + " ".join(f"0x{z:X}," for z in zerouri[i:i + 10]))
    r.append("];")
    r.append("")
    r.append("/// Pașii 1–2 din `norm` (lower + NFKD + fără semne combinante) unde rezultatul nu e jetonul caracterului.")
    r.append("pub static NORM_EXCEPTII: &[(u32, &[u8])] = &[")
    for cp, j in exc:
        r.append(f"    (0x{cp:X}, {lit(j)}),")
    r.append("];")
    with open(iesire, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(r) + "\n")
    print(f"{iesire}: {len(exc)} excepții, {len(zerouri)} grupe de cifre, "
          f"{sum(len(v) for v in cls.values())} intervale")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
