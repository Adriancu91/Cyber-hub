# e25-sim-a (SIM-R): ca aduce.py, dar cu 24 MB de antrenare (aceeași amestecare, aceeași probă,
# același vocabular: primii 3 MB de antrenare sunt aceleași articole). Scrie antr24.bin.
#   python3 aduceR.py /home/claude/sim-date
# --- textul de mai jos e aduce.py, cu mărimea schimbată ---
# e25-sim-a: aduce textul (Wikipedia în română, CC BY-SA 4.0), îl împarte pe articole întregi
# în antrenare / probă nevăzută, face vocabularul de 4.096 din textul de antrenare și scrie
# simbolurile în fișiere. Datele stau în afara hub-ului (DOSAR); în hub rămâne doar manifestul.
#   python3 aduce.py /home/claude/sim-date
import hashlib, json, os, random, sys, urllib.request
import numpy as np
import pyarrow.parquet as pq
from bpe import antreneaza, Codor

URL = ("https://huggingface.co/datasets/wikimedia/wikipedia/resolve/"
       "refs%2Fconvert%2Fparquet/20231101.ro/train/0000.parquet")
OCTETI_ANTR = 24_000_000    # ~24 MB text de antrenare (sub plafonul de ~30 MB)
OCTETI_PROBA = 500_000      # ~0,5 MB text nevăzut
OCTETI_VOCAB = 3_000_000    # din cât text de antrenare se învață vocabularul
MIN_ART = 400               # articolele foarte scurte se sar

DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/sim-date"
os.makedirs(DOSAR, exist_ok=True)
fis = os.path.join(DOSAR, "ro-0000.parquet")
if not os.path.exists(fis):
    urllib.request.urlretrieve(URL, fis)
h = hashlib.sha256()
with open(fis, "rb") as f:
    for bucata in iter(lambda: f.read(1 << 20), b""):
        h.update(bucata)
sha = h.hexdigest()

texte = [t for t in pq.read_table(fis, columns=["text"]).column("text").to_pylist()
         if len(t.encode("utf-8")) >= MIN_ART]
random.Random(25).shuffle(texte)
antr, proba, n = [], [], 0
for t in texte:
    b = len(t.encode("utf-8"))
    if n < OCTETI_PROBA:
        proba.append(t)
    elif n < OCTETI_PROBA + OCTETI_ANTR:
        antr.append(t)
    else:
        break
    n += b

# vocabularul: doar din textul de antrenare
vocab_text, m = [], 0
for t in antr:
    vocab_text.append(t); m += len(t.encode("utf-8"))
    if m >= OCTETI_VOCAB:
        break
contopiri = antreneaza("\n\n".join(vocab_text), 4096)
cod = Codor(contopiri)

def scrie(nume, articole):
    ids = []
    for t in articole:
        ids.extend(cod.codeaza(t + "\n\n"))
    arr = np.array(ids, dtype=np.uint16)
    arr.tofile(os.path.join(DOSAR, nume + ".bin"))
    octeti = sum(len((t + "\n\n").encode("utf-8")) for t in articole)
    return {"articole": len(articole), "octeti": octeti, "simboluri": int(arr.size)}

man = {
    "sursa": URL,
    "licenta": "CC BY-SA 4.0 (Wikipedia în română, instantaneul 2023-11-01, prin setul public wikimedia/wikipedia)",
    "marime_octeti": os.path.getsize(fis),
    "sha256": sha,
    "amestec": "random.Random(25).shuffle pe articole cu >= %d octeți" % MIN_ART,
    "antrenare": scrie("antr24", antr),
    "proba": scrie("proba", proba),
    "vocab": {"marime": 4096, "din_octeti": m, "contopiri": len(contopiri)},
}
with open(os.path.join(DOSAR, "MANIFEST-R.json"), "w") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
with open(os.path.join(DOSAR, "contopiri.json"), "w") as f:
    json.dump(contopiri, f)
print(json.dumps(man, ensure_ascii=False, indent=1))
