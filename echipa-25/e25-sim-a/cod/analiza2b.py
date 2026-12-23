# e25-sim-a: tabelul SIM-2b, citit doar din json-urile din rezultate/sim2b/.
import json, os
R = os.path.join(os.path.dirname(__file__), "..", "rezultate", "sim2b")
F = json.load(open(os.path.join(R, "F.json")))
v = json.load(open(os.path.join(R, "viteza.json")))
print("Aplatizare: pas", F["pas"], "aplatizat", F["aplatizat"], "ultima verificare", F["verificari"][-1] if F["verificari"] else None)
GT, G2T = v["pasi_G_la_T"], v["pasi_G_la_2T"]
br = {}
for n in ("S-s1", "S-s2", "G-a", "G-b"):
    f = os.path.join(R, n + ".json")
    if os.path.exists(f):
        br[n] = json.load(open(f))
def la(n, k):
    d = {h["k"]: h["bpb"] for h in br[n]["istoric"]}
    return d.get(k)
tinte = {"S-s1": (3000, 6000), "S-s2": (3000, 6000), "G-a": (GT, G2T), "G-b": (GT, G2T)}
P0 = next(iter(br.values()))["istoric"][0]["bpb"] if br else None
print("nota la P*:", P0)
rez = {}
for n, b in br.items():
    t, t2 = tinte[n]
    rez[n] = (la(n, t), la(n, t2))
    salt = max([h["bpb"] for h in b["istoric"] if h["k"] in (10, 25, 50, 100)] or [float("nan")]) - b["istoric"][0]["bpb"]
    print(f"{n:5s} T: {rez[n][0]}  2T: {rez[n][1]}  salt(+10..+100): {salt:+.4f}  marire: {b.get('marire')}")
for i, col in ((0, "T"), (1, "2T")):
    if all(n in rez and rez[n][i] is not None for n in ("S-s1", "S-s2")):
        Sm = (rez["S-s1"][i] + rez["S-s2"][i]) / 2; z = abs(rez["S-s1"][i] - rez["S-s2"][i])
        print(f"[{col}] media S {Sm:.4f}  zgomot {z:.4f}  2x zgomot {2*z:.4f}")
        for g in ("G-a", "G-b"):
            if g in rez and rez[g][i] is not None:
                print(f"   {g}: S - G = {Sm - rez[g][i]:+.4f}")
        if all(g in rez and rez[g][i] is not None for g in ("G-a", "G-b")):
            print(f"   |G-a - G-b| = {abs(rez['G-a'][i] - rez['G-b'][i]):.4f}")
# pas cu pas: G față de S-s1 (aceleași ferestre)
for g in ("G-a", "G-b"):
    if g in br and "S-s1" in br:
        s = {h["k"]: h["bpb"] for h in br["S-s1"]["istoric"]}
        row = [(h["k"], round(h["bpb"] - s[h["k"]], 4)) for h in br[g]["istoric"] if h["k"] in s and h["k"] in (10, 25, 50, 100, 500, 1000, 2000, 3000, 4000)]
        print(f"{g} - S-s1 la aceiasi pasi:", row)
