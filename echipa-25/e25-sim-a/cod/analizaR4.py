# e25-sim-a, SIM-R4 („o felie sau două”): citește doar json-urile din rezultate/ și scrie tabelul, zgomotul și verdictele
# după pragurile din simR4/PREDICTIE.md §5. Fără date și fără modele.
#   python3 cod/analizaR4.py        (din echipa-25/e25-sim-a/ sau de oriunde)
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))
REZ = os.path.join(AICI, "..", "rezultate")


def ia(cale):
    f = os.path.join(REZ, cale + ".json")
    if not os.path.exists(f):
        return None
    d = json.load(open(f))
    h = d["istoric"][-1]
    return d, h


BRATE = {  # nume: [(cale, sămânță)]
    "a": [("simR2/a-s1", 1), ("simR2/a-s2", 2)],
    "p": [("simR4/p-s1", 1), ("simR4/p-s2", 2)],
    "r=f16": [("simR2/f16-s1", 1), ("simR2/f16-s2", 2)],
    "u=f4": [("simR2/f4-s1", 1), ("simR4/f4-s2", 2)],
}
med = {}
zg = {}
print("| braț | sămânța | gata | pas | proba Wikipedia | conversația nevăzută C | textul feliei | pe de rost |")
print("|---|---|---|---|---|---|---|---|")
for b, lst in BRATE.items():
    cs, ws, ds = [], [], []
    for cale, s in lst:
        r = ia(cale)
        if r is None:
            print(f"| {b} | s{s} | lipsește | | | | | |")
            continue
        d, h = r
        print(f"| {b} | s{s} | {d['gata']} | {h['pas']} | {h['bpb_proba']:.4f} | {h['bpb_proba_felie']:.4f} | "
              f"{h['bpb_text_felie']:.4f} | {h['dif_felie']:+.4f} |")
        if d["gata"]:
            cs.append(h["bpb_proba_felie"]); ws.append(h["bpb_proba"]); ds.append(h["dif_felie"])
    if cs:
        med[b] = (sum(cs) / len(cs), sum(ws) / len(ws), sum(ds) / len(ds), len(cs))
    if len(cs) == 2:
        zg[b] = abs(cs[0] - cs[1])

print("\nMedii (doar brațele gata):")
for b, (c, w, dd, n) in med.items():
    print(f"  {b:6s} C = {c:.4f}   Wikipedia = {w:.4f}   pe de rost = {dd:+.4f}   ({n} semințe)")
print("Zgomot pe C (|s1 − s2|):", {k: round(v, 4) for k, v in zg.items()})
if not all(k in med for k in ("a", "p", "r=f16", "u=f4")):
    print("\nNu sunt toate brațele gata: fără verdict.")
    raise SystemExit
z = max(zg[k] for k in ("p", "r=f16", "u=f4"))  # regula din PREDICTIE §5: doar r, p, u
print(f"(zgomotul lui a, doar pentru vedere: {zg.get('a', float('nan')):.4f}; nu intră în prag)")
prag = 2 * z
Ca, Cp, Cr, Cu = (med[k][0] for k in ("a", "p", "r=f16", "u=f4"))
print(f"\nz = {z:.4f}, prag 2z = {prag:.4f}")
rep = Cp - Cr
nou = Cp - Cu
prez = Ca - Cp
tot = Ca - Cu
print(f"prezența      C(a) − C(p) = {prez:+.4f}")
print(f"repetarea +   C(p) − C(r) = {rep:+.4f}")
print(f"textul nou    C(p) − C(u) = {nou:+.4f}")
print(f"SIM-R3 1→4×   C(r) − C(u) = {Cr - Cu:+.4f}")
print(f"total u       C(a) − C(u) = {tot:+.4f}  → prezența {100 * prez / tot:.1f} %, textul nou {100 * nou / tot:.1f} %")
if rep > prag:
    v1 = "repetarea în plus ajută"
elif -rep > prag:
    v1 = "repetarea în plus strică"
else:
    v1 = "repetarea în plus nu schimbă nimic"
v2 = "textul nou ajută peste prezență" if nou > prag else "nedovedit"
print(f"(V1) {v1}\n(V2) {v2}")
print(f"Wikipedia: p − r = {med['p'][1] - med['r=f16'][1]:+.4f}, p − u = {med['p'][1] - med['u=f4'][1]:+.4f} "
      f"(prag Wikipedia din SIM-R2: 0,0067)")

# paza: refacerea lui f16-s1 la pașii 0 și 250, și urcările pe proba Wikipedia ale brațelor noi
pz = os.path.join(REZ, "simR4", "paza-f16-s1.json")
if os.path.exists(pz):
    nou_ = {h["pas"]: h for h in json.load(open(pz))["istoric"]}
    vechi = {h["pas"]: h for h in json.load(open(os.path.join(REZ, "simR2", "f16-s1.json")))["istoric"]}
    for pas in sorted(nou_):
        if pas in vechi:
            dif = max(abs(nou_[pas][k] - vechi[pas][k]) for k in ("bpb_proba", "bpb_proba_felie", "bpb_text_felie"))
            print(f"paza f16-s1 pasul {pas}: cea mai mare abatere față de SIM-R2 = {dif:.2e}")
for cale in ("simR4/p-s1", "simR4/p-s2", "simR4/f4-s2"):
    r = ia(cale)
    if r:
        ist = r[0]["istoric"]
        urc = max((ist[i + 1]["bpb_proba"] - ist[i]["bpb_proba"]) for i in range(len(ist) - 1)) if len(ist) > 1 else 0
        print(f"paza {cale}: cea mai mare urcare a probei Wikipedia între note = {urc:+.4f} (prag +0,005)")
