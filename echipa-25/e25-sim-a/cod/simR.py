# e25-sim-a, SIM-R: proba repetării. SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
# Toate brațele văd același număr de simboluri (același număr de pași, același lot), dar pe text
# unic mai lung sau mai scurt: P treceri prin primele 1/P din textul de antrenare.
#   python3 simR.py --brat b-s1 --treceri 4 --samanta 1 --iesire ../rezultate/simR/b-s1.json \
#                   --stare /home/claude/sim-date/R-b-s1.pt
# Brațul „d” (al patrulea, pentru formulă): --treceri 1 --parte 0.63 --pasi-parte 0.63.
# Textul e tăiat în ferestre fixe, fără suprapunere, de 129 de simboluri; la fiecare trecere
# ferestrele brațului se amestecă din nou (amestecarea depinde doar de sămânță și de trecere).
# Programul lr: încălzire 100 de pași, apoi cosinus până la 10 % la ultimul pas al brațului.
# Rulează cel mult --max-sec secunde, salvează starea și iese cu codul 3; pornit din nou, continuă.
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True)
p.add_argument("--treceri", type=int, required=True)
p.add_argument("--parte", type=float, default=0.0, help="partea din text (implicit 1/treceri)")
p.add_argument("--pasi-parte", type=float, default=1.0, help="partea din pașii întregi (brațul d: 0.63)")
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--evaluari", type=int, default=250)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--antr", default="antr24.bin")
p.add_argument("--iesire", required=True)
p.add_argument("--stare", required=True)
p.add_argument("--max-sec", type=float, default=1150)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER = 128
L = FER + 1
antr = np.fromfile(os.path.join(a.date, a.antr), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)

W = antr.size // L                       # ferestrele întregului text (S = W * 129 simboluri)
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
PASI_PLIN = W // a.lot                   # pașii unei treceri prin tot textul = bugetul comun
parte = a.parte if a.parte > 0 else 1.0 / a.treceri
U = int(W * parte)                       # ferestrele brațului: primele U (prefix, deci încuibate)
PASI = int(round(PASI_PLIN * a.pasi_parte))

# proba nevăzută: aceleași 640 de ferestre ca în SIM-1/2/2b
NPROBA = 640
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
# textul propriu al brațului: 640 de ferestre fixe din cele U (aceleași pentru ambele semințe)
alese = np.random.default_rng(1234).choice(U, size=min(NPROBA, U), replace=False)
X_a = ferestre[torch.from_numpy(np.sort(alese))]
oct_a = lung_oct[X_a[:, 1:]].sum().item()


def ordinea(trecere):
    return np.random.default_rng([a.samanta, trecere]).permutation(U)


def lr_la(pas):
    if pas < a.incalzire:
        return a.lr * (pas + 1) / a.incalzire
    f = (pas - a.incalzire) / max(1, PASI - a.incalzire)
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
    h = bpb(model, X_p, oct_p)
    t = bpb(model, X_a, oct_a)
    istoric.append({"pas": pas, "treceri_facute": round(pas * a.lot / U, 3), "bpb_proba": h,
                    "bpb_text_propriu": t, "diferenta": h - t, "lr": lr_la(max(0, pas - 1)),
                    "sec": round(sec_total + time.time() - t0, 1)})
    print(json.dumps(istoric[-1]), flush=True)


def scrie_rezultat(gata):
    rez = {"brat": a.brat, "treceri": a.treceri, "parte_text": parte, "ferestre_brat": U,
           "simboluri_unice": U * L, "ferestre_tot": W, "pasi": PASI, "pasi_plin": PASI_PLIN,
           "simboluri_vazute": PASI * a.lot * L, "lot": a.lot, "lr": a.lr, "samanta": a.samanta,
           "gata": gata, "istoric": istoric, "fire": a.fire,
           "sec_total": round(sec_total + time.time() - t0, 1)}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


t0 = time.time()
if not istoric:
    noteaza()
trecere = pas * a.lot // U
ord_ = ordinea(trecere)
while pas < PASI:
    if time.time() - t0 > a.max_sec:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_torch": torch.get_rng_state(),
                    "pas": pas, "istoric": istoric, "sec_total": sec_total + time.time() - t0}, a.stare)
        scrie_rezultat(False)
        sys.exit(3)
    # lotul: următoarele a.lot ferestre din fluxul de treceri (o trecere = o amestecare a celor U)
    idx = []
    for k in range(pas * a.lot, (pas + 1) * a.lot):
        tr, poz = divmod(k, U)
        if tr != trecere:
            trecere, ord_ = tr, ordinea(tr)
        idx.append(ord_[poz])
    x = ferestre[torch.from_numpy(np.array(idx))]
    for g in opt.param_groups:
        g["lr"] = lr_la(pas)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    pas += 1
    if pas % a.evaluari == 0 or pas == PASI:
        noteaza()

scrie_rezultat(True)
# modelul final rămâne (în afara hub-ului), pentru notarea pe ferestrele comune (cod/comunR.py)
torch.save(model.state_dict(), a.stare.replace(".pt", "-final.pt"))
if os.path.exists(a.stare):
    os.remove(a.stare)
