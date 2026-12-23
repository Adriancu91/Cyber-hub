# e25-sim-b: citește rezultatele din ../rezultate și calculează diferențele și verdictele după pragurile
# din SARCINA.md (pragurile sunt scrise aici exact ca acolo; nu se schimbă).
#   python3 raport.py
import json, os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rezultate")


def citeste(p, n):
    f = os.path.join(R, p, n + ".json")
    return json.load(open(f)) if os.path.exists(f) else None


def pct(a, b):
    return 100.0 * (a - b) / b


print("== SIM-4 ==")
f1, f2, c1, c2 = (citeste("sim4", n) for n in ("F-s1", "F-s2", "C1-s1", "C2-s1"))
if f1 and f2:
    k = "bpo_proba_iesire_intreaga"
    fm = (f1[k] + f2[k]) / 2
    zg = abs(f1[k] - f2[k])
    print("F s1 %.4f  F s2 %.4f  media %.4f  zgomot (diferența) %.4f = %.2f %%" % (f1[k], f2[k], fm, zg, 100 * zg / fm))
    for nume, r in (("C1", c1), ("C2", c2)):
        if r:
            d = r[k] - fm
            print("%s %.4f  față de media F: %+.4f (%+.2f %%)  rânduri %d (%.1f %%)" %
                  (nume, r[k], d, pct(r[k], fm), r["randuri_iesire_pe_pozitie"], 100 * r["fractie_randuri"]))
    if c1:
        d = c1[k] - fm
        trece = c1["fractie_randuri"] <= 0.10 and (d <= 0.01 * fm or d < 2 * zg)
        print("Prag C1 (≤ 1 % sau sub 2× zgomotul, ≤ 10 % rânduri):", "TRECE" if trece else "PICĂ")
        if "acoperire_tinta_in_top64_proba" in c1:
            print("ținta printre cei 64 din tabel, pe probă: %.1f %%" % (100 * c1["acoperire_tinta_in_top64_proba"]))

print("== SIM-3 ==")
b1, b2, l1 = (citeste("sim3", n) for n in ("B0-s1", "B0-s2", "L1-s1"))
for nume, r in (("B0 s1", b1), ("B0 s2", b2), ("L1 s1", l1)):
    if r:
        print("%s  bun %.4f  fără %.4f  la întâmplare %.4f  text %.4f" % (
            nume, r["bpo_raspuns_pasaj_bun"], r["bpo_raspuns_fara_pasaj"], r["bpo_raspuns_pasaj_intamplare"],
            r["bpo_text_obisnuit"]))
if l1:
    bun, fara, intp = l1["bpo_raspuns_pasaj_bun"], l1["bpo_raspuns_fara_pasaj"], l1["bpo_raspuns_pasaj_intamplare"]
    a_ = bun <= 0.8 * fara and bun <= 0.8 * intp
    print("(a) bun față de fără: %+.1f %%, față de la întâmplare: %+.1f %% →" % (pct(bun, fara), pct(bun, intp)),
          "TRECE" if a_ else "PICĂ")
if l1 and b1 and b2:
    ok = True
    for k, nume in (("bpo_raspuns_fara_pasaj", "răspunsuri fără pasaj"), ("bpo_text_obisnuit", "text obișnuit")):
        bm, zg = (b1[k] + b2[k]) / 2, abs(b1[k] - b2[k])
        d = l1[k] - bm
        t = d <= 2 * zg
        ok &= t
        print("(b) %s: L1 %.4f, B0 media %.4f, zgomot %.4f, diferența %+.4f (%+.2f %%), 2× zgomot %.4f → %s" %
              (nume, l1[k], bm, zg, d, pct(l1[k], bm), 2 * zg, "trece" if t else "pică"))
    print("(b) în total:", "TRECE" if ok else "PICĂ")

print("== SIM-3b ==")
lb, bb1, bb2 = (citeste("sim3b", n) for n in ("L1b-s1", "B0b-s1", "B0b-s2"))
for nume, r in (("B0b s1", bb1), ("B0b s2", bb2), ("L1b s1", lb)):
    if r:
        print("%s  bun %.4f  fără %.4f  la întâmplare %.4f  text %.4f" % (
            nume, r["bpo_raspuns_pasaj_bun"], r["bpo_raspuns_fara_pasaj"], r["bpo_raspuns_pasaj_intamplare"],
            r["bpo_text_obisnuit"]))
if lb:
    for h in lb["istoric"]:
        if "drum_bun" in h:
            print("  pe drum, pasul %d: bun %.4f, fără %.4f → %+.1f %%" % (h["pas"], h["drum_bun"], h["drum_fara"],
                                                                         pct(h["drum_bun"], h["drum_fara"])))
    bun, fara, intp = lb["bpo_raspuns_pasaj_bun"], lb["bpo_raspuns_fara_pasaj"], lb["bpo_raspuns_pasaj_intamplare"]
    a_ = bun <= 0.8 * fara and bun <= 0.8 * intp
    print("(a) bun față de fără: %+.1f %%, față de la întâmplare: %+.1f %% →" % (pct(bun, fara), pct(bun, intp)),
          "TRECE" if a_ else "PICĂ")
if lb and bb1:
    ok = True
    for k, nume, zg3 in (("bpo_raspuns_fara_pasaj", "răspunsuri fără pasaj", 0.0107), ("bpo_text_obisnuit", "text obișnuit", 0.0024)):
        if bb2:
            bm, zg, de_unde = (bb1[k] + bb2[k]) / 2, abs(bb1[k] - bb2[k]), "B0b s1/s2"
        else:
            bm, zg, de_unde = bb1[k], zg3, "din SIM-3 (B0b are o singură sămânță)"
        d = lb[k] - bm
        t = d <= 2 * zg
        ok &= t
        print("(b) %s: L1b %.4f, B0b %.4f, zgomot %.4f (%s), diferența %+.4f, 2× zgomot %.4f → %s" %
              (nume, lb[k], bm, zg, de_unde, d, 2 * zg, "trece" if t else "pică"))
    print("(b) în total:", "TRECE" if ok else "PICĂ")
