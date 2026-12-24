"""e25-note, runda R5 (2): vectorii pentru desfacerea Flate a lui `pdf_text_r4` (`inflate::flate`), față de ce face
`pdftext.py` (`zlib.decompress`, apoi `zlib.decompressobj().decompress`). Fluxuri zlib de texte inventate, la niveluri și
ferestre diferite, apoi tăiate, cu biți schimbați sau cu octeți la urmă. Un caz pe rând: `intrare hex<TAB>F|E<TAB>ieșire hex`.

    python3.12 -I vectori/fa_vectori_zlib.py vectori/zlib_r4.tsv [sămânța] [câte] [mari]
(în hub: sămânța 3838, 1200 de cazuri mici; probele mari, nesalvate: 3838 × 6000 și 4040 × 20000, cu `mari`)
"""
import random
import sys
import zlib
from pathlib import Path

R = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 3838)
N = int(sys.argv[3]) if len(sys.argv) > 3 else 1200
MARIMI = [0, 1, 5, 50, 300] + ([2000] if len(sys.argv) > 4 and sys.argv[4] == "mari" else [])


def py(d: bytes):
    try:
        return "F", zlib.decompress(d)
    except zlib.error:
        try:
            return "F", zlib.decompressobj().decompress(d)
        except zlib.error:
            return "E", b""


linii = []
for i in range(N):
    alfabet = R.choice([b"ab", b"abc \n", bytes(range(256)), b"BT /F1 12 Tf (x) Tj ET\n"])
    t = bytes(R.choice(alfabet) for _ in range(R.choice(MARIMI)))
    if R.random() < 0.3:
        t = t * R.randint(2, 20)
    c = zlib.compressobj(R.choice([0, 1, 6, 9]), zlib.DEFLATED, R.choice([9, 12, 15]), 9,
                         R.choice([zlib.Z_DEFAULT_STRATEGY, zlib.Z_FILTERED, zlib.Z_HUFFMAN_ONLY, zlib.Z_RLE, zlib.Z_FIXED]))
    z = bytearray(c.compress(t) + c.flush())
    x = R.random()
    if x < 0.3:
        z = z[:R.randrange(len(z) + 1)]
    elif x < 0.7:
        for _ in range(R.randint(1, 3)):
            z[R.randrange(len(z))] ^= 1 << R.randrange(8)
    elif x < 0.8:
        z[R.randrange(len(z))] = R.randrange(256)
    elif x < 0.9:
        z += bytes(R.randrange(256) for _ in range(R.randint(1, 9)))
    k, o = py(bytes(z))
    linii.append(f"{bytes(z).hex()}\t{k}\t{o.hex()}")
Path(sys.argv[1]).write_text("\n".join(linii) + "\n", encoding="ascii")
print(sum(1 for ln in linii if "\tE\t" in ln), "erori din", len(linii), Path(sys.argv[1]).stat().st_size, "octeți")
