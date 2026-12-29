# "Geamanul", forma simpla: compara doua rulari pornite din ACELASI punct salvat, pe ACELEASI loturi.
# Intrare: fisiere text cu doua coloane "pas,pierdere" (un rand pe pas sau pe masuratoare), pentru martor, geaman si, daca exista, martorul de un bit.
# Iesire: diferenta in % la capat (minus = geamanul e mai bun), avansul in pasi (plus = geamanul e in fata), pragul de zgomot.
# Folosire: python3 geaman_citeste.py martor.csv geaman.csv [martor_un_bit.csv] [--capat N] [--neted K]
import sys, numpy as np
def citeste(f): a = np.loadtxt(f, delimiter=',', ndmin=2); return a[np.argsort(a[:, 0])]
def neted(y, k): return y if k <= 1 else np.convolve(y, np.ones(k) / k, 'same')
def compara(M, G, capat, k):
    pasi = np.intersect1d(M[:, 0], G[:, 0]); m = M[np.isin(M[:, 0], pasi), 1]; g = G[np.isin(G[:, 0], pasi), 1]
    n = min(capat, len(pasi)); dif = 100 * (g[-n:].mean() - m[-n:].mean()) / m[-n:].mean()
    ym = neted(M[:, 1], k); ok = slice(k // 2, len(ym) - k // 2) if k > 1 else slice(None)     # curba martorului, netezita
    x, y = M[ok, 0], ym[ok]; o = np.argsort(-y)                                              # pierderea scade: o intorc pentru interpolare
    av = []                                                                                  # avansul, masuratoare cu masuratoare, apoi media
    for p, q in zip(pasi[-n:], g[-n:]):
        av.append(float('inf') if q < y.min() else float('-inf') if q > y.max() else float(np.interp(-q, -y[o], x[o]) - p))
    avans = float(np.mean(av))
    return dif, avans, n
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; o = sys.argv[1:]
    capat = int(o[o.index('--capat') + 1]) if '--capat' in o else 500; k = int(o[o.index('--neted') + 1]) if '--neted' in o else 101
    if '--capat' in o: a.remove(str(capat))
    if '--neted' in o: a.remove(str(k))
    M, G = citeste(a[0]), citeste(a[1]); dif, av, n = compara(M, G, capat, k)
    print(f'geaman fata de martor, media ultimelor {n} masuratori: {dif:+.3f} %  (minus = mai bun);  avans: {av:+.0f} pasi')
    if len(a) > 2:
        db, _, _ = compara(M, citeste(a[2]), capat, k); print(f'martorul de un bit: {db:+.2e} %  ->  prag de zgomot = 2 x {abs(db):.2e} % ;  efectul e {"PESTE" if abs(dif) > 2 * abs(db) else "SUB"} prag')
