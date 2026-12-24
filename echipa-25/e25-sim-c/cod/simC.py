# e25-sim-c, SIM-C „ordinea treptelor” (nota centrului din 24 dec 2026, 20:40). SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
# Montajul și pragul: ../simC/PREDICTIE.md. Mașina: model.py / bpe.py din e25-sim-a, neschimbate. Text: antr.bin din aduce.py (8 MB).
#   A : cele 16T ferestre amestecate (ca azi).
#   B : aceleași ferestre, sortate după greutate (media lui -log2 p(simbol), p = frecvența în tot textul de antrenare),
#       3 trepte egale (ușor, mediu, greu), fiecare amestecată în ea.
#   C : = B, apoi 20 % din locurile treptei 2 schimbate cu locuri întâmplătoare din treapta 1, și 20 % din locurile treptei 3
#       schimbate cu locuri din treptele 1-2 (aceleași ferestre, o singură dată).
#   python3 simC.py --brat A --samanta 1 --iesire ../rezultate/simC/A-s1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["A", "B", "C"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--T", type=int, default=1200)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--evaluari", type=int, default=100)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--iesire", required=True)
p.add_argument("--max-sec", type=float, default=1150)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER = 128
L = FER + 1
T, s = a.T, a.samanta
antr = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
W = antr.size // L
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
N = T * a.lot
assert N <= W, "nu ajung ferestrele"

# aceleași N ferestre la toate brațele unei semințe
alese = np.random.default_rng([s, 7]).permutation(W)[:N]

# greutatea: media lui -log2 p(simbol), p din tot textul de antrenare
frecv = np.bincount(antr, minlength=4096).astype(np.float64)
surpriza = -np.log2(np.maximum(frecv, 1) / frecv.sum())
greutate = surpriza[antr[:W * L].reshape(W, L)].mean(axis=1)

rng = np.random.default_rng([s, 13])
if a.brat == "A":
    ordine = alese.copy()
else:
    sortat = alese[np.argsort(greutate[alese], kind="stable")]
    trepte = [sortat[i * N // 3:(i + 1) * N // 3].copy() for i in range(3)]
    for t_ in trepte:
        rng.shuffle(t_)
    ordine = np.concatenate(trepte)
    if a.brat == "C":
        n3 = N // 3
        for j in (1, 2):
            locuri = rng.choice(np.arange(j * n3, (j + 1) * n3), size=int(round(0.2 * n3)), replace=False)
            for loc in locuri:
                alt = rng.integers(0, j * n3)
                ordine[loc], ordine[alt] = ordine[alt], ordine[loc]
assert np.array_equal(np.sort(ordine), np.sort(alese)), "brațele trebuie să aibă aceleași ferestre"
# greutatea medie pe fiecare treime a nopții (ca să se vadă ordinea)
g_treimi = [float(greutate[ordine[i * N // 3:(i + 1) * N // 3]].mean()) for i in range(3)]

NPROBA = 640
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()

INC = int(round(0.05 * T))
S_WSD = int(round(0.75 * T))


def lr_la(i):
    if i < INC:
        return a.lr * (i + 1) / INC
    if i < S_WSD:
        return a.lr
    return a.lr * (1 - (i - S_WSD) / (T - S_WSD))


@torch.no_grad()
def bpb(model):
    model.eval()
    tot = 0.0
    for k in range(0, NPROBA, 64):
        x = X_p[k:k + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


f_stare = os.path.join(a.date, f"C-stare-{a.brat}-s{s}.pt")
torch.manual_seed(s)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
pas, istoric, sec_total, pierderi = 0, [], 0.0, []
if os.path.exists(f_stare):
    st = torch.load(f_stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    pas, istoric, sec_total, pierderi = st["pas"], st["istoric"], st["sec_total"], st["pierderi"]
t0 = time.time()


def noteaza():
    r = {"pas": pas, "bpb_proba": bpb(model), "lr": lr_la(max(0, pas - 1)),
         "pierdere_antr_ultimii_50": float(np.mean(pierderi[-50:])) if pierderi else None,
         "sec": round(sec_total + time.time() - t0, 1)}
    istoric.append(r)
    print(json.dumps(r), flush=True)


def scrie_rezultat(gata):
    rez = {"brat": a.brat, "samanta": s, "T": T, "lot": a.lot, "lr_varf": a.lr, "incalzire": INC, "inceput_racire": S_WSD,
           "ferestre": N, "ferestre_tot": W, "greutate_medie_pe_treimi": g_treimi,
           "gata": gata, "nota_finala": istoric[-1]["bpb_proba"] if gata else None, "istoric": istoric,
           "pierdere_pe_25": [round(float(np.mean(pierderi[k:k + 25])), 4) for k in range(0, len(pierderi), 25)],
           "sec_total": round(sec_total + time.time() - t0, 1), "fire": a.fire}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


if not istoric:
    noteaza()
while pas < T:
    if time.time() - t0 > a.max_sec:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": pas, "istoric": istoric,
                    "sec_total": sec_total + time.time() - t0, "pierderi": pierderi}, f_stare)
        scrie_rezultat(False)
        sys.exit(3)
    x = ferestre[torch.from_numpy(ordine[pas * a.lot:(pas + 1) * a.lot])]
    for g in opt.param_groups:
        g["lr"] = lr_la(pas)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    pierderi.append(loss.item())
    pas += 1
    if pas % a.evaluari == 0 or pas == T:
        noteaza()
scrie_rezultat(True)
if os.path.exists(f_stare):
    os.remove(f_stare)
