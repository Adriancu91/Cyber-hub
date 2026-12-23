# e25-sim-b: tabelul numărat pentru SIM-4, scris de noi după ideea din „Memoria numărată”
# (idei/2026-12-23-adrian-memoria-numarata/PACHET.md): pentru fiecare istorie de h = 1..H simboluri,
# care simboluri urmează cel mai des. Aici tabelul NU intră în model: spune doar care rânduri ale
# ieșirii merită calculate. Cheile sunt exacte (vocabular 4.096 = 12 biți, h ≤ 4 încape în int64).
import numpy as np
import torch


def chei(ids, h):
    """cheia istoriei de lungime h care se termină la poziția i (inclusiv); -1 unde nu există"""
    ids = ids.astype(np.int64)
    k = np.zeros(len(ids), np.int64)
    for j in range(h):
        s = np.full(len(ids), 0, np.int64)
        s[j:] = ids[:len(ids) - j]
        k = (k << 12) | s
    k = k | (np.int64(h) << 56)
    k[:h - 1] = -1
    return k


class Tabel:
    def __init__(self, ids, H=3, K=64, prag=2):
        self.H, self.K, self.prag = H, K, prag
        self.niv = []
        urm = ids[1:].astype(np.int64)
        for h in range(1, H + 1):
            k = chei(ids, h)[:-1]
            ok = k >= 0
            k, u = k[ok], urm[ok]
            per = np.unique(np.stack([k, u], 1), axis=0, return_counts=True)
            pk, nr = per[0], per[1]
            ist, inv = np.unique(pk[:, 0], return_inverse=True)
            tot = np.bincount(inv, weights=nr)
            o = np.lexsort((-nr, inv))
            pk, nr, inv = pk[o], nr[o], inv[o]
            prim = np.searchsorted(inv, np.arange(len(ist)))
            rang = np.arange(len(inv)) - prim[inv]
            sel = rang < K
            top = np.full((len(ist), K), -1, np.int16)
            top[inv[sel], rang[sel]] = pk[sel, 1].astype(np.int16)
            pastr = tot >= prag
            self.niv.append((ist[pastr], top[pastr]))
        # rezerva: cele mai dese simboluri din tot textul
        self.unigram = np.argsort(-np.bincount(ids.astype(np.int64), minlength=4096))[:K].astype(np.int64)

    def candidati(self, ids):
        """pentru fiecare poziție i: K simboluri probabile după ids[..i], de la istoria cea mai lungă
        la cea mai scurtă, fără dubluri, completate cu cele mai dese simboluri. Întoarce [n, K] int64."""
        n, K = len(ids), self.K
        liste = []
        for h in range(self.H, 0, -1):
            ist, top = self.niv[h - 1]
            k = chei(ids, h)
            p = np.minimum(np.searchsorted(ist, k), len(ist) - 1)
            gas = (k >= 0) & (ist[p] == k)
            t = np.full((n, K), -1, np.int64)
            t[gas] = top[p[gas]]
            liste.append(t)
        liste.append(np.broadcast_to(self.unigram, (n, K)))
        toate = torch.from_numpy(np.concatenate(liste, 1))          # [n, (H+1)K], ordinea = prioritatea
        L = toate.shape[1]
        prio = torch.arange(L, dtype=torch.int64).expand(n, L)
        prio = torch.where(toate >= 0, prio, torch.full_like(prio, 10 ** 6))
        dens = torch.full((n, 4097), 10 ** 6, dtype=torch.int64)
        dens.scatter_reduce_(1, torch.where(toate >= 0, toate, torch.full_like(toate, 4096)), prio,
                             reduce="amin")
        dens = dens[:, :4096]
        val, sim = torch.topk(-dens, K, dim=1)                       # cele mai mici priorități
        return sim                                                    # unigramele garantează K găsite

    def octeti(self):
        return int(sum(a.nbytes + b.nbytes for a, b in self.niv))
