# e25-sim-a: antrenarea unui braț. SIMULARE pe procesor, model mic.
#   python3 antreneaza.py --brat B0|H1|H2 --samanta 1 --buget 3000 --iesire rez.json
# Axa de buget = „pași-echivalenți”: un pas de antrenare = 1; o trecere de măsurare a hărții
# costă 1/3 de pas pe fereastră, adică ferestre / (3 * lot) pași (se scade din buget).
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--buget", type=float, default=3000)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--straturi", type=int, default=4)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--iesire", required=True)
p.add_argument("--salveaza-la", type=int, default=-1, help="pasul la care se salvează starea")
p.add_argument("--salveaza", default="")
p.add_argument("--porneste", default="", help="stare salvată de la care se continuă")
p.add_argument("--mareste-la", type=int, default=-1, help="(SIM-2) pasul la care se adaugă straturi")
p.add_argument("--straturi-noi", type=int, default=0)
p.add_argument("--evaluari", type=float, default=150, help="o notă la fiecare atâția pași-echivalenți")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)

FER = 128
BUCATI = 2000          # câte bucăți are harta
LA_FIECARE = int(os.environ.get("SIM_LA_FIECARE", 500))  # la câți pași se reface harta (500; altfel doar la teste)
LA_INTAMPLARE = 0.20   # partea din alegeri lăsată la întâmplare

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)

# proba nevăzută: ferestre fixe, fără suprapunere (aceleași pentru toate brațele)
NPROBA = 640
idx_p = torch.arange(NPROBA) * (FER + 1)
X_p = torch.stack([proba[i:i + FER + 1] for i in idx_p])
oct_p = lung_oct[X_p[:, 1:]].sum().item()

N = antr.numel()
marg = torch.linspace(0, N, BUCATI + 1).long()  # marginile bucăților

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(straturi=a.straturi)
opt = optimizator(model, a.lr)
pas, calc = 0, 0.0
istoric, harti = [], []
harta = None
if a.porneste:
    st = torch.load(a.porneste, weights_only=False)
    model = Model(straturi=st["straturi"]); model.load_state_dict(st["model"])
    opt = optimizator(model, a.lr); opt.load_state_dict(st["opt"])
    torch.set_rng_state(st["rng_torch"]); gen.bit_generator.state = st["rng_np"]
    pas, calc, istoric = st["pas"], st["calc"], st["istoric"]


@torch.no_grad()
def nota():
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p  # biți pe octet


@torch.no_grad()
def masoara_harta():
    """Pierderea pe câte o fereastră din fiecare bucată (doar înainte, fără învățare)."""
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


def lot():
    if harta is None:
        s = gen.integers(0, N - FER - 1, size=a.lot)
    else:
        b = gen.choice(BUCATI, size=a.lot, p=harta)
        lo = marg[b].numpy(); hi = np.minimum(marg[b + 1].numpy(), N - FER - 1)
        s = lo + (gen.random(a.lot) * np.maximum(hi - lo, 1)).astype(np.int64)
    return torch.stack([antr[int(i):int(i) + FER + 1] for i in s])


def harta_activa():
    if a.brat == "H1":
        return True
    if a.brat == "H2":
        return calc >= a.buget / 2
    return False


t0 = time.time()
urm_nota = (math.floor(calc / a.evaluari) + 1) * a.evaluari
if not istoric:
    istoric.append({"pas": 0, "calc": 0.0, "bpb": nota(), "sec": 0.0})
while calc < a.buget - 1e-9:
    if a.mareste_la == pas and a.straturi_noi > 0:
        inainte = nota()
        vechi = len(model.blocuri)
        model.mareste(a.straturi_noi)
        # stările AdamW ale vechilor parametri rămân; parametrii noi intră în grupuri noi
        dec, nodec = [], []
        for b in model.blocuri[vechi:]:
            for q in b.parameters():
                (dec if q.dim() >= 2 else nodec).append(q)
        opt.add_param_group({"params": dec, "weight_decay": 0.1})
        opt.add_param_group({"params": nodec, "weight_decay": 0.0})
        dupa = nota()
        istoric.append({"pas": pas, "calc": calc, "bpb": dupa, "marire": {"inainte": inainte, "dupa": dupa},
                        "sec": time.time() - t0})
    if harta_activa() and pas > 0 and pas % LA_FIECARE == 0 and (not harti or harti[-1]["pas"] != pas):
        pierd = masoara_harta()
        pr = pierd / pierd.sum()
        harta = ((1 - LA_INTAMPLARE) * pr + LA_INTAMPLARE / BUCATI).double().numpy()
        harta /= harta.sum()
        calc += BUCATI / (3 * a.lot)
        harti.append({"pas": pas, "calc": calc, "pierdere_min": pierd.min().item(),
                      "pierdere_med": pierd.mean().item(), "pierdere_max": pierd.max().item(),
                      "p_max_pe_p_min": float(harta.max() / harta.min())})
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
    pas += 1
    calc += 1
    if pas == a.salveaza_la and a.salveaza:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_torch": torch.get_rng_state(),
                    "rng_np": gen.bit_generator.state, "pas": pas, "calc": calc, "istoric": list(istoric),
                    "straturi": len(model.blocuri)}, a.salveaza)
    if calc >= urm_nota - 1e-9 or calc >= a.buget - 1e-9:
        istoric.append({"pas": pas, "calc": round(calc, 2), "bpb": nota(), "pierdere_lot": loss.item(),
                        "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
        while urm_nota <= calc + 1e-9:
            urm_nota += a.evaluari

rez = {"brat": a.brat, "samanta": a.samanta, "buget": a.buget, "lot": a.lot, "lr": a.lr,
       "straturi_final": len(model.blocuri), "pasi_antrenare": pas, "harti": harti,
       "istoric": istoric, "sec_total": round(time.time() - t0, 1), "fire": a.fire}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
