# e25-sim-d, SIM-A2 / SIM-A3: AdamW față de Adam-mini cu bucățile rețetei lui Kronos care contează pentru optimizator.
# SIMULARE pe procesor, mașina comună (../cod/model.py). Scris de noi, după ../simA/antreneazaA.py.
# Rețeta (citită în depozitele publice, doar citire; vezi ../PROVENIENTA.md):
#   - AdamW ca la Kronos: un singur grup, betas (0,9; 0,999), eps 1e-8, scăderea greutăților 0,1 pe TOATE greutățile;
#   - vârful ratei 6e-4; încălzire 5 % / palier 70 % / răcire 25 %, liniară până la 0; la pasul 1 rata e 0 (ceasul pornește de la 0);
#   - adunarea pe 4 micro-loturi (pierderea ÷ 4), tăierea normei la 1,0 pe media lor.
# Adam-mini (../simA/adam_mini.py, neschimbat) primește aceleași betas, eps, scădere (pe toate) și rată.
# „Ceasul” programului: --ceas pasi (fracția = pasul / pași; SIM-A2) sau --ceas secunde (timpul de antrenare măsurat, fără
# notare și fără salvări, ca bucla lui Kronos; SIM-A3). La aceeași sămânță ambele brațe pornesc din aceleași greutăți
# (aceeași formă) și văd aceleași loturi, în aceeași ordine.
#   python3 antreneazaA2.py --brat adamw|mini --straturi 8 --samanta 1 --iesire rezultate/adamw8-s1.json
import argparse, json, math, os, sys, time
import numpy as np
import torch
import torch.nn.functional as F
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod"))
sys.path.insert(0, os.path.join(AICI, "..", "simA"))
from model import Model  # noqa: E402
from bpe import Codor  # noqa: E402
from adam_mini import AdamMini  # noqa: E402

p = argparse.ArgumentParser()
p.add_argument("--brat", required=True, choices=["adamw", "mini"])
p.add_argument("--straturi", type=int, default=8)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--ceas", default="pasi", choices=["pasi", "secunde"])
p.add_argument("--pasi", type=int, default=4000, help="bugetul în pași (--ceas pasi)")
p.add_argument("--secunde", type=float, default=0, help="bugetul în secunde de antrenare (--ceas secunde)")
p.add_argument("--micro", type=int, default=4, help="micro-loturi adunate pe pas")
p.add_argument("--ferestre", type=int, default=4, help="ferestre pe micro-lot")
p.add_argument("--lr", type=float, default=6e-4)
p.add_argument("--beta2", type=float, default=0.999, help="doar pentru brațele informative; rețeta: 0,999")
p.add_argument("--date", default="/home/claude/simA2-date")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--evaluari", type=int, default=250, help="la câți pași (--ceas pasi)")
p.add_argument("--evaluari_sec", type=float, default=0, help="la câte secunde de antrenare (--ceas secunde)")
p.add_argument("--iesire", required=True)
p.add_argument("--bucata_sec", type=float, default=0, help="oprește bucata după atâtea secunde de ceas real; 0 = tot")
p.add_argument("--stare", default="", help="starea între bucăți (local, nu în hub)")
p.add_argument("--pasi_max", type=int, default=0, help="doar pentru verificări scurte: oprește după atâția pași")
a = p.parse_args()
torch.set_num_threads(a.fire)
FER, V = 128, 16384
t_real0 = time.time()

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
model = Model(vocab=V, d=256, straturi=a.straturi, capete=4, fereastra=FER)
if a.brat == "adamw":
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, betas=(0.9, a.beta2), eps=1e-8, weight_decay=0.1)
else:
    opt = AdamMini(model, a.lr, betas=(0.9, a.beta2), eps=1e-8, wd=0.1)
    for g in opt.param_groups:      # ca la Kronos: scăderea pe toate greutățile
        g["weight_decay"] = 0.1
bugetul = a.pasi if a.ceas == "pasi" else a.secunde
assert bugetul > 0


def rata(ceas):
    f = ceas / bugetul
    if f < 0.05:
        return a.lr * f / 0.05
    if f < 0.75:
        return a.lr
    return a.lr * max(0.0, 1.0 - (f - 0.75) / 0.25)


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


if a.stare and os.path.exists(a.stare):
    st = torch.load(a.stare, weights_only=False)
    model.load_state_dict(st["model"]); opt.load_state_dict(st["opt"])
    gen.bit_generator.state = st["rng_np"]
    pas, ceas_sec, istoric, fereastra = st["pas"], st["ceas_sec"], st["istoric"], st["fereastra"]
    urm_eval, ema = st["urm_eval"], st.get("ema")
