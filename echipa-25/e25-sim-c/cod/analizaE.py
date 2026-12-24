# e25-sim-c, SIM-E: reface tabelul și verdictul DOAR din rezultate/simE/*.json.   python3 analizaE.py
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simE")
def ia(b, s):
    f = os.path.join(R, f"{b}-s{s}.json")
    return json.load(open(f)) if os.path.exists(f) else None
r = {k: ia(*k) for k in [("B0", 1), ("B0", 2), ("PLD", 1), ("PLD", 2)]}
for k, v in r.items():
    if v:
        h = v["istoric"]
        print(f"{k[0]}-s{k[1]}: gata={v['gata']} pasi={v['pasi']} nota={h[-1]['bpb_proba']:.4f} "
              f"straturi calculate in medie={h[-1]['straturi_calculate_medie']:.2f}")
        print("   note la k/20 din T:", " ".join(f"{e['bpb_proba']:.3f}" for e in h))
b1, b2 = r[("B0", 1)], r[("B0", 2)]
for b in (b1, b2):
    if b and b["gata"]:
        h = b["istoric"]; n80 = h[16]["bpb_proba"]; nT = h[-1]["bpb_proba"]
        print(f"aplatizare B0-s{b['samanta']}: de la 80 % la T {100 * (n80 - nT) / n80:.2f} % (cerut: sub 1 %)")
if not (b1 and b2 and b1["gata"] and b2["gata"]):
    raise SystemExit("B0 nu e gata de doua ori")
z = abs(b1["nota_finala"] - b2["nota_finala"]); tinta = (b1["nota_finala"] + b2["nota_finala"]) / 2
print(f"zgomotul = {z:.4f}; 2 x zgomotul = {2 * z:.4f}; tinta (media B0 la T) = {tinta:.4f}")
for s in (1, 2):
    p = r[("PLD", s)]
    if not (p and p["gata"]):
        continue
    h = p["istoric"]
    ajunge = [k for k, e in enumerate(h) if e["bpb_proba"] <= tinta]
    c1 = bool(ajunge) and ajunge[0] <= 17
    d = p["nota_finala"] - tinta
    c2 = d <= 2 * z
    print(f"PLD-s{s}: ajunge la tinta la {'k=%d/20' % ajunge[0] if ajunge else 'niciodata'} -> (1) {'DA' if c1 else 'NU'}; "
          f"la T PLD - B0 = {d:+.4f} -> (2) {'DA' if c2 else 'NU'}; PRAGUL: {'TRECE' if c1 and c2 else 'NU TRECE'}")

# --- în plus, nu intră în prag: viteza mașinii a variat de la un braț la altul (alt ceas pe aceeași mașină),
# deci compar și la același CALCUL (strat-pași = pași × straturi calculate), care nu depinde de viteza mașinii.
import bisect
def curba(v):
    return [(e["pas"] * (e["straturi_calculate_medie"] if e["pas"] else 0), e["bpb_proba"]) for e in v["istoric"]]
def la(c, x):
    xs = [a for a, _ in c]
    k = bisect.bisect_left(xs, x)
    if k == 0 or k >= len(c):
        return None
    (x0, y0), (x1, y1) = c[k - 1], c[k]
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
print("\nviteza (s pe pas, media pe brat):", {f"{k[0]}-s{k[1]}": round(v["buget_sec"] / v["pasi"], 3) for k, v in r.items() if v and v["gata"]})
for s in (1, 2):
    p = r[("PLD", s)]
    if not (p and p["gata"]):
        continue
    cp = curba(p)
    for x in [c for c, _ in cp[4::4]]:
        vb = [la(curba(b), x) for b in (b1, b2)]
        vp = la(cp, x) if x < cp[-1][0] else cp[-1][1]
        if None in vb or vp is None:
            continue
        print(f"  la {x / 1000:.1f} mii strat-pasi: B0 {sum(vb) / 2:.4f} (s1 {vb[0]:.4f}, s2 {vb[1]:.4f}), PLD-s{s} {vp:.4f}")
