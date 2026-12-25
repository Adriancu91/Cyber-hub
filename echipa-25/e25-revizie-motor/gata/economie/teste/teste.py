#!/usr/bin/env python3
"""Testele lui citeste-raport pe hub-ul inventat (teste/hub-inventat/: toate cifrele sunt inventate)."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
T = os.path.join(D, "..", "citeste_raport.py")
H = os.path.join(D, "hub-inventat")

def run(*a):
    return subprocess.run([sys.executable, "-I", T, *a], capture_output=True, text=True, check=True).stdout

fail = 0
def ok(cond, what):
    global fail
    print(("TRECE " if cond else "PICA  ") + what)
    fail += 0 if cond else 1

o = run("--lista", os.path.join(H, "raport-20991231-0000.txt"))
ok("**NU A RULAT**" in o and "reteta inventata" in o, "rândul care n-a rulat, cu motivul cuvânt cu cuvânt")
ok("**REFUZAT**: `REFUZAT: ultimul-513: inventat" in o, "rândul refuzat, cu motivul")
ok("**început față de sfârșit: DIFERIT**" in o, "sha256 diferit la punct-513 → DIFERIT")
ok("`pe parcurs 2099-12-31 01:00:30: #513 pornit (inventat)`" in o, "primul `pe parcurs`")
o = run("--lista", os.path.join(H, "raport-20991231-0900.txt"))
ok("**început față de sfârșit: la fel**" in o, "același sha256 → la fel")
o = run("--lista", os.path.join(H, "raport-20991231-0300.txt"))
ok("**ÎNTRERUPT**" in o and "fără rândul `== REZULTAT`" in o, "listă întreruptă, fără REZULTAT")
ok("nedovedit" in o, "fără punct-513 → nedovedit")
o = run(os.path.join(H, "ciclu-auto-20991231-0101.txt"))
ok("marit: `antrenare #513: marit (--mareste-16" in o, "rândul marit")
ok("primul pasul 1 → 9.7000; ultimul pasul 20 → 8.5000" in o, "pierderea la primul și la ultimul pas")
ok("pasul întreg 361000 µs = 33900 simboluri/s" in o, "viteza")
ok("durata: 10.0 min (600 s)" in o and "NaN: niciun rând" in o, "durata, fără NaN")
ok("NU A RULAT**" not in o, "textul de ajutor din paranteze nu e luat drept refuz")
o = run(os.path.join(H, "ciclu-auto-20991231-0202.txt"))
ok("**NaN:** pasul 160, pierderea 3.25" in o, "NaN: pasul și pierderea")
ok("REIAU: `#513: punctele de control" in o and "dupa pasul 100" in o, "rândul REIAU")
ok("rândul `puncte de control scrise in aceasta rulare`: 0" in o, "rândul cu punctele scrise = 0")
ok("nefinit: `antrenare #513: unde e primul nefinit" in o, "rândul `unde e primul nefinit`")
ok("media 273000 µs" in o, "viteza din media pasului când lipsește rândul de viteză")

# compara-pas-lung (sesiunea 23): rapoarte inventate în teste/pas-lung-inventat/
C = os.path.join(D, "..", "compara_pas_lung.py")
L = os.path.join(D, "pas-lung-inventat")
def runc(*a):
    p = subprocess.run([sys.executable, "-I", C, *a], capture_output=True, text=True)
    return p.returncode, p.stdout
c, o = runc(os.path.join(L, "martor.txt"), os.path.join(L, "la-fel.txt"))
ok(c == 0 and "REZULTAT: IDENTICE" in o and "randuri comune: 11" in o, "compara-pas-lung: aceleași rânduri → IDENTICE, cod 0")
ok("proba: NaN la pasul 1051, pierderea 2.7000000" in o, "compara-pas-lung: rândul NaN citit")
c, o = runc(os.path.join(L, "martor.txt"), os.path.join(L, "deriva.txt"))
ok(c == 1 and "REZULTAT: DIFERITE de la pasul 600" in o, "compara-pas-lung: primul rând diferit, cod 1")
ok("doar in proba: 1 randuri (primul 1100" in o and "proba: niciun rand `nu e un numar`" in o, "compara-pas-lung: rândul în plus și lipsa NaN")
c, o = runc(os.path.join(L, "martor.txt"), os.path.join(L, "deriva.txt"), "--pana-la", "500")
ok(c == 0 and "randuri comune: 5" in o, "compara-pas-lung: intervalul tăiat cu --pana-la")
c, o = runc(os.path.join(L, "martor.txt"), os.path.join(L, "deriva.txt"), "--de-la", "5000")
ok(c == 2 and "niciun rand `pas-lung` comun" in o, "compara-pas-lung: niciun pas comun → cod 2")

print("REZULTAT:", "toate trec" if not fail else "%d picate" % fail)
sys.exit(1 if fail else 0)
