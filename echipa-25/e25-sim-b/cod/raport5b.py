# e25-sim-b, SIM-5 varianta (2): tabelul, paza și verdictul din rezultate/sim5/v2/*.json (pragurile din sim5/PREDICTIE.md,
# bugetul din sim5/PREDICTIE-2.md). Scris de noi.   python3 cod/raport5b.py   (din echipa-25/e25-sim-b/)
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
J = lambda f: json.load(open(os.path.join(R, f)))
fin = {"L8-s1": "sim5/v2/L8-s1-4020.json", "L8-s2": "sim5/v2/L8-s2-4020.json",
       "Gs": "sim5/v2/Gs-4152.json", "Gsr": "sim5/v2/Gsr-4152.json", "Gz": "sim5/v2/Gz-4152.json"}
d = {b: J(f) for b, f in fin.items() if os.path.exists(os.path.join(R, f))}
mar = {b: J("sim5/v2/%s-1584.json" % b)["marire"] for b in ("Gs", "Gsr", "Gz") if os.path.exists(os.path.join(R, "sim5/v2/%s-1584.json" % b))}
S4 = {}
for n in (3000, 6000, 9000):
    S4.update({h["pas"]: h["bpb"] for h in J("sim6b/B0-s1-%d.json" % n)["istoric"]})
print("== Paza (rezultate/sim5/v2/paza.json) ==")
print(json.dumps({k: v["trece"] for k, v in J("sim5/v2/paza.json").items() if isinstance(v, dict) and "trece" in v}))
print("\n== La T = 7.200 de pași mici (biți pe octet pe proba nevăzută; mai mic = mai bine) ==")
for b in ("L8-s1", "L8-s2", "Gz", "Gs", "Gsr"):
    if b not in d:
        continue
    ex = ""
    if b in mar:
        m = mar[b]
        dup = {h["pas"] - m["pas"]: h["bpb"] for h in d[b]["istoric"] if h["pas"] > m["pas"] and "marire" not in h}
        ex = "  mărire: %.4f -> %.4f (%+.4f); +25: %.4f, +100: %.4f, +300: %.4f" % (m["inainte"], m["dupa"], m["diferenta"],
             dup.get(25, float("nan")), dup.get(100, float("nan")), dup.get(300, float("nan")))
    ist = [h for h in d[b]["istoric"] if "marire" not in h and h["pas"] >= 300]
    urc = max(ist[i + 1]["bpb"] - ist[i]["bpb"] for i in range(len(ist) - 1))
    print("%-6s %.4f  (pas final %d, urcarea cea mai mare %+.4f)%s" % (b, d[b]["final"], d[b]["pas_final"], urc, ex))
print("S4-s1 (martor, 4 × 256; din SIM-6b): la 7.000 %.4f, la 7.500 %.4f" % (S4[7000], S4[7500]))
if all(b in d for b in fin):
    z = abs(d["L8-s1"]["final"] - d["L8-s2"]["final"]); zf = max(z, 0.002)
    L8 = (d["L8-s1"]["final"] + d["L8-s2"]["final"]) / 2
    Gz, Gs, Gsr = d["Gz"]["final"], d["Gs"]["final"], d["Gsr"]["final"]
    print("\nzgomotul |L8-s1 − L8-s2| = %.4f; folosit %.4f; 2 × zgomotul = %.4f; media L8 = %.4f" % (z, zf, 2 * zf, L8))
    print("Gs − L8 = %+.4f ; Gs − Gz = %+.4f" % (Gs - L8, Gs - Gz))
    ok_s = (L8 - Gs >= 2 * zf) and (Gz - Gs >= 2 * zf)
    print("PRAG stivă (Gs mai bun decât L8 ȘI decât Gz cu ≥ 2 × zgomotul): %s" % ("TRECE" if ok_s else "PICĂ"))
    a_ok = abs(mar["Gsr"]["diferenta"]) <= 0.002
    print("PRAG rampă (a) (nota Gsr după mărire = înainte, ≤ 0,002): %s (%+.6f)" % ("TRECE" if a_ok else "PICĂ", mar["Gsr"]["diferenta"]))
    b_ok = (Gsr - Gs <= 2 * zf) and (Gz - Gsr >= 2 * zf)
    print("Gsr − Gs = %+.4f ; Gsr − Gz = %+.4f" % (Gsr - Gs, Gsr - Gz))
    print("PRAG rampă (b) (Gsr nu e mai slab ca Gs cu > 2 × zg. ȘI mai bun ca Gz cu ≥ 2 × zg.): %s" % ("TRECE" if b_ok else "PICĂ"))
    print("Gz − L8 = %+.4f (context)" % (Gz - L8))
