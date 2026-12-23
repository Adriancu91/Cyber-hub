# e25-sim-b, SIM-5: tabelul, paza liniei de bază și verdictul, doar din rezultate/sim5/*.json.
#   python3 cod/raport5.py   (din echipa-25/e25-sim-b/)
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../rezultate/sim5")
d = {b: json.load(open(os.path.join(R, b + ".json")))
     for b in ("S4-s1", "L8-s1", "L8-s2", "Gz", "Gs", "Gsr") if os.path.exists(os.path.join(R, b + ".json"))}


def la(b, pas):
    for h in d[b]["istoric"]:
        if h["pas"] == pas and "marire" not in h:
            return h["bpb"]
    return None


print("== Paza liniei de bază ==")
for b in ("S4-s1", "L8-s1", "L8-s2"):
    if b not in d:
        continue
    ist = [h for h in d[b]["istoric"] if "marire" not in h]
    urc = max([ist[i + 1]["bpb"] - ist[i]["bpb"] for i in range(len(ist) - 1) if ist[i]["pas"] >= 300] or [0])
    print("%-6s urcarea cea mai mare intre doua note (dupa pasul 300): %+.4f  %s" % (b, urc, "lin" if urc <= 0.01 else "NU E LIN"))
if "S4-s1" in d and "L8-s1" in d:
    for pas in (300, 600, 900, 1200, 1500, 1650):
        s, l = la("S4-s1", pas), la("L8-s1", pas)
        if s and l:
            print("  pas %4d: S4 %.4f  L8-s1 %.4f  -> %s" % (pas, s, l, "ok (L8 nu e mai slab)" if l <= s else "L8 MAI SLAB"))
    print("  S4 la 3.000: %.4f (B0-s1 al lui e25-sim-a: 2,0062)" % la("S4-s1", 3000))

print("\n== Tabelul (biti pe octet pe proba nevazuta; mai mic = mai bine) ==")
for b in ("L8-s1", "L8-s2", "Gz", "Gs", "Gsr", "S4-s1"):
    if b in d:
        m = d[b]["marire"]
        extra = ""
        if m:
            dup = {h["pas"] - m["pas"]: h["bpb"] for h in d[b]["istoric"] if h["pas"] > m["pas"]}
            extra = "  marire: %.4f -> %.4f (%+.4f); +25: %.4f, +100: %.4f, +300: %.4f" % (
                m["inainte"], m["dupa"], m["diferenta"], dup.get(25, float("nan")), dup.get(100, float("nan")), dup.get(300, float("nan")))
        print("%-6s la T: %.4f  (%d straturi, pas final %d, %.3f s/pas)%s" % (
            b, d[b]["final"], d[b]["straturi_final"], d[b]["pas_final"], d[b]["sec_pe_pas_antrenare"], extra))

if all(b in d for b in ("L8-s1", "L8-s2", "Gz", "Gs", "Gsr")):
    z = abs(d["L8-s1"]["final"] - d["L8-s2"]["final"])
    zf = max(z, 0.002)
    L8 = (d["L8-s1"]["final"] + d["L8-s2"]["final"]) / 2
    Gz, Gs, Gsr = d["Gz"]["final"], d["Gs"]["final"], d["Gsr"]["final"]
    print("\nzgomotul |L8-s1 - L8-s2| = %.4f; folosit %.4f; 2 x zgomotul = %.4f; media L8 = %.4f" % (z, zf, 2 * zf, L8))
    print("Gs  - L8 = %+.4f ; Gs - Gz = %+.4f" % (Gs - L8, Gs - Gz))
    ok_s = (L8 - Gs >= 2 * zf) and (Gz - Gs >= 2 * zf)
    print("PRAG stiva (Gs mai bun decat L8 SI decat Gz cu >= 2 x zgomotul): %s" % ("TRECE" if ok_s else "PICA"))
    a_ok = abs(d["Gsr"]["marire"]["diferenta"]) <= 0.002
    print("PRAG rampa (a) (nota Gsr dupa marire = inainte, <= 0,002): %s (%+.6f)" % ("TRECE" if a_ok else "PICA", d["Gsr"]["marire"]["diferenta"]))
    b_ok = (Gsr - Gs <= 2 * zf) and (Gz - Gsr >= 2 * zf)
    print("Gsr - Gs = %+.4f ; Gsr - Gz = %+.4f" % (Gsr - Gs, Gsr - Gz))
    print("PRAG rampa (b) (Gsr nu e mai slab ca Gs cu > 2 x zg. SI mai bun ca Gz cu >= 2 x zg.): %s" % ("TRECE" if b_ok else "PICA"))
    print("Gz  - L8 = %+.4f ; S4 la T - L8 = %+.4f (context)" % (Gz - L8, la("S4-s1", 3000) - L8))
