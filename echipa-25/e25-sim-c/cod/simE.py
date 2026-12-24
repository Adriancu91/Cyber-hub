# e25-sim-c, SIM-E: straturile sărite (fișa echipa-25/e25-cercetas/fise/E-straturi-sarite.md). SIMULARE pe procesor. Scris de noi.
# Model 8 x 256 (model.py din e25-sim-a, neschimbat; sărirea e făcută aici, în jurul blocurilor).
# TIMP EGAL: fiecare braț are același buget de secunde de antrenare (--sec); notarea nu intră în ceas.
# Rata urmează CEASUL (partea din buget trecută), nu pașii: încălzire 3 % din timp, apoi cosinus până la 10 % la capăt.
# Brațe: B0 (toate straturile, mereu); PLD: la pasul t, stratul i (1..L) se păstrează cu
#   p_i(t) = 1 - (i / L) * (1 - th(t)),  th(t) = (1 - TH) * exp(-g * t) + TH,  TH = 0,5,  g = 100 / pașii lui B0 (--pasi-b0).
# Un strat păstrat: x <- x + (bloc(x) - x) / p_i. Un strat sărit: x trece neschimbat, greutățile lui nu primesc gradient,
# iar AdamW nu le atinge în acel pas (gradientul lipsește). Tragerea la sorți: din sămânță și pas. La notare: toate straturile.
#   python3 simE.py --brat B0 --samanta 1 --sec 1080 --iesire ../rezultate/simE/B0-s1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["B0", "PLD"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--sec", type=float, required=True, help="bugetul de antrenare, secunde (fără notare)")
p.add_argument("--pasi-b0", type=int, default=0, help="pașii făcuți de B0 în buget (pentru g)")
p.add_argument("--theta", type=float, default=0.5)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--note", type=int, default=20, help="de câte ori se notează pe parcurs (la părți egale din timp)")
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--puncte", default="/home/claude/sim-date/E")
p.add_argument("--iesire", required=True)
p.add_argument("--max-sec", type=float, default=1150, help="ceasul real al unei bucăți")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
os.makedirs(a.puncte, exist_ok=True)
STRATURI = 8
L = 129
antr = np.fromfile(os.path.join(a.date, "antr24.bin"), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
W = antr.size // L
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
ordine = np.random.default_rng([a.samanta, 11]).permutation(W)   # aceeași ordine pentru B0 și PLD la aceeași sămânță
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(640)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()


def lr_la(frac):
    if frac < 0.03:
        return a.lr * max(frac, 1e-4) / 0.03
    f = min(1.0, (frac - 0.03) / 0.97)
    return a.lr * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * f)))


def pastrare(t):
    if a.brat == "B0":
        return [1.0] * STRATURI
    g = 100.0 / a.pasi_b0
    th = (1 - a.theta) * math.exp(-g * t) + a.theta
    return [1 - (i / STRATURI) * (1 - th) for i in range(1, STRATURI + 1)]


def inainte(model, idx, ps=None, gen=None):
    B, T = idx.shape
    x = model.tok(idx) + model.poz(torch.arange(T))
    calc = 0
    for i, b in enumerate(model.blocuri):
        if ps is None:
            x = b(x); calc += 1
        elif torch.rand((), generator=gen).item() < ps[i]:
            x = x + (b(x) - x) / ps[i]; calc += 1
    return model.ln_f(x) @ model.tok.weight.t(), calc


@torch.no_grad()
def bpb(model):
    model.eval()
    tot = 0.0
    for k in range(0, 640, 64):
        x = X_p[k:k + 64]
        y, _ = inainte(model, x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


s = a.samanta
f_stare = os.path.join(a.puncte, f"stare-{a.brat}-s{s}.pt")
torch.manual_seed(s)
model = Model(straturi=STRATURI)
opt = optimizator(model, a.lr)
gen = torch.Generator().manual_seed(1000 + s)
pas, istoric, sec_antr, pierderi, strat_calc = 0, [], 0.0, [], 0
if os.path.exists(f_stare):
    st = torch.load(f_stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"]); gen.set_state(st["gen"])
    pas, istoric, sec_antr, pierderi, strat_calc = st["pas"], st["istoric"], st["sec_antr"], st["pierderi"], st["strat_calc"]


def noteaza():
    r = {"pas": pas, "sec_antr": round(sec_antr, 1), "frac": round(sec_antr / a.sec, 4), "bpb_proba": bpb(model),
         "lr": lr_la(sec_antr / a.sec), "pastrare_medie": float(np.mean(pastrare(pas))),
         "straturi_calculate_medie": strat_calc / max(1, pas),
         "pierdere_antr_ultimii_50": float(np.mean(pierderi[-50:])) if pierderi else None}
    istoric.append(r)
    print(json.dumps(r), flush=True)


def scrie(gata):
    rez = {"brat": a.brat, "samanta": s, "straturi": STRATURI, "buget_sec": a.sec, "pasi": pas, "pasi_b0": a.pasi_b0,
           "theta": a.theta if a.brat == "PLD" else None, "lot": a.lot, "lr_varf": a.lr, "fire": a.fire,
           "gata": gata, "nota_finala": istoric[-1]["bpb_proba"] if gata else None, "istoric": istoric,
           "pierdere_pe_25": [round(float(np.mean(pierderi[k:k + 25])), 4) for k in range(0, len(pierderi), 25)]}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


t_bucata = time.time()
if not istoric:
    noteaza()
urm = len(istoric)                      # următoarea notare: la urm / note din timp
while sec_antr < a.sec:
    if time.time() - t_bucata > a.max_sec:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "gen": gen.get_state(), "pas": pas,
                    "istoric": istoric, "sec_antr": sec_antr, "pierderi": pierderi, "strat_calc": strat_calc}, f_stare)
        scrie(False)
        sys.exit(3)
    t0 = time.perf_counter()
    k0 = (pas * a.lot) % (W - a.lot)
    x = ferestre[torch.from_numpy(ordine[k0:k0 + a.lot])]
    for g in opt.param_groups:
        g["lr"] = lr_la(sec_antr / a.sec)
    y, c = inainte(model, x[:, :-1], pastrare(pas), gen)
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    pierderi.append(loss.item())
    strat_calc += c
    pas += 1
    sec_antr += time.perf_counter() - t0
    if sec_antr >= urm * a.sec / a.note:
        noteaza()
        urm += 1
if istoric[-1]["pas"] != pas:
    noteaza()
scrie(True)
if os.path.exists(f_stare):
    os.remove(f_stare)
