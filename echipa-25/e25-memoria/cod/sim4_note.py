# e25-memoria, pasul 4: numărări (T1) + vecini (SIM-6, magazia A) împreună. Scris de noi.
# Vecinii vin din e25-sim-b/cod/sim6.py rulat neschimbat; p_vecini după formula citită în
# e25-sim-b/cod/note6.py (scrisă din nou aici). Pragul: ../sim4/PREDICTIE.md.
#   python3 sim4_note.py --d /home/claude/sim4 --lucru /home/claude/m1 --date /home/claude/sim-v4k \
#       --unealta <unealta rust> --iesire ../rezultate/sim4/note.json
import argparse, glob, json, math, os, subprocess, sys
import numpy as np
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--d", required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--date", required=True)
p.add_argument("--unealta", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--nfer", type=int, default=160)
a = p.parse_args()
V, W = 4096, 129
n = a.nfer * 128
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
LO = np.array([len(b) for b in cod.octeti], dtype=np.float64)
sim = {t: np.fromfile(os.path.join(a.date, t + ".bin"), dtype=np.uint16) for t in ("proba", "reglaj")}
IDX = {t: np.arange(a.nfer * W).reshape(a.nfer, W)[:, 1:].reshape(-1) for t in sim}
TINTA = {t: sim[t][IDX[t]].astype(np.int64) for t in sim}
OCT = {t: LO[TINTA[t]].sum() for t in sim}
ALFE = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2, 4, 8]
LAM_N = [round(0.05 * i, 2) for i in range(0, 13)]
LAM_K = [round(0.05 * i, 2) for i in range(0, 11)]
KS, TAUS = (8, 16, 32, 64), (0.25, 0.5, 1, 2, 4)


def bpb(pr, t):
    return float(-np.log(pr).sum() / math.log(2) / OCT[t])


def p_tabel(t, alfa):
    f = os.path.join(a.lucru, "pt-v%d-T1-%s-%r.f64" % (V, t, alfa))
    if not os.path.exists(f):
        fq = os.path.join(a.lucru, "v%d-%s.bin" % (V, t))
        if not os.path.exists(fq):
            np.fromfile(os.path.join(a.date, t + ".bin"), dtype=np.uint16).tofile(fq)
        subprocess.run([a.unealta, "prob_fer", os.path.join(a.lucru, "v%d-T1.tab" % V), fq, repr(alfa), str(W), f],
                       check=True)
    full = np.fromfile(f, dtype="<f8")
    nw = full.size // W
    return full[np.arange(nw * W).reshape(nw, W)[:, 1:].reshape(-1)][:n]


def vecini(prefix):
    fs = sorted(glob.glob(prefix + ".*.npz"), key=lambda f: int(f.split(".")[-2].split("-")[0]))
    z = [np.load(f) for f in fs]
    d = np.concatenate([q["d0"] for q in z])[:n]
    v = np.concatenate([q["v0"] for q in z])[:n]
    assert d.shape[0] == n
    return d, v


def p_vec(d, v, tinta, k, tau):
    dd = d[:, :k].astype(np.float64) / tau
    w = np.exp(-(dd - dd[:, :1]))
    w /= w.sum(1, keepdims=True)
    return (w * (v[:, :k] == tinta[:, None])).sum(1)


def amesteca(pm, pt, pv, ln, lk):
    if ln == 0.0 and lk == 0.0:
        return pm
    return (1.0 - ln - lk) * pm + ln * pt + lk * pv


