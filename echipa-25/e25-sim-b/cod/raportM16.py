# e25-sim-b, SIM-M16: raportul din rezultate/simM16/*.json (doar citește fișierele mici din hub; nu antrenează nimic).
#   python3 -I cod/raportM16.py        (din echipa-25/e25-sim-b/)
import json, os, statistics as st

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simM16")
S4 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "sim5", "S4-s1.json")
PUNCTE = (375, 750, 1125, 1500)
NUME = {"0": "(0) tot pe 32 de biți", "1": "(1) m pe 16 biți", "2": "(2) acc pe 16 biți", "3": "(3) amândouă",
        "1scara": "(1) m pe 16 biți, cu scară", "2scara": "(2) acc pe 16 biți, cu scară", "3scara": "(3) amândouă, cu scară"}


def incarca():
    r = {}
    for f in sorted(os.listdir(D)):
        if f.endswith(".json"):
            d = json.load(open(os.path.join(D, f)))
            v, s = f[1:-5].split("-s")
            r.setdefault(v, {})[int(s)] = d
    return r


def nota(d, pas):
    for h in d["istoric"]:
        if h.get("pas") == pas and "bpb" in h:
            return h["bpb"]
    return None


r = incarca()
if "0" not in r:
    raise SystemExit("lipsește (0)")

# paza liniei de bază
d0 = r["0"].get(1)
if d0:
    s4 = {h["pas"]: h["bpb"] for h in json.load(open(S4))["istoric"]}
    note = [(h["pas"], h["bpb"]) for h in d0["istoric"] if "bpb" in h and h["pas"] % 100 == 0]
    urcare = max(b - a for (_, a), (_, b) in zip(note, note[1:]))
    dif = [(p, b - s4[p]) for p, b in note if p in s4 and p >= 300]
    mx = max(abs(x) for _, x in dif)
    print("PAZA: cea mai mare urcare între două note = %+.4f (prag 0,02); cea mai mare |(0)-s1 − S4-s1 din SIM-5| la 300…1500 = %.4f (prag 0,02) → %s"
          % (urcare, mx, "TRECE" if urcare <= 0.02 and mx <= 0.02 else "PICĂ"))
    print("   (0)-s1 − S4-s1:", ", ".join("%d: %+.4f" % (p, x) for p, x in dif))

sem0 = sorted(r["0"])
fin0 = [nota(r["0"][s], 1500) for s in sem0]
med0 = st.mean(fin0)
zg = max(fin0) - min(fin0) if len(fin0) > 1 else float("nan")
print("\n(0): semințele %s, la 1.500: %s; media %.4f; zgomotul (max − min) = %.4f" % (sem0, ", ".join("%.4f" % x for x in fin0), med0, zg))

print("\n| variantă | semințe | la 375 | la 750 | la 1.125 | la 1.500 (media) | diferența față de (0) | pe aceeași sămânță | verdict |")
print("|---|---|---|---|---|---|---|---|---|")
for v in [k for k in ("0", "1", "2", "3", "1scara", "2scara", "3scara") if k in r]:
    sem = sorted(r[v])
    med = {p: st.mean([nota(r[v][s], p) for s in sem]) for p in PUNCTE}
    pere = ["s%d %+.4f" % (s, nota(r[v][s], 1500) - nota(r["0"][s], 1500)) for s in sem if s in r["0"]]
    dif = med[1500] - st.mean([nota(r["0"][s], 1500) for s in sem]) if all(s in r["0"] for s in sem) else float("nan")
    if v == "0":
        verd = "—"
    elif len(sem) < 3 or len(sem0) < 3:
        verd = "incomplet"
    else:
        verd = "TRECE" if abs(dif) < zg else "PICĂ"
    print("| %s | %s | %.4f | %.4f | %.4f | %.4f | %s | %s | %s |" % (
        NUME[v], ",".join(map(str, sem)), med[375], med[750], med[1125], med[1500],
        "—" if v == "0" else "%+.4f" % dif, "; ".join(pere) if v != "0" else "—", verd))

print("\nScrierile pe f16 (însumate pe semințe; la variantele pe 32 de biți: ce s-ar fi pierdut, numărat din 10 în 10 pași)")
print("| variantă | ce | scrieri | ajunse la zero | % din cele nenule | infinite | subnormale % | cel mai mare |x| văzut |")
print("|---|---|---|---|---|---|---|---|")
for v in [k for k in ("0", "1", "2", "3", "1scara", "2scara", "3scara") if k in r]:
    for c in ("m", "acc"):
        sc = sum(r[v][s][c]["scrieri"] for s in r[v]); nz = sum(r[v][s][c]["nenule"] for s in r[v])
        z = sum(r[v][s][c]["la_zero"] for s in r[v]); inf = sum(r[v][s][c]["infinite"] for s in r[v])
        sub = sum(r[v][s][c]["subnormale"] for s in r[v]); mx = max(r[v][s][c]["max_abs"] for s in r[v])
        real = (c == "m" and r[v][min(r[v])]["m16"]) or (c == "acc" and r[v][min(r[v])]["acc16"])
        print("| %s | %s%s | %d | %d | %.3f %% | %d | %.1f %% | %.4g |" % (
            NUME[v], c, "" if real else " (doar numărat)", sc, z, 100 * z / max(1, nz), inf, 100 * sub / max(1, sc), mx))

print("\nTimpul pe pas (s): " + "; ".join("%s %.3f" % (v, st.mean(r[v][s]["sec_pe_pas_antrenare"] for s in r[v])) for v in r))
for v in r:
    for s in r[v]:
        if any(h.get("nefinit") for h in r[v][s]["istoric"]):
            print("ATENȚIE: nefinit în", v, s)
