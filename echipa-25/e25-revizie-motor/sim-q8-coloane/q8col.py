# Proba-jucarie Q8-COL (e25-revizie-motor, 24 dec 2026). SIMULARE pe procesor, numere aleatoare (nu text, nu model).
# Scris de noi, dupa regula din q8_train.rs (Product::Dw): dY si X ale fiecarui micro-lot rotunjite la int8 cu o scara
# pe coloana = maximul absolut al coloanei peste randurile micro-lotului / 127 (q8_scale: 1 la maxim 0), rotunjire la par,
# taiere la +-127; dW-ul pasului = suma produselor micro-loturilor. Eroarea relativa (Frobenius) fata de produsul exact.
import sys
import numpy as np

T, N, K = 24 * 512, 768, 768
SHAPES = [("12 x 2 (Kronos)", 2), ("6 x 4 (A2)", 4), ("3 x 8 (B)", 8)]


def q8(a):
    m = np.abs(a).max(axis=0)
    s = np.where(m > 0, m / 127.0, 1.0)
    q = np.clip(np.rint(a / s), -127, 127)  # np.rint = rotunjire la par
    return q, s


def dw_q8(dy, x, n_micro):
    out = np.zeros((dy.shape[1], x.shape[1]))
    for c in np.split(np.arange(dy.shape[0]), n_micro):
        qa, sa = q8(dy[c])
        qb, sb = q8(x[c])
        out += (qa.T @ qb) * np.outer(sa, sb)
    return out


def data(rng, kind):
    if kind == "gauss":
        return rng.standard_normal((T, N)), rng.standard_normal((T, K))
    # cozi grele: Student cu 3 grade de libertate
    return rng.standard_t(3, (T, N)), rng.standard_t(3, (T, K))


def main():
    seeds = [int(s) for s in sys.argv[1:]] or [1, 2, 3]
    for kind in ("gauss", "student3"):
        for seed in seeds:
            rng = np.random.default_rng(seed)
            dy, x = data(rng, kind)
            exact = dy.T @ x
            ne = np.linalg.norm(exact)
            errs = []
            for name, n in SHAPES:
                e = np.linalg.norm(dw_q8(dy, x, n) - exact) / ne
                errs.append(e)
                print(f"{kind:8s} samanta {seed}  {name:16s} eroarea relativa {e:.5%}")
            print(f"{kind:8s} samanta {seed}  3 x 8 fata de 6 x 4: {errs[2] / errs[1] - 1:+.2%}")


if __name__ == "__main__":
    main()
