"""Runda a paisprezecea (2): partea pyarrow a probei `examples/parquet_rar.rs` — același fișier „rar” (doar coada și
bucățile câtorva grupuri de rânduri), citit de pyarrow 27.0.0 printr-un obiect-fișier care servește doar acele bucăți.
Folosire: python3 -I parquet_rar.py <coada> <marime> <coloana> <grupuri: 0,1,2> <start:fișier>..."""
import hashlib
import io
import sys

import pyarrow.parquet as pq

coada = open(sys.argv[1], "rb").read()
marime = int(sys.argv[2])
col = sys.argv[3]
grupuri = [int(x) for x in sys.argv[4].split(",")]
bucati = [(marime - len(coada), coada)]
for x in sys.argv[5:]:
    s, f = x.split(":", 1)
    bucati.append((int(s), open(f, "rb").read()))


class Rar(io.RawIOBase):
    def __init__(self):
        self.p = 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def seek(self, o, w=0):
        self.p = o if w == 0 else (self.p + o if w == 1 else marime + o)
        return self.p

    def tell(self):
        return self.p

    def readinto(self, b):
        for s, d in bucati:
            if s <= self.p < s + len(d):
                k = min(len(b), s + len(d) - self.p)
                b[:k] = d[self.p - s:self.p - s + k]
                self.p += k
                return k
        raise OSError(f"poziția {self.p} nu e în bucățile aduse")


pf = pq.ParquetFile(Rar())
h = hashlib.sha256()
n = oct_ = 0
for g in grupuri:
    for v in pf.read_row_group(g, columns=[col]).column(0).to_pylist():
        x = v.encode("utf-8")
        h.update(len(x).to_bytes(4, "little") + x)
        n += 1
        oct_ += len(x)
print(f"{n} valori, {oct_} octeți, sha256 {h.hexdigest()}")
