# e25-cercetas, tema „Creșterea din mers” — SOCOTEALĂ pe procesor, nu antrenare. Scris de la zero de noi.
# Bugetele la timp egal pentru probele propuse în fise/C-*.md, din vitezele măsurate de e25-sim-a.
import json, os
aici = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(os.path.join(aici, "../../e25-sim-a/rezultate/viteza.json")))
t4 = sum(v["t4"]) / len(v["t4"]); t6 = sum(v["t6"]) / len(v["t6"])
b = (t6 - t4) / 2.0          # secunde pe pas pentru fiecare strat în plus
a = t4 - 4 * b               # partea fixă (înglobare, ieșire 16.384, optimizator)
t = lambda L: a + b * L
T = 3000 * t4                # timpul egal: 3.000 de pași ai modelului 4 x 256
print("SOCOTEALA (nu masurare). t4=%.4f s/pas, t6=%.4f, pe strat %.4f, fix %.4f" % (t4, t6, b, a))
print("T = %.1f s (3.000 pasi x 4 straturi)" % T)
for L in (4, 6, 8, 16):
    print("  %2d straturi: %.4f s/pas = %.2f pasi de 4; pasi in T: %d" % (L, t(L), t(L) / t4, T / t(L)))
print("Bratele probei 4 -> 8 (timp egal T):")
mare = T / t(8)
print("  L8 de la zero: %d pasi de 8" % mare)
for f in (0.10, 0.25, 0.50):
    mici = 3000 * f
    rest = (T - mici * t4) / t(8)
    print("  marit la %2d%% din T: %4d pasi de 4, apoi %4d pasi de 8 (%.1f%% mai putini pasi mari decat L8)"
          % (f * 100, mici, rest, 100 * (1 - rest / mare)))
print("Kronos (din probe/memoria-rezultat.txt, 3x8 zonele pe rand; MODEL):")
maxim = {"nimic": 24, "(a) P comun": 27, "(b) strat refacut": 39, "(b)+(c)": 48}
for g in (2, 4):
    L = 12 * g
    ok = [k for k, m in maxim.items() if m >= L]
    print("  12 -> %d (g=%d): incape cu %s" % (L, g, ", ".join(ok) if ok else "nimic din lista"))
