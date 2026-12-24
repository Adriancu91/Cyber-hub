# Formatul fișierului tabelului de numărări (`MEMNUMv1`)

Scris de `e25-memoria`, 24 dec 2026. Îl scriu la fel crate-ul Rust (`numarari/src/lib.rs`, `construieste`) și referința Python (`oracol/numarari_ref.py`, `serializeaza`); proba din `rezultate/pasul1/identic.json` arată că ies **aceiași octeți** pe trei texte.

Toate numerele sunt **little-endian**. Fiecare tablou din conținut e completat cu zerouri până la un multiplu de 8 octeți (`pad8`).

## Antetul (96 de octeți) și suma
| Poziția | Mărime | Ce |
|---|---|---|
| 0 | 8 | semnătura `MEMNUMv1` (ASCII) |
| 8 | u32 | versiunea = 1 |
| 12 | u32 | V = mărimea vocabularului (1 … 65.536) |
| 16 | u32 | K = cel mai lung context (1 … 4) |
| 20 | u32 | rezervat, 0 |
| 24 | u64 | N = câte simboluri au fost numărate |
| 32 | 4 × u64 | `nctx[k]` = câte contexte distincte de lungime k (k = 1 … 4; 0 pentru k > K) |
| 64 | 4 × u64 | `npair[k]` = câte perechi (context, următorul) distincte |
| 96 | 32 | **SHA-256** (FIPS 180-4) a conținutului: a tuturor octeților de la 128 până la sfârșit |
| 128 | … | conținutul |

## Conținutul
1. `uni`: u32 × V — de câte ori apare fiecare simbol în tot șirul.
2. Pentru fiecare k = 1 … K, cinci tablouri, în ordinea aceasta:
   - `chei`: u64 × nctx — contextele, **strict crescătoare**. Cheia lui (c₁ … c_k), cu c₁ cel mai vechi: `c₁·2^(16(k−1)) + … + c_k` (cel mai vechi simbol în biții de sus).
   - `start`: u32 × (nctx + 1) — perechile contextului j sunt `start[j] … start[j+1]−1`; `start[0] = 0`, `start[nctx] = npair`.
   - `tot`: u32 × nctx — suma numerelor contextului j (de câte ori apare contextul urmat de ceva).
   - `urm`: u16 × npair — simbolurile care urmează, **strict crescătoare** în fiecare context.
   - `cnt`: u32 × npair — de câte ori (≥ 1).

Numărarea: pentru fiecare poziție i ≥ k din șir, contextul `s[i−k … i−1]` și următorul `s[i]`. La nivelul k sunt deci N − k perechi numărate (0 dacă N ≤ k).

## Citirea fără copiere
`Tabel::deschide(&[u8])` nu copiază nimic: ține doar referința la octeți și pozițiile celor 5·K + 1 tablouri, calculate din antet. La deschidere verifică: semnătura, versiunea, lungimea exactă a fișierului, cheile crescătoare și în limită, `start` crescător, `urm < V` și crescător, `cnt ≥ 1`, `tot` = suma, totalurile pe nivel = N − k, `uni` însumat = N. `Tabel::deschide_verificat` mai verifică și SHA-256. Un fișier stricat e refuzat (testul `fisier_stricat_e_refuzat`), nu citit greșit.

## Prezicerea (aceeași formulă în Rust și în Python, aceeași ordine a operațiilor f64)
```
p₋₁ = 1 / V
p₀  = (uni[y] + α·p₋₁) / (N + α)
p_k = (cnt_k(ctx_k, y) + α·p_{k−1}) / (tot_k(ctx_k) + α)      k = 1 … K
```
`ctx_k` = ultimele k simboluri dinaintea poziției. **Coborârea:** dacă `ctx_k` nu e în tabel (sau contextul dat e mai scurt de k), ne oprim și rămâne `p_{k−1}` (dacă lipsește `ctx_k`, lipsesc sigur și cele mai lungi). α > 0.

**Amestecul la ieșire:** `p = (1 − λ)·p_model + λ·p_tabel`; cu λ = 0 funcția întoarce **exact** `p_model` (testul `lambda_zero_da_exact_modelul`).

## Mărimea
Octeți ≈ 128 + 4V + Σ_k (16·nctx_k + 6·npair_k) (plus completări). La 1 M simboluri de Wikipedia RO: 41,8 MB (V = 4.096), 49,5 MB (V = 16.384) — vezi `REZULTAT-PASUL-1.md`.
