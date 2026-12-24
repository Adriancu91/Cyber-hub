"""Cazul `niveluri` al scenariului `desface-parquet` (DP-1 al lui e25-revizie-os): copia cazului `v1` în care antetele paginilor
v1 spun că nivelurile sunt codate BIT_PACKED (4), nu RLE (3). Octeții paginilor rămân aceiași: se vede doar că programul citește
antetul și refuză cu numele codării.

    python -I fa_niveluri.py <clona OS-ului, cu legarea desface-parquet aplicată>
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

dp = Path(sys.argv[1]) / "tests/disk/desface-parquet/dp"
d = dp / "niveluri"
shutil.rmtree(d, ignore_errors=True)
shutil.copytree(dp / "v1", d)
f = d / "fw.parquet"
vechi = hashlib.sha256(f.read_bytes()).hexdigest()
# DataPageHeader (Thrift compact): 1 num_values, 2 encoding = RLE_DICTIONARY (8 -> 0x10), 3 și 4 nivelurile = RLE (3 -> 0x06)
b, n = re.subn(rb"(\x15.\x15\x10\x15)\x06(\x15\x06)", lambda m: m[1] + b"\x08" + m[2], f.read_bytes(), flags=re.S)
assert n, "niciun antet de pagina v1 gasit"
f.write_bytes(b)
nou = hashlib.sha256(b).hexdigest()
j = d / "c2_documente.json"
t = j.read_text(encoding="utf-8")
assert t.count(vechi) == 1
j.write_text(t.replace(vechi, nou), encoding="utf-8")
assert json.loads(j.read_text(encoding="utf-8"))["sha256_parquet"] == nou
print(f"niveluri: {n} antete schimbate, sha256 {nou}")
