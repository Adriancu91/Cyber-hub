# e25-sim-d, SIM-B: tabelul și verdictele, doar din fișierele de rezultate (rezultate/*.json și, după regula din PREDICTIE.md,
# e25-sim-b/rezultate/simM16/v0-s2/s3.json ca S4-s2/s3). Scris de noi. Pragurile: PREDICTIE.md (neschimbate).
#   python3 analizaB.py            (din echipa-25/e25-sim-d/simB/; scrie și analizaB-rezultat.txt)
import json, os, statistics as st

AICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(AICI, "rezultate")
M16 = os.path.join(AICI, "..", "..", "e25-sim-b", "rezultate", "simM16")
iesire = []


def scrie(s=""):
    print(s); iesire.append(s)


def citeste(n, s):
    f = os.path.join(R, "%s-s%d.json" % (n, s))
    return json.load(open(f)) if os.path.exists(f) else None


def nota_la(r, pas):
    for h in r["istoric"]:
        if h["pas"] == pas and "bpb" in h:
            return h["bpb"]
    return None


def lin(r, pana=None):
    """cea mai mare urcare între două note din 100 în 100 (până la `pana`)"""
    v = [h["bpb"] for h in r["istoric"] if h["pas"] % 100 == 0 and "bpb" in h and (pana is None or h["pas"] <= pana)]
    return max([b - a for a, b in zip(v, v[1:])] + [-9])


f = lambda x: ("%+.4f" % x).replace(".", ",")
g = lambda x: ("%.4f" % x).replace(".", ",")

# ---- paza și regula de refolosire
scrie("SIM-B „bucla” — tabelul (SIMULARE pe procesor, model mic; biți pe octet pe proba nevăzută, mai mic = mai bine)")
s4 = {}
r1 = citeste("B1-S4", 1)
v01 = json.load(open(os.path.join(M16, "v0-s1.json")))
if r1:
    s4[1] = r1["final"]
    dif = [abs(nota_la(r1, p) - nota_la(v01, p)) for p in (375, 750, 1125, 1500)]
    scrie("\nPaza: S4-s1 cea mai mare urcare din 100 în 100 = %s (prag 0,02); abaterea față de e25-sim-b v0-s1 la 375…1.500: max %s (prag 0,02)"
          % (f(lin(r1)), g(max(dif))))
    scrie("  paza %s" % ("TRECE" if lin(r1) <= 0.02 and max(dif) <= 0.02 else "PICĂ"))
    refol = abs(r1["final"] - v01["final"]) <= 0.001
    scrie("  refolosire v0-s2/s3 (|S4-s1 − v0-s1| la 1.500 = %s ≤ 0,001): %s" % (g(abs(r1["final"] - v01["final"])), "DA" if refol else "NU"))
    for s in (2, 3):
        r = citeste("B1-S4", s)
        if r:
            s4[s] = r["final"]
        elif refol:
            s4[s] = json.load(open(os.path.join(M16, "v0-s%d.json" % s)))["final"]


def brat(n, s_ = (1, 2, 3)):
    v = {s: citeste(n, s) for s in s_}
    return {s: r for s, r in v.items() if r}


def rand(nume, note):
    xs = [note[s] for s in sorted(note)]
    return nume, xs, st.mean(xs), max(xs) - min(xs)


def compara(eticheta, ref_nume, ref, test_nume, test, regula):
    if len(ref) < 3 or len(test) < 3:
        scrie("%s: incomplet (%s: %d semințe, %s: %d semințe)" % (eticheta, ref_nume, len(ref), test_nume, len(test))); return
    _, _, mr, zr = rand(ref_nume, ref)
    _, _, mt, _ = rand(test_nume, test)
    d = mt - mr
    if regula == "nu_mai_slab":
        ok = d <= 2 * zr
        txt = "%s − %s = %s; 2 × zgomotul %s = %s → %s" % (test_nume, ref_nume, f(d), ref_nume, g(2 * zr), "TRECE" if ok else "PICĂ")
    else:
        ok = -d > 2 * zr
        txt = "%s − %s = %s; trebuie > 2 × zgomotul %s = %s → %s" % (ref_nume, test_nume, f(-d), ref_nume, g(2 * zr), "TRECE" if ok else "PICĂ")
    scrie("%s: %s" % (eticheta, txt))


