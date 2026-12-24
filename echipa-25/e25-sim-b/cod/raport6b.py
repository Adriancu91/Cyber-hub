# e25-sim-b, SIM-6b: tabelul și verdictul din rezultate/sim6b/*.json (pragul din sim6b/PREDICTIE.md), lângă SIM-6. Scris de noi.
#   python3 cod/raport6b.py      (din echipa-25/e25-sim-b/)
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
n = {s: json.load(open(os.path.join(B, "sim6b", "note-s%d.json" % s))) for s in (1, 2)}
v6 = {s: json.load(open(os.path.join(B, "sim6", "note-s%d.json" % s))) for s in (1, 2)}
b0 = {s: json.load(open(os.path.join(B, "sim6b", "B0-s%d-12000.json" % s)))["final"] for s in (1, 2)}
zg = abs(n[1]["fara_magazie"]["tot"] - n[2]["fara_magazie"]["tot"])
print("B0 la 12.000 de pași, proba întreagă (640 de ferestre): s1 %.4f  s2 %.4f" % (b0[1], b0[2]))
print("zgomot pe cele 20.480 de poziții: %.4f biți pe octet (%.2f %%)" % (zg, 100 * zg / n[1]["fara_magazie"]["tot"]))
print("%-12s %-8s %-8s %-8s %-9s %-7s | SIM-6 (3.000 de pași)" % ("brat", "s1", "s2", "medie", "câștig %", "abs/zg"))
for nume, cheie in (("fără", None), ("(a) doar A", "a_doar_A"), ("(b) A + B", "b_A_plus_B")):
    v = {s: (n[s]["fara_magazie"]["tot"] if cheie is None else n[s][cheie]["proba"]["tot"]) for s in (1, 2)}
    c = [100 * (v[s] / n[s]["fara_magazie"]["tot"] - 1) for s in (1, 2)]
    ab = sum(n[s]["fara_magazie"]["tot"] - v[s] for s in (1, 2)) / 2
    w = {s: (v6[s]["fara_magazie"]["tot"] if cheie is None else v6[s][cheie]["proba"]["tot"]) for s in (1, 2)}
    c6 = sum(100 * (w[s] / v6[s]["fara_magazie"]["tot"] - 1) for s in (1, 2)) / 2
    print("%-12s %.4f   %.4f   %.4f   %+7.2f   %6.1f | %.4f  %+6.2f %%" % (nume, v[1], v[2], (v[1] + v[2]) / 2, sum(c) / 2,
          ab / zg if zg else float("inf"), (w[1] + w[2]) / 2, c6))
    if cheie == "b_A_plus_B":
        m = -sum(c) / 2
        paza = all(n[s][cheie]["paza_lambda0_identic"] and n[s]["a_doar_A"]["paza_lambda0_identic"] for s in (1, 2))
        ver = "RĂMÂNE" if (m >= 3 and ab > 2 * zg) else ("SE TOPEȘTE" if m < 1 else "SCADE")
        print("VERDICT (b): %s (prag: ≥ 3 %% și peste 2 × zgomotul = rămâne; sub 1 %% = se topește; între = scade); λ = 0 identic: %s"
              % (ver, paza))
for s in (1, 2):
    for cheie in ("a_doar_A", "b_A_plus_B"):
        al = n[s][cheie]["ales_pe_reglaj"]
        print("s%d %-10s k=%d τ=%.4g×med λ=%.2f lărgiri=%s margine=%s" % (s, cheie, al["k"], al["tau_ori_mediana"], al["lambda"],
              al["largiri_grila"], al["la_margine"]))
print("grupe (s1 / s2):")
for g in ("context_vazut", "context_nevazut", "vazut_in_A_sau_B", "nevazut_nicaieri"):
    print("  %-17s %5.1f %% din poziții: (a) %+.1f / %+.1f %%   (b) %+.1f / %+.1f %%" % (g, n[1]["procente"][g],
          n[1]["a_doar_A"]["castig_procent"][g], n[2]["a_doar_A"]["castig_procent"][g],
          n[1]["b_A_plus_B"]["castig_procent"][g], n[2]["b_A_plus_B"]["castig_procent"][g]))
for s in (1, 2):
    print("cost s%d: %s" % (s, n[s]["cost"]))
