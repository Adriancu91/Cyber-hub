# e25-sim-c, pasul 3 (media punctelor, fișa R-media-punctelor.md), pe punctele de palier ale brațului B din SIM-L.
# Pentru fiecare sămânță: notează fiecare din ultimele 5 puncte de palier (pașii 750 … 1.350 ai nopții a doua, lr la vârf),
# apoi media uniformă a greutăților lor. Pragul (din fișă): media <= cel mai bun punct singur - 0,003.
# Scrie rezultate/simM/media-s<n>.json.   python3 mediaL.py
import json, math, os
import numpy as np
import torch
import torch.nn.functional as F
from model import Model
from bpe import Codor
torch.set_num_threads(2)
D, PCT = "/home/claude/sim-date", "/home/claude/sim-date/L"
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simM")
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
for s in (1, 2):
    pasi = [750, 900, 1050, 1200, 1350]
    sds = [torch.load(os.path.join(PCT, f"B-s{s}-p{p}.pt"), weights_only=False)["model"] for p in pasi]
    note = {p: bpb(sd) for p, sd in zip(pasi, sds)}
    med = {k: sum(sd[k].double() for sd in sds).div(len(sds)).float() for k in sds[0]}
    nm = bpb(med)
    cel = min(note.values())
    rez = {"samanta": s, "puncte": {str(p): v for p, v in note.items()}, "media_5": nm, "cel_mai_bun_singur": cel,
           "media_minus_cel_mai_bun": nm - cel, "prag": "media <= cel mai bun - 0,003",
           "trece": nm <= cel - 0.003}
    json.dump(rez, open(os.path.join(R, f"media-s{s}.json"), "w"), indent=1)
    print(json.dumps(rez))
