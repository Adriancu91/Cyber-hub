# e25-sim-a, SIM-Z: citește doar json-urile din rezultate/simZ/ (și, pentru pază, rezultate/simN/) și scrie tabelul.
#   python3 analizaZ.py
import json, os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")


def citeste(dosar, n):
    f = os.path.join(R, dosar, n + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def nota(d, pas):
    for x in d["istoric"]:
        if x["pas"] == pas:
            return x["bpb_proba"]
    return None


def capat(d):
    return d["istoric"][-1]["bpb_proba"] if d and d["gata"] else None


print("== Paza: trunchiul ==")
for s in (1, 2):
    t, ln, A = citeste("simZ", f"s{s}-trunchi"), citeste("simN", f"s{s}-lant"), citeste("simN", f"s{s}-A")
    if not t:
        continue
    h = [x["bpb_proba"] for x in t["istoric"]]
    urc = max([b - a for a, b in zip(h, h[1:])] or [0])
    comune = [(x["pas"], x["bpb_proba"], nota(ln, x["pas"])) for x in t["istoric"] if nota(ln, x["pas"]) is not None]
    dif = max(abs(a - b) for _, a, b in comune)
    print(f"s{s}: cea mai mare urcare {urc:+.4f}; față de lanțul SIM-N la {len(comune)} note comune: dif. max {dif:.2e}; "
          f"la 2.850: {capat(t) if t['gata'] else None} (SIM-N A pornește de la {A['istoric'][0]['bpb_proba']:.4f})")

print("\n== Noaptea 1 (3.800) ==")
Z = {}
for c in ("10", "3", "1", "0"):
    Z[c] = [capat(citeste("simZ", f"s{s}-Z{c}")) for s in (1, 2)]
if None not in Z["10"]:
    zg = abs(Z["10"][0] - Z["10"][1])
    print(f"zgomotul |Z10-s1 − Z10-s2| = {zg:.4f}; 2 × zgomotul = {2 * zg:.4f}")
    for c in ("10", "3", "1", "0"):
        v = Z[c]
        if None in v:
            print(f"Z{c}: neterminat {v}"); continue
        m = sum(v) / 2
        mb = sum(Z["10"]) / 2
        d1, d2 = v[0] - Z["10"][0], v[1] - Z["10"][1]
        verd = "" if c == "10" else ("contează" if abs(m - mb) > 2 * zg else "nedovedit")
        print(f"Z{c}: s1 {v[0]:.4f}  s2 {v[1]:.4f}  media {m:.4f}  |s1−s2| {abs(v[0]-v[1]):.4f}  − Z10 {m - mb:+.4f} "
              f"(s1 {d1:+.4f}, s2 {d2:+.4f})  {verd}")
    for c in ("10", "3", "1", "0"):
        d = citeste("simZ", "s1-Z" + c)
        if d:
            print(f"  Z{c}-s1 pe drum:", " ".join(f"{x['pas']}:{x['bpb_proba']:.4f}" for x in d["istoric"][::2]))
    A = [capat(citeste("simN", f"s{s}-A")) for s in (1, 2)]
    A38 = [nota(citeste("simN", f"s{s}-A"), 3800) for s in (1, 2)]
    if None not in Z["0"]:
        print(f"Paza scurtăturii: Z0 = {Z['0']}, SIM-N A la 3.800 = {A38}; la bit: {Z['0'] == A38}")

print("\n== Noaptea 2 (7.600) ==")
N = {}
for c in ("10", "0"):
    N[c] = [capat(citeste("simZ", f"s{s}-Z{c}N2")) for s in (1, 2)]
if None in N["0"]:
    A = [capat(citeste("simN", f"s{s}-A")) for s in (1, 2)]
    if None not in Z["0"] and Z["0"] == [nota(citeste("simN", f"s{s}-A"), 3800) for s in (1, 2)]:
        N["0"] = A
        print("Z0→N2 luat din SIM-N A (paza la bit a trecut):", A)
print("Z10→N2:", N["10"], " Z0→N2:", N["0"])
if None not in N["10"] and None not in N["0"] and None not in Z["0"] and None not in Z["10"]:
    zg2 = abs(N["10"][0] - N["10"][1])
    castig = sum(Z["10"]) / 2 - sum(Z["0"]) / 2
    ramas = sum(N["10"]) / 2 - sum(N["0"]) / 2
    print(f"câștigul nopții 1 (Z10 − Z0) = {castig:+.4f}; rămas după noaptea 2 (Z10→N2 − Z0→N2) = {ramas:+.4f} "
          f"(s1 {N['10'][0]-N['0'][0]:+.4f}, s2 {N['10'][1]-N['0'][1]:+.4f}); partea rămasă = {ramas / castig:.0%}")
    print(f"zgomotul nopții 2 |Z10→N2-s1 − s2| = {zg2:.4f}; 2× = {2*zg2:.4f} → "
          + ("câștigul rămâne" if abs(ramas) > 2 * zg2 else "se pierde la reîncălzire"))
    d = citeste("simZ", "s1-Z10N2")
    a = citeste("simN", "s1-A")
    for x in d["istoric"]:
        if x["pas"] in (3800, 3900, 4000, 4100, 4300, 5000, 6500, 7000, 7600):
            print(f"  pas {x['pas']}: Z10→N2-s1 {x['bpb_proba']:.4f}   Z0→N2-s1 {nota(a, x['pas'])}")
