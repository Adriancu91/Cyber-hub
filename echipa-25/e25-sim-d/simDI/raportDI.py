# e25-sim-d, SIM-DI: tabelul și verdictul, citite doar din ../rezultate/simDI/*.json.   python3 -I raportDI.py
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simDI")
n = json.load(open(os.path.join(R, "nota.json")))
S = sorted(n["seminte"])
F = ["proba", "reglaj", "cifre", "cod", "conv"]
med = lambda xs: sum(xs) / len(xs)
print("| felia | " + " | ".join("s%s: model → cu arbore (câștig)" % s for s in S) + " | media câștigului |")
print("|---|" + "---|" * (len(S) + 1))
g = {}
for f in F:
    v = [n["seminte"][s]["felii"][f] for s in S]
    g[f] = [x["castig_pct"] for x in v]
    print("| %s | " % f + " | ".join("%.4f → %.4f (%+.2f %%)" % (x["bpo_model"], x["bpo_cu_arbore"], x["castig_pct"]) for x in v)
          + " | %+.2f %% |" % med(g[f]))
print("\nε ales pe reglaj:", {s: n["seminte"][s]["eps_ales"] for s in S})
b = [n["seminte"][s]["felii"]["proba"]["bpo_model"] for s in S]
print("linia de bază pe proba:", b, "zgomot %.2f %%" % (100 * abs(b[0] - b[-1]) / med(b)))
zg = abs(g["proba"][0] - g["proba"][-1])
c1 = med(g["proba"]) >= 3.0
dov = med(g["proba"]) > 2 * zg
proza = all(med(g[f]) >= -0.20 for f in ("cifre", "cod"))
print("\nCondiția 1 (media câștigului pe proba ≥ 3 %%): %.2f %% → %s; zgomotul câștigului %.2f %% → %s" %
      (med(g["proba"]), "TRECE" if c1 else "NU TRECE", zg, "dovedit" if dov else "nedovedit"))
print("Cifre / cod (nu mai rău de −0,20 %%): cifre %+.2f %%, cod %+.2f %% → %s" %
      (med(g["cifre"]), med(g["cod"]), "în regulă" if proza else "MAI RĂU (dacă trece: «trece doar pe proză»)"))
if all("tabel" in n["seminte"][s] for s in S):
    print("\nTabelul numărat (raportat, nu hotărăște): α ales", {s: n["seminte"][s]["tabel"]["alfa_ales"] for s in S},
          "ε ales", {s: n["seminte"][s]["tabel"]["eps_ales"] for s in S})
    print("| felia | câștigul tabelului | câștigul arborelui peste tabel |\n|---|---|---|")
    for f in F:
        t = [n["seminte"][s]["tabel"]["felii"][f] for s in S]
        print("| %s | %s | %s |" % (f, " / ".join("%+.2f %%" % x["castig_tabel_pct"] for x in t),
                                    " / ".join("%+.2f %%" % x["castig_arbore_peste_tabel_pct"] for x in t)))
    c2 = med([n["seminte"][s]["tabel"]["felii"]["proba"]["castig_arbore_peste_tabel_pct"] for s in S])
    print("Condiția 2 (raportată): %.2f %% → %s" % (c2, "≥ 1 %" if c2 >= 1 else "< 1 %"))
print("\nVERDICT:", ("TRECE" + ("" if proza else " doar pe proză")) if c1 else "NU TRECE")
