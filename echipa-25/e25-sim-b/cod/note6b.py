# e25-sim-b, SIM-6b: ca note6.py (SIM-6), cu grila lărgită scrisă în sim6b/PREDICTIE.md înaintea cifrelor:
# alegerea (k, τ, λ) doar pe reglaj; dacă iese la marginea lui λ sau τ, grila se lărgește în direcția aceea
# (λ până la 0,9; τ până la 1/64 sau 16), tot pe reglaj, ÎNAINTE de orice calcul pe probă. Apoi nota pe probă:
# fără magazie, (a) doar A, (b) A + B; pe toată proba și pe grupe (context de 12 simboluri văzut în A / restul;
# văzut în A sau B / nevăzut nicăieri); plus costul (ms de căutare pe poziție, GB de magazie). Scris de noi.
#   python3 note6b.py --samanta 1 --jurnal /home/claude/sim6b/lant1.log
import argparse, glob, json, math, os
import numpy as np
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--d", default="/home/claude/sim6b"); p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--samanta", type=int, required=True); p.add_argument("--nproba", type=int, default=20480)
p.add_argument("--jurnal", default="")
p.add_argument("--iesire", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "sim6b"))
a = p.parse_args()
LO = np.array([len(b) for b in Codor(json.load(open(os.path.join(a.date, "contopiri.json")))).octeti], dtype=np.float64)
KS = [8, 16, 32, 64, 128, 256]
LAMS = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5, 0.6, 0.7]
TAUS = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1, 2, 4]
LN2 = math.log(2)


def vecini(prefix, n):
    fs = sorted(glob.glob(prefix + ".*.npz"), key=lambda f: int(f.split(".")[-2].split("-")[0]))
    z = [np.load(f) for f in fs]
    out = {m: (np.concatenate([q["d%d" % m] for q in z])[:n], np.concatenate([q["v%d" % m] for q in z])[:n])
           for m in (0, 1)}
    assert out[0][0].shape[0] == n, (prefix, out[0][0].shape, n)
    return out


def logp_amestec(lp, d, v, tinta, k, tau, lam):
    """log p = log((1-λ)·p_model + λ·p_vecini); la λ = 0 iese exact lp."""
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
    f = lambda e: np.load(os.path.join(a.d, nume + e))
    lp, v, poz = f(".lp.npy"), f(".val.npy").astype(np.int64), f(".poz.npy")
    return (lp, v, poz) if n is None else (lp[:n], v[:n], poz[:n])


def alege(Rlp, rd, rv, Rv, med):
    """Cea mai bună (k, τ, λ) pe reglaj; lărgește grila la margine (doar λ și τ), notând lărgirile."""
    lams, taus, largiri, cache = list(LAMS), list(TAUS), [], {}
    while True:
        cel = None
        for k in KS:
            for tf in taus:
                for lam in lams:
                    if (k, tf, lam) not in cache:
                        cache[(k, tf, lam)] = bpb(logp_amestec(Rlp, rd, rv, Rv, k, tf * med, lam), Rv)
                    r = cache[(k, tf, lam)]
                    if cel is None or r < cel[0]:
                        cel = (r, k, tf, lam)
        r, k, tf, lam = cel
        sch = False
        if lam == lams[-1] and lam < 0.9 - 1e-9:
            lams.append(round(lam + 0.1, 2)); largiri.append("λ → %.1f" % lams[-1]); sch = True
        if tf == taus[0] and tf > 1 / 64 + 1e-12:
            taus.insert(0, tf / 2); largiri.append("τ → 1/%d" % round(1 / taus[0])); sch = True
        if tf == taus[-1] and tf < 16 - 1e-9:
            taus.append(tf * 2); largiri.append("τ → %g" % taus[-1]); sch = True
        if not sch:
            margine = [n for n, c in (("k = 256", k == KS[-1]), ("λ = 0,9", lam >= 0.9 - 1e-9),
                                       ("τ = 1/64", tf <= 1 / 64 + 1e-12), ("τ = 16", tf >= 16 - 1e-9),
                                       ("λ = 0,05", lam == LAMS[0]), ("k = 8", k == KS[0])) if c]
            return cel, largiri, margine


