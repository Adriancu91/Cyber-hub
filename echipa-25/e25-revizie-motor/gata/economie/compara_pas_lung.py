#!/usr/bin/env python3
"""compara-pas-lung: pune față în față rândurile `pas-lung` a două rapoarte #513, pe un interval de pași.

Scris de e25-revizie-motor, 25 dec 2026 (sesiunea 23). Doar biblioteca standard Python 3. Doar citește cele două
fișiere și tipărește câteva rânduri; nu scrie nimic, nu pornește nimic, nu judecă nicio predicție.

Folosire:
  python3 compara_pas_lung.py MARTOR PROBA [--de-la 88001] [--pana-la 90289]

MARTOR, PROBA = rapoarte `ciclu-auto-*.txt` (sau rapoarte de listă) cu rânduri
`… antrenare #513 …: pas-lung <k>: pierderea <x> norma <y>`. Se compară doar pașii care apar în AMÂNDOUĂ, în interval.
Pentru fiecare pas comun: pierderea și norma, ca text (6 zecimale, cum le scrie OS-ul) și ca număr.
Iese cu 0 dacă toate rândurile comune sunt identice ca text, 1 dacă cel puțin unul diferă, 2 la eroare
(fișier lipsă sau niciun pas comun în interval).

Limita, cinstit: OS-ul scrie 6 zecimale; „identic” aici înseamnă identic la a șasea zecimală, nu la bit.
"""
import re
import sys

R_LUNG = re.compile(r"antrenare #513 [^:]*: pas-lung (\d+): pierderea (\S+) norma (\S+)")
R_NAN = re.compile(r"antrenare #513 [^:]*: pasul (\d+): pierderea (\S+) / norma gradientului (\S+) nu e un numar")


def rows(path):
    out, nan = {}, None
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            m = R_LUNG.search(line)
            if m:
                out[int(m.group(1))] = (m.group(2), m.group(3))
                continue
            m = R_NAN.search(line)
            if m and nan is None:
                nan = (int(m.group(1)), m.group(2), m.group(3))
    return out, nan


def num(s):
    try:
        return float(s)
    except ValueError:
        return float("nan")


def main(argv):
    args, lo, hi = [], 1, 10 ** 9
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--de-la", "--pana-la"):
            if i + 1 >= len(argv):
                print("compara-pas-lung: EROARE: lipseste numarul dupa " + a)
                return 2
            v = int(argv[i + 1])
            lo, hi = (v, hi) if a == "--de-la" else (lo, v)
            i += 2
            continue
        args.append(a)
        i += 1
    if len(args) != 2:
        print(__doc__.strip().splitlines()[0])
        print("folosire: compara_pas_lung.py MARTOR PROBA [--de-la N] [--pana-la M]")
        return 2
    try:
        (a, na), (b, nb) = rows(args[0]), rows(args[1])
    except OSError as e:
        print("compara-pas-lung: EROARE: " + str(e))
        return 2
    common = sorted(k for k in a if k in b and lo <= k <= hi)
    only_a = sorted(k for k in a if k not in b and lo <= k <= hi)
    only_b = sorted(k for k in b if k not in a and lo <= k <= hi)
    print("compara-pas-lung: martor %s, proba %s, pasii %d..%s" % (args[0], args[1], lo, hi if hi < 10 ** 9 else "capat"))
    if not common:
        print("compara-pas-lung: EROARE: niciun rand `pas-lung` comun in interval (martor %d, proba %d randuri in total)" % (len(a), len(b)))
        return 2
    diff = [k for k in common if a[k] != b[k]]
    print("randuri comune: %d (de la pasul %d la %d); identice ca text: %d; diferite: %d" % (
        len(common), common[0], common[-1], len(common) - len(diff), len(diff)))
    if only_a:
        print("doar in martor: %d randuri (primul %d, ultimul %d)" % (len(only_a), only_a[0], only_a[-1]))
    if only_b:
        print("doar in proba: %d randuri (primul %d, ultimul %d)" % (len(only_b), only_b[0], only_b[-1]))
    if diff:
        k = diff[0]
        print("primul rand diferit: pasul %d: martor pierderea %s norma %s / proba pierderea %s norma %s" % (k, a[k][0], a[k][1], b[k][0], b[k][1]))
        dl = max(abs(num(a[k][0]) - num(b[k][0])) for k in diff)
        dn = max(abs(num(a[k][1]) - num(b[k][1])) for k in diff)
        print("cea mai mare abatere pe randurile diferite: pierderea %.6f, norma %.6f" % (dl, dn))
        last = diff[-1]
        print("ultimul rand diferit: pasul %d: martor pierderea %s norma %s / proba pierderea %s norma %s" % (last, a[last][0], a[last][1], b[last][0], b[last][1]))
    for tag, n in (("martor", na), ("proba", nb)):
        if n:
            print("%s: NaN la pasul %d, pierderea %s, norma %s" % (tag, n[0], n[1], n[2]))
        else:
            print("%s: niciun rand `nu e un numar`" % tag)
    print("REZULTAT: " + ("IDENTICE" if not diff else "DIFERITE de la pasul %d" % diff[0]))
    return 0 if not diff else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
