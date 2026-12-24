# e25-cercetas, proba D2: tabelul și verdictul la pragul centrului, din rezultate/*.json (fără calcul nou).
#   python3 analiza.py
# Pragul (nota centrului, 2026-12-24 05:52): trece dacă cea mai slabă sămânță (b) e peste cea mai bună sămânță (a)
# ȘI media (b) ≥ 2 × media (a). Verdictul: doar pe semințele noi 3–6; semințele 1–2 (proba D) doar în tabel.
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))
VECHI = os.path.join(AICI, "..", "proba-d", "rezultate", "runda2")
NOI = os.path.join(AICI, "rezultate")


def citeste(dosar, br):
    f = os.path.join(dosar, br + ".json")
    if not os.path.exists(f):
        return None
    x = json.load(open(f))
    sec = x["sec_total"] + sum(json.load(open(os.path.join(dosar, g)))["sec_bucata"] for g in os.listdir(dosar)
                               if g.startswith(br + "-pas") and g.endswith(".json"))
    return x, sec


def rand(br, x, sec, nota=""):
    print(f"{br}: memoria {x['memorie_dupa_pregatire']['exact']*100:.1f} %  nevăzuți {x['nota_proba']['exact']*100:.2f} %"
          f"  văzuți {x['nota_invatare']['exact']*100:.1f} %  pe atribut (nevăzuți) "
          + " ".join(f"{k} {v*100:.1f}" for k, v in x["nota_proba"]["pe_atribut"].items())
          + f"  {sec/60:.1f} min {nota}")


n = {}
print("== semințele 1–2 (proba D, runda a doua; nu intră în verdict) ==")
for br in ("a1", "a2", "b1", "b2"):
    r = citeste(VECHI, br)
    if r:
        rand(br, *r); n[br] = r[0]["nota_proba"]["exact"] * 100
print("== semințele 3–6 (proba D2; verdictul) ==")
for br in ("a3", "a4", "a5", "a6", "b3", "b4", "b5", "b6"):
    r = citeste(NOI, br)
    if r:
        rand(br, *r); n[br] = r[0]["nota_proba"]["exact"] * 100
print("== (c), informativ ==")
for br in ("c1", "c2"):
    r = citeste(NOI, br)
    if r:
        rand(br, *r)
A = [n[f"a{s}"] for s in (3, 4, 5, 6) if f"a{s}" in n]
B = [n[f"b{s}"] for s in (3, 4, 5, 6) if f"b{s}" in n]
if len(A) < 4 or len(B) < 4:
    print(f"incomplet: (a) {len(A)}/4, (b) {len(B)}/4"); raise SystemExit
mA, mB = sum(A) / 4, sum(B) / 4
c1, c2 = min(B) > max(A), mB >= 2 * mA
print(f"\n(a) media {mA:.2f} %  (cea mai bună {max(A):.2f}, cea mai slabă {min(A):.2f})")
print(f"(b) media {mB:.2f} %  (cea mai bună {max(B):.2f}, cea mai slabă {min(B):.2f});  (b)/(a) {mB/mA:.2f}")
print(f"cea mai slabă (b) > cea mai bună (a): {c1};  media (b) ≥ 2 × media (a): {c2}  →  {'TRECE' if c1 and c2 else 'NU TRECE'}")
A6 = A + [n["a1"], n["a2"]]; B6 = B + [n["b1"], n["b2"]]
print(f"(doar informativ, toate 6 semințele: (a) media {sum(A6)/6:.2f} %, (b) media {sum(B6)/6:.2f} %, "
      f"min (b) {min(B6):.2f} > max (a) {max(A6):.2f}: {min(B6) > max(A6)})")
