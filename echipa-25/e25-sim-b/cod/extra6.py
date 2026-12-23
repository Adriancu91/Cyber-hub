# e25-sim-b, SIM-6: lămurire în plus (nu prag, nu e în PREDICTIE.md; adăugată după ce am văzut cifrele lui s1):
# aceeași notă, dar grupele după „contextul de 12 simboluri apare în A + B” (nu doar în A), ca să se vadă
# dacă partea adusă de B vine din șabloane repetate. Folosește parametrii aleși deja pe reglaj (note-s<S>.json).
#   python3 extra6.py --samanta 1
import argparse, glob, json, math, os
import numpy as np
from bpe import Codor

p = argparse.ArgumentParser()
p.add_argument("--d", default="/home/claude/sim6"); p.add_argument("--date", default="/home/claude/simb-date")
p.add_argument("--samanta", type=int, required=True); p.add_argument("--nproba", type=int, default=20480)
a = p.parse_args()
s, n = a.samanta, a.nproba
LO = np.array([len(b) for b in Codor(json.load(open(os.path.join(a.date, "contopiri.json")))).octeti], dtype=np.float64)
note = json.load(open(os.path.join(os.path.dirname(__file__), "..", "rezultate", "sim6", "note-s%d.json" % s)))
lp = np.load(os.path.join(a.d, "P%d.lp.npy" % s))[:n].astype(np.float64)
v = np.load(os.path.join(a.d, "P%d.val.npy" % s))[:n].astype(np.int64)
poz = np.load(os.path.join(a.d, "P%d.poz.npy" % s))[:n]
fs = sorted(glob.glob(os.path.join(a.d, "P%d-vec.*.npz" % s)), key=lambda f: int(f.split(".")[-2].split("-")[0]))
z = [np.load(f) for f in fs]


def amestec(d, vv, k, tau, lam):
    dd = d[:, :k].astype(np.float64) / tau
    w = np.exp(-(dd - dd[:, :1])); w /= w.sum(1, keepdims=True)
    pv = (w * (vv[:, :k] == v[:, None])).sum(1)
    with np.errstate(divide="ignore"):
        return np.logaddexp(math.log1p(-lam) + lp, math.log(lam) + np.log(pv))


def hasuri(x, m=12):
    x = x.astype(np.uint64); h = np.zeros(len(x) - m + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(m):
            h = h * np.uint64(1000003) + x[j:len(x) - m + 1 + j] + np.uint64(1)
    return h


rd = lambda f: np.fromfile(os.path.join(a.date, f), dtype=np.uint16)
HA, HB = np.unique(hasuri(rd("antr.bin"))), np.unique(hasuri(rd("B.bin")))
HP = hasuri(rd("proba.bin"))
st = poz - 12
inA, inB = np.zeros(n, bool), np.zeros(n, bool)
ok = st >= 0
inA[ok] = np.isin(HP[st[ok]], HA); inB[ok] = np.isin(HP[st[ok]], HB)
grupe = {"tot": np.ones(n, bool), "vazut_in_A_sau_B": inA | inB, "doar_in_B": inB & ~inA, "nevazut_nicaieri": ~(inA | inB)}
bpb = lambda L, m: float(-L[m].sum() / math.log(2) / LO[v[m]].sum())
rez = {"samanta": s, "procente": {g: round(100 * m.mean(), 2) for g, m in grupe.items()},
       "fara_magazie": {g: bpb(lp, m) for g, m in grupe.items()}}
for mi, nume in ((0, "a_doar_A"), (1, "b_A_plus_B")):
    al = note[nume]["ales_pe_reglaj"]
    L = amestec(np.concatenate([q["d%d" % mi] for q in z])[:n], np.concatenate([q["v%d" % mi] for q in z])[:n],
                al["k"], al["tau"], al["lambda"])
    rez[nume] = {g: round(100 * (bpb(L, m) / rez["fara_magazie"][g] - 1), 3) for g, m in grupe.items()}
out = os.path.join(os.path.dirname(__file__), "..", "rezultate", "sim6", "extra-s%d.json" % s)
json.dump(rez, open(out, "w"), indent=1, ensure_ascii=False)
print(json.dumps(rez, indent=1, ensure_ascii=False))
