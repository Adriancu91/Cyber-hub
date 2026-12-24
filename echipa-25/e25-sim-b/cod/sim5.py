# e25-sim-b, SIM-5: felurile de mărire 4 -> 8 straturi la același buget. SIMULARE pe procesor, model mic.
# Scris de noi. Bucla de antrenare urmează pas cu pas rețeta lui e25-sim-a (cod/antreneaza.py: același lot,
# aceeași alegere a ferestrelor, aceeași notă), ca S4 să refacă B0-s1 al lor.
#   python3 sim5.py --brat S4 --pasi 3000 --straturi 4 --salveaza-la 300 --salveaza baza.pt --iesire S4.json
#   python3 sim5.py --brat L8 --samanta 1 --pasi 1675 --straturi 8 --iesire L8-s1.json
#   python3 sim5.py --brat Gz|Gs|Gsr --porneste baza.pt --pasi 1507 --iesire G.json   (pași DUPĂ mărire)
import argparse, copy, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, Bloc, optimizator

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi", type=int, required=True)
p.add_argument("--straturi", type=int, default=4)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--phi", type=int, default=150)
p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--porneste", default="")
p.add_argument("--salveaza-la", type=int, default=-1)
p.add_argument("--salveaza", default="")
p.add_argument("--evaluari", type=int, default=100)
p.add_argument("--note_la", default="", help="(SIM-5 v2) pași în plus la care se dă nota, ex. 3500,4000")
p.add_argument("--iesire", required=True)
a = p.parse_args()
torch.set_num_threads(2)
FER, NPROBA = 128, 640

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
contop = json.load(open(os.path.join(a.date, "contopiri.json")))
from bpe import Codor
cod = Codor(contop)
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()


class BlocC(Bloc):
    """Bloc cu rampă: ce adaugă ramurile la curent se înmulțește cu c (c = 0 → blocul nu schimbă nimic)."""
    c = 1.0

    def forward(self, x):
        B, T, D = x.shape
        h = self.ln1(x)
        q, k, v = self.qkv(h).split(D, dim=2)
        q = q.view(B, T, self.capete, -1).transpose(1, 2)
        k = k.view(B, T, self.capete, -1).transpose(1, 2)
        v = v.view(B, T, self.capete, -1).transpose(1, 2)
        at = F.scaled_dot_product_attention(q, k, v, is_causal=True).transpose(1, 2).reshape(B, T, D)
        x = x + self.c * self.proj(at)
        x = x + self.c * self.out(F.gelu(self.fc(self.ln2(x))))
        return x


def copie(b, cls=Bloc):
    n = cls(b.ln1.normalized_shape[0], b.capete)
    n.load_state_dict(copy.deepcopy(b.state_dict()))
    return n


torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(straturi=a.straturi)
opt = optimizator(model, a.lr)
pas, istoric, noi_idx = 0, [], []
if a.porneste:
    st = torch.load(a.porneste, weights_only=False)
    model = Model(straturi=st["straturi"]); model.load_state_dict(st["model"])
    noi_idx = list(st.get("noi", []))
    if noi_idx:   # (SIM-5 v2) reluarea unui model mărit: aceleași 4 grupe ale optimizatorului, în aceeași ordine
        vechi_p = [(n, q) for n, q in model.named_parameters()
                   if not any(n.startswith("blocuri.%d." % i) for i in noi_idx)]
        opt = torch.optim.AdamW([{"params": [q for n, q in vechi_p if q.dim() >= 2 and "poz" not in n], "weight_decay": 0.1},
                                 {"params": [q for n, q in vechi_p if not (q.dim() >= 2 and "poz" not in n)], "weight_decay": 0.0}],
                                lr=a.lr, betas=(0.9, 0.95))
        nq = [q for i in noi_idx for q in model.blocuri[i].parameters()]
        opt.add_param_group({"params": [q for q in nq if q.dim() >= 2], "weight_decay": 0.1})
        opt.add_param_group({"params": [q for q in nq if q.dim() < 2], "weight_decay": 0.0})
    else:
        opt = optimizator(model, a.lr)
    opt.load_state_dict(st["opt"])
    torch.set_rng_state(st["rng_torch"]); gen.bit_generator.state = st["rng_np"]
    pas, istoric = st["pas"], list(st["istoric"])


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


marire, noi = None, []
if a.brat in ("Gz", "Gs", "Gsr"):
    vechi = list(model.blocuri)
    inainte = nota()
    if a.brat == "Gz":       # regula de azi, „printre”: după fiecare strat, copia lui cu ieșirile la zero
        lst = []
        for b in vechi:
            n = copie(b); n.fa_transparent(); lst += [b, n]; noi.append(n)
    else:                    # stivă întreagă: 1..4 apoi copiile 1'..4'
        cls = BlocC if a.brat == "Gsr" else Bloc
        noi = [copie(b, cls) for b in vechi]
        if a.brat == "Gsr":
            for n in noi:
                n.c = 0.0
        lst = vechi + noi
    model.blocuri = torch.nn.ModuleList(lst)
    noi_idx = [i for i, b in enumerate(lst) if any(b is n for n in noi)]
    dec, nodec = [], []
    for n in noi:
        for q in n.parameters():
            (dec if q.dim() >= 2 else nodec).append(q)
    opt.add_param_group({"params": dec, "weight_decay": 0.1})   # stările AdamW noi pornesc de la zero
    opt.add_param_group({"params": nodec, "weight_decay": 0.0})
    dupa = nota()
    marire = {"pas": pas, "inainte": inainte, "dupa": dupa, "diferenta": dupa - inainte}
    istoric.append({"pas": pas, "bpb": dupa, "marire": marire})
    print(json.dumps(marire), flush=True)

p0 = pas
if not istoric:
    istoric.append({"pas": 0, "bpb": nota()})
dupa_marire = {10, 25, 50, 100, 150, 200, 300}
t_antr, t0 = 0.0, time.time()
for k in range(a.pasi):
    if a.brat == "Gsr":
        for n in noi:
            n.c = min(1.0, k / a.phi)
    ts = time.time()
    lr = a.lr * min(1.0, (pas + 1) / a.incalzire)
    for g in opt.param_groups:
        g["lr"] = lr
    x = lot()
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    t_antr += time.time() - ts
    pas += 1
    if pas == a.salveaza_la and a.salveaza:
        istoric.append({"pas": pas, "bpb": nota(), "pierdere_lot": loss.item()})
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_torch": torch.get_rng_state(),
                    "rng_np": gen.bit_generator.state, "pas": pas, "istoric": list(istoric),
                    "straturi": len(model.blocuri), "noi": noi_idx}, a.salveaza)
        continue
    if pas % a.evaluari == 0 or k == a.pasi - 1 or (marire and (pas - p0) in dupa_marire) or pas in (25, 50) \
            or str(pas) in a.note_la.split(","):
        istoric.append({"pas": pas, "bpb": nota(), "pierdere_lot": loss.item(), "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)

rez = {"brat": a.brat, "samanta": a.samanta, "straturi_final": len(model.blocuri), "pasi_dupa_pornire": a.pasi,
       "pas_final": pas, "lr": a.lr, "lot": a.lot, "phi": a.phi if a.brat == "Gsr" else None, "marire": marire,
       "sec_pe_pas_antrenare": round(t_antr / a.pasi, 4), "sec_total": round(time.time() - t0, 1),
       "final": istoric[-1]["bpb"], "istoric": istoric}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
