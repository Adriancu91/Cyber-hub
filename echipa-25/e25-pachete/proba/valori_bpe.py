"""Runda a unsprezecea (3), Î14: datele de aur pentru `pachet_kronos::bpe` din `module/tokenizer_bpe.antreneaza_din_frecvente`
(Kronos `df6b791`, importată neschimbată) și din aceeași funcție cu o singură schimbare făcută în memorie,
`sorted(unde.pop(pereche, set()))` (varianta a). Tabelele sunt mici și la întâmplare (`random.Random(1411)`), cu frecvențe
reale (Σ k·g, adunate pe rând) și întregi; regulile gpt2, ws, cod. Nu scrie nimic în clona Kronos.

    python3 -I valori_bpe.py <clona cyberspace> <fișierul de ieșire>
Rândul: reguli caz fel marime imbinari sha256(„a,b;c,d;…”) [la_fel_ca_originalul]
"""
import hashlib
import inspect
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
from module import tokenizer_bpe as tb  # noqa: E402

sursa = inspect.getsource(tb.antreneaza_din_frecvente)
vechi = "for i in unde.pop(pereche, set()):"
assert sursa.count(vechi) == 1
spatiu = dict(vars(tb))
exec(sursa.replace(vechi, "for i in sorted(unde.pop(pereche, set())):").replace(
    "def antreneaza_din_frecvente", "def antreneaza_sortat"), spatiu)
sortat = spatiu["antreneaza_sortat"]


def text(v):
    return ";".join(f"{a},{b}" for a, b in v)


LITERE = {"gpt2": "abcde ", "ws": "ab1 2", "cod": "ab \t"}
CAZURI = {"gpt2": 200, "ws": 40, "cod": 40}
FIXE = {"gpt2": 0, "ws": 1100, "cod": 21}
r = random.Random(1411)
randuri = []
for reguli in ("gpt2", "ws", "cod"):
    for caz in range(CAZURI[reguli]):
        lit = LITERE[reguli]
        bucati = {"".join(r.choice(lit) for _ in range(r.randint(2, 9))) for _ in range(r.randint(50, 400))}
        greutati = []
        for _ in range(3):
            a = r.randint(1, 40)
            b = r.randint(10**6, 10**8)
            greutati.append(a / b * 1e9)
        reale = {}
        for w in sorted(bucati):
            v = 0.0
            for g in greutati:
                v = v + r.randint(1, 50) * g
            reale[w] = v
        intregi = {w: r.randint(1, 50) for w in sorted(bucati)}
        marime = 256 + 1 + FIXE[reguli] + r.randint(20, 120)
        a = sortat(reale, marime, reguli=reguli).imbinari
        o = tb.antreneaza_din_frecvente(reale, marime, reguli=reguli).imbinari
        i = tb.antreneaza_din_frecvente(intregi, marime, reguli=reguli).imbinari
        i2 = sortat(intregi, marime, reguli=reguli).imbinari
        assert i == i2
        for fel, v, la_fel in (("reale", a, a == o), ("intregi", i, True)):
            randuri.append(f"{reguli} {caz} {fel} {marime} {len(v)} {hashlib.sha256(text(v).encode()).hexdigest()} "
                           f"{int(la_fel)}\n")
Path(sys.argv[2]).write_text("".join(randuri), encoding="utf-8")
dif = sum(1 for x in randuri if x.split()[2] == "reale" and x.split()[6] == "0")
print(len(randuri), "rânduri; tabele reale unde ordinea set-ului schimbă lipirile:", dif)
