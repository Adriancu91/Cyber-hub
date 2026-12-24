# e25-sim-c, SIM-L: reface tabelul și verdictul DOAR din fișierele de cifre rezultate/simL/*.json.
#   python3 analizaL.py
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simL")
def nota(b, s):
    f = os.path.join(R, f"{b}-s{s}.json")
    if not os.path.exists(f):
        return None
    r = json.load(open(f))
    return r["nota_finala"] if r["gata"] else None
def ist(b, s):
    return json.load(open(os.path.join(R, f"{b}-s{s}.json")))
N = {b: [nota(b, s) for s in (1, 2)] for b in ("n1", "A", "Ap", "B", "C")}
med = {b: (sum(v) / 2 if None not in v else None) for b, v in N.items()}
print("| braț | s1 | s2 | media |")
print("|---|---|---|---|")
for b, v in N.items():
    f = lambda x: "—" if x is None else f"{x:.4f}"
    print(f"| {b} | {f(v[0])} | {f(v[1])} | {f(med[b])} |")
# paza: P (dinaintea răcirii) față de R1, pierderea nopții 1
for s in (1, 2):
    try:
        r = ist("n1", s)
        P = [h for h in r["istoric"] if h.get("punct", "").startswith("P")][0]["bpb_proba"]
        pp = r["pierdere_pe_25"]
        salt = max(pp[k + 1] - pp[k] for k in range(len(pp) - 1))
        print(f"paza s{s}: P {P:.4f}, R1 {r['nota_finala']:.4f} (racirea {r['nota_finala'] - P:+.4f}); "
              f"cel mai mare urcus al pierderii pe 25 de pasi: {salt:+.3f}")
    except Exception as e:
        print("paza s%d: lipseste (%s)" % (s, e))
if None in N["A"]:
    raise SystemExit("A nu e gata")
z = abs(N["A"][0] - N["A"][1])
print(f"\nzgomotul |A-s1 - A-s2| = {z:.4f}; 2 x zgomotul = {2 * z:.4f}")
def dif(x, y, prag=None):
    if med[x] is None or med[y] is None:
        return
    d = med[x] - med[y]
    ps = [N[x][i] - N[y][i] for i in (0, 1)]
    v = "nedovedit" if abs(d) < 2 * z else ("mai bun" if d < 0 else "mai slab")
    print(f"{x} - {y} = {d:+.4f} (pe samanta: {ps[0]:+.4f}, {ps[1]:+.4f}) -> {v}" + (f"; prag: {prag}" if prag else ""))
    return d
d = dif("B", "A", "B <= A - 2z")
if d is not None:
    print("  PRAGUL B:", "TRECE" if d <= -2 * z else "NU TRECE")
dif("Ap", "A", "(cerut de centru, fara prag)")
dif("B", "Ap", "(lamurire, nu intra in prag)")
d = dif("C", "B", "C <= B - 2z")
if d is not None:
    print("  PRAGUL C:", "CONTEAZA" if d <= -2 * z else "NU CONTEAZA")
dif("A", "n1", "(paza: noaptea 2 trebuie sa ajute)")
