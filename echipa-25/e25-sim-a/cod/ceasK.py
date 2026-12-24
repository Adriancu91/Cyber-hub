# e25-sim-a, SIM-K: verificarea ceasului. Timpul unei treceri întregi (0) și al unui pas cu memorie (1), la poziția 200,
# pentru cele două modele, pe rând (alternat), de 3 ori câte 15 — ca să se vadă cât tremură ceasul mașinii.
import json, statistics, sys, time, types
import torch
sys.argv = ["simK.py", "--model", "/home/claude/simK-modele/m4.pt", "--iesire", "/dev/null"]
src = open("simK.py").read().split("rez = {")[0]  # doar definițiile (modelul, (0), (1))
g = {}
exec(compile(src, "simK.py", "exec"), g)
Model, Memorie, ultim = g["Model"], g["Memorie"], g["ultim_intreg"]
modele = {}
for n in ("m4", "m8"):
    st = torch.load(f"/home/claude/simK-modele/{n}.pt", weights_only=False)
    m = Model(straturi=st["straturi"], fereastra=st["ctx"]); m.load_state_dict(st["model"]); m.eval(); modele[n] = m
x = g["proba"][3000:3200]
rez = {}
for runda in range(3):
    for n, m in modele.items():
        g["L"] = len(m.blocuri)
        t0s, t1s = [], []
        for _ in range(15):
            t = time.perf_counter(); ultim(m, x); t0s.append(time.perf_counter() - t)
            mem = Memorie(m); mem.treci(x[:-1])
            t = time.perf_counter(); mem.treci(x[-1:]); t1s.append(time.perf_counter() - t)
        rez.setdefault(n, []).append({"ms_0": 1e3 * statistics.median(t0s), "ms_1": 1e3 * statistics.median(t1s)})
for n, v in rez.items():
    print(n, [(round(r["ms_0"], 2), round(r["ms_1"], 2), round(r["ms_0"] / r["ms_1"], 2)) for r in v])
json.dump(rez, open("../rezultate/simK/ceas.json", "w"), indent=1)
