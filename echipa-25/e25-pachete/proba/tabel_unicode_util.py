"""Funcțiile comune ale generatoarelor de tabele (copiate din tabel_unicode.py, aceleași)."""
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
