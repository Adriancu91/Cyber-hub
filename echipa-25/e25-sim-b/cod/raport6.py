# e25-sim-b, SIM-6: tabelul și verdictul din rezultate/sim6/*.json (pragul din sim6/PREDICTIE.md). Scris de noi.
#   python3 cod/raport6.py      (din echipa-25/e25-sim-b/)
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "sim6")
n = {s: json.load(open(os.path.join(R, "note-s%d.json" % s))) for s in (1, 2)}
b0 = {s: json.load(open(os.path.join(R, "B0-s%d.json" % s)))["final"] for s in (1, 2)}
zg = abs(n[1]["fara_magazie"]["tot"] - n[2]["fara_magazie"]["tot"])
print("B0 la 3.000 de pași, proba întreagă (640 ferestre): s1 %.4f  s2 %.4f" % (b0[1], b0[2]))
print("zgomot pe cele 20.480 de poziții: %.4f biți pe octet (%.2f %%)" % (zg, 100 * zg / n[1]["fara_magazie"]["tot"]))
print("%-12s %-8s %-8s %-8s %-9s %-9s" % ("brat", "s1", "s2", "medie", "câștig %", "abs/zg"))
for nume, cheie in (("fără", None), ("(a) doar A", "a_doar_A"), ("(b) A + B", "b_A_plus_B")):
    v = {s: (n[s]["fara_magazie"]["tot"] if cheie is None else n[s][cheie]["proba"]["tot"]) for s in (1, 2)}
    c = [100 * (v[s] / n[s]["fara_magazie"]["tot"] - 1) for s in (1, 2)]
    ab = sum(n[s]["fara_magazie"]["tot"] - v[s] for s in (1, 2)) / 2
    print("%-12s %.4f   %.4f   %.4f   %+7.2f   %6.1f" % (nume, v[1], v[2], (v[1] + v[2]) / 2, sum(c) / 2, ab / zg))
    if cheie == "b_A_plus_B":
        trece = sum(c) / 2 <= -3 and ab > 2 * zg and all(n[s][cheie]["paza_lambda0_identic"] for s in (1, 2))
        print("VERDICT (b): %s (prag: ≥ 3 %% mai bun, peste 2 × zgomotul, λ = 0 identic)" % ("TRECE" if trece else "PICĂ"))
for g in ("context_vazut", "context_nevazut"):
    print("%-16s (%.1f %% din poziții): (a) %+.1f %% / %+.1f %%   (b) %+.1f %% / %+.1f %%" % (
        g, n[1]["context_vazut_procent"] if g == "context_vazut" else 100 - n[1]["context_vazut_procent"],
        n[1]["a_doar_A"]["castig_procent"][g], n[2]["a_doar_A"]["castig_procent"][g],
        n[1]["b_A_plus_B"]["castig_procent"][g], n[2]["b_A_plus_B"]["castig_procent"][g]))
