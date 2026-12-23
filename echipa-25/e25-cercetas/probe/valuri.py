# valuri.py — MODEL pe procesor (socoteala, nu masurare) pentru fisa V-stream-k.
# Scris de noi (e25-cercetas), dupa ideea publica din Osama et al. 2023 (Stream-K); fara cod preluat.
# Unitatea de timp: o iteratie MAC a unui bloc (BM x BN x BK). Pierderea vine doar din "valuri" incomplete.
import math, sys

SM = 48            # unitatile placii GA104 / RTX 3070 Ti
D, FF, V = 768, 3072, 16384
STRATURI = 12
BK = 32
FIXUP = 4          # presupus: lipirea sumelor partiale costa cat 4 iteratii (scriere + citire), o data pe bloc impartit

def inmultiri(T):
    L = []  # (nume, M, N, K, de_cate_ori)
    for nume, din, spre in (("qkv", D, 3 * D), ("proj", D, D), ("fc1", D, FF), ("fc2", FF, D)):
        L.append((nume + ".inainte", T, spre, din, STRATURI))
        L.append((nume + ".dX", T, din, spre, STRATURI))
        L.append((nume + ".dW", din, spre, T, STRATURI))
    L.append(("cap.inainte", T, V, D, 1))
    L.append(("cap.dX", T, D, V, 1))
    L.append(("cap.dW", D, V, T, 1))
    return L

def timp(M, N, K, B, sloturi):
    blocuri = math.ceil(M / B) * math.ceil(N / B)
    it = math.ceil(K / BK)
    dp = math.ceil(blocuri / sloturi) * it
    total = blocuri * it
    if blocuri % sloturi == 0:
        sk = dp
    else:
        sk = min(dp, math.ceil(total / sloturi) + FIXUP)
    ideal = total / sloturi
    return blocuri, dp, sk, ideal

def raport(T, B, pe_unitate):
    sloturi = SM * pe_unitate
    sdp = ssk = sid = 0
    rand = []
    for nume, M, N, K, n in inmultiri(T):
        bl, dp, sk, ideal = timp(M, N, K, B, sloturi)
        sdp += dp * n; ssk += sk * n; sid += ideal * n
        rand.append((nume, bl, ideal / dp))
    return sdp, ssk, sid, rand

print("forma | bloc | blocuri/unitate | folosirea DP | castig Stream-K (din timpul inmultirilor) | cele mai pierdute")
for T in (3072, 1536):
    for B in (128, 64):
        for pu in (1, 2):
            sdp, ssk, sid, rand = raport(T, B, pu)
            rau = sorted(rand, key=lambda r: r[2])[:3]
            rau_s = ", ".join(f"{n} {bl} bl {u*100:.0f}%" for n, bl, u in rau)
            print(f"{T} simb | {B}x{B} | {pu} | {sid/sdp*100:.1f} % | {(1-ssk/sdp)*100:.1f} % | {rau_s}")
