"""Ce feluri de pagini are un fișier parquet: numără antetele de pagină, citite aici din octeți (Thrift compact), pe coloanele
`id` și `text`. Tipul 0 = pagină de date v1, 2 = dicționar, 3 = pagină de date v2.

    python -I pagini.py <fisier.parquet> [...]
"""
import collections
import sys

import pyarrow.parquet as pq


def varint(b, i):
    r = s = 0
    while True:
        r |= (b[i] & 127) << s
        s += 7
        i += 1
        if b[i - 1] < 128:
            return r, i


def camp(b, i, t):
    """Valoarea unui câmp de tip t; structurile ca dicționar."""
    if t in (1, 2):
        return t == 1, i
    if t == 3:
        return b[i], i + 1
    if t in (4, 5, 6):
        v, i = varint(b, i)
        return (v >> 1) ^ -(v & 1), i
    if t == 7:
        return None, i + 8
    if t == 8:
        n, i = varint(b, i)
        return None, i + n
    if t == 12:
        d, k = {}, 0
        while b[i]:
            h = b[i]
            i += 1
            if h >> 4:
                k += h >> 4
            else:
                z, i = varint(b, i)
                k = (z >> 1) ^ -(z & 1)
            d[k], i = camp(b, i, h & 15)
        return d, i + 1
    raise SystemExit(f"tip Thrift {t}")


for f in sys.argv[1:]:
    b, m, c = open(f, "rb").read(), pq.ParquetFile(f).metadata, collections.Counter()
    for g in range(m.num_row_groups):
        for k in range(m.num_columns):
            x = m.row_group(g).column(k)
            if x.path_in_schema not in ("id", "text"):
                continue
            i = min(o for o in (x.dictionary_page_offset, x.data_page_offset) if o)
            capat = i + x.total_compressed_size
            while i < capat:
                h, i = camp(b, i, 12)
                niv = h.get(5, {}).get(3)
                c[(h[1], x.compression, f"niveluri {niv}" if niv is not None else "")] += 1
                i += h[3]
    print(f, dict(c))
