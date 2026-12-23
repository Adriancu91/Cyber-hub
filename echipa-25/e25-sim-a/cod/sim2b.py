# e25-sim-a: SIM-2b (regimul saturat). SIMULARE pe procesor, model mic. Scris de noi.
#   Aplatizarea (pe bucăți, cu stare salvată):
#     python3 sim2b.py aplatizeaza --pana-la 4000 [--porneste st.pt] --salveaza st.pt --iesire F.json
#   Un braț de la punctul aplatizat (sau continuarea lui):
#     python3 sim2b.py brat --tip S|Ga|Gb [--samanta-noua 2] --porneste plat.pt --pasi 3000 --salveaza st.pt --iesire X.json
# Aceleași date, aceeași notă și aceeași alegere a ferestrelor ca antreneaza.py (SIM-1/SIM-2).
import argparse, copy, json, math, os, time
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("mod", choices=["aplatizeaza", "brat"])
p.add_argument("--tip", default="S")
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--samanta-noua", type=int, default=0, help="repornește alegerea ferestrelor (S-s2)")
p.add_argument("--pana-la", type=int, default=4000, help="aplatizare: pasul total până la care merge bucata")
p.add_argument("--pasi", type=int, default=3000, help="braț: pașii brațului (de la punctul aplatizat), total")
p.add_argument("--porneste", default="")
p.add_argument("--salveaza", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER, NPROBA, LA = 128, 640, 250
PUNCTE_SALT = (10, 25, 50, 100)

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()


@torch.no_grad()
def nota(model):
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


def lot(gen):
    s = gen.integers(0, N - FER - 1, size=a.lot)
    return torch.stack([antr[int(i):int(i) + FER + 1] for i in s])


def spread(model):
    """4 -> 6 straturi: după blocul 2 și blocul 4 (numărând de la 1) vine copia lui, cu ieșirile la zero."""
    nou = []
    for i, b in enumerate(model.blocuri):
        nou.append(b)
        if i in (1, 3):
            c = copy.deepcopy(b)
            c.fa_transparent()
            nou.append(c)
    model.blocuri = nn.ModuleList(nou)


def salveaza(model, opt, gen, extra):
    st = {"model": model.state_dict(), "opt": opt.state_dict(), "rng_np": gen.bit_generator.state,
          "straturi": len(model.blocuri)}
    st.update(extra)
    tmp = a.salveaza + ".tmp"
    torch.save(st, tmp)
    os.replace(tmp, a.salveaza)


def incarca(cale):
    st = torch.load(cale, weights_only=False)
    model = Model(straturi=st["straturi"]); model.load_state_dict(st["model"])
    opt = optimizator(model, a.lr); opt.load_state_dict(st["opt"])
    gen = np.random.default_rng(0); gen.bit_generator.state = st["rng_np"]
    return st, model, opt, gen


def pas_antrenare(model, opt, gen, lr):
    for g in opt.param_groups:
        g["lr"] = lr
    x = lot(gen)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    gn = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0).item()
    opt.step()
    return loss.item(), gn


def plat(ist, P):
    """Regula scrisă dinainte: media notelor (P-500, P-250, P) față de media celor 3 din jurul lui 0,8P."""
    d = {h["pas"]: h["bpb"] for h in ist}
    if P < 5000 or P % LA:
        return None
    c = int(round(0.8 * P / LA)) * LA
    try:
        acum = sum(d[q] for q in (P - 500, P - 250, P)) / 3
        atunci = sum(d[q] for q in (c - LA, c, c + LA)) / 3
    except KeyError:
        return None
    return {"pas": P, "centru_08": c, "media_acum": acum, "media_08": atunci, "castig": atunci - acum,
            "aplatizat": (atunci - acum) < 0.005}


