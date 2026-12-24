"""Pachetul `harta-rea` al scenariului `antrenare-pachet-refa` (PK-2 al lui e25-revizie-os): copia lui `uniform` a cărei rețetă
spune o sumă a hărții care nu e hexazecimală și are o literă de 2 octeți peste octeții 11-12. Trebuie REFUZAT, nu panică.

    python -I fa_harta_rea.py <clona OS-ului, cu legarea pachet aplicată>
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path

p = Path(sys.argv[1]) / "tests/disk/pachet-refa/pachete"
d = p / "harta-rea"
shutil.rmtree(d, ignore_errors=True)
shutil.copytree(p / "uniform", d)
r = json.loads((d / "reteta.json").read_text(encoding="utf-8"))
r["date"] = {"harta": {"sha256": "01234567890șstricat"}}
b = (json.dumps(r, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
(d / "reteta.json").write_bytes(b)
s = (d / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
s = [f"{hashlib.sha256(b).hexdigest()}  reteta.json" if x.endswith("  reteta.json") else x for x in s]
(d / "SHA256SUMS").write_text("\n".join(s) + "\n", encoding="utf-8")
print("harta-rea:", len(b), "octeti")
