#!/usr/bin/env python3
# e25-cercetas, tema A (memorie in afara modelului). Scris de la zero de noi, fara biblioteci.
# (1) MASURARE mica: tablou de sufixe pe cuvinte, „cel mai lung sir gasit” (ideea ∞-gram), pe text romanesc public.
# (2) SOCOTEALA: cate simboluri incap in RAM ca tablou de sufixe si ca magazie de vecini.
# Rulare: python3 probe/memorie_ext.py <dosarul UD_Romanian-RRT>
# Textul nu sta in hub: se aduce cu
#   git clone --depth 1 https://github.com/UniversalDependencies/UD_Romanian-RRT
# (licenta CC BY-SA 4.0; commitul si SHA-256 in PROVENIENTA.md).
import sys, os, random, time

def citeste(cale):
    """Propozitiile ca liste de cuvinte (coloana FORM), fara randurile de cuvinte compuse (id cu '-')."""
    prop, cur = [], []
    for rand in open(cale, encoding="utf-8"):
        rand = rand.rstrip("\n")
        if not rand:
            if cur:
                prop.append(cur)
            cur = []
            continue
        if rand.startswith("#"):
            continue
        c = rand.split("\t")
        if "-" in c[0] or "." in c[0]:
            continue
        cur.append(c[1])
    if cur:
        prop.append(cur)
    return prop

def tablou_sufixe(s):
    """Dublarea prefixelor: O(n log^2 n), suficient pentru cateva sute de mii de simboluri."""
    n = len(s)
    rang = list(s)
    sa = list(range(n))
    k = 1
    while True:
        cheie = [(rang[i], rang[i + k] if i + k < n else -1) for i in range(n)]
        sa.sort(key=lambda i: cheie[i])
        nou = [0] * n
        for j in range(1, n):
            nou[sa[j]] = nou[sa[j - 1]] + (cheie[sa[j]] != cheie[sa[j - 1]])
        rang = nou
        if rang[sa[-1]] == n - 1:
            return sa
        k *= 2

def interval(s, sa, tipar):
    """[lo, hi) in sa pentru sufixele care incep cu tipar."""
    L = len(tipar)
    lo, hi = 0, len(sa)
    while lo < hi:  # primul >= tipar
        m = (lo + hi) // 2
        if s[sa[m]:sa[m] + L] < tipar:
            lo = m + 1
        else:
            hi = m
    st = lo
    hi = len(sa)
    while lo < hi:  # primul > tipar (pe primele L)
        m = (lo + hi) // 2
        if s[sa[m]:sa[m] + L] <= tipar:
            lo = m + 1
        else:
            hi = m
    return st, lo

def proba(ref_prop, test_prop, voc):
    SEP = 0
    s = []
    for p in ref_prop:
        s.append(SEP)
        s.extend(voc.setdefault(w, len(voc) + 1) for w in p)
    s.append(SEP)
    t0 = time.time()
    sa = tablou_sufixe(s)
    t_sa = time.time() - t0
    tot = acord = rar = rar_acord = zero = 0
    suma_n = 0
    pe_n = {}
    t0 = time.time()
    for p in test_prop:
        ids = [SEP] + [voc.get(w, -1) for w in p]
        for t in range(1, len(ids)):
            y = ids[t]
            ctx = ids[:t]
            best = None
            L = 1
            while L <= len(ctx):
                tip = ctx[-L:]
                if -1 in tip:
                    break
                lo, hi = interval(s, sa, tip)
                # doar aparitiile urmate de ceva (nu ultimul simbol)
                urm = [s[sa[j] + L] for j in range(lo, hi) if sa[j] + L < len(s)]
                if not urm:
                    break
                best = (L, urm)
                L += 1
            tot += 1
            if best is None:
                n_ef = 1
                pe_n.setdefault(1, [0, 0])[0] += 1
                suma_n += 1
                zero += 1
                continue
            L, urm = best
            n_ef = L + 1
            suma_n += n_ef
            c = {}
            for u in urm:
                c[u] = c.get(u, 0) + 1
            py = c.get(y, 0) / len(urm)
            e_rar = len(c) == 1
            rar += e_rar
            a = py > 0.5
            acord += a
            rar_acord += (e_rar and a)
            zero += (py == 0)
            b = min(n_ef, 6)
            pe_n.setdefault(b, [0, 0])
            pe_n[b][0] += 1
            pe_n[b][1] += a
    t_q = time.time() - t0
    return dict(n_ref=len(s), cuv=tot, acord=acord / tot, rar=rar / tot,
                acord_la_rar=(rar_acord / rar if rar else 0), zero=zero / tot,
                n_mediu=suma_n / tot, pe_n=pe_n, t_sa=t_sa, t_q=t_q)

def socoteala():
    GB = 1e9
    ram = 100 * GB
    r = []
    r.append(("tablou de sufixe, 7 octeti/simbol (lucrarea ∞-gram)", ram / 7))
    r.append(("vecini: cheie 768 x 16 biti + simbol 2 octeti", ram / (768 * 2 + 2)))
    r.append(("vecini: cheie 768 x 8 biti + simbol", ram / (768 + 2)))
    r.append(("vecini: cheie comprimata la 64 octeti (ca la kNN-LM) + simbol", ram / (64 + 2)))
    return r

def main():
    d = sys.argv[1]
    tr = citeste(os.path.join(d, "ro_rrt-ud-train.conllu"))
    te = citeste(os.path.join(d, "ro_rrt-ud-test.conllu"))
    print("SIMULARE/MASURARE pe procesorul din cloud; text UD_Romanian-RRT (CC BY-SA 4.0), cuvinte, nu simbolurile lui Kronos")
    print(f"referinta: {len(tr)} propozitii, {sum(map(len, tr))} cuvinte; text nevazut: {len(te)} propozitii, {sum(map(len, te))} cuvinte")
    rnd = random.Random(1)
    ordine = list(range(len(tr)))
    rnd.shuffle(ordine)
    for frac in (0.25, 0.5, 1.0):
        sub = [tr[i] for i in ordine[:int(len(tr) * frac)]]
        r = proba(sub, te, {})
        print(f"\n== referinta {int(frac*100)} % ({r['n_ref']} simboluri cu separatori)")
        print(f"  acord (P(cuvantul adevarat) > 0,5): {100*r['acord']:.1f} %")
        print(f"  „rar” (un singur urmas posibil):    {100*r['rar']:.1f} %  ·  acord cand e rar: {100*r['acord_la_rar']:.1f} %")
        print(f"  P = 0 pentru cuvantul adevarat:     {100*r['zero']:.1f} %  (de aici, singur, tabelul ar da „imposibil”)")
        print(f"  n efectiv mediu: {r['n_mediu']:.2f}")
        for b in sorted(r["pe_n"]):
            k, a = r["pe_n"][b]
            et = f"n={b}" if b < 6 else "n>=6"
            print(f"    {et}: {100*k/r['cuv']:.1f} % din cuvinte, acord {100*a/k if k else 0:.1f} %")
        print(f"  timp: tablou {r['t_sa']:.1f} s, cautari {r['t_q']:.1f} s ({1e3*r['t_q']/r['cuv']:.2f} ms/cuvant, Python curat)")
    print("\nSOCOTEALA: cat incape in 100 GB de RAM")
    for nume, n in socoteala():
        print(f"  {nume}: {n/1e9:.2f} mld. simboluri")

if __name__ == "__main__":
    main()
