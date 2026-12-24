"""Runda a paisprezecea (2): fișiere parquet MICI, scrise de pyarrow 27.0.0, pentru ce îi lipsea cititorului nostru
(`e25-note/PARQUET-PENTRU-PACHETE.md`): valorile DELTA_LENGTH_BYTE_ARRAY / DELTA_BYTE_ARRAY, arhivările GZIP și ZSTD,
și câte un fișier BROTLI / LZ4_RAW (pe care cititorul trebuie să le refuze limpede). Aceleași texte ca `valori_parquet.py`
(nume de orașe, scrise de noi), plus o coloană lungă `text` făcută din cuvintele de mai jos, cu un generator cu sămânță
(ca paginile să fie mari: mai multe blocuri zstd, literale Huffman, secvențe).
Folosire: python3 -I valori_parquet_r14.py <dosar ieșire>   (cere pyarrow; s-a folosit 27.0.0)"""
import random
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

d = Path(sys.argv[1])
d.mkdir(parents=True, exist_ok=True)
orase = ["Brașov", "Iași", "Timișoara", "Cluj-Napoca", "Constanța", "Sibiu", "Târgu Mureș", "Bistrița", "Galați", "Ploiești"]
ids = [str(1000 + 7 * i) for i in range(300)]
titluri = [f"{orase[i % len(orase)]} ({i // len(orase)})" if i % 3 else orase[i % len(orase)] for i in range(300)]
cuv = ("casa masa drum râu munte deal câmp pădure oraș sat școală carte apă pâine vânt soare lună stea iarnă vară "
       "toamnă primăvară om copil frate soră mamă tată prieten drumeț pod gară tren mașină").split()
r = random.Random(1414)
texte = [" ".join(r.choice(cuv) for _ in range(r.randrange(0, 120))) for _ in range(300)]
t = pa.table({"id": ids, "title": titluri, "text": texte})
pq.write_table(t, d / "gzip_dict.parquet", compression="gzip")
pq.write_table(t, d / "gzip_plain.parquet", compression="gzip", use_dictionary=False)
pq.write_table(t, d / "gzip_9_v2.parquet", compression="gzip", compression_level=9, data_page_version="2.0")
pq.write_table(t, d / "delta_lungimi.parquet", compression="snappy", use_dictionary=False,
               column_encoding={"id": "DELTA_LENGTH_BYTE_ARRAY", "title": "DELTA_LENGTH_BYTE_ARRAY", "text": "DELTA_LENGTH_BYTE_ARRAY"})
pq.write_table(t, d / "delta_prefix.parquet", compression="none", use_dictionary=False,
               column_encoding={"id": "DELTA_BYTE_ARRAY", "title": "DELTA_BYTE_ARRAY", "text": "DELTA_BYTE_ARRAY"})
pq.write_table(t, d / "delta_prefix_v2_mici.parquet", compression="none", use_dictionary=False, data_page_version="2.0",
               data_page_size=512, row_group_size=90,
               column_encoding={"id": "DELTA_BYTE_ARRAY", "title": "DELTA_BYTE_ARRAY", "text": "DELTA_LENGTH_BYTE_ARRAY"})
for nivel in [1, 3, 19]:
    pq.write_table(t, d / f"zstd_{nivel}.parquet", compression="zstd", compression_level=nivel, use_dictionary=False)
pq.write_table(t, d / "zstd_dict_v2.parquet", compression="zstd", data_page_version="2.0")
pq.write_table(t, d / "zstd_delta.parquet", compression="zstd", use_dictionary=False,
               column_encoding={"id": "DELTA_BYTE_ARRAY", "title": "DELTA_LENGTH_BYTE_ARRAY", "text": "DELTA_BYTE_ARRAY"})
pq.write_table(t, d / "brotli.parquet", compression="brotli")
pq.write_table(t, d / "lz4.parquet", compression="lz4")
with open(d / "asteptat_r14.tsv", "w", encoding="utf-8", newline="\n") as f:
    for a, b, c in zip(ids, titluri, texte):
        f.write(f"{a}\t{b}\t{c}\n")
print(pa.__version__, sorted((p.name, p.stat().st_size) for p in d.iterdir() if p.name.endswith(".parquet")))
