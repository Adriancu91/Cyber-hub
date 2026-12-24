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
print("REZULTAT:", "toate trec" if not fail else "%d picate" % fail)
sys.exit(1 if fail else 0)
