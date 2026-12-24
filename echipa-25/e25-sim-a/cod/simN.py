# e25-sim-a, SIM-N: lanțul de nopți A / B / C (fișa cercetașului R-lant-nopti.md). SIMULARE pe procesor,
# model mic 4 x 256, Wikipedia în română 24 MB (aceleași date, probă și vocabular ca SIM-R). Scris de noi.
# O „noapte” = T = 3.800 de pași x 16 ferestre (= o trecere prin tot textul); două nopți la rând.
# Fluxul de date: poziția k (fereastra a k-a văzută de „linia” modelului) → trecerea k // W, amestecarea
# (sămânță, trecere). Ramurile văd fluxul de la punctul din care pornesc, ca orice continuare.
# Lucrări (--lucrare):
#   lant   : încălzire 190 de pași, apoi rata de vârf constantă până la pasul 6.840 (1,8 T); puncte salvate
#            (model + m, v + contor) la 2.850 (0,75 T, pentru A), 3.420 (0,9 T) și 6.840 (1,8 T).
#   ramura : --din <pas> --forma lin|rad : răcire de 380 de pași (0,1 T) din punctul lanțului, până la 0.
#            lin: v·(1 − i/N) ; rad: v·(1 − √(i/N))  (i = 0 … N−1).
#   A      : din punctul 2.850: răcire liniară 950 de pași (noaptea 1 se încheie la 3.800, rata ~0);
#            noaptea 2 din modelul răcit, cu m, v și contorul păstrate: încălzire 190 de pași de la 0,
#            vârf până la 6.650, răcire liniară 950 de pași până la 7.600.
# Rulează cel mult --max-sec secunde, salvează starea și iese cu 3; pornit din nou, continuă.
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--lucrare", required=True, choices=["lant", "lant2", "ramura", "A"])
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--din", type=int, default=0, help="ramura: pasul lanțului din care pornește")
p.add_argument("--forma", default="lin", choices=["lin", "rad"])
p.add_argument("--lung", type=int, default=380, help="ramura: lungimea răcirii (brațul D: 950)")
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--puncte", default="/home/claude/sim-date/N")
p.add_argument("--iesire", required=True)
p.add_argument("--max-sec", type=float, default=1100)
p.add_argument("--fire", type=int, default=1)
p.add_argument("--opreste-la", type=int, default=0, help="doar pentru proba reluării: iese cu 3 la acest pas")
a = p.parse_args()
torch.set_num_threads(a.fire)

T = 3800
INC = 190                      # 5 % încălzire
LANT_PUNCTE = (2850, 3420, 6840)
LANT_CAPAT = 6840
RAMURA = 380                   # 10 %
RACIRE_A = 950                 # 25 %
FER, L = 128, 129

antr = np.fromfile(os.path.join(a.date, "antr24.bin"), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
W = antr.size // L
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
NPROBA = 640
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])   # aceleași 640 ca la SIM-1/2/2b/R
oct_p = lung_oct[X_p[:, 1:]].sum().item()
_perm = {}


def fereastra(k):
    tr, poz = divmod(k, W)
    if tr not in _perm:
        _perm[tr] = np.random.default_rng([a.samanta, tr]).permutation(W)
    return _perm[tr][poz]


# programul ratei, după lucrare; pas = pasul „liniei” (0 = primul pas din antrenare)
if a.lucrare == "lant":
    START, CAPAT = 0, LANT_CAPAT
    def rata(pas):
        return a.lr * (pas + 1) / INC if pas < INC else a.lr
elif a.lucrare == "lant2":
    # brațul D (adăugat după cifrele A/B/C, doar pentru diagnostic): lanțul reluat din punctul 2.850, la vârf până la 5.700
    START, CAPAT = 2850, 5700
    def rata(pas):
        return a.lr
elif a.lucrare == "ramura":
    RAMURA = a.lung
    START, CAPAT = a.din, a.din + RAMURA
    def rata(pas):
        f = (pas - a.din) / RAMURA
        return a.lr * ((1 - f) if a.forma == "lin" else (1 - math.sqrt(f)))
