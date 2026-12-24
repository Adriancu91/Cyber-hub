# e25-memoria, SIM-M1: amestecul la ieșire, reglajul (α, λ) doar pe reglaj, apoi proba. Scris de noi.
#   python3 simM1_eval.py --date /home/claude/sim-v16k --vocab 16384 --unealta <unealta rust> \
#       --lucru /home/claude/m1 --iesire ../rezultate/simM1/eval-v16384.json
# SIMULARE pe procesor. Tabelele le face și le citește crate-ul `numarari` (identic cu oracolul Python).
import argparse, json, math, os, subprocess, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--vocab", type=int, required=True)
p.add_argument("--unealta", required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--seminte", default="1,2")
p.add_argument("--fire", type=int, default=2)
a = p.parse_args()
torch.set_num_threads(a.fire)
V, FER, W = a.vocab, 128, 129
L = a.lucru
ALFE = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8]
ALFE_LARG = [1 / 256, 1 / 128, 1 / 64, 1 / 32] + ALFE + [16, 32, 64]
LAME = [round(0.05 * i, 2) for i in range(1, 15)]
LAME_LARG = [0.01, 0.02, 0.03] + LAME + [0.75, 0.8, 0.85, 0.9, 0.95]

cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
lung = np.array([len(b) for b in cod.octeti], dtype=np.float64)
sim = {n: np.fromfile(os.path.join(a.date, n + ".bin"), dtype=np.uint16) for n in ("antr", "proba", "reglaj", "plus")}


def tinte(n):
    """Indicii țintelor din ferestrele fixe de 129 (toate în afară de primul din fereastră)."""
    nw = sim[n].size // W
    i = np.arange(nw * W).reshape(nw, W)[:, 1:].reshape(-1)
    return i


IDX = {n: tinte(n) for n in ("proba", "reglaj")}
OCT = {n: lung[sim[n][IDX[n]]].sum() for n in IDX}

# tabelele: T1 = A; T2 = A + plus
tab = {}
for nume, parti in (("T1", ["antr"]), ("T2", ["antr", "plus"])):
    ft = os.path.join(L, "v%d-%s.tab" % (V, nume))
    if not os.path.exists(ft):
        fs = os.path.join(L, "v%d-%s.bin" % (V, nume))
        np.concatenate([sim[x] for x in parti]).tofile(fs)
        out = subprocess.run([a.unealta, "construieste", fs, str(V), "4", "1000000000", ft],
                             capture_output=True, text=True, check=True).stdout
        json.dump(json.loads(out), open(ft + ".json", "w"))
    tab[nume] = {"fisier": ft, "info": json.load(open(ft + ".json"))}


def p_tabel(nume, text, alfa):
    f = os.path.join(L, "pt-v%d-%s-%s-%r.f64" % (V, nume, text, alfa))
    if not os.path.exists(f):
        fq = os.path.join(L, "v%d-%s.bin" % (V, text))
        if not os.path.exists(fq):
            sim[text].tofile(fq)
        subprocess.run([a.unealta, "prob_fer", tab[nume]["fisier"], fq, repr(alfa), str(W), f], check=True)
    return np.fromfile(f, dtype="<f8")[IDX[text]]


