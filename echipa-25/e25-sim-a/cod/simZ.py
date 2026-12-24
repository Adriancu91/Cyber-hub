# e25-sim-a, SIM-Z: capătul răcirii (nota centrului 24 dec 08:53). SIMULARE pe procesor, model mic 4 x 256,
# aceleași date, probă și vocabular ca SIM-R / SIM-N. Scris de noi (pornit din simN.py).
# Lucrări (--lucrare):
#   trunchi : încălzire 190 de pași, vârf constant până la 2.850; punct salvat la 2.850 (model + m, v + contor).
#   racire  : --capat c : din punctul 2.850, răcire liniară 950 de pași: v·(1 − (1 − c)·i/950), i = 0 … 949;
#             punct salvat la 3.800.
#   noapte2 : --capat c : din punctul 3.800 al răcirii c: m, v și contorul păstrate; încălzire 190 de la 0, vârf până la
#             6.650, răcire liniară 950 până la v/950 (ca noaptea 2 a brațului A din SIM-N).
# Rulează cel mult --max-sec secunde, salvează starea și iese cu 3; pornit din nou, continuă.
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--lucrare", required=True, choices=["trunchi", "racire", "noapte2"])
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--capat", type=float, default=0.1)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--puncte", default="/home/claude/sim-date/Z")
p.add_argument("--iesire", required=True)
p.add_argument("--max-sec", type=float, default=1100)
p.add_argument("--fire", type=int, default=1)
a = p.parse_args()
torch.set_num_threads(a.fire)

T = 3800
INC = 190
VARF = 2850
RAC = 950
FER, L = 128, 129

antr = np.fromfile(os.path.join(a.date, "antr24.bin"), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
W = antr.size // L
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
NPROBA = 640
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
_perm = {}


def fereastra(k):
    tr, poz = divmod(k, W)
    if tr not in _perm:
        _perm[tr] = np.random.default_rng([a.samanta, tr]).permutation(W)
    return _perm[tr][poz]


cc = a.capat
if a.lucrare == "trunchi":
    START, CAPAT = 0, VARF
    def rata(pas):
        return a.lr * (pas + 1) / INC if pas < INC else a.lr
elif a.lucrare == "racire":
    START, CAPAT = VARF, T
    def rata(pas):
        return a.lr * (1 - (1 - cc) * (pas - VARF) / RAC)
else:
    START, CAPAT = T, 2 * T
    def rata(pas):
        q = pas - T
        if q < INC:
            return a.lr * (q + 1) / INC
        if q < T - RAC:
            return a.lr
        return a.lr * (1 - (q - (T - RAC)) / RAC)


def notam(pas):
    if a.lucrare == "trunchi":
        return pas % 250 == 0
    if a.lucrare == "racire":
        return (pas - START) % 95 == 0
    return pas % 250 == 0 or (T <= pas <= T + 500 and pas % 25 == 0)


@torch.no_grad()
def bpb(model):
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


os.makedirs(a.puncte, exist_ok=True)
ceti = f"{round(cc * 100):d}"
nume = {"trunchi": "trunchi", "racire": f"Z{ceti}", "noapte2": f"Z{ceti}N2"}[a.lucrare]
stare_f = os.path.join(a.puncte, f"s{a.samanta}-{nume}-stare.pt")
pct_trunchi = os.path.join(a.puncte, f"s{a.samanta}-trunchi-{VARF}.pt")
pct_racit = lambda c: os.path.join(a.puncte, f"s{a.samanta}-Z{c}-{T}.pt")

torch.manual_seed(a.samanta)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
pas, istoric, sec_total, sum_loss, n_loss = START, [], 0.0, 0.0, 0
if os.path.exists(stare_f):
    st = torch.load(stare_f, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    pas, istoric, sec_total, sum_loss, n_loss = st["pas"], st["istoric"], st["sec_total"], st["sum_loss"], st["n_loss"]
elif START > 0:
    st = torch.load(pct_trunchi if a.lucrare == "racire" else pct_racit(ceti), weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
t0 = time.time()


def noteaza():
    global sum_loss, n_loss
    istoric.append({"pas": pas, "bpb_proba": bpb(model), "lr_ultim": rata(pas - 1) if pas > START else None,
                    "loss_antr_medie": (sum_loss / n_loss) if n_loss else None,
                    "sec": round(sec_total + time.time() - t0, 1)})
    sum_loss, n_loss = 0.0, 0
    print(json.dumps(istoric[-1]), flush=True)


def scrie(gata):
    rez = {"lucrare": a.lucrare, "nume": nume, "samanta": a.samanta, "capat_racire": cc if a.lucrare != "trunchi" else None,
           "din": START, "capat": CAPAT, "T": T, "lot": a.lot, "lr": a.lr, "fire": a.fire,
           "gata": gata, "istoric": istoric, "sec_total": round(sec_total + time.time() - t0, 1)}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


def salveaza(f):
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": pas, "istoric": istoric,
                "sec_total": sec_total + time.time() - t0, "sum_loss": sum_loss, "n_loss": n_loss}, f + ".tmp")
    os.replace(f + ".tmp", f)


if not istoric:
    noteaza()
while pas < CAPAT:
    if time.time() - t0 > a.max_sec:
        salveaza(stare_f); scrie(False); sys.exit(3)
    idx = np.array([fereastra(k) for k in range(pas * a.lot, (pas + 1) * a.lot)])
    x = ferestre[torch.from_numpy(idx)]
    for g in opt.param_groups:
        g["lr"] = rata(pas)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    sum_loss += loss.item(); n_loss += 1
    pas += 1
    if notam(pas) or pas == CAPAT:
        noteaza()
if a.lucrare == "trunchi":
    salveaza(pct_trunchi)
elif a.lucrare == "racire":
    salveaza(pct_racit(ceti))
scrie(True)
if os.path.exists(stare_f):
    os.remove(stare_f)
