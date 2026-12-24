# e25-sim-a: SIM-1b, tabelele și verdictul pentru sim1b/REZULTAT.md, direct din rezultate/sim1b/*.json
# (și rezultate/sim2b/*.json pentru paza refacerii). Regulile: sim1b/PREDICTIE.md.
#   python3 analiza1b.py            (cu datele în /home/claude/sim-date se face și citirea „ce fel de text e greu”)
import json, os, sys
import numpy as np

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
BUGET = 3000.0


def citeste(p):
    f = os.path.join(R, p)
    return json.load(open(f)) if os.path.exists(f) else None


def grila(r):
    return [(h["calc"], h["bpb"]) for h in r["istoric"] if h.get("grila", True)]


def la(pts, c):
    for (c0, b0), (c1, b1) in zip(pts, pts[1:]):
        if c0 <= c <= c1:
            return b0 + (b1 - b0) * (c - c0) / (c1 - c0) if c1 > c0 else b1
    return pts[-1][1] if c >= pts[-1][0] else None


def ajunge(pts, tinta):
    """Măsura întâi (ca SIM-1): primul punct, interpolat, unde nota coboară la țintă."""
    for (c0, b0), (c1, b1) in zip(pts, pts[1:]):
        if b0 <= tinta and c0 > 0:
            return c0
        if b1 <= tinta < b0:
            return c0 + (c1 - c0) * (b0 - tinta) / (b0 - b1)
    return None


def final2(pts):
    """Măsura a doua: media notelor de pe grilă la 2.700, 2.850, 3.000 (interpolate, dacă grila e decalată)."""
    return sum(la(pts, c) for c in (2700, 2850, 3000)) / 3


def ajunge2(pts, tinta):
    """Primul c al grilei de 150 unde media notelor (c−150, c, c+150) coboară la țintă."""
    for c in np.arange(150, BUGET + 1e-9, 150):
        q = [la(pts, x) for x in (c - 150, c, min(c + 150, BUGET))]
        if None not in q and sum(q) / 3 <= tinta:
            return float(c)
    return None


def paza():
    print("## Paza refacerii")
    F0, F1 = citeste("sim2b/F.json"), citeste("sim1b/F-refacut.json")
    if F1:
        d0 = {h["pas"]: h["bpb"] for h in F0["istoric"]}
        dif = max(abs(h["bpb"] - d0[h["pas"]]) for h in F1["istoric"])
        print(f"F refăcut: pas {F1['pas']}, aplatizat {F1['aplatizat']}, nota la capăt {F1['istoric'][-1]['bpb']:.6f}, "
              f"diferența maximă față de SIM-2b pe {len(F1['istoric'])} note: {dif:.2e}")
    for b, s in (("B0-s1", "S-s1"), ("B0-s2", "S-s2")):
        r, v = citeste(f"sim1b/{b}.json"), citeste(f"sim2b/{s}.json")
        if not r: continue
        dv = {h["k"]: h["bpb"] for h in v["istoric"]}
        com = [(h["k"], h["bpb"]) for h in r["istoric"] if h["k"] in dv]
        dif = max(abs(x - dv[k]) for k, x in com)
        print(f"{b} față de {s} (SIM-2b): {len(com)} note comune, diferența maximă {dif:.2e}")


