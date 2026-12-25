# e25-sim-d, SIM-C5: verdictele probelor 1–3 (și 4, dacă bucla intră), doar din rezultate/*.json. Pragurile: PREDICTIE.md (neschimbate).
#   python3 -I analizaC5.py        (din echipa-25/e25-sim-d/simC5/; scrie și analizaC5-rezultat.txt)
import json, os, statistics as st

AICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(AICI, "rezultate")
out = []


def scrie(s=""):
    print(s); out.append(s)


def j(n):
    f = os.path.join(R, n)
    return json.load(open(f)) if os.path.exists(f) else None


pr = lambda x: ("%+.1f %%" % (100 * x)).replace(".", ",")
mb = lambda x: ("%.2f MB" % (x / 1e6)).replace(".", ",")
scrie("SIM-C5 „combinațiile” — SIMULARE pe procesor, model mic 4 × 256 (bucla doar dacă B4 a trecut)")

# ---- proba 1: la bit
scrie("\nProba 1 — la bit (200 de pași, sămânța 1): pierderea fiecărui pas și amprenta greutăților")
for pre in ("", "L"):
    b = {k: j("bit-%s.json" % (pre + k if pre else k)) for k in (["0", "M", "R", "MR"] if not pre else ["0", "M", "R", "MR"])}
    if pre:
        b = {k: j("bit-L%s.json" % k) for k in ("0", "M", "R", "MR")}
    if not any(b.values()):
        continue
    eti = "bucla L, felia" if pre else "S4, tot textul"

    def la_bit(x, y):
        if not (b[x] and b[y]):
            return None
        return b[x]["pierderi_hex"] == b[y]["pierderi_hex"] and b[x]["amprenta_greutati"] == b[y]["amprenta_greutati"]
    for x, y, rol in (("R", "0", "martorul (refacerea mea e corectă)"), ("MR", "M", "pragul (refacerea nu se mănâncă cu 16 biții)"),
                      ("M", "0", "doar ca să se vadă că 16 biții schimbă numerele")):
        v = la_bit(x, y)
        if v is None:
            scrie("  %s: %s față de %s: lipsește" % (eti, x, y)); continue
        nd = sum(p != q for p, q in zip(b[x]["pierderi_hex"], b[y]["pierderi_hex"]))
        scrie("  %s: %s = %s la bit: %s (pași diferiți: %d din %d; amprente %s / %s) — %s"
              % (eti, x, y, "DA" if v else "NU", nd, len(b[x]["pierderi_hex"]), b[x]["amprenta_greutati"][:12],
                 b[y]["amprenta_greutati"][:12], rol))
    if b["M"] and b["MR"]:
        scrie("  %s: la scrierea pe f16 (M; MR): infinite m %d; %d · acc %d; %d · cel mai mare |acc| %.3g; %.3g"
              % (eti, b["M"]["m"]["infinite"], b["MR"]["m"]["infinite"], b["M"]["acc"]["infinite"], b["MR"]["acc"]["infinite"],
                 b["M"]["acc"]["max_abs"], b["MR"]["acc"]["max_abs"]))
    if la_bit("R", "0") is not None and la_bit("MR", "M") is not None:
        if not la_bit("R", "0"):
            scrie("  → martorul PICĂ: mă opresc și caut greșeala (regula din PREDICTIE.md)")
        scrie("  → proba 1 (%s): %s" % (eti, "TRECE" if la_bit("MR", "M") and la_bit("R", "0") else "PICĂ"))

# ---- proba 2: memoria
m = {k: j("mem-S4%s.json" % k) for k in ("", "m16", "rf2", "m16rf2")}
if all(m.values()):
    tot = {k: v["octeti_stare"] + v["octeti_activari"] for k, v in m.items()}
    eM, eR, eMR = tot[""] - tot["m16"], tot[""] - tot["rf2"], tot[""] - tot["m16rf2"]
    scrie("\nProba 2 — memoria (S4, lot mic de 4 × 128; starea după formulă, activările ținute măsurate):")
    scrie("| braț | starea | activări | împreună | economia față de (0) |")
    scrie("|---|---|---|---|---|")
    for k, n in (("", "(0)"), ("m16", "M"), ("rf2", "R"), ("m16rf2", "MR")):
        scrie("| %s | %s | %s | %s | %s |" % (n, mb(m[k]["octeti_stare"]), mb(m[k]["octeti_activari"]), mb(tot[k]), mb(tot[""] - tot[k])))
    r = eMR / (eM + eR)
    scrie("  economia MR / (economia M + economia R) = %.4f (prag ≥ 0,95) → %s" % (r, "SE ADUNĂ" if r >= 0.95 else "SE MĂNÂNCĂ"))

# ---- proba 3: timpul
for f, eti in (("timp-S4.json", "S4"), ("timp-L.json", "bucla L")):
    t = j(f)
    if not t:
        continue
    c = t["cost_fata_de_0"]
    scrie("\nProba 3 — timpul (%s, %d runde intercalate, mediana rapoartelor față de (0); sferturile):" % (eti, t["runde"]))
    for k in ("M", "R", "MR"):
        scrie("  %s: %s (%s … %s); sec/pas mediana %.3f" % (k, pr(c[k]["mediana"]), pr(c[k]["q1"]), pr(c[k]["q3"]), t["sec_pe_pas_mediana"][k]))
    scrie("  (0): sec/pas mediana %.3f" % t["sec_pe_pas_mediana"]["0"])
    lim = c["M"]["mediana"] + c["R"]["mediana"] + 0.05
    scrie("  MR %s ≤ M + R + 5 puncte = %s → %s" % (pr(c["MR"]["mediana"]), pr(lim), "SE ADUNĂ" if c["MR"]["mediana"] <= lim else "SE MĂNÂNCĂ"))

# ---- proba 4: bucla + 16 biți (doar dacă bucla intră)
LB = os.path.join(AICI, "..", "simB", "rezultate")
lm = [j("LM-s%d.json" % s) for s in (1, 2, 3)]
if all(lm):
    l = [json.load(open(os.path.join(LB, "B2-L-s%d.json" % s)))["final"] for s in (1, 2, 3)]
    zg = max(l) - min(l)
    d = st.mean(x["final"] for x in lm) - st.mean(l)
    inf = sum(x["m"]["infinite"] + x["acc"]["infinite"] for x in lm)
    scrie("\nProba 4 — LM față de L (B2): media LM − media L = %+.4f; zgomotul L %.4f; infinite %d → %s"
          % (d, zg, inf, "TRECE" if abs(d) < zg and inf == 0 else "PICĂ"))

open(os.path.join(AICI, "analizaC5-rezultat.txt"), "w").write("\n".join(out) + "\n")
