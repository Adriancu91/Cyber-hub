# e25-memoria, SIM-G2: scorul (biți pe octet) cu regulile frânei (a) — λ după siguranța modelului —
# pe reglaj și pe probă, ca să se vadă cât din câștigul lui a34 + b rămâne dacă regula s-ar folosi și la notare.
# Scris de noi. p_tabel vine din unealta Rust (prob_fer2, ca la SIM-T / SIM-G); p_model și p_max din modelul comun.
#   python3 simG2_scor.py --date /home/claude/sim-v4k --unealta <unealta> --tabel <a34b.tab> --modele m1.pt,m2.pt \
#       --lucru /home/claude/g2/lucru --iesire ../rezultate/simG2/scor-v4096.json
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
p.add_argument("--modele", required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--vocab", type=int, default=4096)
p.add_argument("--alfa", type=float, default=4.0)
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
V, W, ALFA = a.vocab, 129, a.alfa
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung = np.array([len(b) for b in cod.octeti], dtype=np.float64)
REGULI = {"oprit": None, "a34b": ("fix", 0.4), "ap0.4": ("p", 0.4), "ap0.8": ("p", 0.8),
          "at0.3": ("t", 0.3), "at0.5": ("t", 0.5)}


def lam_de(regula, pmax):
    fel, x = regula
    if fel == "fix":
        return np.full_like(pmax, x)
    if fel == "p":
        return x * (1.0 - pmax)
    return np.where(pmax < x, 0.4, 0.0)


rez = {"tabel_sha256": __import__("hashlib").sha256(open(a.tabel, "rb").read()).hexdigest(), "alfa": ALFA, "seturi": {}}
for st in ("reglaj", "proba"):
    sim = np.fromfile(os.path.join(a.date, st + ".bin"), dtype=np.uint16)
    nw = sim.size // W
    idx = np.arange(nw * W).reshape(nw, W)[:, 1:].reshape(-1)
    octeti = lung[sim[idx]].sum()
    fq = os.path.join(a.lucru, st + ".bin")
    sim.tofile(fq)
    fp = os.path.join(a.lucru, "pt-%s-v%d.f64" % (st, V))
    if not os.path.exists(fp):
        subprocess.run([a.unealta, "prob_fer2", a.tabel, fq, repr(ALFA), str(W), fp], check=True)
    pt = np.fromfile(fp, dtype="<f8")[idx]
    rez["seturi"][st] = {"octeti_tinte": float(octeti), "pozitii": int(idx.size)}
    for i, fm in enumerate(a.modele.split(",")):
        m = Model(vocab=V)
        m.load_state_dict(torch.load(fm))
        m.eval()
        x = torch.from_numpy(sim[:nw * W].astype(np.int64)).view(-1, W)
        pm, pmax = [], []
        with torch.no_grad():
            for j in range(0, x.size(0), 32):
                b = x[j:j + 32]
                pr = torch.softmax(m(b[:, :-1]).double(), -1)
                pm.append(pr.gather(-1, b[:, 1:].unsqueeze(-1)).squeeze(-1).reshape(-1))
                pmax.append(pr.max(-1).values.reshape(-1))
        pm = torch.cat(pm).numpy()
        pmax = torch.cat(pmax).numpy()
        r = {}
        for nume, reg in REGULI.items():
            if reg is None:
                q = pm
                lm = np.zeros_like(pm)
            else:
                lm = lam_de(reg, pmax)
                q = (1.0 - lm) * pm + lm * pt
            r[nume] = {"bpb": float(-np.log(q).sum() / math.log(2) / octeti), "lambda_mediu": float(lm.mean()),
                       "parte_cu_memoria": float((lm > 0).mean())}
        for nume in REGULI:
            r[nume]["castig"] = r[nume]["bpb"] / r["oprit"]["bpb"] - 1.0
            if nume != "oprit":
                r[nume]["pastrat_din_a34b"] = r[nume]["castig"] / r["a34b"]["castig"]
        rez["seturi"][st]["s%d" % (i + 1)] = r
        print(st, "s%d" % (i + 1), {k: (round(v["bpb"], 4), round(v["castig"] * 100, 2)) for k, v in r.items()}, flush=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
