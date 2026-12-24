# e25-memoria, SIM-G2 „memoria care nu recită”: generarea cu frânele (a) λ după siguranța modelului,
# (b) frâna de recitare (semnul din tabelul tăiat: urmare unică), (c) doar contextele scurte. Scris de noi.
# Pornește de la simG_gen.py (același amestec, aceleași semințe ale tragerilor, aceleași începuturi la proba).
#   python3 simG2_gen.py --date /home/claude/sim-v4k --samanta 1 --model /home/claude/m1/v4096-s1.pt \
#       --tabel /home/claude/g2/lucru/v4096-T1-a34b.tab --lib <libnumarari_c.so> --set reglaj \
#       --iesiri ../rezultate/simG2/iesiri --rez ../rezultate/simG2 --brate oprit,a34b,ap0.4,b:k4m2,c3 --moduri argmax,T0.8
# Brațele: oprit | a34b | ap<λ0> (λ = λ0·(1−p_max)) | at<τ> (λ = 0,4 dacă p_max < τ) | b:k<k>m<m> | c<n>.
# SIMULARE pe procesor. Folosește modelul comun e25-sim-a/cod/model.py (import, neschimbat).
import argparse, ctypes, hashlib, json, os, re, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--model", required=True)
p.add_argument("--tabel", required=True)
p.add_argument("--lib", required=True)
p.add_argument("--set", default="proba", choices=["proba", "reglaj"])
p.add_argument("--iesiri", required=True)
p.add_argument("--rez", required=True)
p.add_argument("--brate", required=True)
p.add_argument("--moduri", default="argmax,T0.8")
p.add_argument("--trageri", type=int, default=1)
p.add_argument("--vocab", type=int, default=4096)
p.add_argument("--straturi", type=int, default=4, help="SIM-G3: modelul 8 × 256 (implicit 4 = exact SIM-G2)")
p.add_argument("--fire", type=int, default=2)
p.add_argument("--inceput", type=int, default=32)
p.add_argument("--lungime", type=int, default=96)
p.add_argument("--alfa", type=float, default=4.0)
p.add_argument("--lam", type=float, default=0.4)
p.add_argument("--pas", type=int, default=0, help="pasul ferestrelor (0 = 6 la proba, 12 la reglaj); la 16.384 proba are doar 1.009 ferestre → 5")
a = p.parse_args()
torch.set_num_threads(a.fire)
V, K, W = a.vocab, 4, 129
RASP, PAS = (200, 6) if a.set == "proba" else (100, 12)
if a.pas:
    PAS = a.pas
os.makedirs(a.iesiri, exist_ok=True)
os.makedirs(a.rez, exist_ok=True)

text = np.fromfile(os.path.join(a.date, a.set + ".bin"), dtype=np.uint16)
NW = text.size // W
idx = [i * PAS for i in range(RASP)]
assert idx[-1] < NW
fer = np.stack([text[i * W:(i + 1) * W] for i in idx])
inceputuri = fer[:, :a.inceput].astype(np.int64)
fa = os.path.join(a.iesiri, "adevarat-%s.npy" % a.set)
if not os.path.exists(fa):
    np.save(fa, fer[:, a.inceput:a.inceput + a.lungime])

m = Model(vocab=V, straturi=a.straturi)
m.load_state_dict(torch.load(a.model))
m.eval()

lib = ctypes.CDLL(a.lib)
lib.nm2_deschide.restype = ctypes.c_void_p
lib.nm2_deschide.argtypes = [ctypes.c_char_p, ctypes.c_size_t]
lib.nm2_distributie.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint16), ctypes.c_size_t,
                                ctypes.c_double, ctypes.POINTER(ctypes.c_double)]
lib.nm2_urmare_unica.restype = ctypes.c_int32
lib.nm2_urmare_unica.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint16), ctypes.c_size_t, ctypes.c_size_t]
OCT = open(a.tabel, "rb").read()          # octeții rămân în Python cât trăiește mânerul
H = lib.nm2_deschide(OCT, len(OCT))
assert H
SHA_TAB = hashlib.sha256(OCT).hexdigest()
pt = np.zeros(V, dtype=np.float64)
pt_ptr = pt.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
U16 = ctypes.POINTER(ctypes.c_uint16)


