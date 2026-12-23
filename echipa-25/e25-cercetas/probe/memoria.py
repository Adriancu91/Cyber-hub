# e25-cercetas, tema M: calculatorul de memorie (MODEL pe procesor, socoteală, nu măsurare).
# Scris de la zero de noi. Doar Python standard.
#
# Baza: marjele CALCULATE de Cyber-GPU (C-205, tabelele din §2, E = 768), care sunt liniare în numărul de straturi:
#   3 x 8, zonele lanțului pe rând: 12 str. +3 466 MiB, 24 str. +341 MiB
#   6 x 4, zonele de azi:           12 str. +671 MiB,   16 str. -1 091 MiB
# Peste bază scădem ce ar elibera fiecare idee, după mărimile buferelor din Plan::build_cap (cyber-gpu, train_step.rs):
#   pe strat și pe simbol: ln1 (2), x_mid (E), ln2 (2), h1 (E), qkv (3E), att (E), h2 (E), u (4E), act (4E), x_out (E)
#   = 16E + 4 numere f32; plus P = H * T numere f32 pe simbol.
# Pragul „încape” = M-1c: >= 300 MiB peste rezervă.

MIB = 1024 * 1024
E, H, T, V = 768, 12, 512, 16384
PER_STRAT = 12 * E * E + 13 * E          # greutăți pe strat (qkv, out, fc, proj, cu deplasări și LN)
BAZA_GREUT = 98.0e6 - 12 * PER_STRAT     # înglobările + LN final (din 98,0 M la 12 straturi)
PRAG = 300.0


def greutati(L):
    return BAZA_GREUT + L * PER_STRAT


def linie(l1, m1, l2, m2):
    panta = (m2 - m1) / (l2 - l1)
    return lambda L: m1 + panta * (L - l1)


BAZE = {
    "3x8 zone pe rand": (3, linie(12, 3466, 24, 341)),
    "6x4 zone de azi": (6, linie(12, 671, 16, -1091)),
}


def p_strat(B):            # P al unui strat, octeți
    return B * H * T * T * 4


def act_strat(B):          # activările unui strat (fără P), octeți
    return B * T * (16 * E + 4) * 4


# Ce eliberează fiecare idee, în MiB, la L straturi și micro-lotul B.
def idee_P_comun(L, B):                    # (a) un singur P, refăcut la întoarcere
    return (L - 1) * p_strat(B) / MIB


def idee_selectiv(L, B):                   # (a') P și ieșirea atenției (att) refăcute, restul păstrat
    return (L - 1) * (p_strat(B) + B * T * E * 4) / MIB


def idee_strat_intreg(L, B):               # (b) with_recompute: un singur set de bufere, x_out păstrat pe strat
    return (L - 1) * (p_strat(B) + act_strat(B) - B * T * E * 4) / MIB


def idee_adam_mini(L, B):                  # (c) v: un număr pe bloc în loc de unul pe greutate (~4 B pe greutate)
    return greutati(L) * 4 / MIB


def idee_mesa(L, B):                       # (d) h1, qkv, att, h2, u, act și P păstrate pe 8 biți (1 B în loc de 4)
    return L * (B * T * 14 * E + p_strat(B) // 4) * 3 / MIB


IDEI = [
    ("nimic (baza)", lambda L, B: 0.0),
    ("(a) P comun refacut", idee_P_comun),
    ("(a') selectiv: P + att", idee_selectiv),
    ("(b) strat intreg refacut", idee_strat_intreg),
    ("(c) Adam-mini (v pe bloc)", idee_adam_mini),
    ("(d) Mesa: activari pe 8 biti", idee_mesa),
    ("(a) + (c)", lambda L, B: idee_P_comun(L, B) + idee_adam_mini(L, B)),
    ("(b) + (c)", lambda L, B: idee_strat_intreg(L, B) + idee_adam_mini(L, B)),
    ("(a) + (d) fara P dublat", lambda L, B: idee_P_comun(L, B) + L * B * T * 14 * E * 3 / MIB),
]


def cel_mai_mare(baza, B, f):
    best = None
    for L in range(1, 200):
        if baza(L) + f(L, B) >= PRAG:
            best = L
    return best


def main():
    print("MODEL pe procesor (socoteala, nu masurare). E 768, T 512, H 12, V 16384; prag M-1c = 300 MiB.")
    print("Greutati: 12 str. %.1f M, 26 str. %.1f M" % (greutati(12) / 1e6, greutati(26) / 1e6))
    # verificarea fata de cifra Cyber-GPU: V in RAM la 26 x 768, 3 x 8 -> +523 MiB
    b3 = BAZE["3x8 zone pe rand"][1]
    v_ram = b3(26) + greutati(26) * 4 / MIB
    print("Verificare: V in RAM la 26 str., 3x8: %+.0f MiB (Cyber-GPU: +523)" % v_ram)
    print("Pe strat, la B=3: P %.1f MiB, activari %.1f MiB; la B=6: P %.1f, activari %.1f"
          % (p_strat(3) / MIB, act_strat(3) / MIB, p_strat(6) / MIB, act_strat(6) / MIB))
    for nume, (B, baza) in BAZE.items():
        print()
        print("== %s (micro-lot %d) ==" % (nume, B))
        print("%-32s %10s %10s %10s %12s" % ("idee", "marja@12", "marja@26", "max str.", "greut. max"))
        for inume, f in IDEI:
            mx = cel_mai_mare(baza, B, f)
            print("%-32s %+10.0f %+10.0f %10s %11.0fM" % (
                inume, baza(12) + f(12, B), baza(26) + f(26, B), mx, greutati(mx) / 1e6 if mx else 0))


if __name__ == "__main__":
    main()
