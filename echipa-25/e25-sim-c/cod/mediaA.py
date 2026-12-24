# e25-sim-c, SIM-MA (nota centrului 24 dec 11:16, p. 2): media punctelor din răcirea brațului A (și, în plus, A′).
# Punctele (salvate de simT.py): pașii 1.200, 1.275, 1.350, 1.425, 1.500 ai nopții a doua (1.500 = punctul final).
# Media uniformă a greutăților ultimelor 3 (1.350 … 1.500) și ultimelor 5 (1.200 … 1.500), față de punctul final.
# Pragul (scris de centru dinainte): „ajută” dacă media bate finalul cu peste 2 × zgomotul, zgomotul = |A-s1 − A-s2| la final.
# Scrie rezultate/simMA/media-<braț>-s<n>.json.   python3 mediaA.py
import json, math, os
import numpy as np
import torch
import torch.nn.functional as F
from model import Model
from bpe import Codor
torch.set_num_threads(1)
D, PCT = "/home/claude/sim-date", "/home/claude/sim-date/T"
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simMA")
os.makedirs(R, exist_ok=True)
L = 129
proba = torch.from_numpy(np.fromfile(os.path.join(D, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(D, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X = torch.stack([proba[i * L:(i + 1) * L] for i in range(640)])
octp = lung_oct[X[:, 1:]].sum().item()
@torch.no_grad()
def bpb(sd):
    m = Model(straturi=4); m.load_state_dict(sd); m.eval()
    tot = 0.0
    for k in range(0, 640, 64):
        x = X[k:k + 64]; y = m(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    return tot / math.log(2) / octp
def medie(sds):
    return {k: sum(sd[k].double() for sd in sds).div(len(sds)).float() for k in sds[0]}
pasi = [1200, 1275, 1350, 1425, 1500]
for brat in ("A", "Ap"):
    for s in (1, 2):
        f = [os.path.join(PCT, f"{brat}-s{s}-r{p}.pt") for p in pasi]
        if not all(os.path.exists(x) for x in f):
            print("lipsesc punctele", brat, s); continue
        sds = [torch.load(x, weights_only=False)["model"] for x in f]
        note = {p: bpb(sd) for p, sd in zip(pasi, sds)}
        m3, m5 = bpb(medie(sds[2:])), bpb(medie(sds))
        fin = note[1500]
        rez = {"brat": brat, "samanta": s, "puncte": {str(p): v for p, v in note.items()}, "final": fin,
               "media_3": m3, "media_5": m5, "media_3_minus_final": m3 - fin, "media_5_minus_final": m5 - fin}
        json.dump(rez, open(os.path.join(R, f"media-{brat}-s{s}.json"), "w"), indent=1)
        print(json.dumps(rez))
