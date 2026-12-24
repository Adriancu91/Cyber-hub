# e25-sim-a, SIM-R2: citește doar json-urile din rezultate/simR2/ (și b din rezultate/simR/) și scrie tabelul +
# verdictele după pragurile din simR2/PREDICTIE.md (fixate înaintea cifrelor).   python3 analizaR2.py
import json, os
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")


def ia(cale):
    f = os.path.join(B, cale + ".json")
    if not os.path.exists(f):
        return None
    r = json.load(open(f))
    return r if r.get("gata") else None


brate = ["a-s1", "a-s2", "f16-s1", "f16-s2", "f4-s1", "f16r-s1", "m-s1"]
rez = {b: ia("simR2/" + b) for b in brate}
K = ["bpb_proba", "bpb_proba_felie", "bpb_text_felie", "dif_felie", "dif_wiki"]
print("braț      proba_wiki  proba_felie  text_felie  dif_felie  dif_wiki")
for b, r in rez.items():
    if r:
        h = r["istoric"][-1]
        print(f"{b:9} " + "  ".join(f"{h[k]:+.4f}" if k.startswith("dif") else f"{h[k]:.4f}" for k in K))


def med(x, k):
    v = [rez[b]["istoric"][-1][k] for b in rez if b.startswith(x + "-") and rez[b]]
    return sum(v) / len(v) if v else None, len(v)


# zgomotul
if rez["a-s1"] and rez["a-s2"]:
    z = abs(rez["a-s1"]["istoric"][-1]["bpb_proba"] - rez["a-s2"]["istoric"][-1]["bpb_proba"])
    print(f"\nzgomotul (|a-s1 - a-s2| pe proba Wikipedia) = {z:.4f}; 2 x zgomotul = {2 * z:.4f}")
    for x in ["f16", "f4", "f16r"]:
        m, n = med(x, "bpb_proba")
        ma, _ = med("a", "bpb_proba")
        if m is not None:
            d = m - ma
            print(f"  {x:5} - a pe proba Wikipedia = {d:+.4f} ({n} semințe) -> "
                  + ("STRICĂ textul mare" if d > 2 * z else "nu strică (sub 2 x zgomotul)"))
    for k in ["bpb_proba_felie", "dif_felie"]:
        for x in ["a", "f16"]:
            v = [rez[b]["istoric"][-1][k] for b in rez if b.startswith(x + "-") and rez[b]]
            if len(v) == 2:
                print(f"  |s1 - s2| la {x} pe {k}: {abs(v[0] - v[1]):.4f}")

# diagnosticul m (nu intră în prag): aceleași poziții ca f16-s1, felia scoasă din pierdere
if rez.get("m-s1") and rez["f16-s1"] and rez["a-s1"]:
    fm = {b: rez[b]["istoric"][-1]["bpb_proba"] for b in ["a-s1", "f16-s1", "f4-s1", "m-s1"] if rez.get(b)}
    print(f"\ndiagnostic (sămânța 1): m - a = {fm['m-s1'] - fm['a-s1']:+.4f} (10 % mai puțin Wikipedia); "
          f"f16 - m = {fm['f16-s1'] - fm['m-s1']:+.4f} (felia de 16 ori ca atare); "
          + (f"f4 - m = {fm['f4-s1'] - fm['m-s1']:+.4f}" if "f4-s1" in fm else ""))

# pragul învățării pe de rost: diferența lui b din SIM-R
bb = [ia("simR/b-s%d" % s) for s in (1, 2)]
prag = sum(r["istoric"][-1]["diferenta"] for r in bb) / 2
print(f"\nprag (SIM-R b, media diferenței probă - text propriu la final) = {prag:+.4f}")
for x in ["a", "f16", "f4", "f16r", "m"]:
    m, n = med(x, "dif_felie")
    if m is not None:
        print(f"  {x:5} diferența feliei = {m:+.4f} ({n} semințe) -> "
              + ("SE ÎNVAȚĂ PE DE ROST" if m > prag else "sub prag"))

# drumul în timp (sămânța 1): proba Wikipedia, proba feliei, diferența feliei
print("\npas   " + "  ".join(f"{b:>22}" for b in brate if rez[b]))
lung = max(len(r["istoric"]) for r in rez.values() if r) if any(rez.values()) else 0
for i in range(lung):
    rand = []
    for b in brate:
        r = rez[b]
        if r and i < len(r["istoric"]):
            h = r["istoric"][i]
            rand.append(f"{h['bpb_proba']:.3f}/{h['bpb_proba_felie']:.3f}/{h['dif_felie']:+.3f}")
    pas = next(r["istoric"][i]["pas"] for r in rez.values() if r and i < len(r["istoric"]))
    print(f"{pas:5} " + "  ".join(f"{x:>22}" for x in rand))