else:
    START, CAPAT = 2850, 2 * T
    def rata(pas):
        if pas < T:                                   # coada nopții 1
            return a.lr * (1 - (pas - 2850) / RACIRE_A)
        q = pas - T                                   # noaptea 2
        if q < INC:
            return a.lr * (q + 1) / INC
        if q < T - RACIRE_A:
            return a.lr
        return a.lr * (1 - (q - (T - RACIRE_A)) / RACIRE_A)


def notam(pas):
    if a.lucrare in ("lant", "lant2"):
        return pas % 250 == 0
    if a.lucrare == "ramura":
        return (pas - START) % (RAMURA // 10) == 0
    return pas % 250 == 0 or pas == T or (T <= pas <= T + 500 and pas % 25 == 0)


@torch.no_grad()
def bpb(model):
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


os.makedirs(a.puncte, exist_ok=True)
pct = lambda pas: os.path.join(a.puncte, f"s{a.samanta}-lant-{pas}.pt")
nume = {"lant": "lant", "lant2": "lant2", "A": "A",
        "ramura": f"{'B' if a.forma == 'lin' else 'C'}{a.din}" if a.lung == 380 else f"D{a.din}-{a.lung}"}[a.lucrare]
stare_f = os.path.join(a.puncte, f"s{a.samanta}-{nume}-stare.pt")

torch.manual_seed(a.samanta)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
pas, istoric, sec_total, sum_loss, n_loss = START, [], 0.0, 0.0, 0
if os.path.exists(stare_f):
    st = torch.load(stare_f, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    pas, istoric, sec_total, sum_loss, n_loss = st["pas"], st["istoric"], st["sec_total"], st["sum_loss"], st["n_loss"]
elif START > 0:
    st = torch.load(pct(START if a.lucrare == "ramura" else 2850), weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
t0 = time.time()


def noteaza():
    global sum_loss, n_loss
    istoric.append({"pas": pas, "bpb_proba": bpb(model), "lr_ultim": rata(pas - 1) if pas > START else None,
                    "loss_antr_medie": (sum_loss / n_loss) if n_loss else None,
                    "sec": round(sec_total + time.time() - t0, 1)})
    sum_loss, n_loss = 0.0, 0
    print(json.dumps(istoric[-1]), flush=True)


def scrie(gata):
    rez = {"lucrare": a.lucrare, "nume": nume, "samanta": a.samanta, "din": START, "capat": CAPAT,
           "forma": a.forma if a.lucrare == "ramura" else None, "lung": a.lung if a.lucrare == "ramura" else None, "T": T, "lot": a.lot, "lr": a.lr, "fire": a.fire,
           "gata": gata, "istoric": istoric, "sec_total": round(sec_total + time.time() - t0, 1)}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


def salveaza(f):
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": pas, "istoric": istoric,
                "sec_total": sec_total + time.time() - t0, "sum_loss": sum_loss, "n_loss": n_loss}, f + ".tmp")
    os.replace(f + ".tmp", f)


if not istoric:
    noteaza()
while pas < CAPAT:
    if time.time() - t0 > a.max_sec or (a.opreste_la and pas == a.opreste_la):
        salveaza(stare_f); scrie(False); sys.exit(3)
    if a.lucrare == "lant" and pas in LANT_PUNCTE and not os.path.exists(pct(pas)):
        salveaza(pct(pas))
    idx = np.array([fereastra(k) for k in range(pas * a.lot, (pas + 1) * a.lot)])
    x = ferestre[torch.from_numpy(idx)]
    for g in opt.param_groups:
        g["lr"] = rata(pas)
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    sum_loss += loss.item(); n_loss += 1
    pas += 1
    if notam(pas) or pas == CAPAT:
        noteaza()
if a.lucrare in ("lant", "lant2") and not os.path.exists(pct(pas)):
    salveaza(pct(pas))
scrie(True)
if os.path.exists(stare_f):
    os.remove(stare_f)
