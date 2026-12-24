# e25-memoria: același text și aceeași împărțire ca e25-sim-a/cod/aduce.py (citit, nu schimbat),
# dar cu vocabular de MARIME simboluri, învățat pe aceiași ~3 MB de text de antrenare.
# Folosește bpe.py din e25-sim-a (import, fără schimbări). Datele stau în afara hub-ului.
#   python3 aduce_vocab.py <dosar_cu_parquet> <MARIME> <dosar_iesire>
import hashlib, json, os, random, sys, time
import numpy as np
import pyarrow.parquet as pq
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from bpe import antreneaza, Codor

SHA_ASTEPTAT = "3caae45c692dfa9b205225d2700ab756922700e522c9824aefeb43a075ce653a"
OCTETI_ANTR, OCTETI_PROBA, OCTETI_VOCAB, MIN_ART = 8_000_000, 500_000, 3_000_000, 400

src, marime, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
os.makedirs(out, exist_ok=True)
fis = os.path.join(src, "ro-0000.parquet")
h = hashlib.sha256()
with open(fis, "rb") as f:
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)
assert h.hexdigest() == SHA_ASTEPTAT
texte = [t for t in pq.read_table(fis, columns=["text"]).column("text").to_pylist()
         if len(t.encode("utf-8")) >= MIN_ART]
random.Random(25).shuffle(texte)
antr, proba, rest, n = [], [], [], 0
for t in texte:
    b = len(t.encode("utf-8"))
    if n < OCTETI_PROBA:
        proba.append(t)
    elif n < OCTETI_PROBA + OCTETI_ANTR:
        antr.append(t)
    else:
        rest.append(t)
    n += b
vocab_text, m = [], 0
for t in antr:
    vocab_text.append(t); m += len(t.encode("utf-8"))
    if m >= OCTETI_VOCAB:
        break
t0 = time.time()
contopiri = antreneaza("\n\n".join(vocab_text), marime)
sec_vocab = time.time() - t0
cod = Codor(contopiri)


def scrie(nume, articole):
    ids = []
    for t in articole:
        ids.extend(cod.codeaza(t + "\n\n"))
    arr = np.array(ids, dtype=np.uint16)
    arr.tofile(os.path.join(out, nume + ".bin"))
    octeti = sum(len((t + "\n\n").encode("utf-8")) for t in articole)
    return {"articole": len(articole), "octeti": octeti, "simboluri": int(arr.size)}


# „rest” = articolele de după A (necitite de model): de aici vin reglajul și textul în plus al lui T2
REGLAJ_OCT, PLUS_OCT = 500_000, 16_000_000
reglaj, plus, m = [], [], 0
for t in rest:
    b = len(t.encode("utf-8"))
    if m < REGLAJ_OCT:
        reglaj.append(t)
    elif m < REGLAJ_OCT + PLUS_OCT:
        plus.append(t)
    else:
        break
    m += b
man = {"sursa_sha256": SHA_ASTEPTAT, "vocab": marime, "contopiri": len(contopiri),
       "sec_vocab": round(sec_vocab, 1),
       "antrenare": scrie("antr", antr), "proba": scrie("proba", proba),
       "reglaj": scrie("reglaj", reglaj), "plus": scrie("plus", plus)}
json.dump(contopiri, open(os.path.join(out, "contopiri.json"), "w"))
json.dump(man, open(os.path.join(out, "MANIFEST.json"), "w"), indent=1)
print(json.dumps(man, indent=1))
