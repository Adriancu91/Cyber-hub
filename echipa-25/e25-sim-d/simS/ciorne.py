# e25-sim-d, SIM-S: ciornele din text (ideea REST, din fișa `e25-cercetas/fise/S-ciorne-din-text.md`). Scris de noi.
# Fără model: doar fișiere. „Textul modelului” = răspunsurile deja scrise (alese lacom); „rezerva” = textul de învățare al
# modelului; „conversația proprie” = întrebarea / începutul + ce s-a scris deja din răspuns.
# La fiecare pas: cel mai lung șir de la capăt (16, 12, 8, 6, 5, 4, 3, 2 simboluri) găsit în rezervă și/sau în conversația
# proprie; din aparițiile lui (cel mult 4.000), drumul cel mai des, de cel mult 10 simboluri = ciorna; se primește partea de
# la început care coincide cu răspunsul; pasul dă încă un simbol (al modelului). M = simboluri de răspuns pe pas.
# Aceiași parametri ca `e25-cercetas/probe/sabloane.py`, ca cifrele să se poată pune alături; aici pe simbolurile modelului.
# Rezerva mare (milioane de simboluri) se caută prin dispersie (hash) a n-gramelor, sortată, cu verificarea simbolurilor.
import numpy as np

NS = (16, 12, 8, 6, 5, 4, 3, 2)
GAMMA = 10
CAP = 4000
FEREASTRA = 1024
_P = np.uint64(1099511628211)


def _hash_n(arr, n):
    """Dispersia fiecărei n-grame care se termină la poziția i (i = n … len): întoarce (hash-uri, poziția de după)."""
    a = arr.astype(np.uint64) + np.uint64(1)
    h = np.zeros(len(arr) - n + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for k in range(n):
            h = h * _P + a[k:len(arr) - n + 1 + k]
    return h, np.arange(n, len(arr) + 1, dtype=np.int64)


class Rezerva:
    def __init__(self, simboluri):
        self.s = np.asarray(simboluri, dtype=np.int64)
        self.idx = {}
        for n in NS:
            if len(self.s) < n:
                self.idx[n] = (np.zeros(0, dtype=np.uint64), np.zeros(0, dtype=np.int64))
                continue
            h, poz = _hash_n(self.s, n)
            o = np.argsort(h, kind="stable")
            self.idx[n] = (h[o], poz[o])

    def potrivire(self, ctx):
        """Cea mai lungă potrivire: (n, pozițiile de după ea, cel mult CAP) sau (0, None)."""
        for n in NS:
            if len(ctx) < n:
                continue
            q = np.asarray(ctx[-n:], dtype=np.int64)
            hq, _ = _hash_n(q, n)
            hs, poz = self.idx[n]
            lo, hi = np.searchsorted(hs, hq[0], "left"), np.searchsorted(hs, hq[0], "right")
            if hi <= lo:
                continue
            cand = poz[lo:min(hi, lo + 4 * CAP)]
            ok = np.ones(len(cand), dtype=bool)          # verificarea simbolurilor (dispersia poate avea ciocniri)
            for k in range(n):
                ok &= self.s[cand - n + k] == q[k]
            bune = cand[ok][:CAP]
            if len(bune):
                return n, bune
        return 0, None


def ciorna(sursa, poz, limita):
    if isinstance(sursa, np.ndarray):
        return ciorna_np(sursa, np.asarray(poz)[:CAP], limita)
    out, P = [], list(poz)[:CAP]
    for d in range(GAMMA):
        c = {}
        for p in P:
            if p + d < limita:
                w = int(sursa[p + d])
                c[w] = c.get(w, 0) + 1
        if not c:
            break
        w = max(c, key=c.get)
        out.append(w)
        P = [p for p in P if p + d < limita and int(sursa[p + d]) == w]
    return out


def ciorna_np(sursa, P, limita):
    """La fel ca `ciorna`, cu numpy (pentru rezerva mare); la egalitate câștigă valoarea întâlnită prima, ca acolo."""
    out = []
    for d in range(GAMMA):
        P = P[P + d < limita]
        if len(P) == 0:
            break
        v = sursa[P + d]
        u, prim, c = np.unique(v, return_index=True, return_counts=True)
        sus = c == c.max()
        w = int(u[sus][np.argmin(prim[sus])])
        out.append(w)
        P = P[v == w]
    return out


def potrivire_proprie(text, t):
    """Apariții în conversația proprie de dinainte (ultimele FEREASTRA), cu urmașul cunoscut (< t); cele mai noi întâi."""
    for n in NS:
        if t < n:
            continue
        q = text[t - n:t]
        poz = [p for p in range(max(n, t - FEREASTRA), t) if text[p - n:p] == q]
        if poz:
            return n, poz[::-1]
    return 0, None


def mers(intrare, raspuns, rez, fel):
    """intrare = conversația de dinainte (întrebarea), raspuns = simbolurile modelului. Întoarce (pași, simboluri, oferite, primite)."""
    text = list(intrare) + list(raspuns)
    t, sfarsit = len(intrare), len(text)
    pasi = oferite = primite = 0
    while t < sfarsit:
        ctx = text[max(0, t - 32):t]
        nr, pr = rez.potrivire(ctx) if (rez is not None and fel in ("rezerva", "amandoua")) else (0, None)
        np_, pp = potrivire_proprie(text, t) if fel in ("propria", "amandoua") else (0, None)
        dr = []
        if fel == "amandoua" and pp and np_ >= nr:
            dr = ciorna(text, pp, t)
        elif pr is not None:
            dr = ciorna(rez.s, pr, len(rez.s))
        elif pp:
            dr = ciorna(text, pp, t)
        acc = 0
        for k, w in enumerate(dr):
            if t + k < sfarsit and text[t + k] == w:
                acc += 1
            else:
                break
        pasi += 1
        oferite += bool(dr)
        primite += acc
        t += acc + 1
    return pasi, len(raspuns), oferite, primite


def masoara(perechi, rez):
    """perechi = [(intrare, raspuns)]. M pe toate răspunsurile la un loc, pentru cele trei feluri de ciornă."""
    rez_tot = {}
    for fel in ("rezerva", "propria", "amandoua"):
        P = S = O = A = 0
        for intrare, raspuns in perechi:
            p, s, o, a = mers(intrare, raspuns, rez, fel)
            P += p; S += s; O += o; A += a
        rez_tot[fel] = {"M": round(S / P, 4), "pasi": P, "simboluri": S, "oferita_la": round(O / P, 4),
                        "primite_pe_oferita": round(A / O, 4) if O else 0.0}
    return rez_tot


if __name__ == "__main__":   # verificarea pe un exemplu mic, socotit de mână
    rez = Rezerva([1, 2, 3, 4, 5, 9, 1, 2, 3, 4, 5, 9, 7])
    # după [1, 2] rezerva dă ciorna 3 4 5 9 1 2 3 4 5 9; răspunsul 3 4 5 8: se primesc 3 simboluri, apoi 8 vine din pas
    print(mers([1, 2], [3, 4, 5, 8], rez, "rezerva"))   # așteptat (1, 4, 1, 3): un pas primește 3 + dă 8 → 4 simboluri
    print(mers([6, 6], [6, 6, 6, 6], None, "propria"))  # proprie: [6,6] → ciorna 6 6 …
