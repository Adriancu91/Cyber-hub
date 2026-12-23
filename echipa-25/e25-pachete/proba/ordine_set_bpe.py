"""Veriga 6 (runda a patra): depinde antrenarea BPE a lui Kronos de ordinea în care Python parcurge un `set`?
Compară `antreneaza_din_frecvente` din `module/tokenizer_bpe.py` (neschimbată, importată) cu o copie făcută în memorie
în care singura schimbare e `sorted(unde.pop(pereche, set()))`, pe 200 de tabele mici la întâmplare, cu frecvențe reale
(ca `numara_amestecul`: n × greutate) și întregi. Nu scrie nimic în clona Kronos.

    python3.12 -I ordine_set_bpe.py <dosarul clonei cyberspace>
"""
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

LITERE = "abcde "
r = random.Random(2026)
dif = {"reale": 0, "intregi": 0}
for caz in range(200):
    bucati = {"".join(r.choice(LITERE) for _ in range(r.randint(2, 9))) for _ in range(r.randint(50, 400))}
    greutati = [r.randint(1, 40) / r.randint(10**6, 10**8) * 1e9 for _ in range(3)]  # parte / octeti × 1e9
    reale = {b: sum(r.randint(1, 50) * g for g in greutati) for b in sorted(bucati)}
    intregi = {b: r.randint(1, 50) for b in sorted(bucati)}
    marime = 256 + len(tb.SPECIALE_IMPLICITE) + 80
    for nume, f in (("reale", reale), ("intregi", intregi)):
        a = tb.antreneaza_din_frecvente(f, marime).imbinari
        b = sortat(f, marime).imbinari
        if a != b:
            dif[nume] += 1
print(f"tabele cu lipiri diferite din 200: reale {dif['reale']}, întregi {dif['intregi']}")