def tabel():
    B = [citeste(f"sim1b/B0-s{i}.json") for i in (1, 2, 3)]
    B = [b for b in B if b and b["calc"] >= BUGET - 1e-9]
    if len(B) < 2:
        print("lipsesc B0"); return
    fin = [la(grila(b), BUGET) for b in B]
    fin2 = [final2(grila(b)) for b in B]
    t1, t2 = sum(fin) / len(fin), sum(fin2) / len(fin2)
    z1 = max(abs(x - y) for x in fin for y in fin)
    z2 = max(abs(x - y) for x in fin2 for y in fin2)
    print(f"\n## B0: {len(B)} semințe; finală (întâi) {', '.join(f'{x:.4f}' for x in fin)} → media {t1:.4f}, zgomot {z1:.4f} "
          f"(2× = {2 * z1:.4f}); finală (a doua) {', '.join(f'{x:.4f}' for x in fin2)} → media {t2:.4f}, zgomot {z2:.4f} (2× = {2 * z2:.4f})")
    print("\n| braț | P\\* | 25 % | 50 % | 85 % | 100 % | finala a doua | ajunge (întâi) | ajunge (a doua) | pași de antrenare | hărți |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    rez = {}
    for nume in ["B0-s1", "B0-s2", "B0-s3", "H1", "H2"]:
        r = citeste(f"sim1b/{nume}.json")
        if not r or r["calc"] < BUGET - 1e-9:
            print(f"| {nume} | (lipsește sau neterminat) |"); continue
        pts = grila(r)
        v = [la(pts, BUGET * q) for q in (0, 0.25, 0.5, 0.85, 1.0)]
        a1, a2 = ajunge(pts, t1), ajunge2(pts, t2)
        f2 = final2(pts)
        rez[nume] = (v[4], f2, a1, a2, r)
        s1 = f"{a1:.0f} ({a1 / BUGET * 100:.0f} %)" if a1 is not None else "nu ajunge"
        s2 = f"{a2:.0f} ({a2 / BUGET * 100:.0f} %)" if a2 is not None else "nu ajunge"
        print(f"| {nume} | " + " | ".join(f"{x:.4f}" for x in v) + f" | {f2:.4f} | {s1} | {s2} | {r['k']} | {len(r['harti'])} |")
    print("\n## Verdictul după prag (ambele măsuri)")
    for nume in ["H1", "H2"]:
        if nume not in rez: continue
        F1, F2, a1, a2, r = rez[nume]
        A1 = a1 is not None and a1 <= 0.85 * BUGET
        A2 = a2 is not None and a2 <= 0.85 * BUGET
        d1, d2 = F1 - t1, F2 - t2
        N1, N2 = d1 <= 2 * z1, d2 <= 2 * z2
        T1, T2 = A1 and N1, A2 and N2
        v = "TRECE" if (T1 and T2) else ("nedovedit (tremurul palierului)" if (T1 or T2) else "NU TRECE")
        def cuv(d, z):
            return "dovedit mai bun" if d < -2 * z else ("dovedit mai slab" if d > 2 * z else "nedovedit")
        print(f"{nume}: întâi: ajunge ≤85 % {A1}, final {F1:.4f} − B0 {t1:.4f} = {d1:+.4f} ({cuv(d1, z1)}) → {T1}; "
              f"a doua: ajunge ≤85 % {A2}, final {F2:.4f} − B0 {t2:.4f} = {d2:+.4f} ({cuv(d2, z2)}) → {T2}; VERDICT: {v}")
    print("\n## Etalon: la ce punct ajunge fiecare B0 la nota medie a lui B0")
    for nume in ["B0-s1", "B0-s2", "B0-s3"]:
        if nume in rez:
            _, _, a1, a2, _ = rez[nume]
            print(f"{nume}: întâi {a1 if a1 is None else round(a1)}, a doua {a2 if a2 is None else round(a2)}")
    print("\n## La aceiași pași de antrenare (fără costul hărții)")
    b1 = rez.get("B0-s1")
    for nume in ["H1", "H2"]:
        if nume not in rez or not b1: continue
        r = rez[nume][4]
        pk = [(h["k"], h["bpb"]) for h in r["istoric"]]
        bk = [(h["k"], h["bpb"]) for h in b1[4]["istoric"]]
        ks = r["k"]
        bm = [la(pts, ks) for pts in [[(h["k"], h["bpb"]) for h in rr[4]["istoric"]] for n, rr in rez.items() if n.startswith("B0")]]
        print(f"{nume} la {ks} pași: {la(pk, ks):.4f}; media B0 la {ks} pași: {sum(bm) / len(bm):.4f} "
              f"(B0-s1 {la(bk, ks):.4f}); diferența {la(pk, ks) - sum(bm) / len(bm):+.4f}")
    return rez


def harti(rez):
    print("\n## Hărțile")
    for nume in ["H1", "H2"]:
        if nume not in rez: continue
        r = rez[nume][4]
        for h in r["harti"]:
            print(f"{nume} k={h['k']}: pierdere min {h['pierdere_min']:.2f} medie {h['pierdere_med']:.3f} max {h['pierdere_max']:.2f} "
                  f"nați/simbol; p_max/p_min {h['p_max_pe_p_min']:.2f}")
        L = np.array(r["pierderi_harti"])
        cor = [np.corrcoef(L[i], L[i + 1])[0, 1] for i in range(len(L) - 1)]
        print(f"{nume}: corelația între hărți la rând: {', '.join(f'{c:.2f}' for c in cor)}")
    return


def ce_e_greu(rez):
    if "H1" not in rez: return
    D = "/home/claude/sim-date"
    if not os.path.exists(os.path.join(D, "antr.bin")):
        print("\n(datele lipsesc: citirea „ce fel de text e greu” se sare)"); return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from bpe import Codor
    cod = Codor(json.load(open(os.path.join(D, "contopiri.json"))))
    antr = np.fromfile(os.path.join(D, "antr.bin"), dtype=np.uint16)
    N = antr.size
    import torch
    marg = torch.linspace(0, N, 2001).long().numpy()  # exact marginile din sim1b.py
    L = np.array(rez["H1"][4]["pierderi_harti"]).mean(0)  # media celor 6 hărți (6 ferestre pe bucată)
    ro = set("abcdefghijklmnopqrstuvwxyzăâîșțşţ")
    cifre, strain, spatiu = [], [], []
    for b in range(2000):
        t = b"".join(cod.octeti[i] for i in antr[marg[b]:marg[b + 1]]).decode("utf-8", errors="replace")
        n = max(len(t), 1)
        cifre.append(sum(ch.isdigit() for ch in t) / n)
        strain.append(sum(ch.isalpha() and ch.lower() not in ro for ch in t) / n)
        spatiu.append(sum(ch.isspace() for ch in t) / n)
    cifre, strain, spatiu = map(np.array, (cifre, strain, spatiu))
    o = np.argsort(L)
    u, g = o[:200], o[-200:]
    print("\n## Ce fel de text e greu (H1, media celor 6 hărți; 200 de bucăți = 10 %)")
    print(f"pierderea medie: cele mai ușoare 10 % {L[u].mean():.3f}, cele mai grele 10 % {L[g].mean():.3f} nați/simbol")
    for nume, v in (("cifre", cifre), ("litere din afara alfabetului românesc", strain), ("spații și rânduri noi", spatiu)):
        print(f"{nume}: ușoare {v[u].mean() * 100:.2f} %, grele {v[g].mean() * 100:.2f} %, toate {v.mean() * 100:.2f} %; "
              f"corelația cu pierderea {np.corrcoef(v, L)[0, 1]:+.2f}")


if __name__ == "__main__":
    paza()
    rez = tabel()
    if rez:
        harti(rez)
        ce_e_greu(rez)
