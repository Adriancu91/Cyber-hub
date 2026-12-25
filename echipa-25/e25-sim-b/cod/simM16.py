# e25-sim-b, SIM-M16 (R-7, „starea pe 16 biți”): SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
# Rețeta și ferestrele lui SIM-5 (cod/sim5.py: lot 16, lr 1e-3, încălzire 100, tăiere 1.0, AdamW 0.9/0.95, wd 0.1,
# aceeași alegere a ferestrelor), cu lotul împărțit în 4 loturi mici de câte 4 ferestre, ca la adunarea de 4 a motorului.
# Variantele:
#   0  totul pe 32 de biți
#   1  m (media mișcătoare a lui AdamW) ținut pe 16 biți între pași: citit, folosit pe 32, scris înapoi rotunjit
#   2  acc (suma gradientelor dintre loturile mici) pe 16 biți: după fiecare lot mic, acc se scrie rotunjit
#   3  amândouă
# 16 biți = IEEE f16 (formatul copiilor f16 ale motorului), rotunjire la cel mai apropiat (cum face .half()).
# --scara: o singură încercare cu o scară pe tensor (putere a lui 2, ținută pe 32 de biți) — doar dacă rotunjirea simplă pică.
#   python3 simM16.py --var 0 --samanta 1 --pasi 2000 --iesire ../rezultate/simM16/v0-s1.json
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator

p = argparse.ArgumentParser()
p.add_argument("--var", type=int, required=True, choices=[0, 1, 2, 3])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi", type=int, required=True)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--mici", type=int, default=4)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--scara", action="store_true")
p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--note_la", default="500,1000,1500")
p.add_argument("--iesire", required=True)
a = p.parse_args()
torch.set_num_threads(int(os.environ.get("FIRE", "2")))
FER, NPROBA = 128, 640
M16, A16 = a.var in (1, 3), a.var in (2, 3)
F16MAX = 65504.0

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
contop = json.load(open(os.path.join(a.date, "contopiri.json")))
from bpe import Codor
cod = Codor(contop)
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
params = [q for g in opt.param_groups for q in g["params"]]
NEL = sum(q.numel() for q in params)


class Contor:
    """Ce s-ar întâmpla (sau se întâmplă) la scrierea pe f16: valori nenule ajunse la zero, infinite, subnormale, cel mai mare |x|."""
    def __init__(self):
        self.scrieri = 0; self.zero = 0; self.inf = 0; self.sub = 0; self.nenule = 0; self.max = 0.0

    def vezi(self, x32, x16):
        nz = x32 != 0
        self.scrieri += x32.numel(); self.nenule += int(nz.sum())
        self.zero += int((nz & (x16 == 0)).sum())
        self.inf += int(torch.isinf(x16).sum())
        ab = x16.abs()
        self.sub += int(((ab > 0) & (ab < 6.103515625e-05)).sum())
        self.max = max(self.max, float(x32.abs().max()))

    def dict(self):
        return {"scrieri": self.scrieri, "nenule": self.nenule, "la_zero": self.zero, "infinite": self.inf,
                "subnormale": self.sub, "max_abs": self.max,
                "fractie_la_zero": self.zero / max(1, self.nenule)}


cm, ca = Contor(), Contor()
cost_scara = {"tensori": len(params), "octeti_scari": 4 * len(params), "reduceri_max_pe_pas": 0}


def rotunjeste(x, contor):
    """x (f32) -> valoarea citită înapoi după scrierea pe f16 (cu scară pe tensor, dacă --scara). Numără mereu."""
    if a.scara:
        mx = float(x.abs().max())
        if mx > 0:
            s = 2.0 ** (14 - math.ceil(math.log2(mx)))   # max|x|*s în [2^13, 2^14]: loc până la 65504
        else:
            s = 1.0
        x16 = (x * s).half()
        contor.vezi(x * s, x16)
        return x16.float() / s
    x16 = x.half()
    contor.vezi(x, x16)
    return x16.float()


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


def lot():
    s = gen.integers(0, N - FER - 1, size=a.lot)
    return torch.stack([antr[int(i):int(i) + FER + 1] for i in s])


note_la = {int(v) for v in a.note_la.split(",") if v}
istoric = [{"pas": 0, "bpb": nota()}]
acc = [torch.zeros_like(q) for q in params]
mic = a.lot // a.mici
t0, t_antr = time.time(), 0.0
for pas in range(1, a.pasi + 1):
    ts = time.time()
    lr = a.lr * min(1.0, pas / a.incalzire)
    for g in opt.param_groups:
        g["lr"] = lr
    x = lot()
    pierdere = 0.0
    for j in range(a.mici):
        xm = x[j * mic:(j + 1) * mic]
        y = model(xm[:, :-1])
        loss = F.cross_entropy(y.reshape(-1, y.size(-1)), xm[:, 1:].reshape(-1)) / a.mici
        for q in params:
            q.grad = None
        loss.backward()
        pierdere += loss.item()
        with torch.no_grad():
            for q, ac in zip(params, acc):
                s = q.grad if j == 0 else ac + q.grad
                if A16:
                    s = rotunjeste(s, ca)
                elif pas % 10 == 0:          # la 32 de biți doar numărăm (din 10 în 10 pași): ce s-ar fi pierdut
                    ca.vezi(s, s.half())
                ac.copy_(s)
    for q, ac in zip(params, acc):
        q.grad = ac.clone()
    torch.nn.utils.clip_grad_norm_(params, 1.0)
    opt.step()
    with torch.no_grad():
        for q in params:
            m = opt.state[q]["exp_avg"]
            if M16:
                m.copy_(rotunjeste(m, cm))
            elif pas % 10 == 0:
                cm.vezi(m, m.half())
    if a.scara:
        cost_scara["reduceri_max_pe_pas"] = len(params) * ((a.mici if A16 else 0) + (1 if M16 else 0))
    t_antr += time.time() - ts
    if pas % 100 == 0 or pas in note_la or pas == a.pasi:
        istoric.append({"pas": pas, "bpb": nota(), "pierdere_lot": pierdere, "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
    if not all(torch.isfinite(q).all() for q in params):
        istoric.append({"pas": pas, "nefinit": True}); print("NEFINIT la pasul", pas, flush=True); break

rez = {"proba": "SIM-M16", "var": a.var, "m16": M16, "acc16": A16, "scara": a.scara, "samanta": a.samanta,
       "pasi": a.pasi, "lot": a.lot, "loturi_mici": a.mici, "lr": a.lr, "parametri": NEL,
       "sec_pe_pas_antrenare": round(t_antr / a.pasi, 4), "sec_total": round(time.time() - t0, 1),
       "final": istoric[-1].get("bpb"), "istoric": istoric,
       "m": cm.dict(), "acc": ca.dict(),
       "numarat": {"m": "la fiecare scriere" if M16 else "din 10 în 10 pași, ce s-ar fi pierdut",
                   "acc": "la fiecare scriere" if A16 else "din 10 în 10 pași, ce s-ar fi pierdut"},
       "cost_scara": cost_scara if a.scara else None}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
