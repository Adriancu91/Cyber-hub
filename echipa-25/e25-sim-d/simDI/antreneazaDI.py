# e25-sim-d, SIM-DI: antrenează linia de bază 6 x 384 (forma comună, cod/model.py, neschimbat). Scris de noi.
#   python3 antreneazaDI.py --samanta 1 --date /home/claude/di-date --model /home/claude/di-modele/s1.pt --jurnal ../rezultate/simDI/antr-s1.json
# Rețeta: lot 32 x 128, 4.000 de pași, AdamW (0,9 / 0,95, wd 0,1), lr 1e-3, încălzire 200 de pași, apoi cosinus până la 1e-4,
# tăierea normei la 1,0. Se poate relua de la ultimul punct salvat (la fiecare 250 de pași).
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cod"))
from model import Model, optimizator

p = argparse.ArgumentParser()
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--date", default="/home/claude/di-date")
p.add_argument("--model", required=True)
p.add_argument("--jurnal", required=True)
p.add_argument("--pasi", type=int, default=4000)
p.add_argument("--fire", type=int, default=1)
p.add_argument("--opreste_la", type=int, default=0, help="oprește după acest pas (pentru bucăți); 0 = până la capăt")
a = p.parse_args()
torch.set_num_threads(a.fire)
LOT, T, LR, LR_MIN, INC = 32, 128, 1e-3, 1e-4, 200

antr = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64)
reg = np.fromfile(os.path.join(a.date, "reglaj.bin"), dtype=np.uint16).astype(np.int64)
oct_reg = json.load(open(os.path.join(a.date, "manifestDI.json")))["felii"]["reglaj"]["octeti"]


def lr_la(pas):
    if pas < INC:
        return LR * (pas + 1) / INC
    x = (pas - INC) / max(1, a.pasi - INC)
    return LR_MIN + 0.5 * (LR - LR_MIN) * (1 + math.cos(math.pi * x))


torch.manual_seed(a.samanta)
m = Model(vocab=4096, d=384, straturi=6, capete=6, fereastra=T)
opt = optimizator(m, LR)
pas0, jur = 0, {"samanta": a.samanta, "parametri": sum(q.numel() for q in m.parameters()), "puncte": []}
if os.path.exists(a.model):
    st = torch.load(a.model)
    m.load_state_dict(st["m"]); opt.load_state_dict(st["opt"]); pas0 = st["pas"]
    torch.set_rng_state(st["rng"])
    if os.path.exists(a.jurnal):
        jur = json.load(open(a.jurnal))
gen = np.random.default_rng(1000 * a.samanta + pas0)


@torch.no_grad()
def nota_reglaj(n_fer=48):
    # o bucată fixă din reglaj (primele n_fer ferestre întregi), biți pe octet aproximați pe acea bucată
    m.eval()
    x = torch.from_numpy(reg[: n_fer * T + 1])
    xb, yb = x[:-1].view(n_fer, T), x[1:].view(n_fer, T)
    l = F.cross_entropy(m(xb).view(-1, 4096), yb.reshape(-1), reduction="sum").item()
    m.train()
    return l / math.log(2) / (oct_reg * (n_fer * T) / len(reg))


t0, ultim = time.time(), time.time()
sum_l, n_l = 0.0, 0
for pas in range(pas0, a.pasi):
    for g in opt.param_groups:
        g["lr"] = lr_la(pas)
    st_ = gen.integers(0, len(antr) - T - 1, LOT)
    xb = torch.from_numpy(np.stack([antr[s:s + T] for s in st_]))
    yb = torch.from_numpy(np.stack([antr[s + 1:s + T + 1] for s in st_]))
    loss = F.cross_entropy(m(xb).view(-1, 4096), yb.view(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0)
    opt.step()
    sum_l += loss.item(); n_l += 1
    if (pas + 1) % 250 == 0 or pas + 1 == a.pasi:
        jur["puncte"].append({"pas": pas + 1, "pierdere_antr": round(sum_l / n_l, 4), "bpo_reglaj_bucata": round(nota_reglaj(), 4),
                              "s_pe_pas": round((time.time() - ultim) / n_l, 3)})
        sum_l, n_l, ultim = 0.0, 0, time.time()
        torch.save({"m": m.state_dict(), "opt": opt.state_dict(), "pas": pas + 1, "rng": torch.get_rng_state()}, a.model + ".tmp")
        os.replace(a.model + ".tmp", a.model)
        os.makedirs(os.path.dirname(os.path.abspath(a.jurnal)), exist_ok=True)
        json.dump(jur, open(a.jurnal, "w"), indent=1)
        print(jur["puncte"][-1], flush=True)
        if a.opreste_la and pas + 1 >= a.opreste_la:
            break
