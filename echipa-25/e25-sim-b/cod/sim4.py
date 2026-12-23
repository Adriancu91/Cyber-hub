# e25-sim-b, SIM-4: „ieșirea ieftină”. La antrenare, pierderea se calculează doar pe o mulțime mică
# de rânduri ale ieșirii (candidați); nota se dă mereu cu ieșirea întreagă (biți pe octet, proba nevăzută).
#   F  : ieșirea întreagă (4.096 de rânduri)
#   C1 : ținta + primele 64 din tabelul numărat (istoria ≤ 3) + 256 la întâmplare (aceleași în tot lotul)
#   C2 : ținta + 320 la întâmplare (martor)
#   C1k: ca C1, plus corectura simplă pentru eșantion: logiții celor 256 luați la întâmplare primesc
#        + log((4096 - 65) / 256), adică fiecare ține locul mai multor rânduri necalculate
#        (braț de diagnostic, adăugat după ce C1 a picat; fără prag)
#   python3 sim4.py --brat C1 --samanta 1 --pasi 1200 --date /home/claude/simb-date --iesire ../rezultate/sim4
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F_
from model import Model, optimizator
from tabel import Tabel

ap = argparse.ArgumentParser()
ap.add_argument("--brat", required=True, choices=["F", "C1", "C2", "C1k"])
ap.add_argument("--samanta", type=int, default=1)
ap.add_argument("--pasi", type=int, default=1200)
ap.add_argument("--lot", type=int, default=16)
ap.add_argument("--lr", type=float, default=1e-3)
ap.add_argument("--date", default="/home/claude/simb-date")
ap.add_argument("--iesire", default="../rezultate/sim4")
ap.add_argument("--proba_scurta", type=int, default=0, help="doar pentru încercarea vitezei")
a = ap.parse_args()

torch.manual_seed(a.samanta)
rng = np.random.default_rng(a.samanta)
T, V = 128, 4096
antr = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64)
proba = np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64)
contopiri = json.load(open(os.path.join(a.date, "contopiri.json")))
lung = [1] * 256
for x, y in contopiri:
    lung.append(lung[x] + lung[y])
lung = np.array(lung)

t0 = time.time()
tabel = Tabel(antr, H=3, K=64) if a.brat in ("C1", "C1k") else None
t_tabel = time.time() - t0

model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=T)
opt = optimizator(model, a.lr)


def lr_la(p):
    if p < 100:
        return a.lr * (p + 1) / 100
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * (p - 100) / max(1, a.pasi - 100))))


def corp(x):
    B, T_ = x.shape
    h = model.tok(x) + model.poz(torch.arange(T_))
    for b in model.blocuri:
        h = b(h)
    return model.ln_f(h)


def pierdere(x, y):
    h = corp(x).reshape(-1, model.d)
    tg = y.reshape(-1)
    E = model.tok.weight
    if a.brat == "F":
        return F_.cross_entropy(h @ E.t(), tg), V
    N = tg.shape[0]
    if a.brat in ("C1", "C1k"):
        cand = torch.cat([tabel.candidati(rr) for rr in x.numpy()], 0)               # [N, 64]
        poz = torch.cat([tg[:, None], cand], 1)                                      # [N, 65]
        nr_rnd = 256
    else:
        cand = None
        poz = tg[:, None]
        nr_rnd = 320
    lp = torch.bmm(E[poz], h[:, :, None]).squeeze(2)                                 # [N, 1+64]
    if cand is not None:
        m = torch.cat([torch.zeros(N, 1, dtype=torch.bool), cand == tg[:, None]], 1)
        lp = lp.masked_fill(m, float("-inf"))
    rnd = torch.randperm(V)[:nr_rnd]
    lr_ = h @ E[rnd].t()                                                             # [N, nr_rnd]
    dubla = rnd[None, :] == tg[:, None]
    if cand is not None:
        mem = torch.zeros(N, V, dtype=torch.bool)
        mem.scatter_(1, cand, True)
        dubla |= mem[:, rnd]
    if a.brat == "C1k":
        lr_ = lr_ + math.log((V - 65) / nr_rnd)
    lr_ = lr_.masked_fill(dubla, float("-inf"))
    logits = torch.cat([lp, lr_], 1)
    return F_.cross_entropy(logits, torch.zeros(N, dtype=torch.int64)), poz.shape[1] + nr_rnd


@torch.no_grad()
def nota(n_fer=None):
    model.eval()
    nf = len(proba) // (T + 1) if n_fer is None else n_fer
    nats, octeti = 0.0, 0
    for i in range(0, nf, 32):
        j = np.arange(i, min(nf, i + 32))
        st = j[:, None] * (T + 1) + np.arange(T + 1)[None, :]
        w = torch.from_numpy(proba[st])
        lg = corp(w[:, :-1]) @ model.tok.weight.t()
        nats += F_.cross_entropy(lg.reshape(-1, V), w[:, 1:].reshape(-1), reduction="sum").item()
        octeti += int(lung[proba[st[:, 1:]]].sum())
    model.train()
    return nats / math.log(2) / octeti


def acoperire(n=20000):
    """cât de des e ținta printre cei 64 din tabel, pe proba nevăzută (doar pentru C1)"""
    c = tabel.candidati(proba[:n]).numpy()
    return float((c[:-1] == proba[1:n][:, None]).any(1).mean())


istoric, randuri, t1 = [], [], time.time()
pasi = a.proba_scurta or a.pasi
for p in range(pasi):
    for g in opt.param_groups:
        g["lr"] = lr_la(p)
    st = rng.integers(0, len(antr) - T - 1, a.lot)
    w = torch.from_numpy(antr[st[:, None] + np.arange(T + 1)[None, :]])
    loss, r = pierdere(w[:, :-1], w[:, 1:])
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    randuri.append(r)
    if (p + 1) % 100 == 0:
        istoric.append({"pas": p + 1, "pierdere_antr": round(loss.item(), 4), "sec": round(time.time() - t1, 1)})
        print(istoric[-1], flush=True)
    if (p + 1) == pasi // 2 and not a.proba_scurta:
        istoric.append({"pas": p + 1, "bpo_proba": round(nota(), 4)})
        print(istoric[-1], flush=True)
t_antr = time.time() - t1
if a.proba_scurta:
    print("sec/pas", t_antr / pasi, "tabel sec", t_tabel)
    raise SystemExit
bpo = nota()
rez = {"proba": "SIM-4", "brat": a.brat, "samanta": a.samanta, "pasi": a.pasi, "lot": a.lot, "fereastra": T,
       "model": "4x256, vocab 4096, cap legat", "lr": a.lr,
       "bpo_proba_iesire_intreaga": round(bpo, 4),
       "randuri_iesire_pe_pozitie": int(np.mean(randuri)), "fractie_randuri": round(float(np.mean(randuri)) / V, 4),
       "sec_antrenare": round(t_antr, 1), "sec_tabel": round(t_tabel, 1),
       "istoric": istoric}
if tabel is not None:
    rez["tabel_octeti"] = tabel.octeti()
    rez["acoperire_tinta_in_top64_proba"] = round(acoperire(), 4)
os.makedirs(a.iesire, exist_ok=True)
with open(os.path.join(a.iesire, "%s-s%d.json" % (a.brat, a.samanta)), "w") as f:
    json.dump(rez, f, ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in rez.items() if k != "istoric"}, ensure_ascii=False))
