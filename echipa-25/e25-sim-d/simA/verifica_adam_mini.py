# e25-sim-d, SIM-A: verificarea lui Adam-mini (scrisă de noi).
# 1) Cu toate blocurile „pe element”, AdamMini trebuie să dea aceleași greutăți ca AdamW din PyTorch (aceeași rețetă).
# 2) Cu împărțirea pe blocuri: numărul de v-uri și forma lor.
import os, sys, torch
import torch.nn.functional as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "cod"))
from model import Model, optimizator  # noqa: E402
from adam_mini import AdamMini  # noqa: E402
torch.set_num_threads(1)
torch.manual_seed(0)
m1 = Model(vocab=300, d=64, straturi=2, capete=4, fereastra=32)
m2 = Model(vocab=300, d=64, straturi=2, capete=4, fereastra=32)
m2.load_state_dict(m1.state_dict())
o1 = optimizator(m1, 1e-3)
o2 = AdamMini(m2, 1e-3)
for p in o2.fel:
    o2.fel[p] = None
difs = []
for k in range(20):
    x = torch.randint(0, 300, (4, 33))
    # același gradient la amândouă (din m1), ca să se compare doar pasul optimizatorului
    loss = F.cross_entropy(m1(x[:, :-1]).reshape(-1, 300), x[:, 1:].reshape(-1))
    o1.zero_grad(); loss.backward()
    for a_, b_ in zip(m1.parameters(), m2.parameters()):
        b_.grad = a_.grad.clone()
    o1.step(); o2.step()
    difs.append(max((a - b).abs().max().item() for a, b in zip(m1.parameters(), m2.parameters())))
print("diferența după pașii 1, 2, 5, 20:", [difs[i] for i in (0, 1, 4, 19)])
dif = max((a - b).abs().max().item() for a, b in zip(m1.parameters(), m2.parameters()))
print("pe element față de AdamW: cea mai mare diferență după 20 de pași =", dif)
assert dif < 1e-6
m3 = Model(vocab=16384, d=256, straturi=4, capete=4, fereastra=128)
o3 = AdamMini(m3, 1e-3)
x = torch.randint(0, 16384, (2, 129))
loss = F.cross_entropy(m3(x[:, :-1]).reshape(-1, 16384), x[:, 1:].reshape(-1))
loss.backward(); o3.step()
n_p = sum(p.numel() for p in m3.parameters())
print("model 4 x 256, vocabular 16.384: greutăți", n_p, "; v la AdamW", n_p, "; v la Adam-mini", o3.numere_v())
for n, p in m3.named_parameters():
    if n.startswith("blocuri.0") or not n.startswith("blocuri"):
        print(" ", n, tuple(p.shape), "→ v", tuple(o3.state[p]["v"].shape))
