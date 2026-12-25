# e25-sim-d, SIM-DI: arborele cuvintelor românești peste simbolurile BPE. Scris de noi (nimic copiat).
# Cuvintele: rospell ro_RO 3.3.10 (formele desfăcute de noi din .aff; LGPL 2.1 / MPL 1.1) + UniMorph ron (CC BY-SA 3.0),
# prin simRSF0/dictionar.py (codul nostru de la SIM-RSF-0). Litere mici, ş/ţ cu sedilă -> ș/ț; o formă cu cratimă sau
# apostrof se desface în bucăți (într-o -> într, o).
# Regula: un simbol „iese din arbore” dacă, pus după cuvântul neterminat de până acum, (1) termină un cuvânt care nu e
# în listă sau (2) lasă la coadă un început de cuvânt pe care nu-l are niciun cuvânt din listă. Literă = str.isalpha().
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "simRSF0"))
import dictionar

NORM = str.maketrans({"ş": "ș", "ţ": "ț", "Ş": "ș", "Ţ": "ț"})


def norm(s):
    return s.lower().translate(NORM)


def bucati_litere(s):
    """Taie s în (bucată, e_litere)."""
    out, cur, lit = [], "", None
    for c in s:
        a = c.isalpha()
        if lit is None or a == lit:
            cur += c
        else:
            out.append((cur, lit)); cur = c
        lit = a
    if cur:
        out.append((cur, lit))
    return out


class Arbore:
    def __init__(self, dosar_dict):
        d1 = dictionar.d1_forme(dosar_dict)
        d2 = dictionar.d2_forme(os.path.join(dosar_dict, "ron", "ron"))
        W = set()
        for f in list(d1) + list(d2):
            for b, lit in bucati_litere(norm(f)):
                if lit:
                    W.add(b)
        self.W = W
        P = {""}
        for w in W:
            for i in range(1, len(w) + 1):
                P.add(w[:i])
        self.P = P   # toate începuturile (= nodurile arborelui, cu rădăcina)

    def marime(self):
        """Socoteală pentru o așezare simplă a arborelui: un nod = literă (2 o) + primul copil (4 o) + fratele (4 o) + semn de
        sfârșit (1 o) = 11 octeți. Nodurile = începuturile distincte (rădăcina inclusă)."""
        n = len(self.P)
        return {"cuvinte": len(self.W), "noduri": n, "MiB_11o_pe_nod": round(n * 11 / 2 ** 20, 2)}


class Masti:
    """Pentru fiecare stare (cuvântul neterminat, ca octeți) dă masca simbolurilor care RĂMÂN în arbore (True)."""

    def __init__(self, arbore, octeti_simboluri):
        self.A = arbore
        self.tok = octeti_simboluri          # listă de bytes, câte unul pe simbol
        V = len(self.tok)
        self.V = V
        # simbolurile care sunt UTF-8 întregi: despărțite o dată
        self.rapid = np.zeros(V, bool)
        self.lead, self.brk, self.stat = [""] * V, np.zeros(V, bool), np.ones(V, bool)
        for i, b in enumerate(self.tok):
            try:
                s = norm(b.decode("utf-8"))
            except UnicodeDecodeError:
                continue
            self.rapid[i] = True
            bb = bucati_litere(s)
            if not bb:
                continue
            k = 0
            if bb[0][1]:
                self.lead[i] = bb[0][0]; k = 1
            rest = bb[k:]
            if rest:
                self.brk[i] = True
                ok = True
                for j, (x, lit) in enumerate(rest):
                    if lit:
                        ok &= (x in self.A.W) if j < len(rest) - 1 else (x in self.A.P)
                self.stat[i] = ok
        self.lent = [i for i in range(V) if not self.rapid[i]]
        self.cache = {}

    def _lent(self, stare, b):
        """Calea înceată: octeți neîntregi. Bucata de la coadă care nu se poate decoda se lasă deoparte (îngăduitor)."""
        c = stare + b
        for k in range(0, 4):
            try:
                s = norm(c[: len(c) - k].decode("utf-8")); break
            except UnicodeDecodeError:
                s = None
        if s is None:
            return True
        bb = bucati_litere(s)
        for j, (x, lit) in enumerate(bb):
            if lit:
                if j < len(bb) - 1:
                    if x not in self.A.W:
                        return False
                elif x not in self.A.P:
                    return False
        return True

    def masca(self, stare):
        m = self.cache.get(stare)
        if m is not None:
            return m
        try:
            w = norm(stare.decode("utf-8"))
            intreg = True
        except UnicodeDecodeError:
            intreg = False
        if intreg and w not in self.A.P:
            m = np.zeros(self.V, bool)           # cuvântul a ieșit deja: toate ies, nota rămâne cea a modelului
        elif intreg:
            m = self.stat.copy()
            W, P = self.A.W, self.A.P
            for i in np.nonzero(self.rapid)[0]:
                x = w + self.lead[i]
                if self.brk[i]:
                    if x and x not in W:
                        m[i] = False
                elif x not in P:
                    m[i] = False
            for i in self.lent:
                m[i] = self._lent(stare, self.tok[i])
        else:
            m = np.array([self._lent(stare, b) for b in self.tok], bool)
        self.cache[stare] = m
        return m


def stare_dupa(stare, b):
    """Cuvântul neterminat după ce se scrie simbolul b: coada de octeți care sunt litere (sau un caracter încă neîntreg)."""
    c = stare + b
    # partea de la coadă care nu e încă un caracter întreg
    for k in range(0, 4):
        try:
            s = c[: len(c) - k].decode("utf-8"); coada = c[len(c) - k:]; break
        except UnicodeDecodeError:
            s = None
    if s is None:
        return b""
    j = len(s)
    while j > 0 and s[j - 1].isalpha():
        j -= 1
    return s[j:].encode("utf-8") + coada


def stari(ids, octeti_simboluri):
    """Starea dinaintea fiecărui simbol din șir (pornind de la cuvânt gol)."""
    out, st = [], b""
    for t in ids:
        out.append(st)
        st = stare_dupa(st, octeti_simboluri[t])
    return out
