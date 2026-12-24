# e25-sim-a: SIM-1b (harta greutății pe modelul aplatizat). SIMULARE pe procesor, model mic. Scris de noi.
# Un braț pornește din punctul aplatizat al lui SIM-2b (plat1b.pt, refăcut identic) și merge pe bucăți:
#   python3 sim1b.py --tip B0|H1|H2 --porneste plat1b.pt|X.pt --buget 3000 --pana-la 1500 [--samanta-noua 2] \
#                    --salveaza X.pt --iesire X.json
# Axa de buget = pași-echivalenți (calc), numărați de la punctul aplatizat: un pas de antrenare = 1;
# o măsurare a hărții = 2.000 de ferestre × 1/3 de pas = 2000 / (3 × lot) pași, scăzuți din buget (ca la SIM-1).
# B0 = exact brațul S din sim2b.py (aceeași alegere a ferestrelor, lr constant); harta = exact regula din
# antreneaza.py (SIM-1): 2.000 de bucăți, o fereastră pe bucată, 80 % după pierdere + 20 % la întâmplare,
# refăcută la fiecare 500 de pași de antrenare. H1: harta de la pasul 0 al brațului; H2: din a doua jumătate.
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--tip", required=True, choices=["B0", "H1", "H2"])
p.add_argument("--porneste", required=True)
p.add_argument("--buget", type=float, default=3000)
p.add_argument("--pana-la", type=float, default=1e9, help="bucata se oprește la acest calc (≤ buget)")
p.add_argument("--samanta-noua", type=int, default=0)
p.add_argument("--salveaza", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--evaluari", type=float, default=150)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER, NPROBA, BUCATI, LA_FIECARE, LA_INTAMPLARE = 128, 640, 2000, 500, 0.20
COST_HARTA = BUCATI / (3 * a.lot)

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()
marg = torch.linspace(0, N, BUCATI + 1).long()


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


@torch.no_grad()
def masoara_harta(model, gen):
    model.eval()
    starts = []
    for b in range(BUCATI):
        lo, hi = marg[b].item(), min(marg[b + 1].item(), N - FER - 1)
        starts.append(int(gen.integers(lo, max(lo + 1, hi))))
    st = torch.tensor(starts)
    pierd = torch.empty(BUCATI)
    for i in range(0, BUCATI, 64):
        x = torch.stack([antr[s:s + FER + 1] for s in st[i:i + 64]])
        y = model(x[:, :-1])
        l = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="none")
        pierd[i:i + 64] = l.view(x.size(0), -1).mean(1)
    model.train()
    return pierd


def lot(gen, harta):
    if harta is None:
        s = gen.integers(0, N - FER - 1, size=a.lot)
    else:
        b = gen.choice(BUCATI, size=a.lot, p=harta)
        lo = marg[b].numpy(); hi = np.minimum(marg[b + 1].numpy(), N - FER - 1)
        s = lo + (gen.random(a.lot) * np.maximum(hi - lo, 1)).astype(np.int64)
    return torch.stack([antr[int(i):int(i) + FER + 1] for i in s])


st = torch.load(a.porneste, weights_only=False)
model = Model(straturi=st["straturi"]); model.load_state_dict(st["model"])
opt = optimizator(model, a.lr); opt.load_state_dict(st["opt"])
gen = np.random.default_rng(0); gen.bit_generator.state = st["rng_np"]
if "brat1b" not in st:  # pornire din punctul aplatizat
    if a.samanta_noua:
        gen = np.random.default_rng(a.samanta_noua)
    b = {"tip": a.tip, "P0": st["pas"], "k": 0, "calc": 0.0, "samanta_noua": a.samanta_noua, "buget": a.buget,
         "harti": [], "pierderi_harti": [], "istoric": [{"k": 0, "calc": 0.0, "bpb": nota(model)}]}
    harta = None
else:
    b = st["brat1b"]
    harta = st.get("harta")
    if b["tip"] != a.tip:  # H2 pornește din starea lui B0-s1 de la jumătatea bugetului
        b = dict(b, tip=a.tip, pornit_din=b["tip"] + "@" + str(b["k"]))
b["buget"] = a.buget


def harta_activa():
    return a.tip == "H1" or (a.tip == "H2" and b["calc"] >= a.buget / 2 - 1e-9)


t0 = time.time()
urm = (math.floor(b["calc"] / a.evaluari + 1e-9) + 1) * a.evaluari
suma, n = 0.0, 0
oprire = min(a.pana_la, a.buget)
while b["calc"] < oprire - 1e-9:
    k = b["k"]
    if harta_activa() and k % LA_FIECARE == 0 and (not b["harti"] or b["harti"][-1]["k"] != k):
        pierd = masoara_harta(model, gen)
        pr = pierd / pierd.sum()
        h = ((1 - LA_INTAMPLARE) * pr + LA_INTAMPLARE / BUCATI).double().numpy()
        harta = (h / h.sum()).tolist()
        b["calc"] += COST_HARTA
        b["harti"].append({"k": k, "calc": round(b["calc"], 2), "pierdere_min": pierd.min().item(),
                           "pierdere_med": pierd.mean().item(), "pierdere_max": pierd.max().item(),
                           "p_max_pe_p_min": float(max(harta) / min(harta))})
        b["pierderi_harti"].append([round(v, 3) for v in pierd.tolist()])
        print(json.dumps(b["harti"][-1]), flush=True)
        if b["calc"] >= a.buget - 1e-9:
            break
    for g in opt.param_groups:
        g["lr"] = a.lr
    x = lot(gen, None if harta is None else np.array(harta))
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    b["k"] += 1; b["calc"] += 1; suma += loss.item(); n += 1
    grila = b["calc"] >= urm - 1e-9 or b["calc"] >= a.buget - 1e-9
    if grila or b["k"] % 250 == 0:  # grila = notele pe axa de buget; restul (k % 250) doar pentru refacerea lui S-s1
        b["istoric"].append({"k": b["k"], "calc": round(b["calc"], 2), "bpb": nota(model), "grila": grila,
                             "pierdere_lot_medie": suma / n, "sec": round(time.time() - t0, 1)})
        suma, n = 0.0, 0
        print(json.dumps(b["istoric"][-1]), flush=True)
        while urm <= b["calc"] + 1e-9:
            urm += a.evaluari

stare = {"model": model.state_dict(), "opt": opt.state_dict(), "rng_np": gen.bit_generator.state,
         "straturi": len(model.blocuri), "pas": b["P0"] + b["k"], "brat1b": b, "harta": harta}
tmp = a.salveaza + ".tmp"
torch.save(stare, tmp); os.replace(tmp, a.salveaza)
json.dump({"lot": a.lot, "lr": a.lr, "cost_harta": COST_HARTA, **b}, open(a.iesire, "w"))
