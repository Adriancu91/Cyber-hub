"""R41-1: model pe procesor al testului console_turns_self_test (gpu_i6.rs r. 1471-1500 pe 18126e15).

Lacatul consolei (gfx/console.rs r. 236) e fara rand: la fiecare eliberare a scriitorului, firul care asteapta
intra cu o sansa q, altfel scriitorul mai scrie un rand. Un rand al celuilalt fir asteapta deci k randuri cu
P(k >= n) = (1 - q) ** n. Testul pica daca vreunul din cele 10 randuri asteapta mai mult de 8.
q nu e masurat: comentariul testului spune ~2 randuri de asteptare in QEMU fara incarcare (q ~ 0,5);
sub incarcarea gazdei (9,7 ... 12,9 pe 16 nuclee) firul care asteapta pierde ferestre, deci q scade.
Model, nu masuratoare: arata doar cum se schimba sansa de a pica cu reparatia.
"""
import random


def round_fails(q):
    # exact: un rand pica daca asteapta >= 9 randuri ale scriitorului
    p_row = (1 - q) ** 9
    return 1 - (1 - p_row) ** 10


def simulate(q, rounds_max, trials=200_000, seed=41):
    rng = random.Random(seed)
    fails = 0
    for _ in range(trials):
        ok = False
        for _r in range(rounds_max):
            worst = 0
            for _k in range(10):
                n = 0
                while rng.random() >= q:
                    n += 1
                worst = max(worst, n)
            if worst <= 8:
                ok = True
                break
        fails += not ok
    return fails / trials


print("q = sansa celuilalt fir la o eliberare; azi = o runda; reparat = cel mult 3 runde (R41-1)")
for q in (0.5, 0.4, 0.3, 0.2, 0.0):
    f1 = round_fails(q)
    f3 = f1 ** 3
    s1 = simulate(q, 1, 20_000) if q > 0 else 1.0
    s3 = simulate(q, 3, 20_000) if q > 0 else 1.0
    print(f"q={q:.1f}: pica azi {f1*100:6.2f} % (simulat {s1*100:6.2f} %) | reparat {f3*100:6.3f} % (simulat {s3*100:6.3f} %)")
print("q=0 (consola chiar tine celelalte fire pe loc): pica si azi, si reparat -> paza ramane.")
