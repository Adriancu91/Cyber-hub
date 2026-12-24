"""Runda a douăsprezecea (2′): fișiere parquet MICI, scrise de pyarrow, pentru testul cititorului nostru
(`tests/parquet.rs`). Textele sunt scrise de noi (nume de orașe și cuvinte simple, cu diacritice), nu luate de nicăieri.
Variante: Snappy + dicționar (ca W2), fără arhivare + PLAIN, pagini de date v2, pagini mici (multe pagini într-un grup),
mai multe grupuri de rânduri, o coloană `required`, și una cu o valoare lipsă (cititorul trebuie s-o refuze).
Folosire: python3 -I valori_parquet.py <dosar ieșire>   (cere pyarrow; s-a folosit 27.0.0)"""
import sys
from pathlib import Path

import pyarrow as pa
import pyarrow.parquet as pq

d = Path(sys.argv[1])
d.mkdir(parents=True, exist_ok=True)
orase = ["Brașov", "Iași", "Timișoara", "Cluj-Napoca", "Constanța", "Sibiu", "Târgu Mureș", "Bistrița", "Galați", "Ploiești"]
ids = [str(1000 + 7 * i) for i in range(300)]
titluri = [f"{orase[i % len(orase)]} ({i // len(orase)})" if i % 3 else orase[i % len(orase)] for i in range(300)]
t = pa.table({"id": ids, "url": [f"https://exemplu/{i}" for i in ids], "title": titluri, "text": ["ș" * (i % 17) for i in range(300)]})
pq.write_table(t, d / "snappy_dict.parquet", compression="snappy")
pq.write_table(t, d / "fara_plain.parquet", compression="none", use_dictionary=False)
pq.write_table(t, d / "v2.parquet", compression="snappy", data_page_version="2.0")
pq.write_table(t, d / "pagini_mici.parquet", compression="snappy", data_page_size=256, row_group_size=70)
schema = pa.schema([pa.field("id", pa.string(), nullable=False), pa.field("title", pa.string(), nullable=False)])
pq.write_table(pa.table({"id": ids, "title": titluri}, schema=schema), d / "required.parquet", compression="snappy")
pq.write_table(pa.table({"id": ids[:5], "title": ["a", None, "c", "d", "e"]}), d / "cu_lipsa.parquet")
(d / "asteptat.tsv").write_text("".join(f"{i}\t{x}\n" for i, x in zip(ids, titluri)), encoding="utf-8", newline="\n")
print(pa.__version__, sorted(p.name for p in d.iterdir()))
