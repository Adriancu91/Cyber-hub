"""Runda a paisprezecea (2): vectori de probă pentru desfacerea zstd scrisă de noi (`pachet_kronos::zstd`), făcuți cu
biblioteca de referință (libzstd, prin `zstandard` 0.26.0 = zstd 1.6.0). Textul e făcut aici din cuvinte simple, cu un
generator cu sămânță; în hub stau doar fișierele `.zst` (mici) și `zstd.tsv` (numele, mărimea și SHA-256 al originalului).
Folosire: python3 -I valori_zstd.py <dosar ieșire>"""
import hashlib
import random
import sys
from pathlib import Path

import zstandard as zs

d = Path(sys.argv[1])
d.mkdir(parents=True, exist_ok=True)
cuv = ("casa masa drum râu munte deal câmp pădure oraș sat școală carte apă pâine vânt soare lună stea iarnă vară "
       "toamnă primăvară om copil frate soră mamă tată prieten drumeț pod gară tren mașină").split()
r = random.Random(2412)
text = " ".join(r.choice(cuv) for _ in range(45000)).encode("utf-8")  # ~300 KB
aleator = random.Random(7).randbytes(70000)
mixt = b"".join([random.Random(i).randbytes(3000) + text[i * 9000:(i + 1) * 9000] for i in range(20)])
vect = {}


def scrie(nume, orig, comp):
    (d / f"{nume}.zst").write_bytes(comp)
    vect[nume] = orig


scrie("gol", b"", zs.ZstdCompressor(level=3).compress(b""))
scrie("scurt", "Brașov".encode(), zs.ZstdCompressor(level=3).compress("Brașov".encode()))
for nivel in [1, 3, 9, 19, 22]:
    scrie(f"text_n{nivel}", text, zs.ZstdCompressor(level=nivel).compress(text))
scrie("text_n3_fara_marime_cu_suma", text, zs.ZstdCompressor(level=3, write_content_size=False, write_checksum=True).compress(text))
scrie("text_n-5_rapid", text, zs.ZstdCompressor(level=-5).compress(text))
scrie("aleator", aleator, zs.ZstdCompressor(level=3).compress(aleator))
scrie("rle", b"a" * 300000, zs.ZstdCompressor(level=3).compress(b"a" * 300000))
scrie("mixt_n6", mixt, zs.ZstdCompressor(level=6, write_checksum=True).compress(mixt))
# flux: bucăți de 7 KB, fiecare golită ca bloc (blocuri multe, tabele reluate între blocuri)
co = zs.ZstdCompressor(level=5, write_checksum=True).compressobj()
parti = []
for i in range(0, len(text), 7000):
    parti.append(co.compress(text[i:i + 7000]))
    parti.append(co.flush(zs.COMPRESSOBJ_FLUSH_BLOCK))
parti.append(co.flush())
scrie("flux_blocuri", text, b"".join(parti))
# două cadre cu un cadru „de sărit” între ele
sar = (0x184D2A53).to_bytes(4, "little") + (5).to_bytes(4, "little") + b"12345"
scrie("doua_cadre", text[:5000] + aleator[:3000],
      zs.ZstdCompressor(level=3).compress(text[:5000]) + sar + zs.ZstdCompressor(level=12).compress(aleator[:3000]))
with open(d / "zstd.tsv", "w", encoding="utf-8", newline="\n") as f:
    for n, o in vect.items():
        f.write(f"{n}\t{len(o)}\t{hashlib.sha256(o).hexdigest()}\n")
print(zs.__version__, zs.ZSTD_VERSION, sorted((p.name, p.stat().st_size) for p in d.iterdir()))