@torch.no_grad()
def p_model(s, text):
    f = os.path.join(L, "pm-v%d-s%d-%s.npy" % (V, s, text))
    if os.path.exists(f):
        return np.load(f)
    m = Model(vocab=V)
    m.load_state_dict(torch.load(os.path.join(L, "v%d-s%d.pt" % (V, s))))
    m.eval()
    x = torch.from_numpy(sim[text][:(sim[text].size // W) * W].astype(np.int64)).view(-1, W)
    out = []
    for i in range(0, x.size(0), 64):
        b = x[i:i + 64]
        lp = torch.log_softmax(m(b[:, :-1]).double(), -1)
        out.append(lp.gather(-1, b[:, 1:].unsqueeze(-1)).squeeze(-1).exp().reshape(-1))
    r = torch.cat(out).numpy()
    np.save(f, r)
    return r


def amesteca(pm, pt, lam):
    return pm if lam == 0.0 else (1.0 - lam) * pm + lam * pt


def bpb(pr, text):
    return float(-np.log(pr).sum() / math.log(2) / OCT[text])


# categoriile țintei
def categorie(b):
    sp = b[:1] == b" "
    c = (b[1:] if sp else b)[:4].decode("utf-8", errors="ignore")[:1]
    if c.isdigit():
        return 3
    if c.isalpha() and c.isupper():
        return 2
    return 1 if sp else 0


NUME_CAT = ["continuare", "inceput_cuvant", "nume", "cifre"]
cat_v = np.array([categorie(b) for b in cod.octeti])
cat_p = cat_v[sim["proba"][IDX["proba"]]]
# văzut / nevăzut: cele 12 simboluri care se termină cu ținta apar în A
def hash12(x):
    x = x.astype(np.uint64)
    h = np.zeros(x.size - 11, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(12):
            h = h * np.uint64(1000003) + x[j:x.size - 11 + j] + np.uint64(1)
    return h


hA = np.unique(hash12(sim["antr"]))
hp = hash12(sim["proba"])
vaz_stream = np.zeros(sim["proba"].size, dtype=bool)
k = np.searchsorted(hA, hp)
k[k >= hA.size] = 0
vaz_stream[11:] = hA[k] == hp
vaz = vaz_stream[IDX["proba"]]

rez = {"vocab": V, "fereastra": W, "tinte_proba": int(IDX["proba"].size), "tinte_reglaj": int(IDX["reglaj"].size),
       "octeti_proba": OCT["proba"], "octeti_reglaj": OCT["reglaj"],
       "tabele": {n: tab[n]["info"] for n in tab}, "parte_vazut": float(vaz.mean()),
       "parte_categorii": {NUME_CAT[c]: float((cat_p == c).mean()) for c in range(4)}, "seminte": {}}
t0 = time.time()
for s in [int(x) for x in a.seminte.split(",")]:
    pm_r, pm_p = p_model(s, "reglaj"), p_model(s, "proba")
    r = {"B0_proba": bpb(pm_p, "proba"), "B0_reglaj": bpb(pm_r, "reglaj")}
    for nume in ("T1", "T2"):
        # reglajul: doar pe „reglaj”
        def cauta(alfe, lame):
            best = None
            for al in alfe:
                pt = p_tabel(nume, "reglaj", al)
                for lam in lame:
                    v = bpb(amesteca(pm_r, pt, lam), "reglaj")
                    if best is None or v < best[0]:
                        best = (v, al, lam)
            return best
        best = cauta(ALFE, LAME)
        larg = False
        if best[1] in (ALFE[0], ALFE[-1]) or best[2] in (LAME[0], LAME[-1]):
            larg = True
            best = cauta(ALFE_LARG, LAME_LARG)
        v_r, al, lam = best
        pt_p = p_tabel(nume, "proba", al)
        pmix = amesteca(pm_p, pt_p, lam)
        b_mix = bpb(pmix, "proba")
        # λ = 0 trebuie să dea exact B0
        z = amesteca(pm_p, pt_p, 0.0)
        e = {"alfa": al, "lambda": lam, "grila_largita": larg,
             "la_margine_dupa_largire": larg and (al in (ALFE_LARG[0], ALFE_LARG[-1]) or lam in (LAME_LARG[0], LAME_LARG[-1])),
             "reglaj_bpb": v_r, "proba_bpb": b_mix, "castig": b_mix / r["B0_proba"] - 1,
             "tabel_singur_proba_bpb": bpb(pt_p, "proba"),
             "lambda0_identic_B0": bool(np.array_equal(z, pm_p)) and bpb(z, "proba") == r["B0_proba"]}
        # împărțirile (pe biți)
        b0 = -np.log2(pm_p)
        bm = -np.log2(pmix)
        dif_tot = (b0 - bm).sum()
        e["categorii"] = {}
        for c in range(4):
            m = cat_p == c
            e["categorii"][NUME_CAT[c]] = {"castig": float(bm[m].sum() / b0[m].sum() - 1),
                                           "parte_din_castig": float((b0[m] - bm[m]).sum() / dif_tot)}
        e["vazut"] = {"castig": float(bm[vaz].sum() / b0[vaz].sum() - 1)}
        e["nevazut"] = {"castig": float(bm[~vaz].sum() / b0[~vaz].sum() - 1)}
        e["biti_B0_vazut_nevazut"] = [float(b0[vaz].sum()), float(b0[~vaz].sum())]
        r[nume] = e
    rez["seminte"][str(s)] = r
    print(s, json.dumps(r), flush=True)
ss = list(rez["seminte"].values())
if len(ss) == 2:
    b = [x["B0_proba"] for x in ss]
    rez["zgomot_B0"] = abs(b[0] - b[1]) / (sum(b) / 2)
    for nume in ("T1", "T2"):
        rez["castig_mediu_" + nume] = sum(x[nume]["castig"] for x in ss) / 2
rez["sec"] = round(time.time() - t0, 1)
json.dump(rez, open(a.iesire, "w"), indent=1)
