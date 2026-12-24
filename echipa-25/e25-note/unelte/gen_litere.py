"""e25-note: scrie note_r4/src/litere.rs — ce face `str.lower()` al lui Python 3.12 (Unicode 15.0) caracter cu caracter,
plus cele două proprietăți de care depinde sigma finală (Σ → ς), MĂSURATE din `str.lower()` însuși, și valorile cifrelor
zecimale pentru `int()` / `float()`. Date ale standardului Unicode, nu cod.

    python3.12 -I unelte/gen_litere.py note_r4/src/litere.rs

Proba pentru sigma (c = un caracter): („A”+c+„Σ”) dă ς ⇔ c e ignorabil SAU „cu literă”; (c+„Σ”) dă ς ⇔ c e „cu literă” și
nu e ignorabil; („AΣ”+c) dă ς ⇔ c e ignorabil SAU nu e „cu literă”. Din cele trei: ignorabil și „cu literă” (pentru
caracterele neignorabile — la cele ignorabile Python nu se uită dacă sunt „cu literă”).
"""
import sys
import unicodedata


def intervale(lista):
    r = []
    for cp in lista:
        if r and cp == r[-1][1] + 1:
            r[-1][1] = cp
        else:
            r.append([cp, cp])
    return r


def tabel(nume, perechi, pe_rand=6):
    r = [f"pub static {nume}: &[(u32, u32)] = &["]
    for i in range(0, len(perechi), pe_rand):
        r.append("    " + " ".join(f"(0x{a:X}, 0x{b:X})," for a, b in perechi[i:i + pe_rand]))
    r.append("];")
    return r


def main() -> int:
    assert sys.version_info[:2] == (3, 12), "tabelele se scriu cu Python 3.12 (Unicode 15.0)"
    mici, multe, ign, litera, cifre = [], [], [], [], []
    for cp in range(0x110000):
        if 0xD800 <= cp < 0xE000:
            continue
        c = chr(cp)
        if c != "Σ":
            m = c.lower()
            if m != c:
                if len(m) == 1:
                    mici.append((cp, ord(m)))
                else:
                    multe.append((cp, m))
        p1 = ("A" + c + "Σ").lower()[-1] == "ς"
        p2 = (c + "Σ").lower()[len(c.lower())] == "ς"
        p3 = ("AΣ" + c).lower()[1] == "ς"
        if p1 and not p2 and p3:
            ign.append(cp)
        elif p1 and p2 and not p3:
            litera.append(cp)
        else:
            assert not p1 and not p2 and p3, hex(cp)
        d = unicodedata.decimal(c, None)
        if d is not None:
            cifre.append(cp)
            assert c.isdecimal()
    assert multe == [(0x130, "i\u0307")], multe
    ci = intervale(cifre)
    for a, b in ci:                      # cifrele vin în șiruri de câte 10, de la 0
        for cp in range(a, b + 1):
            assert unicodedata.decimal(chr(cp)) == (cp - a) % 10, hex(cp)
    r = [f"// GENERAT de echipa-25/e25-note/unelte/gen_litere.py cu Python {sys.version.split()[0]} "
         f"(Unicode {unicodedata.unidata_version}). Nu se scrie de mână.",
         "// MICI: (caracter, litera mică) din `str.lower()` (în afară de Σ și İ, tratate în cod). IGNORABILE / CU_LITERA:",
         "// proprietățile folosite de sigma finală, măsurate din `str.lower()`. ZECIMALE: cifrele (valoarea = (c − început) % 10).",
         "",
         f'pub const VERSIUNE_UNICODE: &str = "{unicodedata.unidata_version}";', ""]
    r += tabel("MICI", mici)
    r += [""] + tabel("IGNORABILE", [tuple(x) for x in intervale(ign)])
    r += [""] + tabel("CU_LITERA", [tuple(x) for x in intervale(litera)])
    r += [""] + tabel("ZECIMALE", [tuple(x) for x in ci])
    open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(r) + "\n")
    print(f"mici {len(mici)}, ignorabile {len(ign)}, cu literă {len(litera)}, cifre {len(cifre)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
