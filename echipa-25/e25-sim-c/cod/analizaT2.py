# e25-sim-c, SIM-T2 (câte nopți pe aceleași date): reface tabelul DOAR din rezultate/simT2/*.json
# (și paza față de rezultate/simT/). Citirea e cea scrisă dinainte în simT2/PREDICTIE.md.
#   python3 analizaT2.py
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")


def citeste(d, b, s):
    f = os.path.join(B, d, f"{b}-s{s}.json")
    if not os.path.exists(f):
        return None
    r = json.load(open(f))
    return r if r["gata"] else None


def nota(d, b, s):
    r = citeste(d, b, s)
    return None if r is None else r["nota_finala"]


DRUM = {"repetat (A)": ["n1", "A", "A3", "A4", "A5"], "nou (A')": ["n1", "Ap", "Ap3", "Ap4", "Ap5"]}
BRATE = ["n1", "A", "Ap", "A3", "Ap3", "A4", "Ap4", "A5", "Ap5"]
N = {b: [nota("simT2", b, s) for s in (1, 2)] for b in BRATE}
med = {b: (sum(v) / 2 if None not in v else None) for b, v in N.items()}
f = lambda x: "—" if x is None else f"{x:.4f}"
g = lambda x: "—" if x is None else f"{x:+.4f}"

print("| brat | s1 | s2 | media |\n|---|---|---|---|")
for b in BRATE:
    print(f"| {b} | {f(N[b][0])} | {f(N[b][1])} | {f(med[b])} |")

print("\npaza (refacere fata de SIM-T, aceleasi seminte; prag 0,002):")
for b in ("n1", "A", "Ap", "A3", "Ap3"):
    for s in (1, 2):
        x, y = N[b][s - 1], nota("simT", b, s)
        if x is not None and y is not None:
            print(f"  {b}-s{s}: {x:.6f} vs SIM-T {y:.6f} (dif {x - y:+.6f})" + ("" if abs(x - y) <= 0.002 else "  <-- PESTE 0,002, STOP"))

# zgomotul la noaptea k: |Ak-s1 - Ak-s2| pe drumul repetat ("ca azi")
z = {}
for k, b in ((2, "A"), (3, "A3"), (4, "A4"), (5, "A5")):
    if None not in N[b]:
        z[k] = abs(N[b][0] - N[b][1])
print("\nzgomotul z_k = |Ak-s1 - Ak-s2|: " + ", ".join(f"noaptea {k}: {v:.4f} (2z = {2 * v:.4f})" for k, v in z.items()))

print("\ncastigul fiecarei nopti (nota(k) - nota(k-1)), media si pe samanta; citirea fata de -2 z_k:")
for nume, br in DRUM.items():
    oprit, lipsa = None, False
    for k in range(2, 6):
        x, y = br[k - 1], br[k - 2]
        if med[x] is None or med[y] is None:
            print(f"  {nume}, noaptea {k}: lipseste"); lipsa = True; continue
        d = med[x] - med[y]
        ps = [N[x][i] - N[y][i] for i in (0, 1)]
        zk = z.get(k)
        if zk is None:
            v = "fara zgomot"
        elif d <= -2 * zk:
            v = "aduce, dovedit"
        elif d >= 2 * zk:
            v = "STRICA (nota urca peste 2z)"
        else:
            v = "SE OPRESTE (sub 2z)"
        if zk is not None and d > -2 * zk and oprit is None:
            oprit = k
        print(f"  {nume}, noaptea {k}: {d:+.4f} (pe samanta {ps[0]:+.4f}, {ps[1]:+.4f}) -> {v}")
    print(f"  {nume}: castigul se opreste la noaptea " + (str(oprit) if oprit else ("— (lipsesc nopti)" if lipsa else "— (nu pana la noaptea 5)")))

print("\ncostul repetarii la noaptea k: Ap_k - A_k")
for k, (x, y) in ((2, ("Ap", "A")), (3, ("Ap3", "A3")), (4, ("Ap4", "A4")), (5, ("Ap5", "A5"))):
    if med[x] is None or med[y] is None:
        print(f"  noaptea {k}: lipseste"); continue
    d = med[x] - med[y]
    ps = [N[x][i] - N[y][i] for i in (0, 1)]
    zk = z.get(k)
    v = "—" if zk is None else ("nedovedit" if abs(d) < 2 * zk else ("drumul nou mai bun" if d < 0 else "drumul repetat mai bun"))
    print(f"  noaptea {k}: {d:+.4f} (pe samanta {ps[0]:+.4f}, {ps[1]:+.4f}) -> {v}")

print("\nsaltul reincalzirii (nota la pasul 150 minus nota de pornire = capatul noptii de dinainte), media pe seminte:")
for nume, br in DRUM.items():
    rand = []
    for k in range(2, 6):
        sal = []
        for s in (1, 2):
            r = citeste("simT2", br[k - 1], s)
            if r is None:
                break
            ist = r["istoric"]
            p0 = [h for h in ist if h["pas"] == 0][0]["bpb_proba"]
            p150 = [h for h in ist if h["pas"] == 150][0]["bpb_proba"]
            sal.append(p150 - p0)
        rand.append(f"noaptea {k}: {g(sum(sal) / 2) if len(sal) == 2 else '—'}")
    print(f"  {nume}: " + "; ".join(rand))

print("\npierderea de antrenare la capat (ultimii 50 de pasi), s1 / s2:")
for b in BRATE:
    v = []
    for s in (1, 2):
        r = citeste("simT2", b, s)
        v.append("—" if r is None else f"{r['istoric'][-1]['pierdere_antr_ultimii_50']:.3f}")
    print(f"  {b}: {v[0]} / {v[1]}")
