# e25-memoria, SIM-G: ce face memoria (tabelul de numărări) cu textul SCRIS de model. Scris de noi.
# 200 de începuturi din proba nevăzută, 96 de simboluri generate, cu și fără tabel, argmax și temperatură 0,8.
# Fiecare braț se salvează separat (ieșirile în afara hub-ului, măsurile mici în hub); o rulare sare peste brațele gata.
#   python3 simG_gen.py --date /home/claude/sim-v4k --samanta 1 --lucru /home/claude/m1 \
#       --lib <libnumarari_c.so> --iesiri /home/claude/g --rez ../rezultate/simG
# SIMULARE pe procesor. Folosește modelul comun e25-sim-a/cod/model.py (import, neschimbat).
import argparse, ctypes, json, os, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--samanta", type=int, required=True)
p.add_argument("--lucru", required=True)
p.add_argument("--lib", required=True)
p.add_argument("--iesiri", required=True)
p.add_argument("--rez", required=True)
p.add_argument("--fire", type=int, default=2)
p.add_argument("--raspunsuri", type=int, default=200)
p.add_argument("--pas_fereastra", type=int, default=6)
p.add_argument("--inceput", type=int, default=32)
p.add_argument("--lungime", type=int, default=96)
p.add_argument("--alfa", type=float, default=4.0)
p.add_argument("--lam", type=float, default=0.4)
p.add_argument("--temp", type=float, default=0.8)
p.add_argument("--brate", default="toate")
a = p.parse_args()
torch.set_num_threads(a.fire)
V, K, W = 4096, 4, 129
os.makedirs(a.iesiri, exist_ok=True)
os.makedirs(a.rez, exist_ok=True)

proba = np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16)
NW = proba.size // W
idx = [i * a.pas_fereastra for i in range(a.raspunsuri)]
assert idx[-1] < NW
fer = np.stack([proba[i * W:(i + 1) * W] for i in idx])          # [200, 129]
inceputuri = fer[:, :a.inceput].astype(np.int64)
np.save(os.path.join(a.iesiri, "adevarat.npy"), fer[:, a.inceput:a.inceput + a.lungime])

m = Model(vocab=V)
m.load_state_dict(torch.load(os.path.join(a.lucru, "v%d-s%d.pt" % (V, a.samanta))))
m.eval()

lib = ctypes.CDLL(a.lib)
for pre in ("nm", "nm2"):
    getattr(lib, pre + "_deschide").restype = ctypes.c_void_p
    getattr(lib, pre + "_deschide").argtypes = [ctypes.c_char_p, ctypes.c_size_t]
    getattr(lib, pre + "_distributie").argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint16), ctypes.c_size_t,
                                                   ctypes.c_double, ctypes.POINTER(ctypes.c_double)]
TAB = {}
for nume, fis, pre in (("v1", "v4096-T1.tab", "nm"), ("a34b", "v4096-T1-a34b.tab", "nm2")):
    d = open(os.path.join(a.lucru, fis), "rb").read()      # octeții rămân în Python cât trăiește mânerul
    h = getattr(lib, pre + "_deschide")(d, len(d))
    assert h, nume
    TAB[nume] = (d, h, getattr(lib, pre + "_distributie"))

pt = np.zeros(V, dtype=np.float64)
pt_ptr = pt.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


@torch.no_grad()
def genereaza(tabel, temp, sam_trageri):
    B = inceputuri.shape[0]
    seq = torch.from_numpy(inceputuri.copy())
    rng = [np.random.default_rng([sam_trageri, b]) for b in range(B)]
    for _ in range(a.lungime):
        pm = torch.softmax(m(seq[:, -128:])[:, -1].double(), -1).numpy()
        if tabel is not None:
            _, h, f = TAB[tabel]
            s = seq.numpy()
            for b in range(B):
                c = np.ascontiguousarray(s[b, -K:].astype(np.uint16))
                f(h, c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint16)), K, a.alfa, pt_ptr)
                pm[b] = (1.0 - a.lam) * pm[b] + a.lam * pt
        if temp == 0.0:
            y = pm.argmax(1)
        else:
            q = pm ** (1.0 / temp)
            q /= q.sum(1, keepdims=True)
            cs = np.cumsum(q, 1)
            y = np.array([min(int(np.searchsorted(cs[b], rng[b].random() * cs[b, -1], side="right")), V - 1)
                          for b in range(B)])
        seq = torch.cat([seq, torch.from_numpy(y.astype(np.int64))[:, None]], 1)
    return seq[:, a.inceput:].numpy().astype(np.uint16)


BRATE = [("oprit", None, 0.0, 1), ("v1", "v1", 0.0, 1), ("a34b", "a34b", 0.0, 1),
         ("oprit", None, a.temp, 1), ("v1", "v1", a.temp, 1), ("a34b", "a34b", a.temp, 1),
         ("oprit", None, a.temp, 2)]
for nume, tabel, temp, st in BRATE:
    eticheta = "s%d-%s-%s-t%d" % (a.samanta, nume, "argmax" if temp == 0 else "T%g" % temp, st)
    if tabel is not None and a.lam != 0.4:  # în plus (nu în verdict): alt λ la generare
        eticheta += "-lam%g" % a.lam
    if a.brate != "toate" and eticheta not in a.brate.split(","):
        continue
    fo = os.path.join(a.iesiri, eticheta + ".npy")
    fj = os.path.join(a.rez, "gen-" + eticheta + ".json")
    if os.path.exists(fj):
        continue
    t0 = time.time()
    g = genereaza(tabel, temp, st)
    np.save(fo, g)
    json.dump({"eticheta": eticheta, "samanta_model": a.samanta, "tabel": tabel or "oprit", "temp": temp,
               "samanta_trageri": st, "alfa": a.alfa, "lambda": a.lam if tabel else 0.0,
               "raspunsuri": int(g.shape[0]), "simboluri": int(g.shape[1]), "ferestre_proba": idx[:3] + ["..."],
               "sha256_iesire": __import__("hashlib").sha256(g.tobytes()).hexdigest(),
               "sec": round(time.time() - t0, 1), "torch": torch.__version__, "fire": a.fire},
              open(fj, "w"), indent=1)
    print(eticheta, round(time.time() - t0, 1), "s", flush=True)
