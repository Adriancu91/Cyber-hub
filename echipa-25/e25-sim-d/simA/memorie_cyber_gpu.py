# e25-sim-d, SIM-A (3): socoteala memoriei pentru `PENTRU-CYBER-GPU.md`. Doar CALCUL, nimic rulat pe placă.
# Forma tensorilor = `Arch::tensors` din Cyber-GPU (`crates/gpu-compute/src/train.rs`, ordinea named_parameters):
#   emb_token [V, C], emb_pozitie [T, C], pe strat: ln1 g/b [C], qkv [3C, C] + [3C], proj [C, C] + [C], ln2 g/b [C],
#   fc [4C, C] + [4C], out [C, 4C] + [C]; la capăt ln [C] + [C].
# Blocurile lui Adam-mini = cele din `adam_mini.py` (SIM-A): un v pe rând la tabele, proj, fc, out și la V din qkv;
# un v pe cap la Q și K; un v pe element la abateri și LayerNorm.
#   python3 memorie_cyber_gpu.py
V, T, C, H = 16384, 512, 768, 12
MiB = 1 << 20


def numara(L):
    par = V * C + T * C
    vm = V + T                                      # tabelele: un v pe rând
    for _ in range(L):
        par += 4 * C + 3 * C * C + 3 * C + C * C + C + 4 * C * C + 4 * C + 4 * C * C + C
        vm += 4 * C                                 # ln1, ln2 (g, b): pe element
        vm += 2 * H + C + 3 * C                     # qkv: Q, K pe cap, V pe rând; abaterea qkv pe element
        vm += C + C                                 # proj: pe rând + abaterea
        vm += 4 * C + 4 * C                         # fc: pe rând + abaterea
        vm += C + C                                 # out: pe rând + abaterea
    par += 2 * C
    vm += 2 * C
    return par, vm


print("Forma lui Kronos: vocabular %d, context %d, lățime %d, %d capete. f32 = 4 octeți." % (V, T, C, H))
for L in (12, 16, 26):
    p, vm = numara(L)
    liber = 4 * (p - vm)
    print(f"{L:>2} × {C}: greutăți {p:>11,} | v AdamW {p:>11,} = {4 * p / MiB:7.1f} MiB | v Adam-mini {vm:>7,} = "
          f"{4 * vm / MiB:5.2f} MiB | eliberat {liber / MiB:7.1f} MiB | w+g+m+v+acc azi {20 * p / MiB:7.1f} MiB → "
          f"{(16 * p + 4 * vm) / MiB:7.1f} MiB".replace(",", "."))
p12, _ = numara(12)
p13, _ = numara(13)
strat = p13 - p12
print(f"un strat la {C}: {strat:,} greutăți; starea lui fără v (w, g, m, acc) = {16 * strat / MiB:.1f} MiB".replace(",", "."))
