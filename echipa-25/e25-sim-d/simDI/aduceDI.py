# e25-sim-d, SIM-DI „Dicționarul la ieșire”: aduce textul și îl împarte pe articole întregi. Scris de noi.
# Datele stau în afara hub-ului; în hub rămâne doar manifestul (manifestDI.json).
#   python3 aduceDI.py /home/claude/di-date
# Felii (toate pe articole întregi, amestec random.Random(25) ca la e25-sim-a / simB):
#   proba   1,0 MB  Wikipedia ro nevăzută (nota principală)
#   reglaj  0,3 MB  Wikipedia ro nevăzută (aici se aleg ε și ponderea tabelului; NU pe probă)
#   cifre   ~150 KB paragrafe cu multe cifre (>= 15 % din caractere), din alte articole nevăzute
#   antr    50 MB   antrenare; vocabularul BPE (4.096) din primii 3 MB ai ei
#   cod     ~150 KB fișiere .py din biblioteca standard Python (PSF-2.0, scrise de oameni)
#   conv    ~150 KB propoziții Tatoeba în română (CC BY 2.0 FR), ca la SIM-RSF-0
import hashlib, json, os, random, sys, urllib.request, glob
import numpy as np
import pyarrow.parquet as pq
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cod"))
from bpe import antreneaza, Codor

URL = ("https://huggingface.co/datasets/wikimedia/wikipedia/resolve/"
       "refs%2Fconvert%2Fparquet/20231101.ro/train/0000.parquet")
URL_TAT = ("https://huggingface.co/datasets/loretoparisi/tatoeba-sentences/resolve/"
           "af87ac826a01c8ce7aaed0015c8710cee48007bc/sentences.csv")
MB = 1_000_000
O_PROBA, O_REGLAJ, O_ANTR, O_VOCAB, O_FELIE, MIN_ART = 1 * MB, 300_000, 50 * MB, 3 * MB, 150_000, 400

D = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/di-date"
os.makedirs(D, exist_ok=True)


def sha(cale):
    h = hashlib.sha256()
    with open(cale, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


fis = os.path.join(D, "ro-0000.parquet")
if not os.path.exists(fis):
    urllib.request.urlretrieve(URL, fis)
tab = pq.read_table(fis, columns=["title", "text"])
art = [tx for tx in tab.column("text").to_pylist() if len(tx.encode("utf-8")) >= MIN_ART]
idx = list(range(len(art)))
random.Random(25).shuffle(idx)
felii = {"proba": [], "reglaj": [], "antr": []}
pool, k = [], 0
lim = [("proba", O_PROBA), ("reglaj", O_REGLAJ)]
n = 0
for nume, o in lim:
    while n < o:
        t = art[idx[k]]; k += 1
        felii[nume].append(t); n += len(t.encode("utf-8"))
    n = 0
# felia cu cifre: paragrafe din următoarele 20.000 de articole (care nu intră nici în antrenare)
cifre, n = [], 0
for i in idx[k:k + 20000]:
    for par in art[i].split("\n"):
        if len(par) >= 40 and sum(c.isdigit() for c in par) >= 0.15 * len(par):
            cifre.append(par); n += len(par.encode("utf-8")) + 1
    if n >= O_FELIE:
        break
k += 20000
n = 0
while n < O_ANTR:
    t = art[idx[k]]; k += 1
    felii["antr"].append(t); n += len(t.encode("utf-8"))

# vocabularul, doar din antrenare
vt, m = [], 0
for t in felii["antr"]:
    vt.append(t); m += len(t.encode("utf-8"))
    if m >= O_VOCAB:
        break
contopiri = antreneaza("\n\n".join(vt), 4096)
with open(os.path.join(D, "contopiri.json"), "w") as f:
    json.dump(contopiri, f)
cod = Codor(contopiri)

# codul: biblioteca standard Python, fișiere în ordine fixă
stdlib = os.path.dirname(os.__file__)
cod_txt, n, fis_cod = [], 0, []
for sub in ["json", "email", "http", "html", "urllib", "logging", "concurrent/futures"]:
    for p in sorted(glob.glob(os.path.join(stdlib, sub, "*.py"))):
        t = open(p, encoding="utf-8").read()
        cod_txt.append(t); fis_cod.append(os.path.relpath(p, stdlib)); n += len(t.encode("utf-8"))
        if n >= O_FELIE:
            break
    if n >= O_FELIE:
        break

# conversația: Tatoeba, rândurile „ron”
ftat = os.path.join(D, "tatoeba.csv")
if not os.path.exists(ftat):
    urllib.request.urlretrieve(URL_TAT, ftat)
conv, n = [], 0
with open(ftat, encoding="utf-8") as f:
    for r in f:
        p = r.rstrip("\n").split("\t")
        if len(p) == 2 and p[0] == "ron":   # oglinda are două coloane: limba, propoziția
            conv.append(p[1]); n += len(p[1].encode("utf-8")) + 1
            if n >= O_FELIE:
                break

texte = {"proba": "\n\n".join(felii["proba"]) + "\n\n", "reglaj": "\n\n".join(felii["reglaj"]) + "\n\n",
         "cifre": "\n".join(cifre) + "\n", "cod": "\n".join(cod_txt), "conv": "\n".join(conv) + "\n"}
man = {"sursa_wiki": URL, "licenta_wiki": "CC BY-SA 4.0 (Wikipedia în română, 2023-11-01)",
       "parquet_octeti": os.path.getsize(fis), "parquet_sha256": sha(fis),
       "sursa_conv": URL_TAT, "licenta_conv": "CC BY 2.0 FR (Tatoeba)", "tatoeba_sha256": sha(ftat),
       "sursa_cod": "biblioteca standard Python %s (PSF-2.0): %s" % (sys.version.split()[0], ", ".join(fis_cod)),
       "amestec": "random.Random(25).shuffle pe articole cu >= %d octeți" % MIN_ART,
       "vocab": {"marime": 4096, "din_octeti": m}, "felii": {}}
for nume, t in texte.items():
    with open(os.path.join(D, nume + ".txt"), "w", encoding="utf-8") as f:
        f.write(t)
    arr = np.array(cod.codeaza(t), dtype=np.uint16)
    arr.tofile(os.path.join(D, nume + ".bin"))
    man["felii"][nume] = {"octeti": len(t.encode("utf-8")), "simboluri": int(arr.size),
                          "sha256_text": hashlib.sha256(t.encode("utf-8")).hexdigest()}
ids = []
for t in felii["antr"]:
    ids.extend(cod.codeaza(t + "\n\n"))
arr = np.array(ids, dtype=np.uint16)
arr.tofile(os.path.join(D, "antr.bin"))
man["felii"]["antr"] = {"articole": len(felii["antr"]), "octeti": sum(len((t + "\n\n").encode("utf-8")) for t in felii["antr"]),
                        "simboluri": int(arr.size)}
man["felii"]["proba"]["articole"] = len(felii["proba"]); man["felii"]["reglaj"]["articole"] = len(felii["reglaj"])
with open(os.path.join(D, "manifestDI.json"), "w") as f:
    json.dump(man, f, ensure_ascii=False, indent=1)
print(json.dumps(man["felii"], indent=1))
