# e25-sim-c, SIM-RF: reface tabelele din REZULTAT.md doar din fișierele de cifre (rezultate/simRF/*.json). Scris de noi.
#   python3 echipa-25/e25-sim-c/cod/analizaRF.py
import json, math, os, statistics

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate", "simRF")
BRATE = [0, 1, 2, 3, 4, 6]  # k = 1: adăugat peste cererea centrului
MiB = 2 ** 20
c = lambda nume: json.load(open(os.path.join(R, nume)))

print("SIM-RF — SIMULARE pe procesor, model 12 x 256, fereastra 128, lot 8 (N = 1.024 simboluri)\n")

# 1. gradientele și memoria (3 loturi, același model pornit la fel)
g = {k: c(f"grad-k{k}.json") for k in BRATE}
L, D, N = 12, 256, g[0]["N_simboluri"]
unit = N * D * 4
rest0 = g[0]["loturi"][0]["tinute_rest_octeti"]
cc = g[0]["loturi"][0]["tinute_straturi_octeti"] / (L * unit)
v0 = g[0]["loturi"][0]["varf_peste_baza_octeti"]
print("1. Gradientele (3 loturi) și memoria (lotul 1)")
print("| k | gradiente la bit | abaterea maximă | pierderea, aceeași la bit | ținute după drumul înainte, MiB | vârf peste bază, MiB | vârf față de (0) |")
print("|---|---|---|---|---|---|---|")
for k in BRATE:
    r = g[k]; l0 = r["loturi"][0]
    acel = all(a["pierdere_hex"] == b["pierdere_hex"] for a, b in zip(r["loturi"], g[0]["loturi"]))
    tin = (l0["tinute_straturi_octeti"] + l0["tinute_rest_octeti"]) / MiB
    v = l0["varf_peste_baza_octeti"]
    print(f"| {k} | {'da' if r['gradiente_identice_la_bit'] else 'NU'} | {r['abatere_maxima']:.3g} | {'da' if acel else 'NU'} "
          f"| {tin:.1f} | {v / MiB:.1f} | {100 * v / v0:.0f} % |")
print(f"\nc (calcule ținute pe simbol și pe strat, în numere de 32 de biți / d): {cc:.3f}")
print(f"partea din afara straturilor la (0) (simboluri, capul de ieșire): {rest0 / MiB:.1f} MiB")
for k in BRATE[1:]:
    ck = (g[k]["loturi"][0]["tinute_rest_octeti"] - rest0) / unit
    print(f"  k = {k}: punctele ținute = {ck:.2f} x N·d (așteptat {math.ceil(L / k)})")

# 2. 200 de pași
a = {k: c(f"antren-k{k}.json") for k in BRATE}
print("\n2. 200 de pași AdamW de la aceeași pornire, aceleași loturi")
print("| k | toate cele 200 de pierderi la bit cu (0) | pierderea la pasul 200 | greutățile finale (SHA-256, primele 16) | aceeași amprentă |")
print("|---|---|---|---|---|")
for k in BRATE:
    r = a[k]
    acel = r["pierderi_hex"] == a[0]["pierderi_hex"]
    print(f"| {k} | {'da' if acel else 'NU'} | {r['pierdere_finala']:.6f} | {r['amprenta_greutati'][:16]} "
          f"| {'da' if r['amprenta_greutati'] == a[0]['amprenta_greutati'] else 'NU'} |")

# 3. timpul pe pas (drumul înainte + înapoi), runde intercalate; prima rundă e încălzire și nu intră
t = c("timp.json"); P = t["pasi_pe_runda"]
med = {}
B3 = [k for k in BRATE if str(k) in t["timpi_s"]]
for k in B3:
    v = t["timpi_s"][str(k)][P:]
    med[k] = statistics.median(v)
pe_runda = {k: [statistics.median(t["timpi_s"][str(k)][i * P:(i + 1) * P]) for i in range(1, t["runde"])] for k in B3}
print(f"\n3a. Timpul pe pas (înainte + înapoi), {t['runde'] - 1} runde a câte {P} pași, intercalate (prima rundă, încălzire, scoasă)")
print("| k | mediana, ms | față de (0) | pe runde, față de (0) |")
print("|---|---|---|---|")
for k in B3:
    rr = ", ".join(f"{100 * (x / y - 1):+.0f} %" for x, y in zip(pe_runda[k], pe_runda[0]))
    print(f"| {k} | {1000 * med[k]:.0f} | {100 * (med[k] / med[0] - 1):+.1f} % | {rr} |")