def regula(nume):
    """(fel, parametri) pentru un braț."""
    if nume in ("oprit", "a34b"):
        return nume, {}
    r = re.fullmatch(r"ap([\d.]+)", nume)
    if r:
        return "ap", {"lam0": float(r.group(1))}
    r = re.fullmatch(r"at([\d.]+)", nume)
    if r:
        return "at", {"tau": float(r.group(1))}
    r = re.fullmatch(r"b:k(\d)m(\d+)", nume)
    if r:
        return "b", {"k": int(r.group(1)), "m": int(r.group(2))}
    r = re.fullmatch(r"c(\d)b:k(\d)m(\d+)", nume)       # în plus (nu în PREDICTIE): (c) și (b) împreună
    if r:
        return "cb", {"n": int(r.group(1)), "k": int(r.group(2)), "m": int(r.group(3))}
    r = re.fullmatch(r"c(\d)", nume)
    if r:
        return "c", {"n": int(r.group(1))}
    raise SystemExit("braț necunoscut: " + nume)


@torch.no_grad()
def genereaza(nume, temp, sam_trageri):
    fel, par = regula(nume)
    B = inceputuri.shape[0]
    seq = torch.from_numpy(inceputuri.copy())
    rng = [np.random.default_rng([sam_trageri, b]) for b in range(B)]
    r = np.zeros(B, dtype=np.int64)          # (b): pași forțați la rând
    pornit, lam_sum, pasi = 0, 0.0, 0
    for _ in range(a.lungime):
        pm = torch.softmax(m(seq[:, -128:])[:, -1].double(), -1).numpy()
        s = seq.numpy()
        unic = np.full(B, -1, dtype=np.int64)
        if fel != "oprit":
            pmax = pm.max(1)
            for b in range(B):
                if fel == "ap":
                    lam = par["lam0"] * (1.0 - pmax[b])
                elif fel == "at":
                    lam = a.lam if pmax[b] < par["tau"] else 0.0
                elif fel in ("b", "cb"):
                    c = np.ascontiguousarray(s[b, -K:].astype(np.uint16))
                    unic[b] = lib.nm2_urmare_unica(H, c.ctypes.data_as(U16), K, par["k"])
                    lam = 0.0 if r[b] >= par["m"] else a.lam
                else:
                    lam = a.lam
                pasi += 1
                lam_sum += lam
                if lam > 0.0:
                    pornit += 1
                    n = par["n"] if fel in ("c", "cb") else K
                    c = np.ascontiguousarray(s[b, -n:].astype(np.uint16))
                    lib.nm2_distributie(H, c.ctypes.data_as(U16), n, a.alfa, pt_ptr)
                    pm[b] = (1.0 - lam) * pm[b] + lam * pt
        if temp == 0.0:
            y = pm.argmax(1)
        else:
            q = pm ** (1.0 / temp)
            q /= q.sum(1, keepdims=True)
            cs = np.cumsum(q, 1)
            y = np.array([min(int(np.searchsorted(cs[b], rng[b].random() * cs[b, -1], side="right")), V - 1)
                          for b in range(B)])
        if fel in ("b", "cb"):
            r = np.where((unic >= 0) & (unic == y), r + 1, 0)
        seq = torch.cat([seq, torch.from_numpy(y.astype(np.int64))[:, None]], 1)
    g = seq[:, a.inceput:].numpy().astype(np.uint16)
    return g, {"parte_pasi_cu_memoria": pornit / pasi if pasi else 0.0, "lambda_mediu": lam_sum / pasi if pasi else 0.0}


for nume in a.brate.split(","):
    for mod in a.moduri.split(","):
        temp = 0.0 if mod == "argmax" else float(mod[1:])
        et = "%s-v%d-s%d-%s-%s-t%d" % (a.set, V, a.samanta, nume.replace(":", ""), mod, a.trageri)
        if nume != "oprit" and a.lam != 0.4:   # în plus: alt λ₀
            et += "-lam%g" % a.lam
        fj = os.path.join(a.rez, "gen-" + et + ".json")
        if os.path.exists(fj):
            continue
        t0 = time.time()
        g, info = genereaza(nume, temp, a.trageri)
        np.save(os.path.join(a.iesiri, et + ".npy"), g)
        d = {"eticheta": et, "set": a.set, "vocab": V, "samanta_model": a.samanta, "brat": nume, "regula": regula(nume),
             "temp": temp, "samanta_trageri": a.trageri, "alfa": a.alfa, "lambda0": a.lam, "raspunsuri": int(g.shape[0]),
             "simboluri": int(g.shape[1]), "ferestre": "i*%d, i<%d" % (PAS, RASP), "sha256_tabel": SHA_TAB,
             "sha256_iesire": hashlib.sha256(g.tobytes()).hexdigest(), "sec": round(time.time() - t0, 1),
             "torch": torch.__version__, "fire": a.fire, "straturi": a.straturi}
        d.update(info)
        json.dump(d, open(fj, "w"), indent=1)
        print(et, d["sec"], "s", round(info["parte_pasi_cu_memoria"], 3), flush=True)
