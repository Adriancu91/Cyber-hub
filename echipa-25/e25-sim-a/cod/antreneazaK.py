# e25-sim-a, SIM-K: antrenează modelul mic cu context 512 (forma din model.py), ca să avem un model
# „deja antrenat” pe care să măsurăm scrisul cu și fără memoria cheilor. SIMULARE pe procesor.
#   python3 antreneazaK.py --straturi 4 --pasi 1500 --iesire /home/claude/simK-modele/m4.pt --jurnal ../rezultate/simK/antrenare-4.json
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--straturi", type=int, default=4)
p.add_argument("--pasi", type=int, default=1500)
p.add_argument("--lot", type=int, default=8)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--iesire", required=True)
p.add_argument("--jurnal", required=True)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
CTX = 512

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
NPROBA = 64  # 64 de ferestre de 512 fără suprapunere, din proba nevăzută
X_p = torch.stack([proba[i * (CTX + 1): i * (CTX + 1) + CTX + 1] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(straturi=a.straturi, fereastra=CTX)
opt = optimizator(model, a.lr)


@torch.no_grad()
def nota():
    model.eval(); tot = 0.0
    for i in range(0, NPROBA, 16):
        x = X_p[i:i + 16]; y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train(); return tot / math.log(2) / oct_p


def lr_la(pas):
    if pas < a.incalzire:
        return a.lr * (pas + 1) / a.incalzire
    f = (pas - a.incalzire) / max(1, a.pasi - a.incalzire)
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * f)))


ist = {"straturi": a.straturi, "ctx": CTX, "lot": a.lot, "pasi": a.pasi, "pierdere": [], "note": []}
t0 = time.time()
for pas in range(a.pasi):
    for g in opt.param_groups:
        g["lr"] = lr_la(pas)
    st = gen.integers(0, antr.numel() - CTX - 1, size=a.lot)
    x = torch.stack([antr[s:s + CTX + 1] for s in st])
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True); loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step()
    if pas % 25 == 0:
        ist["pierdere"].append([pas, round(loss.item(), 4)])
    if pas % 250 == 0 or pas == a.pasi - 1:
        n = nota(); ist["note"].append([pas, round(n, 4), round(time.time() - t0, 1)])
        print(pas, round(loss.item(), 3), round(n, 4), round(time.time() - t0), flush=True)
os.makedirs(os.path.dirname(a.iesire), exist_ok=True)
torch.save({"model": model.state_dict(), "straturi": a.straturi, "ctx": CTX}, a.iesire)
ist["secunde"] = round(time.time() - t0, 1)
os.makedirs(os.path.dirname(a.jurnal), exist_ok=True)
json.dump(ist, open(a.jurnal, "w"))
