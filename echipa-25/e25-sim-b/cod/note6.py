# e25-sim-b, SIM-6: alege k, τ, λ pe textul de reglaj și dă nota pe probă (fără magazie, (a), (b)),
# pe toată proba și pe cele două grupe (context de 12 simboluri văzut / nevăzut în A). Scris de noi.
#   python3 note6.py --d /home/claude/sim6 --samanta 1 --iesire ../rezultate/sim6/note-s1.json
import argparse, glob, json, math, os
import numpy as np
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--d", default="/home/claude/sim6"); p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--samanta", type=int, required=True); p.add_argument("--nproba", type=int, default=20480)
p.add_argument("--iesire", required=True)
a = p.parse_args()
cod = Codor(json.load(open(os.path.join(a.date, "contopiri.json"))))
LO = np.array([len(b) for b in cod.octeti], dtype=np.float64)
KS, LAMS, TAUS = (8, 16, 32, 64), (0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5), (0.25, 0.5, 1, 2, 4)
LN2 = math.log(2)


def vecini(prefix, n):
    fs = sorted(glob.glob(prefix + ".*.npz"), key=lambda f: int(f.split(".")[-2].split("-")[0]))
    z = [np.load(f) for f in fs]
    out = {m: (np.concatenate([q["d%d" % m] for q in z])[:n], np.concatenate([q["v%d" % m] for q in z])[:n])
           for m in (0, 1)}
    assert out[0][0].shape[0] == n, (prefix, out[0][0].shape, n)
    return out


def logp_amestec(lp, d, v, tinta, k, tau, lam):
    """log p = log((1-λ)·p_model + λ·p_vecini); la λ = 0 iese exact lp (logaddexp(x, -inf) = x)."""
    dd = d[:, :k].astype(np.float64) / tau
    w = np.exp(-(dd - dd[:, :1]))
    w /= w.sum(1, keepdims=True)
    pv = (w * (v[:, :k] == tinta[:, None])).sum(1)
    with np.errstate(divide="ignore"):
        return np.logaddexp(math.log1p(-lam) + lp.astype(np.float64), (math.log(lam) if lam > 0 else -np.inf) + np.log(pv))


def bpb(logp, tinta, masca=None):
    if masca is None:
        masca = np.ones(len(tinta), bool)
    return float(-logp[masca].sum() / LN2 / LO[tinta[masca]].sum())


def incarca(nume, n=None):
    lp = np.load(os.path.join(a.d, nume + ".lp.npy")); v = np.load(os.path.join(a.d, nume + ".val.npy")).astype(np.int64)
    poz = np.load(os.path.join(a.d, nume + ".poz.npy"))
    return (lp, v, poz) if n is None else (lp[:n], v[:n], poz[:n])


s = a.samanta
Rlp, Rv, _ = incarca("R%d" % s)
Plp_all, Pv_all, _ = incarca("P%d" % s)
Plp, Pv, Ppoz = incarca("P%d" % s, a.nproba)
RV = vecini(os.path.join(a.d, "R%d-vec" % s), len(Rv))
PV = vecini(os.path.join(a.d, "P%d-vec" % s), a.nproba)

# împărțirea: contextul de 12 simboluri care se termină la simbolul curent apare în A?
antr = np.fromfile(os.path.join(a.date, "antr.bin"), dtype=np.uint16).astype(np.uint64)
proba = np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16).astype(np.uint64)


def hasuri(x, n=12):
    h = np.zeros(len(x) - n + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(n):
            h = h * np.uint64(1000003) + x[j:len(x) - n + 1 + j] + np.uint64(1)
    return h


HA = np.unique(hasuri(antr))
HP = hasuri(proba)            # HP[i] = contextul proba[i:i+12], care se termină la proba[i+11]
start = Ppoz - 12             # ținta e proba[poz]; contextul = proba[poz-12 : poz]
vazut = np.zeros(len(Ppoz), bool)
ok = start >= 0
vazut[ok] = np.isin(HP[start[ok]], HA)

rez = {"samanta": s, "pozitii_proba": int(a.nproba), "pozitii_reglaj": int(len(Rv)),
       "fara_magazie_proba_640": bpb(Plp_all.astype(np.float64), Pv_all),
       "context_vazut_procent": round(100 * vazut.mean(), 2)}
grupe = {"tot": None, "context_vazut": vazut, "context_nevazut": ~vazut}
rez["fara_magazie"] = {g: bpb(Plp.astype(np.float64), Pv, m) for g, m in grupe.items()}
for m, nume in ((0, "a_doar_A"), (1, "b_A_plus_B")):
    rd, rv = RV[m]
    med = float(np.median(rd[:, 0]))
    cel, tabel = None, []
    for k in KS:
        for tf in TAUS:
            for lam in LAMS:
                r = bpb(logp_amestec(Rlp, rd, rv, Rv, k, tf * med, lam), Rv)
                tabel.append((r, k, tf, lam))
                if cel is None or r < cel[0]:
                    cel = (r, k, tf, lam)
    r_reg, k, tf, lam = cel
    pd, pv = PV[m]
    lpm = logp_amestec(Plp, pd, pv, Pv, k, tf * med, lam)
    paza = logp_amestec(Plp, pd, pv, Pv, k, tf * med, 0.0)
    rez[nume] = {"ales_pe_reglaj": {"k": k, "tau_ori_mediana": tf, "tau": tf * med, "lambda": lam,
                                     "reglaj_bpb": r_reg, "reglaj_fara_magazie": bpb(Rlp.astype(np.float64), Rv)},
                 "proba": {g: bpb(lpm, Pv, mm) for g, mm in grupe.items()},
                 "paza_lambda0_identic": bool(np.array_equal(paza, Plp.astype(np.float64))),
                 "mediana_d1_reglaj": med,
                 "acord_vecin1_proba_procent": round(100 * float((pv[:, 0] == Pv).mean()), 2)}
    rez[nume]["castig_procent"] = {g: round(100 * (rez[nume]["proba"][g] / rez["fara_magazie"][g] - 1), 3)
                                   for g in grupe}
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1, ensure_ascii=False)
print(json.dumps(rez, indent=1, ensure_ascii=False))
