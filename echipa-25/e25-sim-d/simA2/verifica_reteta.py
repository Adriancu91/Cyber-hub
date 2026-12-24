# e25-sim-d, SIM-A2: verificarea lui Adam-mini pe rețeta lui Kronos (scrisă de noi).
# Cu toate blocurile „pe element” și scăderea pe toate greutățile, AdamMini (../simA/adam_mini.py) trebuie să dea
# greutățile lui torch.optim.AdamW(model.parameters(), betas=(0.9, 0.999), weight_decay=0.1), la același gradient.
import os, sys, torch
import torch.nn.functional as F
AICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AICI, "..", "cod")); sys.path.insert(0, os.path.join(AICI, "..", "simA"))
from model import Model  # noqa: E402
from adam_mini import AdamMini  # noqa: E402
torch.set_num_threads(1); torch.manual_seed(0)
m1 = Model(vocab=300, d=64, straturi=2, capete=4, fereastra=32)
m2 = Model(vocab=300, d=64, straturi=2, capete=4, fereastra=32); m2.load_state_dict(m1.state_dict())
o1 = torch.optim.AdamW(m1.parameters(), lr=6e-4, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.1)
o2 = AdamMini(m2, 6e-4, betas=(0.9, 0.999), eps=1e-8, wd=0.1)
for g in o2.param_groups: g["weight_decay"] = 0.1
for q in o2.fel: o2.fel[q] = None
for k in range(20):
    x = torch.randint(0, 300, (4, 33))
    loss = F.cross_entropy(m1(x[:, :-1]).reshape(-1, 300), x[:, 1:].reshape(-1))
    o1.zero_grad(); loss.backward()
    for a_, b_ in zip(m1.parameters(), m2.parameters()): b_.grad = a_.grad.clone()
    o1.step(); o2.step()
print("pe element, rețeta Kronos, față de AdamW: cea mai mare diferență după 20 de pași =",
      max((a - b).abs().max().item() for a, b in zip(m1.parameters(), m2.parameters())))
for L in (8, 9):
    m = Model(vocab=16384, d=256, straturi=L, capete=4, fereastra=128)
    o = AdamMini(m, 6e-4)
    x = torch.randint(0, 16384, (1, 129)); F.cross_entropy(m(x[:, :-1]).reshape(-1, 16384), x[:, 1:].reshape(-1)).backward(); o.step()
    n = sum(q.numel() for q in m.parameters())
    print(f"{L} x 256, vocabular 16.384: greutăți {n:,}, v-uri AdamW {n:,}, v-uri Adam-mini {o.numere_v():,}".replace(",", "."))
