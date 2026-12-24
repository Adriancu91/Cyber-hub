# e25-sim-a, SIM-R2: felia repetată. SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
# Fluxul de ferestre (pași x lot) e făcut dinainte: 10 % din poziții vin din „felie” (Tatoeba, conversație),
# repetată de P ori (felia = primele 6.080 / P ferestre din tato_antr), restul de 90 % din Wikipedia, o singură
# trecere prin primele ferestre. Brațul a: fără felie, tot Wikipedia proaspătă (exact fluxul lui SIM-R a).
#   python3 simR2.py --brat f16-s1 --felie-treceri 16 --samanta 1 --iesire ../rezultate/simR2/f16-s1.json \
#                    --stare /home/claude/sim-date/R2-f16-s1.pt          [--tarziu  = felia doar în ultima treime]
#   [--mascat = diagnostic: aceleași poziții, dar ferestrele feliei nu intră în pierdere: doar „10 % mai puțin Wikipedia”]
# Pozițiile feliei sunt împrăștiate uniform (fără grămezi) în tot fluxul sau, cu --tarziu, în ultima treime.
# Programul lr: ca la SIM-R (încălzire 100, cosinus până la 10 %). Rulează cel mult --max-sec, salvează, iese cu 3.
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True)
p.add_argument("--felie-treceri", type=int, default=0, help="0 = fără felie (brațul a)")
p.add_argument("--felie-parte", type=float, default=0.10)
p.add_argument("--tarziu", action="store_true")
p.add_argument("--mascat", action="store_true", help="diagnostic: pozițiile feliei nu intră în pierdere")
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--pasi", type=int, default=3800)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--evaluari", type=int, default=250)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--iesire", required=True)
p.add_argument("--stare", required=True)
p.add_argument("--max-sec", type=float, default=1150)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER = 128
L = FER + 1
NPROBA = 640


def ferestre_din(nume):
    x = np.fromfile(os.path.join(a.date, nume), dtype=np.uint16).astype(np.int64)
    n = x.size // L
    return torch.from_numpy(x[:n * L].reshape(n, L))


wiki = ferestre_din("antr24.bin")
tato = ferestre_din("tato_antr.bin")
W = wiki.size(0)
N = a.pasi * a.lot                                  # poziții în flux
F_ = int(round(N * a.felie_parte)) if a.felie_treceri > 0 else 0
U_f = F_ // a.felie_treceri if a.felie_treceri > 0 else 0
U_w = W if F_ == 0 else N - F_                      # brațul a: ca SIM-R (permutare peste tot textul)
assert U_f <= tato.size(0) and N - F_ <= U_w <= W

# care poziții sunt din felie: F_ poziții împrăștiate uniform în zona [z0, N)
e_felie = np.zeros(N, dtype=bool)
if F_:
    z0 = (2 * N) // 3 if a.tarziu else 0
    M = N - z0
    j = np.arange(M)
    e_felie[z0:] = ((j + 1) * F_) // M > (j * F_) // M
    assert e_felie.sum() == F_
# fluxul: (sursa, fereastra)
ord_w = np.random.default_rng([a.samanta, 0]).permutation(U_w)[:N - F_]
# SIM-R3 (24 dec): când F_ nu se împarte exact la treceri, ultimele F_ − treceri·U_f poziții vin dintr-o amestecare în plus
# (ex. f3: 3 × 2.026 = 6.078, plus 2); când se împarte exact, fluxul e identic cu cel de la SIM-R2.
_nt = -(-F_ // U_f) if F_ else 0
ord_f = (np.concatenate([np.random.default_rng([a.samanta, 1000 + t]).permutation(U_f)
                         for t in range(_nt)])[:F_] if F_ else np.zeros(0, dtype=np.int64))
flux_idx = np.zeros(N, dtype=np.int64)
flux_idx[~e_felie] = ord_w
flux_idx[e_felie] = ord_f

cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)


def set_(X):
    return X, lung_oct[X[:, 1:]].sum().item()


