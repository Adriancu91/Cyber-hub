"""Runda a paisprezecea (2): partea pyarrow a lui `examples/parquet_tot.rs` (aceeași sumă: lungime u32 LE + octeți UTF-8).
Folosire: python3 -I parquet_tot.py <fișier.parquet> <coloana>..."""
import hashlib
import sys

import pyarrow.parquet as pq

for col in sys.argv[2:]:
    h = hashlib.sha256()
    n = o = 0
    for v in pq.read_table(sys.argv[1], columns=[col]).column(0).to_pylist():
        x = v.encode("utf-8")
        h.update(len(x).to_bytes(4, "little") + x)
        n += 1
        o += len(x)
    print(f"{col}: {n} valori, {o} octeți, sha256 {h.hexdigest()}")
