"""Măsoară câte pagini cu rețete românești are un fișier FineWeb-2 ron_Latn (doar numără; nu scoate date).

    python masoara_retete_ro.py train/000_00000.parquet > masurat.json

Regula (fixă): documentul are „ingrediente” și („mod de preparare” sau „preparare:”), plus cel puțin 3 rânduri
numerotate diferite („1.”, „2)”, …). Cere pyarrow. Rulat pe fișierul 0 pe 23 dec 2026 (cifrele în ../SURSE.md).
"""

import json
import re
import sys

import pyarrow.parquet as pq

PREP = re.compile(r"mod(ul)? de preparare|preparare:|ingrediente", re.I)
PAS = re.compile(r"(?m)^\s*(\d{1,2})[.)]\s+\S")


def main() -> None:
    f = pq.ParquetFile(sys.argv[1], memory_map=True)
    n = ret = ret_pasi = octeti = 0
    exemple = []
    for g in range(f.num_row_groups):
        for t in f.read_row_group(g, columns=["text"]).column(0).to_pylist():
            n += 1
            if PREP.search(t) and re.search(r"(?i)ingrediente", t):
                ret += 1
                if len({int(m.group(1)) for m in PAS.finditer(t)}) >= 3:
                    ret_pasi += 1
                    octeti += len(t.encode())
                    if len(exemple) < 5:
                        exemple.append(t[:200])
    print(json.dumps({"documente": n, "cu_ingrediente_si_preparare": ret, "si_cu_3_pasi_numerotati": ret_pasi,
                      "octeti_acestea": octeti, "exemple": exemple}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