rez = {"pozitii": n, "seminte": {}}
for s in (1, 2):
    pm = {t: np.load(os.path.join(a.lucru, "pm-v%d-s%d-%s.npy" % (V, s, t)))[:n] for t in sim}
    # aceleași ținte la sim6 și la mine
    for t, pre in (("proba", "P"), ("reglaj", "R")):
        assert np.array_equal(np.load(os.path.join(a.d, "%s%d.val.npy" % (pre, s)))[:n].astype(np.int64), TINTA[t])
    vd = {t: vecini(os.path.join(a.d, "%s%d-vec" % (pre, s))) for t, pre in (("proba", "P"), ("reglaj", "R"))}
    med = float(np.median(vd["reglaj"][0][:, 0]))
    r = {"B0": bpb(pm["proba"], "proba"), "mediana_d1_reglaj": med}
    # N: doar numărările
    best = None
    for al in ALFE:
        pt = p_tabel("reglaj", al)
        for ln in LAM_N[1:]:
            x = bpb(amesteca(pm["reglaj"], pt, 0, ln, 0.0), "reglaj")
            if best is None or x < best[0]:
                best = (x, al, ln)
    _, al, ln = best
    ptp, ptr = p_tabel("proba", al), p_tabel("reglaj", al)
    r["N"] = {"alfa": al, "lambda_N": ln, "la_margine": al in (ALFE[0], ALFE[-1]) or ln in (LAM_N[1], LAM_N[-1]),
              "bpb": bpb(amesteca(pm["proba"], ptp, 0, ln, 0.0), "proba")}
    # K: doar vecinii
    best = None
    for k in KS:
        for tf in TAUS:
            pv = p_vec(*vd["reglaj"], TINTA["reglaj"], k, tf * med)
            for lk in LAM_K[1:]:
                x = bpb(amesteca(pm["reglaj"], 0, pv, 0.0, lk), "reglaj")
                if best is None or x < best[0]:
                    best = (x, k, tf, lk)
    _, k, tf, lk = best
    pvp = p_vec(*vd["proba"], TINTA["proba"], k, tf * med)
    pvr = p_vec(*vd["reglaj"], TINTA["reglaj"], k, tf * med)
    r["K"] = {"k": k, "tau_ori_mediana": tf, "lambda_K": lk,
              "la_margine": k in (KS[0], KS[-1]) or tf in (TAUS[0], TAUS[-1]) or lk in (LAM_K[1], LAM_K[-1]),
              "bpb": bpb(amesteca(pm["proba"], 0, pvp, 0.0, lk), "proba")}
    # N + K
    best = None
    for ln2 in LAM_N:
        for lk2 in LAM_K:
            if ln2 + lk2 > 0.9 + 1e-12:
                continue
            x = bpb(amesteca(pm["reglaj"], ptr, pvr, ln2, lk2), "reglaj")
            if best is None or x < best[0]:
                best = (x, ln2, lk2)
    _, ln2, lk2 = best
    r["NK"] = {"lambda_N": ln2, "lambda_K": lk2, "bpb": bpb(amesteca(pm["proba"], ptp, pvp, ln2, lk2), "proba"),
               "la_margine": ln2 == LAM_N[-1] or lk2 == LAM_K[-1]}
    r["paza_lambda0_identic"] = bpb(amesteca(pm["proba"], ptp, pvp, 0.0, 0.0), "proba") == r["B0"]
    for b in ("N", "K", "NK"):
        r[b]["castig_bpb"] = r["B0"] - r[b]["bpb"]
        r[b]["castig_procent"] = 100 * (r[b]["bpb"] / r["B0"] - 1)
    rez["seminte"][str(s)] = r
    print(s, json.dumps(r), flush=True)
S = list(rez["seminte"].values())
z = abs(S[0]["B0"] - S[1]["B0"])
G = {b: sum(x[b]["castig_bpb"] for x in S) / 2 for b in ("N", "K", "NK")}
gmax, gmin = max(G["N"], G["K"]), min(G["N"], G["K"])
if G["NK"] >= gmax + 0.75 * gmin and G["NK"] - gmax > 2 * z:
    verdict = "se aduna"
elif G["NK"] < gmax + 0.25 * gmin or G["NK"] - gmax <= 2 * z:
    verdict = "se suprapun"
else:
    verdict = "se aduna in parte"
rez.update({"zgomot_bpb": z, "G_bpb": G, "G_procent": {b: sum(x[b]["castig_procent"] for x in S) / 2 for b in G},
            "fractia_din_cel_mic_adaugata": (G["NK"] - gmax) / gmin if gmin > 0 else None, "verdict": verdict})
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
print(json.dumps({k: v for k, v in rez.items() if k != "seminte"}, indent=1))