# notele: proba Wikipedia (aceleași 640 de ferestre ca la SIM-1/2/2b/R); proba feliei (Tatoeba nevăzut);
# textul feliei (primele 380 de ferestre din tato_antr = felia lui f16, comune tuturor brațelor);
# textul Wikipedia propriu (640 de ferestre fixe din cele U_w; la a, exact cele din SIM-R)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
SETURI = {
    "proba": set_(torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])),
    "proba_felie": set_(ferestre_din("tato_proba.bin")[:NPROBA]),
    "text_felie": set_(tato[:380]),
    "text_wiki": set_(wiki[torch.from_numpy(np.sort(np.random.default_rng(1234).choice(U_w, size=NPROBA, replace=False)))]),
}


def lr_la(pas):
    if pas < a.incalzire:
        return a.lr * (pas + 1) / a.incalzire
    f = (pas - a.incalzire) / max(1, a.pasi - a.incalzire)
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * min(1.0, f))))


@torch.no_grad()
def bpb(model, X, octeti):
    model.eval()
    tot = 0.0
    for i in range(0, X.size(0), 64):
        x = X[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / octeti


torch.manual_seed(a.samanta)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
pas, istoric, sec_total = 0, [], 0.0
if os.path.exists(a.stare):
    st = torch.load(a.stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    torch.set_rng_state(st["rng_torch"])
    pas, istoric, sec_total = st["pas"], st["istoric"], st["sec_total"]


def noteaza():
    n = {k: bpb(model, X, o) for k, (X, o) in SETURI.items()}
    k = pas * a.lot
    istoric.append({"pas": pas, "felie_vazuta": int(e_felie[:k].sum()),
                    "treceri_felie": round(e_felie[:k].sum() / U_f, 3) if U_f else 0.0,
                    "bpb_proba": n["proba"], "bpb_proba_felie": n["proba_felie"],
                    "bpb_text_felie": n["text_felie"], "bpb_text_wiki": n["text_wiki"],
                    "dif_felie": n["proba_felie"] - n["text_felie"], "dif_wiki": n["proba"] - n["text_wiki"],
                    "lr": lr_la(max(0, pas - 1)), "sec": round(sec_total + time.time() - t0, 1)})
    print(json.dumps(istoric[-1]), flush=True)


def scrie_rezultat(gata):
    rez = {"brat": a.brat, "felie_treceri": a.felie_treceri, "felie_parte": a.felie_parte, "tarziu": a.tarziu, "mascat": a.mascat,
           "ferestre_felie": U_f, "pozitii_felie": F_, "ferestre_wiki_folosite": N - F_, "ferestre_wiki_tot": W,
           "pasi": a.pasi, "lot": a.lot, "lr": a.lr, "samanta": a.samanta, "gata": gata, "istoric": istoric,
           "fire": a.fire, "sec_total": round(sec_total + time.time() - t0, 1)}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


t0 = time.time()
if not istoric:
    noteaza()
while pas < a.pasi:
    if time.time() - t0 > a.max_sec:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_torch": torch.get_rng_state(),
                    "pas": pas, "istoric": istoric, "sec_total": sec_total + time.time() - t0}, a.stare)
        scrie_rezultat(False)
        sys.exit(3)
    k0 = pas * a.lot
    sel = torch.from_numpy(flux_idx[k0:k0 + a.lot])
    din_f = torch.from_numpy(e_felie[k0:k0 + a.lot])
    x = torch.where(din_f[:, None], tato[sel.clamp(max=max(0, tato.size(0) - 1))], wiki[sel.clamp(max=W - 1)])
    for g in opt.param_groups:
        g["lr"] = lr_la(pas)
    y = model(x[:, :-1])
    if a.mascat:   # diagnostic: doar ferestrele Wikipedia din lot intră în pierdere (felia nu se învață deloc)
        loss = F.cross_entropy(y[~din_f].reshape(-1, y.size(-1)), x[~din_f, 1:].reshape(-1))
    else:
        loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    pas += 1
    if pas % a.evaluari == 0 or pas == a.pasi:
        noteaza()

scrie_rezultat(True)
if os.path.exists(a.stare):
    os.remove(a.stare)