def hasuri(x, n=12):
    x = x.astype(np.uint64); h = np.zeros(len(x) - n + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(n):
            h = h * np.uint64(1000003) + x[j:len(x) - n + 1 + j] + np.uint64(1)
    return h


s = a.samanta
Rlp, Rv, _ = incarca("R%d" % s)
Plp_all, Pv_all, _ = incarca("P%d" % s)
Plp, Pv, Ppoz = incarca("P%d" % s, a.nproba)
RV = vecini(os.path.join(a.d, "R%d-vec" % s), len(Rv))

# 1) alegerea pe reglaj, pentru ambele magazii, înainte de a încărca vecinii probei
alese = {}
for m, nume in ((0, "a_doar_A"), (1, "b_A_plus_B")):
    rd, rv = RV[m]
    med = float(np.median(rd[:, 0]))
    alese[nume] = (alege(Rlp, rd, rv, Rv, med), med)
    print(nume, alese[nume], flush=True)

# 2) abia acum proba
PV = vecini(os.path.join(a.d, "P%d-vec" % s), a.nproba)
rd_ = lambda f: np.fromfile(os.path.join(a.date, f), dtype=np.uint16)
HA, HB = np.unique(hasuri(rd_("antr.bin"))), np.unique(hasuri(rd_("B.bin")))
HP = hasuri(rd_("proba.bin"))
st = Ppoz - 12
inA, inB = np.zeros(len(Ppoz), bool), np.zeros(len(Ppoz), bool)
ok = st >= 0
inA[ok] = np.isin(HP[st[ok]], HA); inB[ok] = np.isin(HP[st[ok]], HB)
grupe = {"tot": np.ones(len(Ppoz), bool), "context_vazut": inA, "context_nevazut": ~inA,
         "vazut_in_A_sau_B": inA | inB, "nevazut_nicaieri": ~(inA | inB)}

rez = {"samanta": s, "pozitii_proba": int(a.nproba), "pozitii_reglaj": int(len(Rv)),
       "fara_magazie_proba_640": bpb(Plp_all.astype(np.float64), Pv_all),
       "procente": {g: round(100 * mm.mean(), 2) for g, mm in grupe.items()},
       "fara_magazie": {g: bpb(Plp.astype(np.float64), Pv, mm) for g, mm in grupe.items()},
       "reglaj_fara_magazie": bpb(Rlp.astype(np.float64), Rv)}
for m, nume in ((0, "a_doar_A"), (1, "b_A_plus_B")):
    ((r_reg, k, tf, lam), largiri, margine), med = alese[nume]
    pd, pv = PV[m]
    lpm = logp_amestec(Plp, pd, pv, Pv, k, tf * med, lam)
    paza = logp_amestec(Plp, pd, pv, Pv, k, tf * med, 0.0)
    rez[nume] = {"ales_pe_reglaj": {"k": k, "tau_ori_mediana": tf, "tau": tf * med, "lambda": lam, "reglaj_bpb": r_reg,
                                     "largiri_grila": largiri, "la_margine": margine},
                 "proba": {g: bpb(lpm, Pv, mm) for g, mm in grupe.items()},
                 "paza_lambda0_identic": bool(np.array_equal(paza, Plp.astype(np.float64))),
                 "mediana_d1_reglaj": med,
                 "acord_vecin1_proba_procent": round(100 * float((pv[:, 0] == Pv).mean()), 2)}
    rez[nume]["castig_procent"] = {g: round(100 * (rez[nume]["proba"][g] / rez["fara_magazie"][g] - 1), 3) for g in grupe}

# 3) costul
nA = np.load(os.path.join(a.d, "A%d.val.npy" % s)).shape[0]; nB = np.load(os.path.join(a.d, "B%d.val.npy" % s)).shape[0]
rez["cost"] = {"pozitii_magazie_A": int(nA), "pozitii_magazie_A_plus_B": int(nA + nB),
               "GB_A": round(nA * 256 * 2 / 1e9, 2), "GB_A_plus_B": round((nA + nB) * 256 * 2 / 1e9, 2)}
if a.jurnal and os.path.exists(a.jurnal):
    sec = [json.loads(l) for l in open(a.jurnal) if l.startswith("{") and '"gata"' in l and "/P%d-vec" % s in l]
    if sec:
        tot = sum(x["sec"] for x in sec); n = sum(x["bucata"][1] - x["bucata"][0] for x in sec)
        rez["cost"]["ms_pe_pozitie_cautare_A_plus_B_k256"] = round(1000 * tot / n, 1)
json.dump(rez, open(os.path.join(a.iesire, "note-s%d.json" % s), "w"), indent=1, ensure_ascii=False)
print(json.dumps(rez, indent=1, ensure_ascii=False))
