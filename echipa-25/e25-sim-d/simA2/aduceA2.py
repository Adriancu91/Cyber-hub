# e25-sim-d, SIM-A2 (copie a lui ../simA/aduceA.py, doar OCTETI_ANTR mărit): textul (Wikipedia în română, CC BY-SA 4.0, același fișier public ca la e25-sim-a), împărțit pe
# articole întregi în antrenare / probă nevăzută; vocabular de 16.384 făcut DOAR din textul de antrenare.
# Scris de noi, după `e25-sim-a/cod/aduce.py` (aceeași sursă și același amestec; mai mult text, alt vocabular).
# Datele stau în afara hub-ului; în hub rămâne doar manifestul.   python3 aduceA.py /home/claude/simA2-date
import hashlib, json, os, random, sys, urllib.request
import numpy as np
import pyarrow.parquet as pq
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cod"))
from bpe import antreneaza, Codor  # noqa: E402

URL = ("https://huggingface.co/datasets/wikimedia/wikipedia/resolve/"
       "refs%2Fconvert%2Fparquet/20231101.ro/train/0000.parquet")
OCTETI_ANTR = 28_000_000    # ~28 MB text de antrenare (sub plafonul de ~30 MB cu tot cu proba): ~1,1 treceri la 4.000 de pași × 16 ferestre
OCTETI_PROBA = 500_000      # ~0,5 MB text nevăzut (aceleași articole ca la e25-sim-a: același amestec, aceeași ordine)
OCTETI_VOCAB = 6_000_000
VOCAB = 16384
MIN_ART = 400

DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/simA2-date"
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

vocab_text, m = [], 0
for t in antr:
    vocab_text.append(t); m += len(t.encode("utf-8"))
    if m >= OCTETI_VOCAB:
        break
contopiri = antreneaza("\n\n".join(vocab_text), VOCAB)
cod = Codor(contopiri)


def scrie(nume, articole):
    ids = []
    for t in articole:
        ids.extend(cod.codeaza(t + "\n\n"))
    arr = np.array(ids, dtype=np.uint16)
    arr.tofile(os.path.join(DOSAR, nume + ".bin"))
    octeti = sum(len((t + "\n\n").encode("utf-8")) for t in articole)
    return {"articole": len(articole), "octeti": octeti, "simboluri": int(arr.size)}


man = {"sursa": URL,
       "licenta": "CC BY-SA 4.0 (Wikipedia în română, instantaneul 2023-11-01, prin setul public wikimedia/wikipedia)",
       "marime_octeti": os.path.getsize(fis), "sha256": sha,
       "amestec": "random.Random(25).shuffle pe articole cu >= %d octeți" % MIN_ART,
       "antrenare": scrie("antr", antr), "proba": scrie("proba", proba),
       "vocab": {"marime": VOCAB, "din_octeti": m, "contopiri": len(contopiri)}}
json.dump(contopiri, open(os.path.join(DOSAR, "contopiri.json"), "w"))
print(json.dumps(man, ensure_ascii=False, indent=1))
