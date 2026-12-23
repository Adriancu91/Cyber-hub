"""Vectorii de probă pentru `blake2b` și `text_py` (runda a treia), în `../pachet_kronos/tests/aur/`:
- `blake2b_kat.txt`: cele 256 de rezultate BLAKE2b-512 fără cheie din vectorii publici ai autorilor BLAKE2
  (`github.com/BLAKE2/BLAKE2`, `testvectors/blake2-kat.json`, CC0; intrarea k = octeții 00 01 … k−1), luate din fișierul
  dat ca argument, plus BLAKE2b cu 8 octeți de ieșire din `hashlib` (Python 3.12) pe aceleași intrări;
- `text_py.txt`: SHA-256 peste `NFC(c)`, `c.lower()`, `c.isalpha()` pentru fiecare caracter Unicode și 1.500 de șiruri
  amestecate (sămânța 2025) cu NFC, `lower()`, `" ".join(s.split())` și `s.strip()` ale lui Python.

    python3.12 -I valori_curatare.py <blake2-kat.json>"""
import hashlib
import json
import random
import sys
import unicodedata
from pathlib import Path

AUR = Path(__file__).resolve().parent.parent / "pachet_kronos" / "tests" / "aur"
kat = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
u = [x for x in kat if x["hash"] == "blake2b" and x["key"] == ""]
assert len(u) == 256
with (AUR / "blake2b_kat.txt").open("w", encoding="utf-8", newline="\n") as f:
    f.write("# lungimea intrarii (octetii 00 01 ... k-1), BLAKE2b-512 din blake2-kat.json, BLAKE2b-8 din hashlib\n")
    for k, x in enumerate(u):
        intrare = bytes(range(k))
        assert x["in"] == intrare.hex() and hashlib.blake2b(intrare).hexdigest() == x["out"]
        f.write(f"{k} {x['out']} {hashlib.blake2b(intrare, digest_size=8).hexdigest()}\n")
    for n in (1000, 100_000):
        intrare = bytes(i % 251 for i in range(n))
        f.write(f"mod251_{n} {hashlib.blake2b(intrare).hexdigest()} {hashlib.blake2b(intrare, digest_size=8).hexdigest()}\n")

TOATE = [chr(c) for c in range(0x110000) if not 0xD800 <= c <= 0xDFFF]


def suma(f):
    h = hashlib.sha256()
    for c in TOATE:
        h.update(f(c).encode("utf-8") + b"\0")
    return h.hexdigest()


BAZIN = (list("aAeEiIoOsStTzZqQkK ,.'\u00b7-") + [chr(c) for c in range(0x300, 0x370)] + ["\u0323", "\u0327", "\u0326",
         "\u031b", "\u0345", "\u05b0", "\u0591", "\u093c", "\u094d", "\u0e48", "\u3099", "\u309a"] +
         ["\u1100", "\u1112", "\u1161", "\u1175", "\u11a7", "\u11a8", "\u11c2", "\uac00", "\uac01", "\ud7a3", "\u1176"] +
         list("ΣσςΑΒΩΌάİıIÅÄÈÃâ€ßẞǄǅǆ\u212b\u2126\u1e9b\u0958\u0915\u0928\u00a0\u3000\u2028\u0085\t\n\u200d\u00ad"))
rnd = random.Random(2025)
with (AUR / "text_py.txt").open("w", encoding="utf-8", newline="\n") as f:
    f.write(f"nfc {suma(lambda c: unicodedata.normalize('NFC', c))}\n")
    f.write(f"lower {suma(str.lower)}\n")
    f.write(f"isalpha {suma(lambda c: '1' if c.isalpha() else '0')}\n")
    f.write(f"isspace {suma(lambda c: '1' if c.isspace() else '0')}\n")
    for _ in range(1500):
        s = "".join(rnd.choice(BAZIN) for _ in range(rnd.randint(1, 14)))
        f.write(json.dumps([s, unicodedata.normalize("NFC", s), s.lower(), " ".join(s.split()), s.strip()],
                           ensure_ascii=True) + "\n")
print("gata")
