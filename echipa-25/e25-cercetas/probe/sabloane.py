#!/usr/bin/env python3
# e25-cercetas, tema S (raspunsuri din sabloane si structura). Scris de la zero de noi, fara biblioteci.
# (1) MASURARE mica: ciorne luate din text (ideea REST: cel mai lung sir de dinainte gasit, urmasul cel mai des),
#     verificate pe textul adevarat (inlocuitor pentru model). M = simboluri pe pas de verificare.
# (2) SOCOTEALA: viteza la diferite costuri ale verificarii; costul mastii de forma (automat finit -> index pe stari).
# Rulare: python3 probe/sabloane.py <dosarul UD_Romanian-RRT>
# Textul nu sta in hub: git clone https://github.com/UniversalDependencies/UD_Romanian-RRT (CC BY-SA 4.0;
# commitul si SHA-256 in PROVENIENTA.md, aceleasi ca la probe/memorie_ext.py).
import sys, os, time

SEP = "</p>"          # sfarsitul de propozitie, numarat ca un simbol (ca un rand nou)
NS = (16, 12, 8, 6, 5, 4, 3, 2)   # lungimile de potrivire incercate, de la cea mai lunga
GAMMA = 10            # lungimea ciornei
FEREASTRA = 1024      # „propria conversatie”: ultimele 1.024 de cuvinte
CAP = 4000            # cel mult atatea aparitii cercetate pe ramura

def citeste(cale):
    s, cur = [], []
    for rand in open(cale, encoding="utf-8"):
        rand = rand.rstrip("\n")
        if not rand:
            if cur:
                s.extend(cur); s.append(SEP)
            cur = []
            continue
        if rand.startswith("#"):
            continue
        c = rand.split("\t")
        if "-" in c[0] or "." in c[0]:
            continue
        cur.append(c[1])
    if cur:
        s.extend(cur); s.append(SEP)
    return s

def index_ngrame(ids):
    """n-grama -> lista pozitiilor de dupa ea (unde incepe urmasul)."""
    idx = {n: {} for n in NS}
    for n in NS:
        d = idx[n]
        for i in range(n, len(ids) + 1):
            d.setdefault(tuple(ids[i - n:i]), []).append(i)
    return idx

def ciorna(sursa, poz, limita):
    """Din aparitiile poz (in sursa), drumul cel mai des, cel mult GAMMA simboluri, doar sub limita."""
    out = []
    P = poz[:CAP]
    for d in range(GAMMA):
        c = {}
        for p in P:
            if p + d < limita(p):
                w = sursa[p + d]
                c[w] = c.get(w, 0) + 1
        if not c:
            break
        w = max(c, key=c.get)
        out.append(w)
        P = [p for p in P if p + d < limita(p) and sursa[p + d] == w]
    return out

def potrivire_rezerva(idx, ctx):
    for n in NS:
        if len(ctx) >= n:
            poz = idx[n].get(tuple(ctx[-n:]))
            if poz:
                return n, poz
    return 0, None

def potrivire_proprie(idx_t, test, t):
    """Aparitii in textul de dinainte (ultimele FEREASTRA), cu urmas cunoscut (< t)."""
    for n in NS:
        if t >= n:
            poz = idx_t[n].get(tuple(test[t - n:t]))
            if poz:
                poz = [p for p in poz if t - FEREASTRA <= p < t]
                if poz:
                    return n, poz[::-1]   # cele mai noi intai
    return 0, None

def mers(test, rezerva, idx_r, idx_t, fel):
    t = 1
    pasi = oferite = primite = 0
    while t < len(test):
        ctx = test[:t] if t < 32 else test[t - 32:t]
        nr, pr = potrivire_rezerva(idx_r, ctx) if fel in ("rezerva", "amandoua") else (0, None)
        np_, pp = potrivire_proprie(idx_t, test, t) if fel in ("propria", "amandoua") else (0, None)
        dr = []
        if fel == "amandoua" and np_ >= nr and pp:
            dr = ciorna(test, pp, lambda p: t)
        elif pr and fel in ("rezerva", "amandoua"):
            dr = ciorna(rezerva, pr, lambda p: len(rezerva))
        elif pp:
            dr = ciorna(test, pp, lambda p: t)
        acc = 0
        for k, w in enumerate(dr):
            if t + k < len(test) and test[t + k] == w:
                acc += 1
            else:
                break
        pasi += 1
        oferite += bool(dr)
        primite += acc
        t += acc + 1
    return dict(pasi=pasi, simboluri=len(test) - 1, M=(len(test) - 1) / pasi,
                oferite=oferite / pasi, primite_pe_oferita=(primite / oferite if oferite else 0))