else:
    pas, ceas_sec = 0, 0.0
    istoric = [{"pas": 0, "ceas_sec": 0.0, **nota()}]
    fereastra = {"pierderi": [], "norme": [], "taiate": 0, "max_norma": 0.0, "salt_max": 0.0}
    urm_eval = a.evaluari if a.ceas == "pasi" else a.evaluari_sec
    ema = None


def ceas():
    return pas if a.ceas == "pasi" else ceas_sec


terminat = False
while True:
    if ceas() >= bugetul:          # ca la Kronos: oprirea la buget, înaintea unui pas
        terminat = True; break
    if a.pasi_max and pas >= a.pasi_max:
        break
    if a.bucata_sec and time.time() - t_real0 >= a.bucata_sec:
        break
    t0 = time.perf_counter()
    r = rata(ceas())
    for g in opt.param_groups:
        g["lr"] = r
    opt.zero_grad(set_to_none=True)
    suma = 0.0
    for _ in range(a.micro):
        s = gen.integers(0, N - FER - 1, size=a.ferestre)
        x = torch.stack([antr[int(i):int(i) + FER + 1] for i in s])
        loss = F.cross_entropy(model(x[:, :-1]).reshape(-1, V), x[:, 1:].reshape(-1))
        (loss / a.micro).backward()
        suma += loss.item() / a.micro
    norma = torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0).item()
    if not (math.isfinite(suma) and math.isfinite(norma)):
        istoric.append({"pas": pas + 1, "EROARE": "pierdere sau normă ne-finită", "rata": r}); break
    opt.step()
    pas += 1
    ceas_sec += time.perf_counter() - t0
    # paza: saltul pierderii față de media ei mișcătoare (după 200 de pași), normele, câte pași tăiați
    if ema is not None and pas > 200:
        fereastra["salt_max"] = max(fereastra["salt_max"], suma - ema)
    ema = suma if ema is None else 0.98 * ema + 0.02 * suma
    fereastra["pierderi"].append(suma); fereastra["norme"].append(norma)
    fereastra["taiate"] += norma > 1.0
    fereastra["max_norma"] = max(fereastra["max_norma"], norma)
    if ceas() >= urm_eval or ceas() >= bugetul:
        n = len(fereastra["pierderi"])
        istoric.append({"pas": pas, "ceas_sec": round(ceas_sec, 1), "pierdere_lot": round(sum(fereastra["pierderi"]) / n, 4),
                        **nota(), "rata": round(r, 7), "norma_medie": round(sum(fereastra["norme"]) / n, 4),
                        "norma_max": round(fereastra["max_norma"], 4), "pasi_taiati": fereastra["taiate"], "pasi": n,
                        "salt_max": round(fereastra["salt_max"], 4)})
        print(json.dumps(istoric[-1]), flush=True)
        fereastra = {"pierderi": [], "norme": [], "taiate": 0, "max_norma": 0.0, "salt_max": 0.0}
        urm_eval += a.evaluari if a.ceas == "pasi" else a.evaluari_sec

n_par = sum(q.numel() for q in model.parameters())
v_nr = n_par if a.brat == "adamw" else opt.numere_v()
if not terminat:   # bucată neterminată: starea local, un fișier mic în hub
    if a.stare:
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "rng_np": gen.bit_generator.state, "pas": pas,
                    "ceas_sec": ceas_sec, "istoric": istoric, "fereastra": fereastra, "urm_eval": urm_eval, "ema": ema}, a.stare)
    json.dump({"brat": a.brat, "straturi": a.straturi, "samanta": a.samanta, "bucata_pana_la_pas": pas,
               "ceas_sec": round(ceas_sec, 1), "istoric": istoric, "sec_bucata": round(time.time() - t_real0, 1)},
              open(a.iesire.replace(".json", "-bucata.json"), "w"), indent=1)
    print("bucata", pas, round(ceas_sec, 1), flush=True)
    sys.exit(0)
rez = {"brat": a.brat, "straturi": a.straturi, "samanta": a.samanta, "ceas": a.ceas, "buget": bugetul, "pasi_facuti": pas,
       "ceas_sec": round(ceas_sec, 1), "beta2": a.beta2, "micro": a.micro, "ferestre_pe_micro": a.ferestre, "lr_varf": a.lr,
       "fereastra": FER, "vocab": V, "ferestre_proba": NPROBA, "final": istoric[-1], "greutati": n_par, "v_numere": v_nr,
       "memorie_greutati_plus_stare_f32_octeti": 4 * (n_par + n_par + v_nr), "istoric": istoric, "fire": a.fire,
       "SIMULARE": "procesor, mașina comună PyTorch (nu placa, nu oracolul gpu-compute)"}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: rez[k] for k in ("brat", "straturi", "samanta", "final", "pasi_facuti", "v_numere")}), flush=True)
