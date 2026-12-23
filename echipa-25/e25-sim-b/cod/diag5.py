# e25-sim-b, SIM-5, paza liniei de bază: de ce e 8 × 256 mai slab decât 4 × 256 la aceiași pași?
# Scris de noi. Aceeași buclă ca sim5.py (aceleași loturi pentru aceeași sămânță), cu norma gradientului
# înregistrată înainte de tăiere și cu două variante de rețetă: --clip 0 (fără tăiere) și --lr.
#   python3 diag5.py --straturi 8 --pasi 600 --clip 1.0 --lr 1e-3 --iesire d.json
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--straturi", type=int, default=8)
p.add_argument("--pasi", type=int, default=600)
p.add_argument("--clip", type=float, default=1.0)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--iesire", required=True)
a = p.parse_args()
torch.set_num_threads(2)
FER, NPROBA, LOT = 128, 640, 16
antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()
torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(straturi=a.straturi)
opt = optimizator(model, a.lr)


@torch.no_grad()
def nota():
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


norme, note = [], []
for pas in range(a.pasi):
    for g in opt.param_groups:
        g["lr"] = a.lr * min(1.0, (pas + 1) / 100)
    s = gen.integers(0, N - FER - 1, size=LOT)
    x = torch.stack([antr[int(i):int(i) + FER + 1] for i in s])
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    if a.clip > 0:
        n = torch.nn.utils.clip_grad_norm_(model.parameters(), a.clip).item()
    else:
        n = torch.sqrt(sum((q.grad ** 2).sum() for q in model.parameters())).item()
    norme.append(n)
    opt.step()
    if pas + 1 in (150, 300, 450, 600, 900):
        note.append({"pas": pas + 1, "bpb": nota()})
        print(json.dumps(note[-1]), flush=True)


def felie(lo, hi):
    v = np.array(norme[lo:hi])
    return {"pasi": "%d-%d" % (lo, hi), "mediana": round(float(np.median(v)), 3), "max": round(float(v.max()), 3),
            "partea_taiata": round(float((v > 1.0).mean()), 3)}


rez = {"straturi": a.straturi, "pasi": a.pasi, "clip": a.clip, "lr": a.lr, "samanta": a.samanta, "note": note,
       "norma_gradientului": [felie(i, min(i + 100, a.pasi)) for i in range(0, a.pasi, 100)]}
json.dump(rez, open(a.iesire, "w"), indent=1)
print(json.dumps(rez["norma_gradientului"]))
