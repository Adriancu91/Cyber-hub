# e25-sim-a (SIM-R2): textul „feliei” — propoziții românești de conversație din Tatoeba (scrise de oameni,
# licența CC BY 2.0 FR), prin copia publică loretoparisi/tatoeba-sentences de pe Hugging Face.
# Împarte propozițiile în blocuri de câte 100 la rând (ca traducerile vecine ale aceleiași fraze să stea
# în același bloc), amestecă blocurile, pune primele în proba nevăzută (până la ~90.000 de simboluri),
# restul în textul feliei. Din probă scoate propozițiile care apar identic și în textul feliei.
# Vocabularul e același ca la SIM-R (contopiri.json, făcut din Wikipedia). Datele stau în afara hub-ului.
#   python3 aduceT.py /home/claude/sim-date
import hashlib, json, os, random, sys, urllib.request
import numpy as np
from bpe import Codor

URL = "https://huggingface.co/datasets/loretoparisi/tatoeba-sentences/resolve/main/sentences.csv"
BLOC = 100
SIMB_PROBA = 90_000
DOSAR = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/sim-date"
fis = os.path.join(DOSAR, "tatoeba-sentences.csv")
if not os.path.exists(fis):
    urllib.request.urlretrieve(URL, fis)
h = hashlib.sha256()
with open(fis, "rb") as f:
    for b in iter(lambda: f.read(1 << 20), b""):
        h.update(b)

prop = []
with open(fis, encoding="utf-8") as f:
    for rand in f:
        lb, _, t = rand.rstrip("\n").partition("\t")
        if lb == "ron" and t.strip():
            prop.append(t.strip())
blocuri = [prop[i:i + BLOC] for i in range(0, len(prop), BLOC)]
random.Random(25).shuffle(blocuri)
cod = Codor(json.load(open(os.path.join(DOSAR, "contopiri.json"))))

proba_b, antr_b, n = [], [], 0
for bl in blocuri:
    if n < SIMB_PROBA:
        proba_b.append(bl)
        n += sum(len(cod.codeaza(t + "\n")) for t in bl)
    else:
        antr_b.append(bl)
antr = [t for bl in antr_b for t in bl]
vazute = set(antr)
proba = [t for bl in proba_b for t in bl if t not in vazute]


def scrie(nume, propozitii):
    ids = []
    for t in propozitii:
        ids.extend(cod.codeaza(t + "\n"))
    arr = np.array(ids, dtype=np.uint16)
    arr.tofile(os.path.join(DOSAR, nume + ".bin"))
    return {"propozitii": len(propozitii), "octeti": sum(len((t + "\n").encode("utf-8")) for t in propozitii),
            "simboluri": int(arr.size)}


man = {"sursa": URL, "licenta": "CC BY 2.0 FR (Tatoeba, propoziții scrise de oameni), copia loretoparisi/tatoeba-sentences",
       "marime_octeti": os.path.getsize(fis), "sha256": h.hexdigest(),
       "propozitii_ron": len(prop), "blocuri": len(blocuri), "bloc": BLOC,
       "amestec": "random.Random(25).shuffle pe blocuri de %d propoziții la rând" % BLOC,
       "scoase_din_proba_identice_cu_felia": sum(len(bl) for bl in proba_b) - len(proba),
       "felie": scrie("tato_antr", antr), "proba_felie": scrie("tato_proba", proba)}
json.dump(man, open(os.path.join(DOSAR, "MANIFEST-T.json"), "w"), ensure_ascii=False, indent=1)
print(json.dumps(man, ensure_ascii=False, indent=1))
