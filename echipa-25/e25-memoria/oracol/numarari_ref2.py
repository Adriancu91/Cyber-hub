# e25-memoria: referința simplă (oracolul) pentru formatul v2 „tăiat” (SIM-T), scrisă de noi.
# Dicționare Python, fără trucuri; aceeași formulă și aceeași ordine a operațiilor f64 ca în Rust
# (numarari/src/v2.rs). Formatul e descris în ../FORMAT.md (secțiunea v2).
import functools
import hashlib
import struct
from numarari_ref import numara, KMAX

MAGIC2 = b"MEMNUMv2"
VERSIUNE2 = 2
ANTET2 = 104
INCEPUT2 = ANTET2 + 32


def _trepte():
    t = []
    for c in range(256):
        if c < 16:
            t.append(c + 1)
        else:
            p = t[-1]
            t.append(min(p + max(1, p >> 4), 0xFFFFFFFF))
    return t


TREPTE = _trepte()


@functools.lru_cache(maxsize=None)
def cod_treapta(n):
    """Treapta cea mai apropiată de n (la egalitate, cea de jos); căutare liniară, simplă."""
    if n <= 16:
        return max(n, 1) - 1
    best = 15
    for c in range(16, 256):
        if TREPTE[c] <= n:
            best = c
    if best == 255:
        return 255
    a, b = TREPTE[best], TREPTE[best + 1]
    return best if n - a <= b - n else best + 1


def cheie_intoarsa(ctx):
    """c1 (cel mai vechi) în biții de jos."""
    return sum(t << (16 * j) for j, t in enumerate(ctx))


def _pad8(b):
    return b + b"\0" * ((-len(b)) % 8)


def taie(simb, V, K=KMAX, singur_de_la=0, primele=0, trepte=False, numarate=None, masa=False):
    """Numără (sau ia `numarate` = numara(simb, V, K)), apoi aplică tăierile. Întoarce uni și
    pastrat[k] = {ctx: [(y, c_pastrat), ...]} (contextele ca tupluri, cel mai vechi primul)."""
    uni, pastrat, _ = taie_cu_total(simb, V, K, singur_de_la, primele, trepte, numarate, masa)
    return uni, pastrat


def taie_cu_total(simb, V, K=KMAX, singur_de_la=0, primele=0, trepte=False, numarate=None, masa=False):
    """Ca `taie`, plus total[k] = {ctx: totalul scris în fișier}: suma celor păstrate; cu `masa`
    („c reparat”), suma tuturor urmărilor (pe trepte, dacă e cazul) de dinaintea tăierii „primele”."""
    uni, tab = numarate if numarate is not None else numara(simb, V, K)
    pastrat, total = {}, {}
    for k in range(1, K + 1):
        d, dt = {}, {}
        for ctx, urm in tab[k].items():
            tot0 = sum(urm.values())
            if singur_de_la and k >= singur_de_la and tot0 == 1:
                continue
            if k >= 2 and ctx[1:] not in pastrat[k - 1]:
                continue
            per = sorted(urm.items())
            tot_inainte = sum(TREPTE[cod_treapta(c)] if trepte else c for _, c in per)
            if primele and len(per) > primele:
                per = sorted(per, key=lambda yc: (-yc[1], yc[0]))[:primele]
                per = sorted(per)
            if trepte:
                per = [(y, TREPTE[cod_treapta(c)]) for y, c in per]
            d[ctx] = per
            dt[ctx] = tot_inainte if masa else sum(c for _, c in per)
        pastrat[k] = d
        total[k] = dt
    return uni, pastrat, total


def serializeaza2(simb, V, K=KMAX, singur_de_la=0, primele=0, trepte=False, numarate=None, masa=False):
    uni, pastrat, total = taie_cu_total(simb, V, K, singur_de_la, primele, trepte, numarate, masa)
    corp = _pad8(struct.pack("<%dI" % V, *uni))
    nctx, npair = [0] * KMAX, [0] * KMAX
    ordine = {k: sorted(pastrat[k], key=cheie_intoarsa) for k in pastrat}
    for k in range(1, K + 1):
        ctxs = ordine[k]
        sim, start, tot, urm, cnt = [], [0], [], [], []
        for c in ctxs:
            sim.append(c[0])
            for y, n in pastrat[k][c]:
                urm.append(y)
                cnt.append(cod_treapta(n) if trepte else n)
            start.append(len(urm))
            tot.append(total[k][c])
        nctx[k - 1], npair[k - 1] = len(ctxs), len(urm)
        corp += _pad8(struct.pack("<%dH" % len(sim), *sim))
        corp += _pad8(struct.pack("<%dI" % len(start), *start))
        corp += _pad8(struct.pack("<%dI" % len(tot), *tot))
        if k < K:
            # fii: copiii fiecărui context (contextele de lungime k+1 al căror părinte e el), la rând
            poz = {c: j for j, c in enumerate(ctxs)}
            copii = [0] * len(ctxs)
            for c in ordine[k + 1]:
                copii[poz[c[1:]]] += 1
            fii = [0]
            for x in copii:
                fii.append(fii[-1] + x)
            corp += _pad8(struct.pack("<%dI" % len(fii), *fii))
        corp += _pad8(struct.pack("<%dH" % len(urm), *urm))
        corp += _pad8(struct.pack("<%dB" % len(cnt), *cnt) if trepte else struct.pack("<%dI" % len(cnt), *cnt))
    steag = singur_de_la | (8 if trepte else 0) | (16 if masa else 0)
    antet = MAGIC2 + struct.pack("<IIIIIIQ", VERSIUNE2, V, K, steag, primele, 0, len(simb))
    antet += struct.pack("<4Q", *nctx) + struct.pack("<4Q", *npair)
    assert len(antet) == ANTET2
    return antet + hashlib.sha256(corp).digest() + corp


class Tabel2:
    """Prezicerea din numărările tăiate, direct din dicționare (nu din fișier)."""

    def __init__(self, simb, V, K=KMAX, **taieri):
        self.V, self.K, self.N = V, K, len(simb)
        self.uni, p, tot = taie_cu_total(simb, V, K, **taieri)
        self.masa = taieri.get("masa", False)
        self.niv = {k: {c: (tot[k][c], dict(per)) for c, per in p[k].items()} for k in p}

    def prob(self, ctx, y, alfa):
        p = 1.0 / self.V
        p = (float(self.uni[y]) + alfa * p) / (float(self.N) + alfa)
        for k in range(1, self.K + 1):
            if len(ctx) < k:
                break
            e = self.niv[k].get(tuple(ctx[len(ctx) - k:]))
            if e is None:
                break
            tot, urm = e
            if getattr(self, "masa", False):
                # „c reparat”: masa tăiată (totalul − suma păstrată) se adaugă la α, deci trece la coborâre
                r = tot - sum(urm.values())
                p = (float(urm.get(y, 0)) + (alfa + float(r)) * p) / (float(tot) + alfa)
            else:
                p = (float(urm.get(y, 0)) + alfa * p) / (float(tot) + alfa)
        return p
