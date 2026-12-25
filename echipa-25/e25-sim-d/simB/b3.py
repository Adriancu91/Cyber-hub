# e25-sim-d, SIM-B, B3 (paza): bucla adăugată cu poarta la zero pe un model antrenat lasă nota identică, la bit. Scris de noi.
# Ia S4-s1 antrenat (simB.py --salveaza), îi adaugă trecerile a doua prin blocurile 1 și 2 (drumul 0,1,2,1',2',3), fiecare cu o poartă g = 0:
#   x <- x + g * (bloc(x) - x)
# și compară nota și toate ieșirile (logits) cu modelul fără buclă. Dă și gradientul porților la 0 (pe un lot de antrenare).
#   python3 b3.py /home/claude/simb-runs/S4-s1.pt rezultate/B3.json
import json, math, os, sys
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from model import Model
from bpe import Codor

torch.set_num_threads(int(os.environ.get("FIRE", "2")))
DATE, FER, NPROBA = "/home/claude/simb-date", 128, 640
stare, iesire = sys.argv[1], sys.argv[2]


class Cubucla(nn.Module):
    def __init__(self, baza, bucla=(1, 2)):
        super().__init__()
        self.b = baza
        self.bucla = list(bucla)
        self.porti = nn.Parameter(torch.zeros(len(self.bucla)))

    def forward(self, idx, cu_bucla=True):
        B, T = idx.shape
        m = self.b
        x = m.tok(idx) + m.poz(torch.arange(T))
        for i, blk in enumerate(m.blocuri):
            x = blk(x)
            if cu_bucla and i == self.bucla[-1]:
                for j, k in enumerate(self.bucla):          # a doua trecere prin 1, apoi prin 2, cu poartă
                    x = x + self.porti[j] * (m.blocuri[k](x) - x)
        x = m.ln_f(x)
        return x @ m.tok.weight.t()


proba = torch.from_numpy(np.fromfile(os.path.join(DATE, "proba.bin"), dtype=np.uint16).astype(np.int64))
antr = torch.from_numpy(np.fromfile(os.path.join(DATE, "antr.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(DATE, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()

baza = Model(straturi=4)
baza.load_state_dict(torch.load(stare))
mb = Cubucla(baza).eval()


@torch.no_grad()
def compara():
    """nota fără buclă, nota cu bucla (porți 0) și compararea logits, bucată cu bucată (fără să țină tot în memorie)"""
    t0, t1, egal, mx = 0.0, 0.0, True, 0.0
    for i in range(0, NPROBA, 16):
        x = X_p[i:i + 16]
        y0 = baza(x[:, :-1])
        y1 = mb(x[:, :-1], cu_bucla=True)
        egal = egal and bool(torch.equal(y0, y1))
        mx = max(mx, float((y0 - y1).abs().max()))
        t0 += F.cross_entropy(y0.reshape(-1, y0.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
        t1 += F.cross_entropy(y1.reshape(-1, y1.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    return t0 / math.log(2) / oct_p, t1 / math.log(2) / oct_p, egal, mx


n0, n1, egal, mx = compara()
identic = egal and n0 == n1
# gradientul porților la 0, pe un lot de antrenare (sămânța 1, 16 ferestre)
gen = np.random.default_rng(1)
s = gen.integers(0, antr.numel() - FER - 1, size=16)
x = torch.stack([antr[int(i):int(i) + FER + 1] for i in s])
mb.train()
y = mb(x[:, :-1], cu_bucla=True)
F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1)).backward()
rez = {"proba": "SIM-B B3", "stare": os.path.basename(stare), "nota_fara_bucla": n0, "nota_cu_bucla_porti_0": n1,
       "logits_identice_la_bit": egal, "abaterea_maxima_logits": mx,
       "identic": identic, "trece": identic, "gradient_porti_la_0": [float(g) for g in mb.porti.grad]}
print(json.dumps(rez, indent=1))
json.dump(rez, open(iesire, "w"), indent=1)
