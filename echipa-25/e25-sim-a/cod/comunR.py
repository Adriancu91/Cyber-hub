# e25-sim-a, SIM-R: notarea modelelor finale pe ACELEAȘI ferestre de antrenare pentru toate brațele.
# Ferestrele comune = cele 640 alese din textul lui c (c ⊂ e8 ⊂ b ⊂ e2 ⊂ a ⊂ ... : fiecare braț le-a văzut,
# de 1, 2, 4, 8 sau 16 ori; d le-a văzut o dată). Diferența proba − comune e astfel comparabilă între brațe.
# Măsurare adăugată în timpul rulării lui a-s1 (nu schimbă antrenarea și nu intră în prag).
#   python3 comunR.py     → rezultate/simR/comune.json
import json, math, os
import numpy as np
import torch
import torch.nn.functional as F
from model import Model
from bpe import Codor

D = "/home/claude/sim-date"
torch.set_num_threads(2)
L = 129
antr = np.fromfile(os.path.join(D, "antr24.bin"), dtype=np.uint16).astype(np.int64)
W = antr.size // L
fer = torch.from_numpy(antr[:W * L].reshape(W, L))
proba = torch.from_numpy(np.fromfile(os.path.join(D, "proba.bin"), dtype=np.uint16).astype(np.int64))
cod = Codor(json.load(open(os.path.join(D, "contopiri.json"))))
lo = torch.tensor([len(b) for b in cod.octeti], dtype=torch.float64)
U_c = int(W / 16)
X_c = fer[torch.from_numpy(np.sort(np.random.default_rng(1234).choice(U_c, size=640, replace=False)))]
X_p = torch.stack([proba[i * L:(i + 1) * L] for i in range(640)])
# și 640 de ferestre pe care NICIUN braț nu le-a văzut în afară de a (din ultima parte a textului, peste 0,63 S)
X_n = fer[torch.from_numpy(np.sort(np.random.default_rng(99).choice(np.arange(int(W * 0.63) + 1, W), size=640, replace=False)))]


@torch.no_grad()
def bpb(m, X):
    t = 0.0
    for i in range(0, 640, 64):
        x = X[i:i + 64]; y = m(x[:, :-1])
        t += F.cross_entropy(y.reshape(-1, y.size(-1)), x[:, 1:].reshape(-1), reduction="sum").item()
    return t / math.log(2) / lo[X[:, 1:]].sum().item()


out = {}
for b in ["a-s1", "a-s2", "e2-s1", "b-s1", "b-s2", "e8-s1", "c-s1", "c-s2", "d-s1"]:
    f = os.path.join(D, f"R-{b}-final.pt")
    if not os.path.exists(f):
        continue
    m = Model(straturi=4); m.load_state_dict(torch.load(f)); m.eval()
    p, c, n = bpb(m, X_p), bpb(m, X_c), bpb(m, X_n)
    out[b] = {"proba": p, "comune": c, "proba_minus_comune": p - c, "nevazute_de_b_c_d": n}
    print(b, json.dumps(out[b]))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simR", "comune.json"), "w"), indent=1)
