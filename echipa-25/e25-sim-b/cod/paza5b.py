# e25-sim-b, SIM-5 varianta (2): paza liniei de bază, scrisă în sim5/PREDICTIE-2.md înaintea cifrelor. Scris de noi.
# Iese cu 0 dacă trece, cu 1 dacă pică; scrie rezultate/sim5/v2/paza.json.
#   python3 paza5b.py
import json, os, sys
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")
ist = lambda f: {h["pas"]: h["bpb"] for h in json.load(open(os.path.join(B, f)))["istoric"]}
L8 = {}
for n in (1340, 2680, 4020):
    L8.update(ist("sim5/v2/L8-s1-%d.json" % n))
S4 = {}
for n in (3000, 6000):
    S4.update(ist("sim6b/B0-s1-%d.json" % n))        # S4-s1 = B0-s1 (aceeași rulare, la bit)
vechi_S4, vechi_L8 = ist("sim5/S4-s1.json"), ist("sim5/paza/L8-s1-3000.json")
baza = ist("sim5/v2/S4-300.json")
r = {}
p = sorted(k for k in L8 if k >= 300)
salt = max(L8[b] - L8[a] for a, b in zip(p, p[1:]))
r["1_scade_lin"] = {"cel_mai_mare_salt_in_sus": salt, "trece": salt <= 0.01}
comune = [k for k in (3000, 3500, 4000) if k in L8 and k in S4]
r["2_L8_sub_S4"] = {"pasi": {k: {"L8": L8[k], "S4": S4[k], "dif": L8[k] - S4[k]} for k in comune},
                    "L8_4020": L8.get(4020), "nota": "S4 nu are notă la 4.020; ultima notă comună e 4.000 (marja de 0,005 cerută acolo)"}
r["2_L8_sub_S4"]["trece"] = len(comune) == 3 and all(L8[k] < S4[k] for k in comune) and L8[4000] <= S4[4000] - 0.005 \
    and L8[4020] < S4[4000]
r["3_baza_reface_S4"] = {"S4_300_acum": baza[300], "S4_300_vechi": vechi_S4[300], "trece": baza[300] == vechi_S4[300]}
r["L8_reface_vechiul_L8"] = {k: [L8.get(k), vechi_L8.get(k)] for k in (1500, 3000)}
r["trece"] = all(r[k]["trece"] for k in ("1_scade_lin", "2_L8_sub_S4", "3_baza_reface_S4"))
json.dump(r, open(os.path.join(B, "sim5", "v2", "paza.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps(r, indent=1, ensure_ascii=False))
sys.exit(0 if r["trece"] else 1)
