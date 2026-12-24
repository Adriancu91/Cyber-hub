# e25-cercetas, proba D: tabelul și verdictul la prag, din rezultate/*.json (fără calcul nou).
#   python3 analiza.py
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))


def bucati(dosar, br):
    d = os.path.join(AICI, dosar)
    return sum(json.load(open(os.path.join(d, f)))["sec_bucata"] for f in os.listdir(d)
               if f.startswith(br + "-pas") and f.endswith(".json"))


def runda(dosar, nume):
    r = {}
    for br in ("a1", "a2", "b1", "b2"):
        f = os.path.join(AICI, dosar, br + ".json")
        if os.path.exists(f):
            r[br] = json.load(open(f))
    print(f"\n== {nume} ==")
    for br, x in r.items():
        print(f"{br}: memoria {x['memorie_dupa_pregatire']['exact']*100:.2f} %  nevăzuți {x['nota_proba']['exact']*100:.2f} %"
              f"  văzuți {x['nota_invatare']['exact']*100:.2f} %  pe atribut (nevăzuți) "
              + " ".join(f"{k} {v*100:.1f}" for k, v in x["nota_proba"]["pe_atribut"].items())
              + f"  {(x['sec_total'] + bucati(dosar, br))/60:.1f} min în total")
    if len(r) < 4:
        print("incomplet"); return
    n = {k: v["nota_proba"]["exact"] * 100 for k, v in r.items()}
    A, B = (n["a1"] + n["a2"]) / 2, (n["b1"] + n["b2"]) / 2
    zg = max(abs(n["a1"] - n["a2"]), abs(n["b1"] - n["b2"]))
    c1, c2 = B >= 2 * A, (B - A) > 3 * zg
    print(f"(a) {A:.2f} %  (b) {B:.2f} %  zgomot {zg:.2f} p.  (b)/(a) {B/A:.2f}  (b)-(a) {B-A:.2f} p.  3×zgomot {3*zg:.2f} p.")
    print(f"(b) ≥ 2×(a): {c1};  (b)−(a) > 3×zgomot: {c2}  →  {'TRECE' if c1 and c2 else 'NU TRECE'}")


runda("rezultate", "runda întâi: 2.400 + 400 de pași")
runda("rezultate/runda2", "runda a doua: 7.200 + 1.200 de pași")
