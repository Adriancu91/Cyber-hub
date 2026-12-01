# os-542 — pasul pe 8 biți S2 (`--mm-tc --q8-s2`, P6-297, PREDAREA Cyber-GPU C-169 S2)

Pornit de centru 09:08 (laboratorul LIBER, S146 B oprită), gata 09:31. Jurnal: `rezultate/os-automat/2026-12-01/ciclu-auto-20261201-0931.txt`.

**Corectitudine: perfectă.** 24 / 24 seturi mici (4 forme × fwd / dX / dW × lanț / lipit) = oracolul `q8_step` bit cu bit; pe formele mari lipit = lanțul bit cu bit (9 / 9). Programele noi `q8_rows`, `q8_colmax`, `q8_cols_t`, `q8_rescale`, `mm_s8_v9n_nt_rs` au rulat corect pe placă prima dată.

| Linear întreg (fwd + dX + dW), lipit | 8 biți | f16 v10 (os-535 / os-539) | Predicția Cyber-GPU |
|---|---|---|---|
| **qkv** 3072×768×2304 | **0,993 ms** (fwd 0,236 / dX 0,278 / dW 0,478) | ≈ 2,28 ms (0,684 + 0,656 + 0,944) | 0,62–0,95 (lanț 0,80–1,15: 1,16) |
| **fc** 3072×768×3072 | **16,56 ms** ❌ | ≈ 3 ms (estimare) | — |
| **proj** 3072×3072×768 | **21,19 ms** ❌ | ≈ 3 ms (estimare) | — |

- **qkv: ×2,3 mai rapid decât f16 v10** (aproape de predicție, puțin peste capătul de sus).
- **fc și proj: de ~6–7 ori mai lente decât ar trebui.** Vinovații sunt programele ajutătoare când o dimensiune e 3072: `q8_rows` 3,5 ms (fc dX, proj fwd), `q8_cols_t` 3,8 ms, `q8_colmax` 2,1 ms (pe formele mici ~30–80 µs), plus `mm_s8_v9n_nt_rs` 1,8–3,4 ms acolo unde la qkv e 0,17. Predicție ratată pentru fc / proj (Cyber-GPU nu dăduse cifre pentru ele).
- Verdict: **numerele sunt corecte, viteza e bună doar pe qkv.** Înainte de S3 (în pas), Cyber-GPU repară ajutoarele pe rânduri / coloane lungi (3072) și `mm_s8_..._rs` pe K = 3072; altfel pasul pe 8 biți ar fi mai lent decât f16.
