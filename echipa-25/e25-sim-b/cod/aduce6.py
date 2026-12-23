# e25-sim-b, SIM-6: textul B (doar pentru magazie, ≥ 3 × A în octeți) și textul de reglaj, din același fișier
# Wikipedia RO (CC BY-SA 4.0) și același amestec ca aduce.py (sămânța 25). Scris de noi.
# Ordinea în amestec: proba, A (antrenare), apoi B, apoi reglajul — niciun articol în două locuri.
#   python3 aduce6.py /home/claude/simb-date
import json, os, random, sys
import numpy as np
import pyarrow.parquet as pq
from bpe import Codor

MIN_ART, OCTETI_PROBA, OCTETI_ANTR = 400, 500_000, 8_000_000
DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/simb-date"
tab = pq.read_table(os.path.join(DOSAR, "ro-0000.parquet"), columns=["title", "text"])
art = [(ti, tx) for ti, tx in zip(tab.column("title").to_pylist(), tab.column("text").to_pylist())
       if len(tx.encode("utf-8")) >= MIN_ART]
idx = list(range(len(art)))
random.Random(25).shuffle(idx)
# refacem exact tăietura din aduce.py
n, k = 0, 0
for i in idx:
    if n >= OCTETI_PROBA + OCTETI_ANTR:
        break
    n += len(art[i][1].encode("utf-8")); k += 1
assert k == 133 + 2070, k  # proba + antrenare, ca în date/MANIFEST.json
cod = Codor(json.load(open(os.path.join(DOSAR, "contopiri.json"))))


def ia(start, tinta):
    ids, m, j = [], 0, start
    while m < tinta:
        t = art[idx[j]][1] + "\n\n"
        ids.extend(cod.codeaza(t)); m += len(t.encode("utf-8")); j += 1
    return np.array(ids, dtype=np.uint16), m, j


OCT_A = 8_003_838  # din date/MANIFEST.json (antrenare.octeti)
B, mB, jB = ia(k, int(3.05 * OCT_A))
B.tofile(os.path.join(DOSAR, "B.bin"))
R, mR, jR = ia(jB, 300_000)
R.tofile(os.path.join(DOSAR, "reglaj.bin"))
man = {"B": {"articole": jB - k, "octeti": mB, "simboluri": int(B.size), "fata_de_A": round(mB / OCT_A, 3),
             "pozitii_in_amestec": [k, jB]},
       "reglaj": {"articole": jR - jB, "octeti": mR, "simboluri": int(R.size), "pozitii_in_amestec": [jB, jR]},
       "nota": "proba + A = pozițiile [0, %d) din amestec; B și reglajul urmează, fără suprapunere" % k}
print(json.dumps(man, ensure_ascii=False, indent=1))
