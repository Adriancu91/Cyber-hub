# e25-memoria, SIM-G3: α și λ aleși pe reglaj pentru fiecare model (ca la SIM-T: grila, lărgirea la margine,
# modelul sămânța 1), apoi nota pe probă și câștigul la scor, la ambele semințe. Scris de noi. SIMULARE pe procesor.
#   python3 simG3_lam.py --date /home/claude/sim-v4k --unealta <unealta> --tabel a34b.tab --lucru /home/claude/g3/lucru \
#       --nume M8 --straturi 8 --modele m8-s1.pt,m8-s2.pt --iesire ../rezultate/simG3/lam.json
import argparse, json, math, os, subprocess, sys
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--unealta", required=True)
p.add_argument("--tabel", required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--nume", required=True)
p.add_argument("--straturi", type=int, default=4)
p.add_argument("--modele", required=True, help="întâi sămânța 1 (pe ea se alege), apoi sămânța 2")
p.add_argument("--iesire", required=True)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
V, W = 4096, 129
ALFE = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8]
ALFE_LARG = [1 / 256, 1 / 128, 1 / 64, 1 / 32] + ALFE + [16, 32, 64]
LAME = [round(0.05 * i, 2) for i in range(1, 15)]
LAME_LARG = [0.01, 0.02, 0.03] + LAME + [0.75, 0.8, 0.85, 0.9, 0.95]
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung = np.array([len(b) for b in cod.octeti], dtype=np.float64)
sim = {n: np.fromfile(os.path.join(a.date, n + ".bin"), dtype=np.uint16) for n in ("proba", "reglaj")}
IDX = {n: np.arange((sim[n].size // W) * W).reshape(-1, W)[:, 1:].reshape(-1) for n in sim}
OCT = {n: lung[sim[n][IDX[n]]].sum() for n in sim}
for n in sim:
    f = os.path.join(a.lucru, n + ".bin")
    if not os.path.exists(f):
        sim[n].tofile(f)


def p_tabel(text, alfa):
    f = os.path.join(a.lucru, "pt-a34b-%s-%r.f64" % (text, alfa))
    if not os.path.exists(f):
        subprocess.run([a.unealta, "prob_fer2", a.tabel, os.path.join(a.lucru, text + ".bin"), repr(alfa), str(W), f], check=True)
    return np.fromfile(f, dtype="<f8")[IDX[text]]


@torch.no_grad()
def p_model(fm, text):
    m = Model(vocab=V, straturi=a.straturi)
    m.load_state_dict(torch.load(fm))
    m.eval()
    x = torch.from_numpy(sim[text][:(sim[text].size // W) * W].astype(np.int64)).view(-1, W)
    out = []
    for i in range(0, x.size(0), 64):
        b = x[i:i + 64]
        lp = torch.log_softmax(m(b[:, :-1]).double(), -1)
        out.append(lp.gather(-1, b[:, 1:].unsqueeze(-1)).squeeze(-1).exp().reshape(-1))
    return torch.cat(out).numpy()


def bpb(pr, text):
    return float(-np.log(pr).sum() / math.log(2) / OCT[text])


def amesteca(pm, pt, lam):
    return pm if lam == 0.0 else (1.0 - lam) * pm + lam * pt


modele = a.modele.split(",")
pm_r = p_model(modele[0], "reglaj")


def cauta(alfe, lame):
    best = None
    for al in alfe:
        pt = p_tabel("reglaj", al)
        for lam in lame:
            v = bpb(amesteca(pm_r, pt, lam), "reglaj")
            if best is None or v < best[0]:
                best = (v, al, lam)
    return best


best = cauta(ALFE, LAME)
larg = best[1] in (ALFE[0], ALFE[-1]) or best[2] in (LAME[0], LAME[-1])
if larg:
    best = cauta(ALFE_LARG, LAME_LARG)
v_r, al, lam = best
e = {"straturi": a.straturi, "alfa": al, "lambda": lam, "grila_largita": larg, "reglaj_bpb_s1": v_r,
     "reglaj_B_s1": bpb(pm_r, "reglaj"), "tabel_sha256": __import__("hashlib").sha256(open(a.tabel, "rb").read()).hexdigest(),
     "seminte": {}}
pt_p = p_tabel("proba", al)
for i, fm in enumerate(modele):
    pm_p = p_model(fm, "proba")
    B = bpb(pm_p, "proba")
    mix = bpb(amesteca(pm_p, pt_p, lam), "proba")
    e["seminte"][str(i + 1)] = {"model": os.path.basename(fm), "proba_bpb": B, "proba_bpb_cu_tabel": mix, "castig": mix / B - 1}
rez = json.load(open(a.iesire)) if os.path.exists(a.iesire) else {}
rez[a.nume] = e
json.dump(rez, open(a.iesire, "w"), indent=1)
print(a.nume, json.dumps(e))