def automat_numar():
    """Forma „numar”: -?[0-9]+(,[0-9]+)?  ca automat finit scris de noi. Starea -1 = moarta."""
    acc = {2, 4}
    def pas(q, ch):
        if q == 0:
            return 1 if ch == "-" else (2 if ch.isdigit() else -1)
        if q == 1:
            return 2 if ch.isdigit() else -1
        if q == 2:
            return 2 if ch.isdigit() else (3 if ch == "," else -1)
        if q == 3:
            return 4 if ch.isdigit() else -1
        if q == 4:
            return 4 if ch.isdigit() else -1
        return -1
    return [0, 1, 2, 3, 4], pas, acc

def masca(vocab):
    """Indexul: pentru fiecare stare, simbolurile permise (care nu omoara automatul) si unde ajung. Construit o data."""
    stari, pas, acc = automat_numar()
    idx = {}
    for q in stari:
        perm = {}
        for i, tok in enumerate(vocab):
            r = q
            for ch in tok:
                r = pas(r, ch)
                if r < 0:
                    break
            if r >= 0:
                perm[i] = r
        idx[q] = perm
    return idx, acc

def main():
    d = sys.argv[1]
    rez = citeste(os.path.join(d, "ro_rrt-ud-train.conllu"))
    test = citeste(os.path.join(d, "ro_rrt-ud-test.conllu"))
    voc = {}
    rid = [voc.setdefault(w, len(voc)) for w in rez]
    tid = [voc.setdefault(w, len(voc)) for w in test]   # cuvintele nevazute primesc numere noi: in rezerva nu se gasesc
    print("MASURARE pe procesorul din cloud; text UD_Romanian-RRT (CC BY-SA 4.0); cuvinte, nu simbolurile lui Kronos;")
    print("textul adevarat tine locul modelului (o ciorna e „primita” daca se potriveste cu textul).")
    print(f"rezerva: {len(rid)} simboluri (cu sfarsiturile de propozitie); text de proba: {len(tid)}")
    t0 = time.time()
    idx_r = index_ngrame(rid)
    idx_t = index_ngrame(tid)
    print(f"indexuri: {time.time()-t0:.1f} s")
    rez_tot = {}
    for fel in ("rezerva", "propria", "amandoua"):
        t0 = time.time()
        r = mers(tid, rid, idx_r, idx_t, fel)
        rez_tot[fel] = r
        print(f"\n== ciorna din {fel}: M = {r['M']:.3f} simboluri pe pas · ciorna oferita la {100*r['oferite']:.1f} % din pasi"
              f" · primite pe ciorna oferita {r['primite_pe_oferita']:.2f} · {time.time()-t0:.1f} s")
    print("\nSOCOTEALA: viteza = M / costul pasului de verificare (relativ la un pas obisnuit; regasirea inclusa in cost)")
    for fel, r in rez_tot.items():
        print("  " + fel + ": " + " · ".join(f"cost {c:.1f} -> {r['M']/c:.2f}x" for c in (1.0, 1.1, 1.2, 1.5)))
    print("  (referinta, din lucrarea REST, rezumat: M 1,96-2,65 la cod cu rezerve de 0,9-27 GB, modele de 7 mld.)")
    # masca de forma
    frec = {}
    for w in rez:
        frec[w] = frec.get(w, 0) + 1
    vocab = sorted(frec, key=lambda w: -frec[w])[:16384]
    t0 = time.time()
    idx, acc = masca(vocab)
    tc = time.time() - t0
    print(f"\nSOCOTEALA masca de forma „numar” pe un vocabular-inlocuitor de {len(vocab)} (cele mai dese cuvinte, nu al lui Kronos):")
    for q, perm in idx.items():
        print(f"  starea {q}{' (se poate opri)' if q in acc else ''}: {len(perm)} simboluri permise")
    biti = len(idx) * 16384 // 8
    print(f"  index ca masti de biti: {len(idx)} stari x 2.048 octeti = {biti} octeti; construit o data in {tc:.2f} s (Python curat)")
    op_model = 2 * 98e6
    print(f"  la un pas: o masca de 16.384 de comparatii ~ {100*16384/op_model:.4f} % din ~{op_model/1e6:.0f} mil. operatii ale unui simbol Kronos (12 x 768)")

if __name__ == "__main__":
    main()
