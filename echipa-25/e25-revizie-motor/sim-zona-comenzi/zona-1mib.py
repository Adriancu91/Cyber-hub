#!/usr/bin/env python3
"""e25-revizie-motor, sesiunea 64 (29 dec 2026): zona de comenzi de 1 MiB (OS 951105d, P6-666 + P6-668).

CALCUL pe gazda, nimic pe placa. O parte de n lansari = 4 * (2 + 6 + 12 n) = 32 + 48 n octeti
(transfer::sequence_words_fresh din Cyber-GPU e9c4ba4, aceeasi functie in OS si in StepCut).
Randurile MASURATE vin din rapoartele din hub (rezultate/os-automat/2026-12-2x).
"""

ZONA_VECHE = 128 * 1024
ZONA_24 = 1024 * 1024


def parte(n):
    return 32 + 48 * n


def pas(lansari, parti):
    # suma partilor: 8 cuvinte pe parte + 12 pe lansare (independent de cum sunt impartite)
    return 4 * (8 * parti + 12 * lansari)


masurate = [  # (forma, lansari, parti, octeti din raport)
    ("12 x 768 (noaptea veche)", 1949, 9, 93840),
    ("12 x 768", 1953, 9, 94032),
    ("12 x 768", 1964, 9, 94560),
    ("16 x 768 6x4 bucati (PF-4 r.1)", 2573, 12, 123888),
    ("16 x 768 6x4 simboluri (PF-4 r.2)", 2577, 12, 124080),
    ("24 x 768 3x8 bucati (proba-24)", 7633, 31, 367376),
]

print("1. Formula fata de rapoarte (trebuie la octet):")
for f, n, k, o in masurate:
    c = pas(n, k)
    print(f"   {f:36s} {n:5d} lansari {k:2d} parti: {c:7d} o. (raport {o:7d}) {'LA OCTET' if c == o else 'DIFERA'}")

print("\n2. Proba-24 reluata, randul 1 (bucati), zona de 1 MiB:")
need = pas(7633, 31)
print(f"   need = {need} o.; 2 x need = {2 * need} o.; rezerva = {ZONA_24 - need} o.;"
      f" {'fara' if 2 * need <= ZONA_24 else 'cu'} '(bucata pasului urmator asteapta locul)'")

print("\n3. Randul 2 (dupa trecere, pe simboluri) - PROBABIL: la 16 x 768 6 x 4 simbolurile au +4 lansari")
print("   fata de bucati (2577 - 2573, MASURAT); presupun +1 pe micro-lot => +8 la 3 x 8; banda 0...+16:")
for extra in (0, 8, 16):
    n = 7633 + extra
    for k in (31, 32):
        o = pas(n, k)
        print(f"   {n} lansari in {k} parti: {o} o., 2 x = {2 * o}, rezerva in 1 MiB {ZONA_24 - o}, in 128 KiB {ZONA_VECHE - o}")

print("\n4. Pana unde tine 1 MiB (un pas intreg; 31-45 de parti):")
for k in (31, 45, 90):
    nmax = (ZONA_24 // 4 - 8 * k) // 12
    print(f"   cu {k} parti: cel mult {nmax} lansari pe pas")
