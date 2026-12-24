# e25-sim-c, SIM-T (a treia noapte) și SIM-MA (media punctelor din răcirea lui A). Copie a lui simL.py (SIM-L, predat),
# cu două brațe noi (A3, Ap3) și cu puncte salvate în răcirea lui A / Ap. Brațele n1, A, Ap se antrenează la fel ca în simL.py.
# Nota centrului din 24 dec, 11:16, p. (2) și (3). SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
#   A3  : noaptea 3 „ca azi” peste A: din R2(A) (doar greutățile), încălzire nouă, ACELEAȘI ferestre 0 .. 16T (a treia oară).
#   Ap3 : noaptea 3 peste A′: din R2(Ap) (doar greutățile), încălzire nouă; întâi restul ferestrelor nevăzute (32T .. W),
#         apoi ferestre văzute o dată (alese fără repetare din 0 .. 32T, cu sămânța [s, 11]), până la 16T ferestre.
#   A, Ap salvează în afara hub-ului punctele de răcire RACIRE (pașii 1.200, 1.275, 1.350, 1.425 și 1.500 la T = 1.500)
#   și modelul răcit R2.
# --- mai jos, antetul lui simL.py ---
# e25-sim-c, SIM-L: lanțul de nopți. SIMULARE pe procesor, model mic 4 x 256. Scris de noi.
# Fișa: echipa-25/e25-cercetas/fise/R-lant-nopti.md. Mașina: model.py / bpe.py din e25-sim-a, neschimbate.
#
# O „noapte” = T pași, lot 16 ferestre de 129 simboluri, lr de vârf 1e-3, AdamW (0,9 / 0,95), wd 0,1, tăiere grad 1,0.
# Ferestrele: toate cele W ferestre din antr24.bin, amestecate o singură dată după sămânță; fiecare braț
# citește un șir de ferestre din această ordine, de la o poziție de start (în ferestre).
#
# Brațele (la fiecare sămânță):
#   n1 : noaptea 1, ca azi: încălzire 5 %, vârf până la 75 %, răcire liniară 25 % până la 0.
#        Ferestrele 0 .. 16T. Salvează punctul P (dinaintea răcirii, pasul 0,75T, cu m, v și contorul AdamW)
#        și modelul răcit R1.
#   A  : noaptea 2 ca azi: din R1 (doar greutățile; m = v = 0, contorul de la 0), aceeași rețetă ca n1,
#        ACELEAȘI ferestre, în aceeași ordine (ferestrele 0 .. 16T; ca pe placă, DRUMUL-NOPTII F1).
#   Ap : A′ = A, dar pe ALTE ferestre: 16T .. 32T (cerut de centru).
#   B  : lanț: din P (greutăți + m, v + contorul), fără încălzire: vârf 90 % din T, apoi răcire liniară
#        pe ramura de 10 % până la 0. Ferestrele continuă de unde a rămas P: 12T .. 28T (noi pentru trunchi).
#   C  : = B, dar răcirea ramurii în forma 1-√: lr = vârf · (1 − √f), f = partea parcursă din răcire.
# Nota: biți pe octet pe proba nevăzută (aceleași 640 de ferestre ca la SIM-1/2/2b/R).
# B salvează în afara hub-ului punctele de palier PALIER (ultimele 5 la câte 0,1T, până la ramură), pentru pasul 3.
#   python3 simL.py --brat n1 --samanta 1 --T 1800 --iesire ../rezultate/simL/n1-s1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["n1", "A", "Ap", "B", "C", "A3", "Ap3"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--T", type=int, default=1800)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--evaluari", type=int, default=150)
p.add_argument("--date", default="/home/claude/sim-date")
p.add_argument("--puncte", default="/home/claude/sim-date/T")
p.add_argument("--iesire", required=True)
p.add_argument("--max-sec", type=float, default=1150)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
os.makedirs(a.puncte, exist_ok=True)

FER = 128
L = FER + 1
T = a.T
antr = np.fromfile(os.path.join(a.date, "antr24.bin"), dtype=np.uint16).astype(np.int64)
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
W = antr.size // L
ferestre = torch.from_numpy(antr[:W * L].reshape(W, L))
ordine = np.random.default_rng([a.samanta, 7]).permutation(W)

NPROBA = 640
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()

INC = int(round(0.05 * T))          # încălzirea
S_WSD = int(round(0.75 * T))        # începutul răcirii la rețeta de azi
S_LANT = int(round(0.90 * T))       # începutul ramurii de răcire în lanț
START = {"n1": 0, "A": 0, "Ap": T * a.lot, "B": S_WSD * a.lot, "C": S_WSD * a.lot, "A3": 0, "Ap3": 2 * T * a.lot}[a.brat]
if a.brat == "Ap3":
    nevazute = ordine[2 * T * a.lot:]                                   # restul nevăzutelor (după n1 și Ap)
    o_data = np.random.default_rng([a.samanta, 11]).choice(2 * T * a.lot, T * a.lot - nevazute.size, replace=False)
    sir = np.concatenate([nevazute, ordine[o_data]])                    # întâi nevăzutele, apoi văzute o dată
    N_NEVAZUTE = int(nevazute.size)
else:
    assert START + T * a.lot <= W, "nu ajung ferestrele"
    sir = ordine[START:START + T * a.lot]
    N_NEVAZUTE = None
assert sir.size == T * a.lot


