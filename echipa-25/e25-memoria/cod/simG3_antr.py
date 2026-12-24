# e25-memoria, SIM-G3: antrenarea modelelor (B0 = 4 × 256 cu două treceri; „mai bun” = 8 × 256 sau patru treceri).
# Copia lui simM1_antr.py (scris de noi) cu un singur adaos: --straturi (implicit 4 = exact SIM-M1).
# Folosește modelul comun e25-sim-a/cod/model.py (import, neschimbat). SIMULARE pe procesor.
#   python3 simM1_antr.py --date /home/claude/sim-v16k --vocab 16384 --samanta 1 \
#       --model /home/claude/m1/v16384-s1.pt --iesire ../rezultate/simM1/B0-v16384-s1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model, optimizator
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--vocab", type=int, required=True)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--treceri", type=float, default=2.0)
p.add_argument("--lot", type=int, default=16)
p.add_argument("--lr", type=float, default=1e-3)
p.add_argument("--incalzire", type=int, default=100)
p.add_argument("--fire", type=int, default=2)
p.add_argument("--straturi", type=int, default=4)
p.add_argument("--model", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--bucata", type=int, default=1000, help="câți pași într-o rulare (sub 20 de minute)")
a = p.parse_args()
torch.set_num_threads(a.fire)
FER = 128

antr = torch.from_numpy(np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.int64))
proba = torch.from_numpy(np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
assert len(cod.octeti) == a.vocab
lung_oct = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
# ferestrele probei: 129 simboluri, fără suprapunere, toată proba
NW = (proba.numel()) // (FER + 1)
X_p = proba[:NW * (FER + 1)].view(NW, FER + 1)
oct_p = lung_oct[X_p[:, 1:]].sum().item()
N = antr.numel()
PASI = math.ceil(a.treceri * N / (a.lot * FER))

torch.manual_seed(a.samanta)
gen = np.random.default_rng(a.samanta)
model = Model(vocab=a.vocab, straturi=a.straturi)
opt = optimizator(model, a.lr)


@torch.no_grad()
def nota():
    model.eval()
    tot = 0.0
    for i in range(0, NW, 64):
        x = X_p[i:i + 64]
        y = model(x[:, :-1])
        tot += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    model.train()
    return tot / math.log(2) / oct_p


# bucăți de cel mult `--bucata` pași: starea completă (model, optimizator, generatoare) în afara hub-ului,
# istoricul mic în hub; rularea următoare continuă exact de unde a rămas
STARE = a.model + ".stare"
t0 = time.time()
if os.path.exists(STARE):
    st = torch.load(STARE, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    torch.set_rng_state(st["rng_torch"]); gen.bit_generator.state = st["rng_np"]
    pas0, istoric, sec0 = st["pas"], st["istoric"], st["sec"]
else:
    pas0, istoric, sec0 = 0, [{"pas": 0, "bpb": nota(), "sec": 0.0}], 0.0
EVAL = 250
pas_stop = min(PASI, pas0 + a.bucata)
for pas in range(pas0 + 1, pas_stop + 1):
    lr = a.lr * min(1.0, pas / a.incalzire)
    for g in opt.param_groups:
        g["lr"] = lr
    s = gen.integers(0, N - FER - 1, size=a.lot)
    x = torch.stack([antr[int(i):int(i) + FER + 1] for i in s])
    y = model(x[:, :-1])
    loss = F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1))
    opt.zero_grad(set_to_none=True)
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
    opt.step()
    if pas % EVAL == 0 or pas == PASI:
        istoric.append({"pas": pas, "bpb": nota(), "pierdere_lot": round(loss.item(), 4),
                        "sec": round(sec0 + time.time() - t0, 1)})
        print(json.dumps(istoric[-1]), flush=True)
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
if pas_stop < PASI:
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_torch": torch.get_rng_state(),
                "rng_np": gen.bit_generator.state, "pas": pas_stop, "istoric": istoric,
                "sec": sec0 + time.time() - t0}, STARE)
    json.dump({"vocab": a.vocab, "samanta": a.samanta, "straturi": a.straturi, "treceri": a.treceri, "pasi": PASI, "facuti": pas_stop, "istoric": istoric},
              open(a.iesire.replace(".json", ".partial.json"), "w"), indent=1)
    sys.exit(0)
os.makedirs(os.path.dirname(os.path.abspath(a.model)), exist_ok=True)
torch.save(model.state_dict(), a.model)
rez = {"vocab": a.vocab, "samanta": a.samanta, "straturi": a.straturi, "treceri": a.treceri, "pasi": PASI, "lot": a.lot, "lr": a.lr,
       "simboluri_A": N, "ferestre_proba": NW, "octeti_tinte_proba": oct_p, "fire": a.fire,
       "istoric": istoric, "sec_total": round(sec0 + time.time() - t0, 1), "torch": torch.__version__,
       "bucata": a.bucata}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
