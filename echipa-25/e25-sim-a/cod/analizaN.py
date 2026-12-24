# e25-sim-a, SIM-N: citește doar json-urile din rezultate/simN/ și scrie tabelul + verdictul după pragul din
# simN/PREDICTIE.md (fixat înaintea cifrelor).   python3 analizaN.py
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simN")


def ia(n):
    f = os.path.join(R, n + ".json")
    if not os.path.exists(f):
        return None
    return json.load(open(f))


def la(r, pas):
    for h in r["istoric"]:
        if h["pas"] == pas:
            return h["bpb_proba"]
    return None


def fin(r):
    return r["istoric"][-1]["bpb_proba"] if r and r["gata"] else None


v = {}
for s in (1, 2):
    lant, A = ia(f"s{s}-lant"), ia(f"s{s}-A")
    B1, C1, B2, C2 = (ia(f"s{s}-{x}") for x in ("B3420", "C3420", "B6840", "C6840"))
    D2, lant2 = ia(f"s{s}-D5700-950"), ia(f"s{s}-lant2")
    v[s] = {"A1": la(A, 3800) if A else None, "A2": fin(A), "B1": fin(B1), "C1": fin(C1), "B2": fin(B2), "C2": fin(C2),
            "D2": fin(D2), "lant5700": la(lant2, 5700) if lant2 else None,
            "lant6840": la(lant, 6840) if lant else None}
    if lant and lant2:   # paza lui D: lanțul reluat din 2.850 = lanțul inițial, la pașii comuni
        a1 = {h["pas"]: h["bpb_proba"] for h in lant["istoric"]}
        com = [h for h in lant2["istoric"] if h["pas"] in a1]
        v[s]["paza_D_egale"] = f"{sum(a1[h['pas']] == h['bpb_proba'] for h in com)} / {len(com)}"
    if A:
        h = [x["bpb_proba"] for x in A["istoric"] if x["pas"] <= 3800]
        v[s]["urcare_n1"] = max(h[i + 1] - h[i] for i in range(len(h) - 1)) if len(h) > 1 else None
        n2 = [x["bpb_proba"] for x in A["istoric"] if 3800 < x["pas"] <= 4300]
        if n2 and v[s]["A1"]:
            v[s]["salt_reincalzire"] = max(n2) - v[s]["A1"]
            v[s]["salt_la_pasul"] = [x["pas"] for x in A["istoric"] if x["bpb_proba"] == max(n2)][0]
    if lant:
        h = [x["bpb_proba"] for x in lant["istoric"] if x["pas"] <= 2850]
        v[s]["urcare_lant_pana_2850"] = max(h[i + 1] - h[i] for i in range(len(h) - 1)) if len(h) > 1 else None

print(json.dumps(v, indent=1))


def med(k):
    a, b = v[1].get(k), v[2].get(k)
    return ((a + b) / 2, abs(a - b)) if a is not None and b is not None else (None, None)


A, z = med("A2"); B, zb = med("B2"); C, zc = med("C2")
for k in ("A1", "B1", "C1", "A2", "B2", "C2", "D2", "lant5700", "lant6840"):
    m, d = med(k)
    if m is not None:
        print(f"{k:9} media {m:.4f}  |s1 − s2| {d:.4f}")
if A is not None:
    print(f"\nzgomotul |A-s1 − A-s2| = {z:.4f}; 2 × zgomotul = {2 * z:.4f}")
    if B is not None:
        print(f"B − A = {B - A:+.4f} → " + ("lanțul ajută" if B <= A - 2 * z else
                                            ("lanțul e mai rău" if B >= A + 2 * z else "lanțul: nedovedit")))
    if C is not None and B is not None:
        print(f"C − B = {C - B:+.4f} → " + ("1-√ contează (peste lanț)" if C <= B - 2 * z else
                                            ("1-√ e mai rău" if C >= B + 2 * z else "1-√: nedovedit")))
        print(f"C − A = {C - A:+.4f} (în afara pragului)")
    D, zd = med("D2")
    if D is not None:
        print(f"D − A = {D - A:+.4f}; D − B = {D - B:+.4f} (brațul D, diagnostic, în afara pragului)")
