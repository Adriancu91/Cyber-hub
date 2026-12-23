# e25-cercetas, tema E (calcule evitate) — SOCOTEALĂ pe procesor, nu antrenare, nu placă. Scris de la zero de noi.
# Numără înmulțirile (FLOP, înainte; întoarcerea e ~2x și nu schimbă proporțiile) pe simbol, la forma lui Kronos,
# și cât ar tăia teoretic fiecare idee din fise/E-*.md. Fără biblioteci.
V = 16384      # vocabularul
N = 512        # fereastra (din „lot 9 x 512”)

def pas(L, d, n=N, cauzal=0.5):
    strat = 24 * d * d                  # QKV 3d², ieșirea atenției d², MLP 8d² -> 12d² greutăți x 2
    atentie = 4 * n * d * cauzal        # QK^T și AV; doar jumătatea de sub diagonală, dacă programul o sare
    iesire = 2 * d * V
    return L * strat, L * atentie, iesire

def medie(f, k=20000):
    return sum(f((i + 0.5) / k) for i in range(k)) / k

def trepte(d, acoperire, cap=2048):
    # cap de 2.048 + 2 indicatori de cozi; coada 1: următoarele 4.096 cu d/4; coada 2: restul cu d/16.
    # La antrenare, o coadă se calculează doar pentru simbolurile al căror răspuns e în ea.
    c1, c2 = 4096, V - cap - 4096
    p1 = (1 - acoperire) * 0.6; p2 = (1 - acoperire) * 0.4   # cum se împarte restul (presupus)
    cost = 2 * d * (cap + 2)
    cost += p1 * (2 * d * (d // 4) + 2 * (d // 4) * c1)
    cost += p2 * (2 * d * (d // 16) + 2 * (d // 16) * c2)
    return cost

def straturi_sarite(L, tb=0.5, gamma_T=100.0):
    # θ̄(t) = (1-θ̄)·e^(-γt) + θ̄, γ = 100/T; strat i (1..L) păstrat cu p = 1 - (i/L)(1 - θ̄(t))
    def la(t):
        th = (1 - tb) * pow(2.718281828, -gamma_T * t) + tb
        return sum(1 - (i / L) * (1 - th) for i in range(1, L + 1)) / L
    return medie(la)                     # fracția medie de strat-simboluri calculate

def simboluri_sarite(start=128 / 2048, plin=0.70):
    # în straturile din mijloc: păstrat de la 1/16 crescând liniar până la tot, la 70 % din antrenare, apoi tot
    f = lambda t: start + (1 - start) * t / plin if t < plin else 1.0
    return medie(f), medie(lambda t: f(t) ** 2)   # (straturi: liniar, atenție: pătratic)

print("SOCOTEALA (nu masurare). FLOP inainte pe simbol; fereastra %d, vocabular %d, cap legat" % (N, V))
for L, d in ((12, 768), (16, 768), (24, 768)):
    s, a, o = pas(L, d); tot = s + a + o
    print("\n%d x %d: straturi %.1f M, atentie %.1f M, iesire %.1f M  ->  iesirea = %.1f%% din pas"
          % (L, d, s / 1e6, a / 1e6, o / 1e6, 100 * o / tot))
    for ac in (0.70, 0.80, 0.90):
        t = trepte(d, ac)
        print("  (1) iesire in trepte, capul acopera %2d%%: iesirea %.1f M (-%.0f%%), pasul -%.1f%%"
              % (ac * 100, t / 1e6, 100 * (1 - t / o), 100 * (o - t) / tot))
    k = straturi_sarite(L)
    print("  (2) straturi sarite (theta=0,5): %.1f%% din strat-simboluri calculate -> pasul -%.1f%%"
          % (100 * k, 100 * (1 - k) * (s + a) / tot))
    lin, pat = simboluri_sarite()
    mij = (L - 2) / L
    taiat = mij * ((1 - lin) * s + (1 - pat) * a)
    print("  (3) simboluri sarite in %d straturi din mijloc: liniar %.1f%%, atentie %.1f%% calculate -> pasul -%.1f%%"
          % (L - 2, 100 * lin, 100 * pat, 100 * taiat / tot))
print("\nAtentie: e teorie. La lucrari, ceasul a dat 14,3% (350 M) si 25,6% (1,3 mld.) din 33,3% teoretic (simboluri sarite).")
