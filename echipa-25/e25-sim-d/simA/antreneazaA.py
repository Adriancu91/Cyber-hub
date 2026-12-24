# e25-sim-d, SIM-A: AdamW față de Adam-mini. SIMULARE pe procesor, mașina comună (../cod/model.py), 4 × 256,
# vocabular 16.384, fereastră 128, lot 16, 2.000 de pași, aceeași rată (1e-3) și același program (WSD 5 / 70 / 25 %,
# răcire liniară până la 0,1 × rata). La aceeași sămânță, ambele brațe pornesc din aceleași greutăți și văd aceleași loturi.
# Scris de noi, după `e25-sim-a/cod/antreneaza.py` (lotul la întâmplare, nota pe ferestre fixe).
#   python3 antreneazaA.py --brat adamw|mini --samanta 1 --iesire rezultate/adamw1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod"))
sys.path.insert(0, AICI)
from model import Model, optimizator  # noqa: E402
from bpe import Codor  # noqa: E402
from adam_mini import AdamMini  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["adamw", "mini"])
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--pasi", type=int, default=2000)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--date", default="/home/claude/simA-date")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--evaluari", type=int, default=250)
p.add_argument("--iesire", required=True)
p.add_argument("--bucata", type=int, default=0, help="câți pași într-o bucată; 0 = tot")
p.add_argument("--stare", default="", help="starea între bucăți (local, nu în hub)")
p.add_argument("--salveaza", default="", help="(pentru SIM-S) greutățile finale, local, nu în hub")
a = p.parse_args()
torch.set_num_threads(a.fire)
FER, V = 128, 16384
t0 = time.time()

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
assert 256 + len(cod.rang) == V
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
NPROBA = (proba.numel() - 1) // (FER + 1)
X_p = torch.stack([proba[i * (FER + 1):(i + 1) * (FER + 1)] for i in range(NPROBA)])
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(vocab=V, d=256, straturi=4, capete=4, fereastra=FER)
opt = optimizator(model, a.lr) if a.brat == "adamw" else AdamMini(model, a.lr)


def rata(pas):
    inc, rac = round(0.05 * a.pasi), round(0.75 * a.pasi)
    if pas < inc:
        return a.lr * (pas + 1) / inc
    if pas < rac:
        return a.lr
    return a.lr * (1.0 - 0.9 * (pas - rac) / (a.pasi - rac))


@torch.no_grad()
def nota():
    model.eval()
    tot = 0.0
    for i in range(0, NPROBA, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, V), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    n = NPROBA * FER
    return {"nats_pe_simbol": round(tot / n, 5), "biti_pe_octet": round(tot / math.log(2) / oct_p, 5)}


start = 0
if a.stare and os.path.exists(a.stare):
    st = torch.load(a.stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    gen.bit_generator.state = st["rng_np"]
    start, istoric = st["pas"], st["istoric"]
else:
    istoric = [{"pas": 0, **nota(), "sec": round(time.time() - t0, 1)}]
stop = min(a.pasi, start + a.bucata) if a.bucata else a.pasi
suma = n_s = 0
for pas in range(start, stop):
    for g in opt.param_groups:
        g["lr"] = rata(pas)
    s = gen.integers(0, N - FER - 1, size=a.lot)
    x = torch.stack([antr[int(i):int(i) + FER + 1] for i in s])
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, V), x[:, 1:].reshape(-1))
    if not math.isfinite(loss.item()):
        istoric.append({"pas": pas, "EROARE": "pierdere ne-finită"}); break
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    suma += loss.item(); n_s += 1
    if (pas + 1) % a.evaluari == 0:
        istoric.append({"pas": pas + 1, "pierdere_lot": round(suma / n_s, 4), **nota(), "rata": round(rata(pas), 6),
                        "sec": round(time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
        suma = n_s = 0

if stop < a.pasi:   # bucată neterminată: starea local, un fișier mic în hub, și gata
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_np": gen.bit_generator.state,
                "pas": stop, "istoric": istoric}, a.stare)
    json.dump({"brat": a.brat, "samanta": a.samanta, "bucata_pana_la_pas": stop, "istoric": istoric,
               "sec_bucata": round(time.time() - t0, 1)}, open(a.iesire.replace(".json", f"-pas{stop}.json"), "w"), indent=1)
    print("bucata", stop, flush=True)
    sys.exit(0)
if a.salveaza:
    torch.save(model.state_dict(), a.salveaza)
n_par = sum(q.numel() for q in model.parameters())
v_nr = n_par if a.brat == "adamw" else opt.numere_v()
rez = {"brat": a.brat, "samanta": a.samanta, "pasi": a.pasi, "lot": a.lot, "lr": a.lr, "fereastra": FER, "vocab": V,
       "ferestre_proba": NPROBA, "final": istoric[-1], "greutati": n_par, "v_numere": v_nr,
       "stare_optimizator_octeti_f32": 4 * (n_par + v_nr), "istoric": istoric, "sec_ultima_bucata": round(time.time() - t0, 1),
       "fire": a.fire, "SIMULARE": "procesor, mașina comună PyTorch (nu oracolul gpu-compute)"}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: rez[k] for k in ("brat", "samanta", "final", "v_numere", "sec_ultima_bucata")}), flush=True)