# punctele de palier ale lui B (pentru pasul 3, media punctelor): ultimele 5, din 0,1T în 0,1T până la ramură, plus 0,36T
PALIER = sorted({int(0.36 * T)} | {S_LANT - k * int(0.1 * T) for k in range(5)})
# punctele din răcirea lui A / Ap (pentru SIM-MA): ultimele 5, din 0,05T în 0,05T, ultimul = capătul nopții
RACIRE = [T - k * int(0.05 * T) for k in range(4, -1, -1)]


def lr_la(i):
    """i = pasul din noaptea brațului (0 .. T-1)."""
    if a.brat in ("n1", "A", "Ap", "A3", "Ap3"):
        if i < INC:
            return a.lr * (i + 1) / INC
        if i < S_WSD:
            return a.lr
        return a.lr * (1 - (i - S_WSD) / (T - S_WSD))
    if i < S_LANT:
        return a.lr
    f = (i - S_LANT) / (T - S_LANT)
    return a.lr * ((1 - f) if a.brat == "B" else (1 - math.sqrt(f)))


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


s = a.samanta
f_P = os.path.join(a.puncte, f"P-s{s}.pt")
f_R1 = os.path.join(a.puncte, f"R1-s{s}.pt")
f_stare = os.path.join(a.puncte, f"stare-{a.brat}-s{s}.pt")
f_R2 = {"A": os.path.join(a.puncte, f"R2-A-s{s}.pt"), "Ap": os.path.join(a.puncte, f"R2-Ap-s{s}.pt")}

torch.manual_seed(s)
model = Model(straturi=4)
opt = optimizator(model, a.lr)
pas, istoric, sec_total, pierderi = 0, [], 0.0, []
if os.path.exists(f_stare):                    # reluare după o bucată
    st = torch.load(f_stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    pas, istoric, sec_total, pierderi = st["pas"], st["istoric"], st["sec_total"], st["pierderi"]
elif a.brat in ("A", "Ap"):
    model.load_state_dict(torch.load(f_R1, weights_only=False)["model"])   # doar greutățile
elif a.brat in ("A3", "Ap3"):
    model.load_state_dict(torch.load(f_R2[a.brat[:-1]], weights_only=False)["model"])   # doar greutățile
elif a.brat in ("B", "C"):
    st = torch.load(f_P, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])    # greutăți + m, v, contor
    assert st["pas"] == S_WSD


def noteaza(extra=None):
    r = {"pas": pas, "bpb_proba": bpb(model), "lr": lr_la(max(0, pas - 1)),
         "pierdere_antr_ultimii_50": float(np.mean(pierderi[-50:])) if pierderi else None,
         "sec": round(sec_total + time.time() - t0, 1)}
    if extra:
        r.update(extra)
    istoric.append(r)
    print(json.dumps(r), flush=True)


def scrie_rezultat(gata):
    rez = {"brat": a.brat, "samanta": s, "T": T, "lot": a.lot, "lr_varf": a.lr, "incalzire": INC,
           "inceput_racire": S_WSD if a.brat in ("n1", "A", "Ap", "A3", "Ap3") else S_LANT,
           "forma_racire": "1-sqrt" if a.brat == "C" else "liniara",
           "ferestre_start": START, "ferestre_stop": START + T * a.lot, "ferestre_tot": W,
           "porneste_din": {"n1": "zero", "A": "R1 (greutati)", "Ap": "R1 (greutati)",
                            "B": "P (greutati+m,v+contor)", "C": "P (greutati+m,v+contor)",
                            "A3": "R2 al lui A (greutati)", "Ap3": "R2 al lui Ap (greutati)"}[a.brat],
           "ferestre_nevazute_la_inceput": N_NEVAZUTE,
           "puncte_racire": RACIRE if a.brat in ("A", "Ap") else None,
           "gata": gata, "nota_finala": istoric[-1]["bpb_proba"] if gata else None,
           "istoric": istoric,
           # pierderea pe lot, mediată pe câte 25 de pași (pentru paza liniei de bază: scade lin?)
           "pierdere_pe_25": [round(float(np.mean(pierderi[k:k + 25])), 4) for k in range(0, len(pierderi), 25)],
           "sec_total": round(sec_total + time.time() - t0, 1), "fire": a.fire}
    os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
    json.dump(rez, open(a.iesire, "w"), indent=1)


t0 = time.time()
if not istoric:
    noteaza()
while pas < T:
    if time.time() - t0 > a.max_sec:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": pas, "istoric": istoric,
                    "sec_total": sec_total + time.time() - t0, "pierderi": pierderi}, f_stare)
        scrie_rezultat(False)
        sys.exit(3)
    k0 = pas * a.lot
    x = ferestre[torch.from_numpy(sir[k0:k0 + a.lot])]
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
    if a.brat == "n1" and pas == S_WSD:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "pas": pas}, f_P)
        noteaza({"punct": "P (dinaintea racirii)"})
    elif a.brat == "B" and pas in PALIER:
        torch.save({"model": model.state_dict(), "pas": pas}, os.path.join(a.puncte, f"B-s{s}-p{pas}.pt"))
        noteaza({"punct": f"palier B, pasul {pas}"})
    elif a.brat in ("A", "Ap") and pas in RACIRE:
        torch.save({"model": model.state_dict(), "pas": pas}, os.path.join(a.puncte, f"{a.brat}-s{s}-r{pas}.pt"))
        noteaza({"punct": f"racire {a.brat}, pasul {pas}"})
    elif pas % a.evaluari == 0 or pas == T:
        noteaza()

if a.brat == "n1":
    torch.save({"model": model.state_dict()}, f_R1)
if a.brat in ("A", "Ap"):
    torch.save({"model": model.state_dict()}, f_R2[a.brat])
scrie_rezultat(True)
if os.path.exists(f_stare):
    os.remove(f_stare)
