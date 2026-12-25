# e25-sim-d, SIM-B: preluat neschimbat din echipa-25/e25-sim-b/cod/aduce.py (cod scris de echipă), ca textul, împărțirea și vocabularul să fie aceleași ca la SIM-5 / SIM-M16.
# e25-sim-b: aduce textul (Wikipedia în română, CC BY-SA 4.0) și îl împarte pe articole întregi
# în antrenare / probă nevăzută, cu ACELAȘI amestec și aceleași mărimi ca e25-sim-a (sămânța 25),
# ca vocabularul și împărțirea să fie aceleași. Păstrează și titlurile (pentru SIM-3).
# Datele stau în afara hub-ului; în hub rămâne doar manifestul.
#   python3 aduce.py /home/claude/simb-date
import hashlib, json, os, random, sys, urllib.request
import numpy as np
import pyarrow.parquet as pq
from bpe import antreneaza, Codor

URL = ("https://huggingface.co/datasets/wikimedia/wikipedia/resolve/"
       "refs%2Fconvert%2Fparquet/20231101.ro/train/0000.parquet")
OCTETI_ANTR, OCTETI_PROBA, OCTETI_VOCAB, MIN_ART = 8_000_000, 500_000, 3_000_000, 400

DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/simb-date"
os.makedirs(DOSAR, exist_ok=True)
fis = os.path.join(DOSAR, "ro-0000.parquet")
if not os.path.exists(fis):
    urllib.request.urlretrieve(URL, fis)
h = hashlib.sha256()
with open(fis, "rb") as f:
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)

tab = pq.read_table(fis, columns=["title", "text"])
art = [(ti, tx) for ti, tx in zip(tab.column("title").to_pylist(), tab.column("text").to_pylist())
       if len(tx.encode("utf-8")) >= MIN_ART]
# același amestec ca la e25-sim-a: se amestecă lista textelor, deci amestecăm indicii la fel
idx = list(range(len(art)))
random.Random(25).shuffle(idx)
antr, proba, n = [], [], 0
for i in idx:
    b = len(art[i][1].encode("utf-8"))
    if n < OCTETI_PROBA:
        proba.append(art[i])
    elif n < OCTETI_PROBA + OCTETI_ANTR:
        antr.append(art[i])
    else:
        break
    n += b
# articolele rămase (nefolosite) — rezervă pentru pasaje „la întâmplare” și perechi în plus
rest = [art[i] for i in idx[len(antr) + len(proba):len(antr) + len(proba) + 4000]]

vt, m = [], 0
for _, t in antr:
    vt.append(t); m += len(t.encode("utf-8"))
    if m >= OCTETI_VOCAB:
        break
contopiri = antreneaza("\n\n".join(vt), 4096)
cod = Codor(contopiri)


def scrie(nume, articole):
    ids = []
    for _, t in articole:
        ids.extend(cod.codeaza(t + "\n\n"))
    arr = np.array(ids, dtype=np.uint16)
    arr.tofile(os.path.join(DOSAR, nume + ".bin"))
    with open(os.path.join(DOSAR, nume + ".jsonl"), "w") as f:
        for ti, tx in articole:
            f.write(json.dumps({"titlu": ti, "text": tx}, ensure_ascii=False) + "\n")
    return {"articole": len(articole), "octeti": sum(len((t + "\n\n").encode("utf-8")) for _, t in articole),
            "simboluri": int(arr.size)}


man = {"sursa": URL,
       "licenta": "CC BY-SA 4.0 (Wikipedia în română, instantaneul 2023-11-01, prin setul public wikimedia/wikipedia)",
       "marime_octeti": os.path.getsize(fis), "sha256": h.hexdigest(),
       "amestec": "random.Random(25).shuffle pe articole cu >= %d octeți (ca e25-sim-a)" % MIN_ART,
       "antrenare": scrie("antr", antr), "proba": scrie("proba", proba),
       "rest": {"articole": len(rest)},
       "vocab": {"marime": 4096, "din_octeti": m, "contopiri": len(contopiri)}}
with open(os.path.join(DOSAR, "rest.jsonl"), "w") as f:
    for ti, tx in rest:
        f.write(json.dumps({"titlu": ti, "text": tx}, ensure_ascii=False) + "\n")
# încă 30.000 de articole (doar începutul), numai pentru perechile de antrenare din SIM-3;
# nu se suprapun cu proba, cu „rest” sau cu textul de antrenare
k0 = len(antr) + len(proba) + 4000
extra = [art[i] for i in idx[k0:k0 + 30000]]
with open(os.path.join(DOSAR, "extra.jsonl"), "w") as f:
    for ti, tx in extra:
        f.write(json.dumps({"titlu": ti, "text": tx[:1500]}, ensure_ascii=False) + "\n")
man["extra"] = {"articole": len(extra), "folosit": "doar perechi de antrenare SIM-3 (primii 1.500 de caractere)"}
with open(os.path.join(DOSAR, "contopiri.json"), "w") as f:
    json.dump(contopiri, f)
print(json.dumps(man, ensure_ascii=False, indent=1))
