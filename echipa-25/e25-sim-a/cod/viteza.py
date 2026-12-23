# e25-sim-a: raportul vitezelor 4 vs 6 straturi (SIM-2, timp egal). Măsurări alternate.
import json, time, torch, torch.nn.functional as F
from model import Model, optimizator
torch.set_num_threads(2); torch.manual_seed(0)
x = torch.randint(0, 4096, (16, 129))
def masoara(L, pasi=30):
    m = Model(straturi=L); o = optimizator(m, 1e-3)
    for i in range(pasi + 3):
        if i == 3: t = time.time()
        y = m(x[:, :-1]); l = F.cross_entropy(y.reshape(-1, 4096), x[:, 1:].reshape(-1))
        o.zero_grad(); l.backward(); torch.nn.utils.clip_grad_norm_(m.parameters(), 1.0); o.step()
    return (time.time() - t) / pasi
r = {"t4": [], "t6": []}
for _ in range(3):
    r["t4"].append(masoara(4)); r["t6"].append(masoara(6))
t4 = sum(r["t4"]) / 3; t6 = sum(r["t6"]) / 3
r["r"] = t4 / t6
print(json.dumps(r))