tab = []
J2 = {s: r["final"] for s, r in brat("B1-J2").items()}
L = {s: r["final"] for s, r in brat("B2-L").items()}
A = {s: r["final"] for s, r in brat("B2-S4").items()}
B = {s: r["final"] for s, r in brat("B2-S6").items()}
L272 = {s: r["final"] for s, r in brat("B4-L272").items()}
scrie("\n| braț | text | pași | semințele (1; 2; 3) | media | zgomotul (max − min) |")
scrie("|---|---|---|---|---|---|")
for nume, text, pasi, note in (("B1 S4 (referința)", "tot", 1500, s4), ("B1 J2 „jumătate”", "tot", 1500, J2),
                               ("B2 L „bucla”", "felia × 16", 1500, L), ("B2 (a) S4, același calcul", "felia", 2068, A),
                               ("B2 (b) S6 nelegat", "felia", 1500, B), ("B4 L272 (lățimea câștigată)", "felia", 1345, L272)):
    if note:
        _, xs, m, z = rand(nume, note)
        scrie("| %s | %s | %d | %s | %s | %s |" % (nume, text, pasi, "; ".join(g(x) for x in xs), g(m), g(z) if len(xs) > 1 else "—"))
scrie("(B1 S4-s2 / s3: din e25-sim-b/rezultate/simM16/v0-s2/s3.json, după regula de refolosire din PREDICTIE.md, dacă nu sunt rulate aici)")

scrie("\nVerdictele (pragurile din PREDICTIE.md):")
compara("B1", "S4", s4, "J2", J2, "nu_mai_slab")
compara("B2 (a)", "S4@2068", A, "L", L, "bate")
compara("B2 (b)", "S6", B, "L", L, "bate")
compara("B4", "S6", B, "L272", L272, "bate")
f3 = os.path.join(R, "B3.json")
if os.path.exists(f3):
    b3 = json.load(open(f3))
    scrie("B3: nota fără buclă %r, cu bucla (porți 0) %r; logits identice la bit: %s → %s; gradientul porților la 0: %s"
          % (b3["nota_fara_bucla"], b3["nota_cu_bucla_porti_0"], b3["logits_identice_la_bit"], "TRECE" if b3["trece"] else "PICĂ",
             ", ".join("%.3g" % x for x in b3["gradient_porti_la_0"])))

# ---- pe drum (media semințelor)
scrie("\nPe drum (media semințelor existente):")
for n in ("B1-J2", "B2-L", "B2-S4", "B2-S6", "B4-L272"):
    rs = brat(n)
    if rs:
        pasi = [h["pas"] for h in next(iter(rs.values()))["istoric"] if h["pas"] in (375, 750, 1125, 1345, 1500, 2068)]
        scrie("  %s: " % n + "; ".join("%d: %s" % (p, g(st.mean(nota_la(r, p) for r in rs.values()))) for p in pasi)
              + "  · cea mai mare urcare din 100 în 100 până la 300: %s · după: %s"
              % (f(max(lin(r, 300) for r in rs.values())), f(max(lin(r) for r in rs.values()))))

# ---- norma gradientului (cerută de centru)
scrie("\nNorma gradientului înainte de tăiere, pe bloc unic (media pașilor 500…capăt, media semințelor); cea mai mare |g| văzută:")
for n in ("B1-S4", "B1-J2", "B2-L", "B2-S4", "B2-S6", "B4-L272"):
    rs = brat(n)
    if not rs:
        continue
    nb = len(next(iter(rs.values()))["norme_gradient"][0]["bloc"])
    med = [st.mean(st.mean(e["bloc"][k] for e in r["norme_gradient"] if e["pas"] >= 500) for r in rs.values()) for k in range(nb)]
    mx = max(e["max_abs"] for r in rs.values() for e in r["norme_gradient"])
    vf = [max(((sum(b * b for b in e["bloc"]) ** 0.5, e["pas"]) for e in r["norme_gradient"] if e["pas"] > 1)) for r in rs.values()]
    scrie("  %s: blocuri %s · max |g| %s · sec/pas %s · cea mai mare normă (blocurile, fără pasul 1) pe semințe: %s"
          % (n, " / ".join(g(x) for x in med), g(mx), g(st.mean(r["sec_pe_pas_antrenare"] for r in rs.values())),
             "; ".join("%.2f la pasul %d" % v for v in vf)))

# ---- în plus, fără prag: cea mai bună notă de pe drum (din 100 în 100) și S4 pe felie la pasul 1.500 (aceiași pași ca L)
scrie("\nÎn plus, fără prag (nu schimbă verdictele): cea mai bună notă de pe drum, media semințelor (pasul la care a fost, pe semințe):")
for n in ("B2-L", "B2-S4", "B2-S6", "B4-L272"):
    rs = brat(n)
    if rs:
        mins = [min((h["bpb"], h["pas"]) for h in r["istoric"] if "bpb" in h and h["pas"] > 0) for r in rs.values()]
        scrie("  %s: %s (pașii %s)" % (n, g(st.mean(m[0] for m in mins)), ", ".join(str(m[1]) for m in mins)))
rs = brat("B2-S4")
if rs:
    scrie("  B2-S4 la pasul 1.500 (aceiași pași ca L, calcul mai mic): %s" % g(st.mean(nota_la(r, 1500) for r in rs.values())))

open(os.path.join(AICI, "analizaB-rezultat.txt"), "w").write("\n".join(iesire) + "\n")
