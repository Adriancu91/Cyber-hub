# e25-sim-a, SIM-R3: citește doar json-urile din rezultate/simR3/ și rezultate/simR2/ și scrie tabelul și verdictele.
#   python3 analizaR3.py
import json, os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")


def cap(dosar, b):
    f = os.path.join(R, dosar, b + ".json")
    if not os.path.exists(f):
        return None
    d = json.load(open(f))
    return d["istoric"][-1] if d["gata"] else None


B = {"a-s1": "simR2", "a-s2": "simR2", "f16-s1": "simR2", "f16-s2": "simR2", "f8-s1": "simR3", "f4-s1": "simR2",
     "f3-s1": "simR3", "f3-s2": "simR3", "f6x20-s1": "simR3"}
H = {b: cap(d, b) for b, d in B.items()}

print("== Paza ==")
pz = os.path.join(R, "simR3", "paza-f16-s1.json")
if os.path.exists(pz):
    nou = {x["pas"]: x for x in json.load(open(pz))["istoric"]}
    vechi = {x["pas"]: x for x in json.load(open(os.path.join(R, "simR2", "f16-s1.json")))["istoric"]}
    for p in sorted(set(nou) & set(vechi)):
        print(f"pas {p}: nou {nou[p]['bpb_proba']!r} vechi {vechi[p]['bpb_proba']!r} la bit: {nou[p]['bpb_proba'] == vechi[p]['bpb_proba']}")
for b in ("f8-s1", "f3-s1", "f3-s2", "f6x20-s1"):
    f = os.path.join(R, "simR3", b + ".json")
    if os.path.exists(f):
        h = [x["bpb_proba"] for x in json.load(open(f))["istoric"]]
        print(f"{b}: cea mai mare urcare pe Wikipedia {max(y - x for x, y in zip(h, h[1:])):+.4f}")

print("\n== Tabelul (pasul 3.800) ==")
print("braț | proba Wikipedia | proba feliei (nevăzută) | textul feliei | pe de rost")
for b, x in H.items():
    if x:
        print(f"{b} | {x['bpb_proba']:.4f} | {x['bpb_proba_felie']:.4f} | {x['bpb_text_felie']:.4f} | {x['dif_felie']:+.4f}")


def med(*bs):
    v = [H[b]["bpb_proba_felie"] for b in bs if H[b]]
    return sum(v) / len(v) if len(v) == len(bs) else None


if all(H[b] for b in ("f16-s1", "f16-s2", "f3-s1", "f3-s2", "f8-s1", "f4-s1")):
    z1 = abs(H["f16-s1"]["bpb_proba_felie"] - H["f16-s2"]["bpb_proba_felie"])
    z2 = abs(H["f3-s1"]["bpb_proba_felie"] - H["f3-s2"]["bpb_proba_felie"])
    zg = max(z1, z2)
    print(f"\nzgomotul: |f16 s1−s2| {z1:.4f}, |f3 s1−s2| {z2:.4f} → {zg:.4f}; 2 × = {2 * zg:.4f}")
    t = {"1×": med("f16-s1", "f16-s2"), "2×": med("f8-s1"), "4×": med("f4-s1"), "5,33×": med("f3-s1", "f3-s2")}
    print("nota nevăzută (medii unde sunt 2 semințe):", {k: round(v, 4) for k, v in t.items()})
    for a_, b_ in (("1×", "2×"), ("2×", "4×")):
        d = t[b_] - t[a_]
        print(f"dublarea {a_} → {b_}: {d:+.4f} → {'ajută' if d < -2 * zg else 'nu mai ajută de aici'}")
    d = t["5,33×"] - t["4×"]
    print(f"4× → 5,33×: {d:+.4f} → {'încă ajută la +33 % text' if d < -2 * zg else 'nedovedit'}")
    # aceeași sămânță (s1), ca verificare
    s = {k: H[b]["bpb_proba_felie"] for k, b in (("1×", "f16-s1"), ("2×", "f8-s1"), ("4×", "f4-s1"), ("5,33×", "f3-s1"))}
    print("doar sămânța 1:", {k: round(v, 4) for k, v in s.items()})
    if H["f6x20-s1"]:
        x, y = H["f6x20-s1"], H["f3-s1"]
        dn = x["bpb_proba_felie"] - y["bpb_proba_felie"]
        dw = x["bpb_proba"] - y["bpb_proba"]
        print(f"felia 20 % față de f3-s1 (același text): nevăzut {dn:+.4f} → {'pe conversație ajută' if dn < -2 * zg else 'nedovedit'}; "
              f"Wikipedia {dw:+.4f} (prag 0,0067: {'costă' if dw > 0.0067 else 'în zgomot'}); pe de rost {x['dif_felie']:+.4f} față de {y['dif_felie']:+.4f}")
