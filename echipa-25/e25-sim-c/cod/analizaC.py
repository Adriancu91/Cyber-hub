# e25-sim-c, SIM-C: reface tabelul din simC/REZULTAT.md doar din rezultate/simC/*.json. Scris de noi.
#   python3 echipa-25/e25-sim-c/cod/analizaC.py
import json, os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simC")
r = {(b, s): json.load(open(os.path.join(R, f"{b}-s{s}.json"))) for b in "ABC" for s in (1, 2)}
for k, v in r.items():
    assert v["gata"], f"{k} nu e gata"
nota = {k: v["nota_finala"] for k, v in r.items()}
z = abs(nota[("A", 1)] - nota[("A", 2)])
med = {b: (nota[(b, 1)] + nota[(b, 2)]) / 2 for b in "ABC"}
print("SIM-C — SIMULARE pe procesor, model 4 x 256, T = %d, lot %d, aceleași %d ferestre la toate brațele"
      % (r[("A", 1)]["T"], r[("A", 1)]["lot"], r[("A", 1)]["ferestre"]))
print("\n| braț | s1 | s2 | media | față de A | greutatea pe treimile nopții |")
print("|---|---|---|---|---|---|")
for b in "ABC":
    g = r[(b, 1)]["greutate_medie_pe_treimi"]
    print(f"| {b} | {nota[(b, 1)]:.4f} | {nota[(b, 2)]:.4f} | {med[b]:.4f} | {med[b] - med['A']:+.4f} "
          f"| {g[0]:.2f} / {g[1]:.2f} / {g[2]:.2f} |")
print(f"\nzgomotul z = |A(s1) − A(s2)| = {z:.4f}; pragul: media ≤ media lui A − 2z = {med['A'] - 2 * z:.4f}")
for b in "BC":
    d = med[b] - med["A"]
    v = "BATE A" if d <= -2 * z else ("pierde față de A, dovedit" if d >= 2 * z else "nedovedit (sub 2 × zgomotul)")
    print(f"  {b}: {d:+.4f} → {v}")
# pe parcurs: nota pe probă la fiecare evaluare, media semințelor
print("\nPe parcurs (media celor 2 semințe), biți pe octet pe probă:")
pasi = [h["pas"] for h in r[("A", 1)]["istoric"]]
print("| pas | " + " | ".join(str(p) for p in pasi) + " |")
print("|---|" + "---|" * len(pasi))
for b in "ABC":
    v = [(h1["bpb_proba"] + h2["bpb_proba"]) / 2 for h1, h2 in zip(r[(b, 1)]["istoric"], r[(b, 2)]["istoric"])]
    print(f"| {b} | " + " | ".join(f"{x:.3f}" for x in v) + " |")
# paza liniei de bază: pierderea lui A pe câte 25 de pași
for s in (1, 2):
    p = r[("A", s)]["pierdere_pe_25"]
    cresteri = sum(1 for x, y in zip(p, p[1:]) if y > x + 0.05)
    print(f"\npaza, A s{s}: pierderea pe câte 25 de pași {p[0]:.3f} → {p[len(p) // 2]:.3f} → {p[-1]:.3f}; "
          f"urcări de peste 0,05 între blocuri vecine: {cresteri}")

# perechile pe aceeași sămânță (aceleași ferestre, aceeași pornire) și împrăștierea fiecărui braț
print("\nPe aceeași sămânță, față de A: " + "; ".join(
    f"{b} s{s} {nota[(b, s)] - nota[('A', s)]:+.4f}" for b in "BC" for s in (1, 2)))
print("Împrăștierea între semințe: " + ", ".join(f"{b} {abs(nota[(b, 1)] - nota[(b, 2)]):.4f}" for b in "ABC"))

# a treia sămânță, rulată DUPĂ ce s-au văzut cifrele primelor două (verificare; verdictul de mai sus rămâne cel după prag)
f3 = {b: os.path.join(R, f"{b}-s3.json") for b in "ABC"}
are3 = [b for b in "ABC" if os.path.exists(f3[b]) and json.load(open(f3[b]))["gata"]]
if are3:
    n3 = {b: json.load(open(f3[b]))["nota_finala"] for b in are3}
    print("\nVerificare cu sămânța 3 (adăugată după primele cifre): " + ", ".join(f"{b} {n3[b]:.4f}" for b in are3))
    if "A" in n3:
        for b in are3:
            if b != "A":
                print(f"  {b} s3 − A s3 = {n3[b] - n3['A']:+.4f}")
        if len(are3) == 3:
            import statistics
            m3 = {b: statistics.mean([nota[(b, 1)], nota[(b, 2)], n3[b]]) for b in "ABC"}
            sd = {b: statistics.stdev([nota[(b, 1)], nota[(b, 2)], n3[b]]) for b in "ABC"}
            print("  pe 3 semințe: " + ", ".join(f"{b} {m3[b]:.4f} (abaterea {sd[b]:.4f})" for b in "ABC"))
            print("  diferențele pe aceeași sămânță, toate 3: " + "; ".join(
                f"{b}: " + ", ".join(f"{x:+.4f}" for x in
                                     [nota[(b, 1)] - nota[('A', 1)], nota[(b, 2)] - nota[('A', 2)], n3[b] - n3['A']])
                for b in "BC"))
