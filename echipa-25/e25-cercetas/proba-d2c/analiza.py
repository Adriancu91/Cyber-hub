# e25-cercetas, proba D2c: brațul (c) cu semințele 3 și 4 lângă cele vechi (informativ, fără prag), din rezultate/*.json.
#   python3 analiza.py
# Citirile scrise dinainte în PREDICTIE.md: (1) c3 și c4 peste cea mai bună (a) din toate 6 semințele (10,38 %)?
# (2) media celor 4 semințe (c) în ±10 puncte de media (b) pe 6 semințe (39,83 %)?
import json, os

AICI = os.path.dirname(os.path.abspath(__file__))
D1 = os.path.join(AICI, "..", "proba-d", "rezultate", "runda2")
D2 = os.path.join(AICI, "..", "proba-d2", "rezultate")
NOI = os.path.join(AICI, "rezultate")


def nota(dosar, br):
    f = os.path.join(dosar, br + ".json")
    if not os.path.exists(f):
        return None
    return json.load(open(f))


def minute(dosar, br, x):
    return (x["sec_total"] + sum(json.load(open(os.path.join(dosar, g)))["sec_bucata"] for g in os.listdir(dosar)
                                 if g.startswith(br + "-pas") and g.endswith(".json"))) / 60


def rand(dosar, br):
    x = nota(dosar, br)
    if x is None:
        print(f"{br}: lipsește"); return None
    p = x["nota_proba"]
    print(f"{br}: memoria {x['memorie_dupa_pregatire']['exact']*100:.1f} %  nevăzuți {p['exact']*100:.2f} %  "
          f"văzuți {x['nota_invatare']['exact']*100:.1f} %  pe atribut (nevăzuți) "
          + " ".join(f"{k} {v*100:.1f}" for k, v in p["pe_atribut"].items()) + f"  {minute(dosar, br, x):.1f} min")
    return p["exact"] * 100


A = [nota(D1, f"a{s}") for s in (1, 2)] + [nota(D2, f"a{s}") for s in (3, 4, 5, 6)]
B = [nota(D1, f"b{s}") for s in (1, 2)] + [nota(D2, f"b{s}") for s in (3, 4, 5, 6)]
A = [x["nota_proba"]["exact"] * 100 for x in A]; B = [x["nota_proba"]["exact"] * 100 for x in B]
print("== (c) vechi, semințele 1–2 (proba D2) ==")
C = [rand(D2, "c1"), rand(D2, "c2")]
print("== (c) nou, semințele 3–4 (proba D2c) ==")
CN = [rand(NOI, "c3"), rand(NOI, "c4")]
if None in CN:
    raise SystemExit("incomplet")
C4 = C + CN
mA, mB, mC = sum(A) / 6, sum(B) / 6, sum(C4) / 4
print(f"\n(a) 6 semințe: media {mA:.2f} %, cea mai bună {max(A):.2f}")
print(f"(b) 6 semințe: media {mB:.2f} %, cea mai slabă {min(B):.2f}")
print(f"(c) 4 semințe: media {mC:.2f} %, cea mai slabă {min(C4):.2f}, cea mai bună {max(C4):.2f}; (c)/(a) {mC/mA:.2f}")
print(f"citirea 1 — c3 și c4 peste cea mai bună (a) {max(A):.2f}: {min(CN) > max(A)}")
print(f"citirea 2 — media (c) în ±10 puncte de media (b): {abs(mC - mB) <= 10} (diferența {mC - mB:+.2f})")
print(f"întinderea c3–c4: {abs(CN[0] - CN[1]):.2f} puncte")