t0 = time.time()
if a.mod == "aplatizeaza":
    if a.porneste:
        st, model, opt, gen = incarca(a.porneste)
        pas, ist, verif = st["pas"], st["istoric"], st["verificari"]
    else:
        torch.manual_seed(a.samanta)
        gen = np.random.default_rng(a.samanta)
        model = Model(straturi=4); opt = optimizator(model, a.lr)
        pas, verif = 0, []
        ist = [{"pas": 0, "bpb": nota(model)}]
    suma, n, gmax = 0.0, 0, 0.0
    gata = any(v["aplatizat"] for v in verif)
    while pas < a.pana_la and not gata:
        loss, gn = pas_antrenare(model, opt, gen, a.lr * min(1.0, (pas + 1) / a.incalzire))
        pas += 1; suma += loss; n += 1; gmax = max(gmax, gn)
        if pas % LA == 0:
            ist.append({"pas": pas, "bpb": nota(model), "pierdere_lot_medie": suma / n, "grad_max": gmax,
                        "sec": round(time.time() - t0, 1)})
            suma, n, gmax = 0.0, 0, 0.0
            print(json.dumps(ist[-1]), flush=True)
            v = plat(ist, pas)
            if v:
                verif.append(v)
                gata = v["aplatizat"]
    salveaza(model, opt, gen, {"pas": pas, "istoric": ist, "verificari": verif})
    json.dump({"mod": "aplatizeaza", "samanta": a.samanta, "lot": a.lot, "lr": a.lr, "pas": pas,
               "aplatizat": gata, "verificari": verif, "istoric": ist}, open(a.iesire, "w"), indent=1)

else:
    st, model, opt, gen = incarca(a.porneste)
    if "brat" not in st:  # pornire de la punctul aplatizat
        P0 = st["pas"]
        if a.samanta_noua:
            gen = np.random.default_rng(a.samanta_noua)
        b = {"tip": a.tip, "P0": P0, "k": 0, "samanta_noua": a.samanta_noua,
             "istoric": [{"k": 0, "bpb": nota(model)}]}
        if a.tip in ("Ga", "Gb"):
            inainte = b["istoric"][0]["bpb"]
            vechi = opt
            spread(model)
            opt = optimizator(model, a.lr)
            if a.tip == "Ga":
                for q in model.parameters():
                    if q in vechi.state:
                        opt.state[q] = vechi.state[q]
                    else:
                        opt.state[q] = {"step": torch.tensor(float(P0)), "exp_avg": torch.zeros_like(q),
                                        "exp_avg_sq": torch.zeros_like(q)}
            dupa = nota(model)
            b["marire"] = {"inainte": inainte, "dupa": dupa, "diferenta": dupa - inainte,
                           "straturi": len(model.blocuri)}
            print(json.dumps(b["marire"]), flush=True)
            if abs(dupa - inainte) > 0.002:
                raise SystemExit("GRESEALA: marirea schimba nota cu peste 0,002; proba se opreste")
    else:
        b = st["brat"]
    suma, n, gmax = 0.0, 0, 0.0
    while b["k"] < a.pasi:
        k = b["k"]
        lr = a.lr * min(1.0, (k + 1) / a.incalzire) if a.tip == "Gb" else a.lr
        loss, gn = pas_antrenare(model, opt, gen, lr)
        b["k"] = k = k + 1; suma += loss; n += 1; gmax = max(gmax, gn)
        if k % LA == 0 or k in PUNCTE_SALT or k == a.pasi:
            b["istoric"].append({"k": k, "bpb": nota(model), "pierdere_lot_medie": suma / n, "grad_max": gmax,
                                 "sec": round(time.time() - t0, 1)})
            suma, n, gmax = 0.0, 0, 0.0
            print(json.dumps(b["istoric"][-1]), flush=True)
    salveaza(model, opt, gen, {"brat": b, "pas": b["P0"] + b["k"]})
    json.dump({"mod": "brat", "lot": a.lot, "lr": a.lr, "straturi": len(model.blocuri), **b},
              open(a.iesire, "w"), indent=1)
