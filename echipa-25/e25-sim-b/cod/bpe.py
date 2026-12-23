# e25-sim-b: preluat neschimbat din echipa-25/e25-sim-a/cod/bpe.py (cod scris de echipă, commit f93228d86), ca vocabularul și modelul să fie aceleași în ambele simulări.
# e25-sim-a: vocabular pe octeți prin contopirea perechilor celor mai dese (BPE), scris de noi.
# Textul se taie întâi în „cuvinte” (spațiu opțional + litere/cifre, spațiu opțional + semne,
# sau spații); contopirile nu trec peste marginea unui cuvânt. Cele 256 de octeți sunt mereu
# în vocabular, deci orice text se poate scrie și se reface exact.
import heapq
import re
from collections import Counter, defaultdict

TAIE = re.compile(r" ?\w+| ?[^\w\s]+|\s+")


def antreneaza(text, marime):
    cuv = Counter(TAIE.findall(text))
    cuvinte = [list(w.encode("utf-8")) for w in cuv]
    frecv = list(cuv.values())
    perechi = defaultdict(int)
    unde = defaultdict(set)
    for i, w in enumerate(cuvinte):
        for a, b in zip(w, w[1:]):
            perechi[(a, b)] += frecv[i]
            unde[(a, b)].add(i)
    heap = [(-c, p) for p, c in perechi.items()]
    heapq.heapify(heap)
    contopiri = []
    nou = 256
    while nou < marime and heap:
        c, p = heapq.heappop(heap)
        if -c != perechi.get(p, 0) or -c <= 0:
            continue  # intrare veche
        contopiri.append(list(p))
        schimbate = defaultdict(int)
        for i in list(unde[p]):
            w, f = cuvinte[i], frecv[i]
            for a, b in zip(w, w[1:]):
                perechi[(a, b)] -= f
                schimbate[(a, b)] += 1
            nw, j = [], 0
            while j < len(w):
                if j + 1 < len(w) and w[j] == p[0] and w[j + 1] == p[1]:
                    nw.append(nou); j += 2
                else:
                    nw.append(w[j]); j += 1
            cuvinte[i] = nw
            for a, b in zip(nw, nw[1:]):
                perechi[(a, b)] += f
                unde[(a, b)].add(i)
                schimbate[(a, b)] += 1
        del unde[p]
        perechi.pop(p, None)
        for q in schimbate:
            if perechi.get(q, 0) > 0:
                heapq.heappush(heap, (-perechi[q], q))
        nou += 1
    return contopiri


class Codor:
    def __init__(self, contopiri):
        self.rang = {tuple(p): 256 + i for i, p in enumerate(contopiri)}
        self.octeti = [bytes([i]) for i in range(256)]
        for a, b in contopiri:
            self.octeti.append(self.octeti[a] + self.octeti[b])
        self.cache = {}

    def _cuvant(self, w):
        s = list(w.encode("utf-8"))
        while len(s) > 1:
            best, bi = None, -1
            for j in range(len(s) - 1):
                r = self.rang.get((s[j], s[j + 1]))
                if r is not None and (best is None or r < best):
                    best, bi = r, j
            if best is None:
                break
            s = s[:bi] + [best] + s[bi + 2:]
        return s

    def codeaza(self, text):
        out = []
        for w in TAIE.findall(text):
            r = self.cache.get(w)
            if r is None:
                r = self._cuvant(w)
                self.cache[w] = r
            out.extend(r)
        return out

    def decodeaza(self, ids):
        return b"".join(self.octeti[i] for i in ids).decode("utf-8", errors="replace")
