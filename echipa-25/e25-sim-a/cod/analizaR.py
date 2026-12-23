# e25-sim-a, SIM-R: citește doar json-urile din rezultate/simR/ și scrie tabelul + verdictul după pragul
# din simR/PREDICTIE.md (fixat înaintea cifrelor).   python3 analizaR.py
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simR")


def ia(b):
    f = os.path.join(R, b + ".json")
    if not os.path.exists(f):
        return None
    r = json.load(open(f))
    return r if r.get("gata") else None


def fin(r):
    return r["istoric"][-1]


rez = {b: ia(b) for b in ["a-s1", "a-s2", "b-s1", "b-s2", "c-s1", "c-s2", "d-s1", "e2-s1", "e8-s1"]}
print("braț   treceri  pași  proba    text_propriu  diferența")
for b, r in rez.items():
    if r:
        h = fin(r)
        print(f"{b:6} {r['treceri']:>4}  {r['pasi']:>6}  {h['bpb_proba']:.4f}   {h['bpb_text_propriu']:.4f}       {h['diferenta']:+.4f}")


def med(x):
    r1, r2 = rez.get(x + "-s1"), rez.get(x + "-s2")
    if not (r1 and r2):
        return None, None
    v1, v2 = fin(r1)["bpb_proba"], fin(r2)["bpb_proba"]
    return (v1 + v2) / 2, abs(v1 - v2)


A, z = med("a"); B, zb = med("b"); C, zc = med("c")
if A is not None:
    print(f"\na = {A:.4f}; zgomotul |a-s1 − a-s2| = {z:.4f}; 2 × zgomotul = {2 * z:.4f}")
    # paza: scădere fără urcări > 0,005
    for b in ("a-s1", "a-s2"):
        h = [x["bpb_proba"] for x in rez[b]["istoric"]]
        urc = max([h[i + 1] - h[i] for i in range(len(h) - 1)])
        print(f"paza {b}: cea mai mare urcare între două note = {urc:+.4f} (prag 0,005)")
    if B is not None:
        print(f"b − a = {B - A:+.4f} (|b-s1 − b-s2| = {zb:.4f}) → " +
              ("repetarea ține" if B - A <= 2 * z else "repetarea NU ține"))
    if C is not None:
        print(f"c − a = {C - A:+.4f} (|c-s1 − c-s2| = {zc:.4f})")
        if rez["d-s1"]:
            D = fin(rez["d-s1"])["bpb_proba"]; p = D - A
            ok = 0.5 * p <= C - A <= 1.5 * p
            print(f"d − a (prezis) = {p:+.4f}; banda [{0.5 * p:.4f}; {1.5 * p:.4f}] → " +
                  ("formula se potrivește" if ok else "formula NU se potrivește"))
    for e in ("e2-s1", "e8-s1"):
        if rez[e]:
            print(f"{e} − a = {fin(rez[e])['bpb_proba'] - A:+.4f} (o sămânță)")
# treptele: diferența proba − text propriu, după treceri făcute
print("\ndiferența proba − text propriu, pe trepte (sămânța 1):")
for b in ("a-s1", "e2-s1", "b-s1", "e8-s1", "c-s1"):
    r = rez.get(b)
    if r:
        print(b, " ".join(f"{x['treceri_facute']:.1f}:{x['diferenta']:+.3f}" for x in r["istoric"][::2]))
