# e25-sim-b, SIM-6c: tabelul din rezultate/sim6c/*/note-s1.json, cu pragul din sim6c/PREDICTIE.md
# (brațul trece dacă păstrează cel puțin 80 % din câștigul (b) al căutării exacte, pe aceeași sămânță). Scris de noi.
#   python3 cod/raport6c.py        (din echipa-25/e25-sim-b/)
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "sim6c")
BRATE = [("exact", "căutare exactă (reperul, = SIM-6b)", None), ("mici", "1 · chei 64 × 8 biți, exact", True),
         ("grupe-p8", "2 · 8 din 1.024 de grupe", True), ("grupe-p2", "2 din 1.024 de grupe", False),
         ("grupe-p32", "32 din 1.024 de grupe", False), ("mici-grupe-p8", "1 + 2 · chei mici în 8 grupe", False)]
ex = json.load(open(os.path.join(R, "exact", "note-s1.json")))
n = ex["cost"]["pozitii_magazie_A_plus_B"]
c0 = ex["b_A_plus_B"]["castig_procent"]["tot"]
print("| braț | (b) biți pe octet | câștig | din câștigul exact | prag 80 % | (a) doar A | (b) nevăzut nicăieri | ms pe poziție | GB chei A + B | k, τ×med, λ |")
print("|---|---|---|---|---|---|---|---|---|---|")
for nume, eticheta, prag in BRATE:
    f = os.path.join(R, nume, "note-s1.json")
    if not os.path.exists(f):
        print("| %s | (nerulat) |||||||||" % eticheta); continue
    r = json.load(open(f))
    b = r["b_A_plus_B"]; c = b["castig_procent"]["tot"]; fr = c / c0
    gb = n * (64 if "mici" in nume else 512) / 1e9
    al = b["ales_pe_reglaj"]
    ver = "—" if prag is None else ("TRECE" if fr >= 0.8 else "PICĂ") + ("" if prag else " (fără prag)")
    print("| %s | %.4f | %.1f %% | %.0f %% | %s | %.1f %% | %.1f %% | %s | %.2f | %d, %g, %g |" % (
        eticheta, b["proba"]["tot"], c, 100 * fr, ver, r["a_doar_A"]["castig_procent"]["tot"],
        b["castig_procent"]["nevazut_nicaieri"], r["cost"].get("ms_pe_pozitie_cautare_A_plus_B_k256", "?"), gb,
        al["k"], al["tau_ori_mediana"], al["lambda"]))
print()
print("fără magazie:", ex["fara_magazie"]["tot"], "· paza λ = 0:", all(json.load(open(os.path.join(R, x, "note-s1.json")))["b_A_plus_B"]["paza_lambda0_identic"]
      for x, _, _ in BRATE if os.path.exists(os.path.join(R, x, "note-s1.json"))))
