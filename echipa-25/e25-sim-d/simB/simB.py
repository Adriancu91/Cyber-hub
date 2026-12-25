# e25-sim-d, SIM-B „bucla” (fișa idei/2026-12-24-adrian-bucla-parametri-refolositi.md, §7; nota centrului 24 dec 21:07).
# SIMULARE pe procesor, model mic. Scris de noi. Modelul și vocabularul: cod/model.py, cod/bpe.py (ale echipei, neschimbate).
# Rețeta lui SIM-5 / SIM-M16 (e25-sim-b): lot 16 ferestre x 128, lr 1e-3 constant după 100 de pași de încălzire,
# tăierea gradientului la 1,0, AdamW (0,9, 0,95), wd 0,1, aceeași alegere a ferestrelor (np.random.default_rng(sămânța)).
# Un model = `unice` blocuri cu parametri proprii + `drum` = ordinea în care se trec blocurile (un bloc poate apărea de mai multe ori:
# aceiași parametri, altă trecere = „bucla”). Exemple:
#   S4  unice 4, drum 0,1,2,3          (modelul obișnuit)
#   J2  unice 2, drum 0,1,0,1          (B1 „jumătate”: 2 straturi unice trecute de două ori)
#   L   unice 4, drum 0,1,2,1,2,3      (B2: cele 2 din mijloc trecute de două ori)
#   S6  unice 6, drum 0,1,2,3,4,5      (B2 (b): 6 straturi nelegate)
# --felie N: antrenarea doar pe primele N simboluri din textul de antrenare (B2: text repetat).
# --salveaza / --b3: paza B3 (bucla adăugată cu poarta la zero pe un model antrenat: nota identică la bit).
#   python3 simB.py --brat S4 --samanta 1 --pasi 1500 --iesire ../rezultate/simB/B1-S4-s1.json
import argparse, json, math, os, time
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

BRATE = {"S4": (4, [0, 1, 2, 3]), "J2": (2, [0, 1, 0, 1]),
         "L": (4, [0, 1, 2, 1, 2, 3]), "S6": (6, [0, 1, 2, 3, 4, 5])}

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi", type=int, required=True)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--d", type=int, default=256)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--felie", type=int, default=0)
p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--note_la", default="")
p.add_argument("--salveaza", default="")
p.add_argument("--memorie", action="store_true", help="doar măsoară memoria (parametri, stare, activări) și iese")
p.add_argument("--iesire", required=True)
a = p.parse_args()
torch.set_num_threads(int(os.environ.get("FIRE", "2")))
FER, NPROBA = 128, 640
UNICE, DRUM = BRATE[a.brat]


class ModelB(Model):
    """Modelul echipei, cu drumul blocurilor dat (blocurile se pot refolosi)."""
    def __init__(self, unice, drum, d=256):
        super().__init__(straturi=unice, d=d)
        self.drum = list(drum)
        if len(self.drum) != unice:
            # ieșirile reziduale scalate după numărul de TRECERI (cum face modelul echipei după straturi)
            for b in self.blocuri:
                for lin in (b.proj, b.out):
                    nn.init.normal_(lin.weight, std=0.02 / math.sqrt(2 * len(self.drum)))

    def forward(self, idx):
        B, T = idx.shape
        x = self.tok(idx) + self.poz(torch.arange(T, device=idx.device))
        for i in self.drum:
            x = self.blocuri[i](x)
        x = self.ln_f(x)
        return x @ self.tok.weight.t()


antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
X_p = torch.stack([proba[i:i + FER + 1] for i in torch.arange(NPROBA) * (FER + 1)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
if a.felie:
    antr = antr[:a.felie]
N = antr.numel()

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = ModelB(UNICE, DRUM, d=a.d)
opt = optimizator(model, a.lr)
params = [q for g in opt.param_groups for q in g["params"]]
NEL = sum(q.numel() for q in params)
NBLOC = sum(q.numel() for q in model.blocuri[0].parameters())


def lot():
    s = gen.integers(0, N - FER - 1, size=a.lot)
    return torch.stack([antr[int(i):int(i) + FER + 1] for i in s])


def masoara_memoria():
    """Parametri + gradient + m + v (4 octeți fiecare) și activările ținute pentru drumul înapoi, măsurate cu
    saved_tensors_hooks (fiecare zonă de memorie numărată o singură dată), la un lot."""
    vazute, tot = set(), [0]

    def pune(t):
        k = (t.untyped_storage().data_ptr(), t.untyped_storage().nbytes())
        if k not in vazute:
            vazute.add(k); tot[0] += t.untyped_storage().nbytes()
        return t
    x = lot()
    with torch.autograd.graph.saved_tensors_hooks(pune, lambda t: t):
        y = model(x[:, :-1])
        loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    # parametrii înșiși pot apărea printre cele ținute; îi scoatem (îi numărăm la „parametri”)
    for q in params:
        k = (q.untyped_storage().data_ptr(), q.untyped_storage().nbytes())
        if k in vazute:
            tot[0] -= q.untyped_storage().nbytes()
    return {"parametri": NEL, "octeti_parametri_si_stare": 16 * NEL, "octeti_activari": tot[0], "lot": a.lot}


if a.memorie:
    rez = {"brat": a.brat, "d": a.d, "unice": UNICE, "drum": DRUM, **masoara_memoria()}
    print(json.dumps(rez)); json.dump(rez, open(a.iesire, "w"), indent=1); raise SystemExit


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


def norme_bloc():
    """Norma gradientului (înainte de tăiere) pe fiecare bloc unic și cea mai mare |g| din blocuri."""
    out = []
    for b in model.blocuri:
        g = [q.grad for q in b.parameters() if q.grad is not None]
        out.append(round(float(torch.sqrt(sum((x.float() ** 2).sum() for x in g))), 5))
    mx = max(float(q.grad.abs().max()) for b in model.blocuri for q in b.parameters())
    return out, mx


note_la = {int(v) for v in a.note_la.split(",") if v}
istoric = [{"pas": 0, "bpb": nota()}]
norme = []
t0, t_antr = time.time(), 0.0
for pas in range(1, a.pasi + 1):
    ts = time.time()
    lr = a.lr * min(1.0, pas / a.incalzire)
    for g in opt.param_groups:
        g["lr"] = lr
    x = lot()
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    if pas % 50 == 0 or pas == 1:
        nb, mx = norme_bloc()
        norme.append({"pas": pas, "bloc": nb, "max_abs": mx})
    gn = torch.nn.utils.clip_grad_norm_(params, 1.0)
    opt.step()
    t_antr += time.time() - ts
    if pas % 100 == 0 or pas in note_la or pas == a.pasi:
        istoric.append({"pas": pas, "bpb": nota(), "pierdere_lot": loss.item(), "norma_totala": float(gn),
                        "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
    if not torch.isfinite(loss):
        istoric.append({"pas": pas, "nefinit": True}); print("NEFINIT la pasul", pas, flush=True); break

rez = {"proba": "SIM-B", "brat": a.brat, "unice": UNICE, "drum": DRUM, "treceri": len(DRUM), "samanta": a.samanta,
       "pasi": a.pasi, "lot": a.lot, "d": a.d, "lr": a.lr, "felie": a.felie or None, "parametri": NEL,
       "parametri_pe_bloc": NBLOC, "treceri_x_pasi": len(DRUM) * a.pasi,
       "sec_pe_pas_antrenare": round(t_antr / a.pasi, 4), "sec_total": round(time.time() - t0, 1),
       "final": istoric[-1].get("bpb"), "istoric": istoric, "norme_gradient": norme}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
if a.salveaza:
    torch.save(model.state_dict(), a.salveaza)
