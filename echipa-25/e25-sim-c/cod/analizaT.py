# e25-sim-c, SIM-T (a treia noapte): reface tabelul DOAR din rezultate/simT/*.json (și paza față de rezultate/simL/).
#   python3 analizaT.py
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
def nota(d, b, s):
    f = os.path.join(B, d, f"{b}-s{s}.json")
    if not os.path.exists(f):
        return None
    r = json.load(open(f))
    return r["nota_finala"] if r["gata"] else None
N = {b: [nota("simT", b, s) for s in (1, 2)] for b in ("n1", "A", "Ap", "A3", "Ap3")}
med = {b: (sum(v) / 2 if None not in v else None) for b, v in N.items()}
f = lambda x: "—" if x is None else f"{x:.4f}"
print("| braț | s1 | s2 | media |\n|---|---|---|---|")
for b, v in N.items():
    print(f"| {b} | {f(v[0])} | {f(v[1])} | {f(med[b])} |")
print("\npaza (refacere fata de SIM-L, aceleasi seminte):")
for b in ("n1", "A", "Ap"):
    for s in (1, 2):
        x, y = N[b][s - 1], nota("simL", b, s)
        if x is not None and y is not None:
            print(f"  {b}-s{s}: {x:.6f} vs SIM-L {y:.6f} (dif {x - y:+.6f})" + ("" if abs(x - y) <= 0.002 else "  <-- PESTE 0,002, STOP"))
if None in N["A3"]:
    raise SystemExit("A3 nu e gata")
z = abs(N["A3"][0] - N["A3"][1])
zA = abs(N["A"][0] - N["A"][1])
print(f"\nzgomotul z = |A3-s1 - A3-s2| = {z:.4f}; 2z = {2 * z:.4f}  (pentru comparatie, |A-s1 - A-s2| = {zA:.4f})")
def dif(x, y, ce):
    if med[x] is None or med[y] is None:
        print(f"{x} - {y}: lipseste"); return None
    d = med[x] - med[y]
    ps = [N[x][i] - N[y][i] for i in (0, 1)]
    v = "nedovedit" if abs(d) < 2 * z else ("mai bun" if d < 0 else "mai slab")
    print(f"{x} - {y} = {d:+.4f} (pe samanta {ps[0]:+.4f}, {ps[1]:+.4f}) -> {v}   [{ce}]")
    return d
dif("A3", "A", "cat aduce noaptea 3, ca azi (aceleasi ferestre a treia oara)")
dif("Ap3", "Ap", "cat aduce noaptea 3 peste A', nevazute + vazute o data")
d3 = dif("Ap3", "A3", "cat costa repetarea, in total dupa 3 nopti")
d2 = dif("Ap", "A", "acelasi lucru dupa noaptea 2 (SIM-L)")
if d3 is not None and d2 is not None:
    print(f"(Ap3 - A3) - (Ap - A) = {d3 - d2:+.4f}  [cat s-a adaugat in noaptea 3]")
dif("A", "n1", "paza: noaptea 2 ajuta")
