# e25-memoria: referința simplă (oracolul) pentru tabelul de numărări, scrisă de noi.
# Fără trucuri: dicționare Python, aceeași formulă și aceeași ordine a operațiilor ca în Rust,
# ca rezultatele să iasă identice la ultimul bit (numere f64 IEEE în ambele).
# Formatul fișierului e descris în ../FORMAT.md.
import hashlib
import struct
from collections import defaultdict

MAGIC = b"MEMNUMv1"
VERSIUNE = 1
KMAX = 4
ANTET = 96          # octeți de antet înaintea sumei SHA-256
INCEPUT = ANTET + 32  # de aici începe conținutul (acoperit de SHA-256)


def cheie(ctx):
    """Contextul (cel mai vechi simbol primul) împachetat într-un u64."""
    k = 0
    for t in ctx:
        k = (k << 16) | t
    return k


def numara(simb, V, K=KMAX):
    """Numărările: uni[x] și, pentru k=1..K, tab[k][ctx][urm] = de câte ori."""
    assert 1 <= K <= KMAX
    uni = [0] * V
    for t in simb:
        assert 0 <= t < V
        uni[t] += 1
    tab = {}
    for k in range(1, K + 1):
        d = defaultdict(lambda: defaultdict(int))
        for i in range(k, len(simb)):
            d[tuple(simb[i - k:i])][simb[i]] += 1
        tab[k] = d
    return uni, tab


def _pad8(b):
    return b + b"\0" * ((-len(b)) % 8)


def serializeaza(simb, V, K=KMAX):
    uni, tab = numara(simb, V, K)
    N = len(simb)
    corp = _pad8(struct.pack("<%dI" % V, *uni))
    nctx, npair = [0] * KMAX, [0] * KMAX
    for k in range(1, K + 1):
        d = tab[k]
        ctxs = sorted(d.keys(), key=cheie)
        chei, start, tot, urm, cnt = [], [0], [], [], []
        for c in ctxs:
            chei.append(cheie(c))
            perechi = sorted(d[c].items())
            for y, n in perechi:
                urm.append(y)
                cnt.append(n)
            start.append(len(urm))
            tot.append(sum(n for _, n in perechi))
        nctx[k - 1], npair[k - 1] = len(chei), len(urm)
        corp += _pad8(struct.pack("<%dQ" % len(chei), *chei))
        corp += _pad8(struct.pack("<%dI" % len(start), *start))
        corp += _pad8(struct.pack("<%dI" % len(tot), *tot))
        corp += _pad8(struct.pack("<%dH" % len(urm), *urm))
        corp += _pad8(struct.pack("<%dI" % len(cnt), *cnt))
    antet = MAGIC + struct.pack("<IIIIQ", VERSIUNE, V, K, 0, N)
    antet += struct.pack("<4Q", *nctx) + struct.pack("<4Q", *npair)
    assert len(antet) == ANTET
    return antet + hashlib.sha256(corp).digest() + corp


class Tabel:
    """Citirea fișierului, tot în stilul simplu (dicționare)."""

    def __init__(self, date):
        assert date[:8] == MAGIC
        ver, V, K, _r, N = struct.unpack_from("<IIIIQ", date, 8)
        assert ver == VERSIUNE
        nctx = struct.unpack_from("<4Q", date, 32)
        npair = struct.unpack_from("<4Q", date, 64)
        assert hashlib.sha256(date[INCEPUT:]).digest() == date[ANTET:INCEPUT]
        self.V, self.K, self.N = V, K, N
        p = INCEPUT

        def ia(fmt, n):
            nonlocal p
            m = struct.calcsize("<" + fmt) * n
            v = struct.unpack_from("<%d%s" % (n, fmt), date, p)
            p += m + ((-m) % 8)
            return v

        self.uni = ia("I", V)
        self.niv = {}
        for k in range(1, K + 1):
            chei = ia("Q", nctx[k - 1])
            start = ia("I", nctx[k - 1] + 1)
            tot = ia("I", nctx[k - 1])
            urm = ia("H", npair[k - 1])
            cnt = ia("I", npair[k - 1])
            d = {}
            for j, c in enumerate(chei):
                d[c] = (tot[j], {urm[i]: cnt[i] for i in range(start[j], start[j + 1])})
            self.niv[k] = d
        assert p == len(date)

    def prob(self, ctx, y, alfa):
        """p(y | ultimele simboluri din ctx). Netezire recursivă:
        p_-1 = 1/V;  p_k = (c_k(y) + alfa * p_{k-1}) / (C_k + alfa);
        coborâre: dacă un context de lungime k lipsește, ne oprim la k-1."""
        p = 1.0 / self.V
        p = (float(self.uni[y]) + alfa * p) / (float(self.N) + alfa)
        for k in range(1, self.K + 1):
            if len(ctx) < k:
                break
            e = self.niv[k].get(cheie(ctx[len(ctx) - k:]))
            if e is None:
                break
            tot, urm = e
            p = (float(urm.get(y, 0)) + alfa * p) / (float(tot) + alfa)
        return p

    def lungime(self, ctx):
        """Lungimea celui mai lung context găsit (0 … K)."""
        L = 0
        for k in range(1, self.K + 1):
            if len(ctx) < k or cheie(ctx[len(ctx) - k:]) not in self.niv[k]:
                break
            L = k
        return L


def amesteca(p_model, p_tabel, lam):
    """Amestecul la ieșire. Cu lam == 0 rezultatul e exact p_model."""
    if lam == 0.0:
        return p_model
    return (1.0 - lam) * p_model + lam * p_tabel
