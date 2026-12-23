# e25-sim-a: tabelele pentru REZULTAT.md, direct din rezultate/*.json.
import json, os, sys
R = os.path.join(os.path.dirname(__file__), "..", "rezultate")


def citeste(p):
    f = os.path.join(R, p)
    return json.load(open(f)) if os.path.exists(f) else None


def la(ist, c):
    """Nota la pasul-echivalent c (interpolare liniară între note)."""
    pts = [(h["calc"], h["bpb"]) for h in ist if "marire" not in h]
    for (c0, b0), (c1, b1) in zip(pts, pts[1:]):
        if c0 <= c <= c1:
            return b0 + (b1 - b0) * (c - c0) / (c1 - c0) if c1 > c0 else b1
    return pts[-1][1] if c >= pts[-1][0] else None


def ajunge(ist, tinta):
    """Primul pas-echivalent la care nota coboară la ținta dată (interpolat)."""
    pts = [(h["calc"], h["bpb"]) for h in ist if "marire" not in h]
    for (c0, b0), (c1, b1) in zip(pts, pts[1:]):
        if b1 <= tinta < b0:
            return c0 + (c1 - c0) * (b0 - tinta) / (b0 - b1)
        if b0 <= tinta and c0 > 0:
            return c0
    return None


def sim1():
    b1, b2 = citeste("sim1/B0-s1.json"), citeste("sim1/B0-s2.json")
    if not (b1 and b2):
        print("SIM-1: lipsesc B0"); return
    N = b1["buget"]
    f1, f2 = la(b1["istoric"], N), la(b2["istoric"], N)
    zg = abs(f1 - f2); tinta = (f1 + f2) / 2
    print(f"SIM-1  buget {N:.0f}  B0 final s1 {f1:.4f}  s2 {f2:.4f}  media {tinta:.4f}  zgomot |s1-s2| {zg:.4f}")
    print("| braț | 25 % | 50 % | 85 % | 100 % | ajunge la media finală B0 la | % din buget | ultimele 20 %: scădere |")
    print("|---|---|---|---|---|---|---|---|")
    for nume in ["B0-s1", "B0-s2", "H1", "H2"]:
        r = citeste(f"sim1/{nume}.json")
        if not r:
            print(f"| {nume} | (lipsește) |"); continue
        ist = r["istoric"]
        v = [la(ist, N * q) for q in (0.25, 0.5, 0.85, 1.0)]
        aj = ajunge(ist, tinta)
        sc = (la(ist, 0.8 * N) - v[3]) / la(ist, 0.8 * N) * 100
        ajs = f"{aj:.0f} | {aj / N * 100:.1f} %" if aj else "nu ajunge | —"
        print(f"| {nume} | " + " | ".join(f"{x:.4f}" for x in v) + f" | {ajs} | {sc:.2f} % |")
    for nume in ["H1", "H2"]:
        r = citeste(f"sim1/{nume}.json")
        if not r: continue
        aj = ajunge(r["istoric"], tinta); fin = la(r["istoric"], N)
        a = aj is not None and aj <= 0.85 * N
        b_strict = fin <= tinta
        b_zg = fin <= tinta + 2 * zg
        print(f"{nume}: ajunge ≤85 %: {a}; final {fin:.4f} vs media B0 {tinta:.4f} (dif {fin - tinta:+.4f}); "
              f"nu mai slab strict: {b_strict}; nu mai slab peste 2×zgomot: {b_zg}; "
              f"hărți: {[(h['pas'], round(h['p_max_pe_p_min'], 2), round(h['pierdere_min'], 2), round(h['pierdere_max'], 2)) for h in r['harti']]}; "
              f"pași de antrenare {r['pasi_antrenare']}")


def sim2():
    s1, s2, g, l = (citeste(p) for p in ["sim1/B0-s1.json", "sim1/B0-s2.json", "sim2/G.json", "sim2/L.json"])
    v = citeste("viteza.json")
    if not (s1 and s2 and v):
        print("SIM-2: lipsesc S sau viteza"); return
    r = v["r"]
    S1, S2 = la(s1["istoric"], 3000), la(s2["istoric"], 3000)
    zg = abs(S1 - S2); S = (S1 + S2) / 2
    print(f"SIM-2  r = t4/t6 = {r:.4f}  S-s1 {S1:.4f}  S-s2 {S2:.4f}  media {S:.4f}  zgomot {zg:.4f}")
    if g:
        m = [h for h in g["istoric"] if "marire" in h][0]["marire"]
        print(f"(a) înainte {m['inainte']:.6f} după {m['dupa']:.6f} dif {abs(m['dupa'] - m['inainte']):.2e} -> "
              f"{'trece' if abs(m['dupa'] - m['inainte']) <= 0.002 else 'PICĂ'}")
        G = la(g["istoric"], g["buget"])
        print(f"(b) G la T {G:.4f}; S - G = {S - G:+.4f}; 2×zgomot = {2 * zg:.4f} -> "
              f"{'mărirea devreme ajută' if S - G >= 2 * zg else 'nu ajută la timp egal'}")
        # curba G pe axa timpului (în pași de 4 straturi)
        for h in g["istoric"]:
            if "marire" in h: continue
            c = h["calc"]; t = c if c <= 1500 else 1500 + (c - 1500) / r
            if abs(t - 2250) < 80 or abs(t - 3000) < 1 or abs(t - 1500) < 1:
                print(f"   G la timp {t:.0f}: {h['bpb']:.4f}")
    if l:
        L = la(l["istoric"], l["buget"])
        print(f"L la T {L:.4f}; S - L = {S - L:+.4f}; G - L = {(G - L) if g else float('nan'):+.4f}")
        print(f"L la timp 1500 (pas {1500 * r:.0f}): {la(l['istoric'], 1500 * r):.4f}; S la 1500: {(la(s1['istoric'], 1500) + la(s2['istoric'], 1500)) / 2:.4f}")


if __name__ == "__main__":
    sim1(); print(); sim2()
