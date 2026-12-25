# e25-sim-d, SIM-C5 proba 3: timpul pe pas, intercalat pas cu pas, ordinea rotită (ca e25-sim-c la SIM-RF). Scris de noi.
# Fiecare braț are antrenorul lui (comb.py); într-o rundă fiecare face un pas, în altă ordine la fiecare rundă; raportul față de (0)
# se ia în aceeași rundă, apoi mediana și sferturile. Se rulează doar cu mașina liberă.
#   python3 timp.py --runde 40 --iesire rezultate/timp-S4.json            (--brat L --felie 192000 pentru buclă)
import argparse, json, os, statistics as st, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comb import Antrenor, argumente

p = argparse.ArgumentParser()
p.add_argument("--runde", type=int, default=40)
p.add_argument("--incalzire_runde", type=int, default=5)
p.add_argument("--brat", default="S4")
p.add_argument("--felie", type=int, default=0)
p.add_argument("--iesire", required=True)
a = p.parse_args()
baza = ["--brat", a.brat, "--felie", str(a.felie)]
BRATE = {"0": [], "M": ["--m16"], "R": ["--rf", "2"], "MR": ["--m16", "--rf", "2"]}
ant = {k: Antrenor(argumente(baza + v)) for k, v in BRATE.items()}
nume = list(BRATE)
timpi = {k: [] for k in nume}
for r in range(a.incalzire_runde + a.runde):
    ordine = nume[r % 4:] + nume[:r % 4]
    for k in ordine:
        t0 = time.perf_counter(); ant[k].un_pas(); dt = time.perf_counter() - t0
        if r >= a.incalzire_runde:
            timpi[k].append(dt)
rap = {k: [t / t0 - 1 for t, t0 in zip(timpi[k], timpi["0"])] for k in nume if k != "0"}


def sferturi(x):
    q = st.quantiles(x, n=4)
    return {"mediana": st.median(x), "q1": q[0], "q3": q[2]}


rez = {"proba": "SIM-C5 timp", "brat": a.brat, "runde": a.runde, "fire": os.environ.get("FIRE", "2"),
       "sec_pe_pas_mediana": {k: st.median(v) for k, v in timpi.items()},
       "cost_fata_de_0": {k: sferturi(v) for k, v in rap.items()}}
json.dump(rez, open(a.iesire, "w"), indent=1)
print(json.dumps(rez, indent=1))