t2 = c("timp2.json"); I = t2["incalzire"]
m2 = {k: statistics.median(t2["timpi_s"][str(k)][I:]) for k in BRATE}
# pe fiecare trecere, raportul față de (0) din aceeași trecere (pași vecini în timp), apoi mediana rapoartelor
rap = {k: statistics.median([x / y for x, y in zip(t2["timpi_s"][str(k)][I:], t2["timpi_s"]["0"][I:])]) for k in BRATE}
print(f"\n3b. Timpul pe pas, intercalat PAS CU PAS ({t2['treceri'] - I} treceri, ordinea rotită; primele {I} scoase) — din acesta e costul")
print("| k | mediana, ms | față de (0), din medianele brațelor | mediana rapoartelor pe aceeași trecere | rapoartele, sfertul de jos … de sus |")
print("|---|---|---|---|---|")
for k in BRATE:
    q = statistics.quantiles([x / y for x, y in zip(t2["timpi_s"][str(k)][I:], t2["timpi_s"]["0"][I:])], n=4)
    print(f"| {k} | {1000 * m2[k]:.0f} | {100 * (m2[k] / m2[0] - 1):+.1f} % | {100 * (rap[k] - 1):+.1f} % "
          f"| {100 * (q[0] - 1):+.0f} % … {100 * (q[2] - 1):+.0f} % |")
cost = {k: rap[k] - 1 for k in BRATE}
t1 = c("timp2-fara-k1.json")
r1 = {k: statistics.median([x / y for x, y in zip(t1["timpi_s"][str(k)][I:], t1["timpi_s"]["0"][I:])])
      for k in BRATE if str(k) in t1["timpi_s"]}
print("(prima rulare pas cu pas, fără k = 1, aceeași mașină: "
      + ", ".join(f"k={k} {100 * (v - 1):+.1f} %" for k, v in r1.items() if k) + ")")
ant = {k: a[k]["timp_pas_mediana_s"] for k in BRATE}
print("(pas întreg cu AdamW, din rulările de 200 de pași, pe rând: "
      + ", ".join(f"k={k} {1000 * ant[k]:.0f} ms ({100 * (ant[k] / ant[0] - 1):+.0f} %)" for k in BRATE) + ")")

# 4. socoteala pentru placă: formula, cu c măsurat aici
print("\n4. SOCOTEALĂ pentru 12 / 16 / 26 x 768, lot 6 x 512 (N = 3.072), calcule pe 32 de biți")
print("   ținute la (0):  L · c · N · d · 4      ținute la (k): ⌈L/k⌉ · N · d · 4 + k · c · N · d · 4 (punctele + o bucată refăcută)")
print("   eliberat(k) = [L · c − ⌈L/k⌉ − k · c] · N · d · 4;  timpul: procentul măsurat la 3b., înmulțit cu pasul plăcii")
print("   RAM (măsurat pe placă, pe pasul probei): ~61,5 ms pe pas la fiecare 373 MiB mutați\n")
Np, dp, PAS = 3072, 768, 279.0
up = Np * dp * 4 / MiB
print(f"   un strat ține c · N · d · 4 = {cc * up:.1f} MiB (cu 16 biți: jumătate)")
print("| forma | k | ținute la (0), MiB | ținute la (k), MiB | se eliberează, MiB | timp în plus (procent măsurat, x 279 ms) | RAM-ul pentru aceiași MiB |")
print("|---|---|---|---|---|---|---|")
for Lp in (12, 16, 26):
    tot = Lp * cc * up
    for k in BRATE[1:]:
        tk = math.ceil(Lp / k) * up + min(k, Lp) * cc * up
        el = tot - tk
        print(f"| {Lp} x 768 | {k} | {tot:,.0f} | {tk:,.0f} | {el:,.0f} | {100 * cost[k]:+.0f} % ≈ {cost[k] * PAS:.0f} ms "
              f"| ≈ {el / 373 * 61.5:.0f} ms |")
print("\n(279 ms = pasul rapid al nopții, SOCOTEALA centrului din rezultate/2026-12-24-workstation-m1/REZULTAT.md; "
      "procentul de timp e măsurat pe procesor, nu pe placă)")

# 5. aceeași socoteală dacă motorul plăcii ține și probabilitățile atenției P (a · T² pe secvență și pe strat; a = 12 capete,
#    T = 512, după fișa echipa-25/e25-cercetas/fise/M-recalcul-selectiv.md): c devine c + a · T / d = c + 8
cP = cc + 12 * 512 / 768
print(f"\n5. SOCOTEALĂ, varianta „motorul ține și P” (c = {cP:.2f}; un strat ține {cP * up:.1f} MiB; P singur {8 * up:.1f} MiB pe strat)")
print("| forma | k | ținute la (0), MiB | ținute la (k), MiB | se eliberează, MiB | RAM-ul pentru aceiași MiB |")
print("|---|---|---|---|---|---|")
for Lp in (12, 16, 26):
    tot = Lp * cP * up
    for k in (1, 2, 4):
        tk = math.ceil(Lp / k) * up + min(k, Lp) * cP * up
        el = tot - tk
        print(f"| {Lp} x 768 | {k} | {tot:,.0f} | {tk:,.0f} | {el:,.0f} | ≈ {el / 373 * 61.5:.0f} ms |")
