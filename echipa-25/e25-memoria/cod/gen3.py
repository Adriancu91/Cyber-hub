# e25-memoria, pasul 3: memoria folosită simbol cu simbol la generare (argmax). Scris de noi.
# Fără prag — doar cifre: câte simboluri pe secundă pierde modelul mic și cât RAM ține tabelul.
#   python3 gen3.py --date /home/claude/sim-v16k --vocab 16384 --samanta 1 --lucru /home/claude/m1 \
#       --eval ../rezultate/simM1/eval-v16384.json --lib <libnumarari_c.so> --iesire ../rezultate/pasul3/gen-v16384.json
import argparse, ctypes, json, os, sys, time
import numpy as np
import torch
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "..", "e25-sim-a", "cod"))
from model import Model

p = argparse.ArgumentParser()
p.add_argument("--date", required=True)
p.add_argument("--vocab", type=int, required=True)
p.add_argument("--samanta", type=int, default=1)
p.add_argument("--lucru", required=True)
p.add_argument("--eval", required=True)
p.add_argument("--lib", required=True)
p.add_argument("--iesire", required=True)
p.add_argument("--fire", type=int, default=2)
p.add_argument("--raspunsuri", type=int, default=20)
p.add_argument("--inceput", type=int, default=32)
p.add_argument("--lungime", type=int, default=96)
a = p.parse_args()
torch.set_num_threads(a.fire)
V, K = a.vocab, 4


def rss_kb():
    for l in open("/proc/self/status"):
        if l.startswith("VmRSS:"):
            return int(l.split()[1])


ev = json.load(open(a.eval))["seminte"][str(a.samanta)]["T1"]
ALFA, LAM = ev["alfa"], ev["lambda"]
proba = np.fromfile(os.path.join(a.date, "proba.bin"), dtype=np.uint16)
m = Model(vocab=V)
m.load_state_dict(torch.load(os.path.join(a.lucru, "v%d-s%d.pt" % (V, a.samanta))))
m.eval()

lib = ctypes.CDLL(a.lib)
lib.nm_deschide.restype = ctypes.c_void_p
lib.nm_deschide.argtypes = [ctypes.c_char_p, ctypes.c_size_t]
lib.nm_distributie.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_uint16), ctypes.c_size_t,
                               ctypes.c_double, ctypes.POINTER(ctypes.c_double)]
rss0 = rss_kb()
date_tab = open(os.path.join(a.lucru, "v%d-T1.tab" % V), "rb").read()  # octeții rămân în Python
rss1 = rss_kb()
t0 = time.perf_counter()
h = lib.nm_deschide(date_tab, len(date_tab))
sec_desch = time.perf_counter() - t0
assert h
rss2 = rss_kb()
pt = np.zeros(V, dtype=np.float64)
pt_ptr = pt.ctypes.data_as(ctypes.POINTER(ctypes.c_double))


@torch.no_grad()
def genereaza(inceput, lam):
    seq = list(int(x) for x in inceput)
    t_mod = t_tab = t_mix = 0.0
    for _ in range(a.lungime):
        t = time.perf_counter()
        x = torch.tensor([seq[-128:]], dtype=torch.long)
        pm = torch.softmax(m(x)[0, -1].double(), -1).numpy()
        t_mod += time.perf_counter() - t
        if lam == 0.0:
            y = int(pm.argmax())
        else:
            t = time.perf_counter()
            c = np.array(seq[-K:], dtype=np.uint16)
            lib.nm_distributie(h, c.ctypes.data_as(ctypes.POINTER(ctypes.c_uint16)), c.size, ALFA, pt_ptr)
            t_tab += time.perf_counter() - t
            t = time.perf_counter()
            y = int(((1.0 - lam) * pm + lam * pt).argmax())
            t_mix += time.perf_counter() - t
        seq.append(y)
    return seq[len(inceput):], t_mod, t_tab, t_mix


W = 129
starturi = [(i * 7) % (proba.size // W) * W for i in range(a.raspunsuri)]
rez = {"vocab": V, "samanta": a.samanta, "alfa": ALFA, "lambda": LAM, "fire": a.fire,
       "raspunsuri": a.raspunsuri, "simboluri_inceput": a.inceput, "simboluri_generate": a.lungime,
       "octeti_tabel": len(date_tab), "RAM_kb_citire_fisier": rss1 - rss0, "RAM_kb_deschidere": rss2 - rss1,
       "ms_deschidere_cu_sha": sec_desch * 1e3}
genereaza(proba[:a.inceput], LAM)  # încălzire
# brațele pe rând la fiecare răspuns (nu unul după altul), ca viteza schimbătoare a mașinii din cloud
# să cadă la fel pe toate
BRATE = (("doar_model", 0.0), ("cu_memoria", LAM), ("doar_model_2", 0.0))
acc = {nume: [0.0, 0.0, 0.0, 0.0, []] for nume, _ in BRATE}
for s in starturi:
    for nume, lam in BRATE:
        t = time.perf_counter()
        g, a1, a2, a3 = genereaza(proba[s:s + a.inceput], lam)
        x = acc[nume]
        x[0] += time.perf_counter() - t; x[1] += a1; x[2] += a2; x[3] += a3; x[4].append(g)
n = a.raspunsuri * a.lungime
for nume, _ in BRATE:
    tot, tm, tt, tx, out = acc[nume]
    rez[nume] = {"simboluri_pe_secunda": n / tot, "ms_model_pe_simbol": tm / n * 1e3,
                 "us_tabel_pe_simbol": tt / n * 1e6, "us_amestec_argmax_pe_simbol": tx / n * 1e6}
    rez[nume + "_iesiri"] = out
c = rez["cu_memoria"]
rez["partea_memoriei_din_timpul_cu_memoria"] = (c["us_tabel_pe_simbol"] + c["us_amestec_argmax_pe_simbol"]) / 1e3 / (1e3 / c["simboluri_pe_secunda"])
dm = rez.pop("doar_model_iesiri"); cm = rez.pop("cu_memoria_iesiri"); d2 = rez.pop("doar_model_2_iesiri")
rez["doar_model_repetat_identic"] = dm == d2
rez["simboluri_diferite_cu_memoria"] = sum(x != y for g1, g2 in zip(dm, cm) for x, y in zip(g1, g2))
rez["primul_simbol_diferit"] = [next((i for i, (x, y) in enumerate(zip(g1, g2)) if x != y), None) for g1, g2 in zip(dm, cm)]
v_ref = (rez["doar_model"]["simboluri_pe_secunda"] + rez["doar_model_2"]["simboluri_pe_secunda"]) / 2
rez["pierdere_viteza"] = 1 - rez["cu_memoria"]["simboluri_pe_secunda"] / v_ref
rez["zgomot_viteza_model"] = abs(rez["doar_model"]["simboluri_pe_secunda"] - rez["doar_model_2"]["simboluri_pe_secunda"]) / v_ref
os.makedirs(os.path.dirname(os.path.abspath(a.iesire)), exist_ok=True)
json.dump(rez, open(a.iesire, "w"), indent=1)
print(json.dumps(rez, indent=1))
