# Proba R8P: „triunghiul împăturit” (R-8) pe placă — 26 dec 2026, 05:58–06:11

**Versiunea:** `cand-834j` (`bc5d60d`; P6-622, Cyber-GPU `b6f38fa`, `Plan::with_folded_p`). **Cererea:** `bc5d60d` a sesiunii OS. **Lista:** a e25-revizie-os (`gata/economie/PROBA-bc5d60d.txt`): `ceas 30` · `antrenare punct-513` · martorul · rândul cu `--p-impaturit` · `antrenare punct-513`. Ambele revizii: „sigur”, rândurile nu scriu nimic în `punct-513/`.

**Rapoartele:** `D:\auto\raport-20261226-0558.txt` — `REZULTAT: 4 rulate, 0 refuzate, 723 s; teste pe placa pornite: 2`; `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-0604` (martorul), `-0610` (R8P).

| | Martorul (rândul „O” din 25 dec) | Cu `--p-impaturit` |
|---|---|---|
| Pași | 200 / 200, toate numere | 200 / 200, toate numere |
| RP-1: pierderile și normele | `49ac83a913f43a5e` | `49ac83a913f43a5e` |
| RP-1: greutățile de la capăt | `33b6bf2d358577d0` | `33b6bf2d358577d0` |
| Arena aleasă | 5.064 MiB | 4.686 MiB |
| Liber după arenă | 2.024 MiB | **2.402 MiB** |
| ms pe pas (banc) | 269,383 | 269,111 |
| Rândul nou | — | `R-8 … 12 zone P impaturite pe placi 64 x 64 (42467328 B in loc de 75497472 B pe strat) = -378,0 MiB din arena`; `p-impaturit: DA, -396361728 octeti, rescrise 12/12/12 (… 592 QMD-uri cercetate, 800 liste finale … attn_fold::finish_folded: DA)` |

→ **Dovada la bit: DA** (aceleași două sume ca martorul și ca rândul „O” de ieri pe `cand-834e`). **−378 MiB din arenă, 0 ms** (269,1 față de 269,4 ms: în zgomot). Predicțiile reviziei (PR: 800 liste, 12/12/12, −378,0 MiB) se potrivesc.

Rândul `NU TRECE (vezi randurile de mai sus)` apare la ambele, ca la toate rândurile cu `--rata-pe-pas` din 25 dec (pragurile vechi ale probei lungi); nu ține de R-8.

## Punctul nopții A2
`punct.ck`, pasul 88000 din 170000, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la ambele citiri. Windows înapoi, `laborator-ocupat` LIBER.

## Ce înseamnă
**Îndreptat de centru la 09:25:** rândul R8P are R-1 + D-1 + R-8, **fără R-3** (`--fara-zone-moarte` nu e în rând). Deci la 12 × 768 lot 6: **2.402 MiB liberi cu R-1 + D-1 + R-8** (904 fără nicio economie: +1.498 MiB); cu R-1 + D-1 + R-3, măsurat ieri: 2.252 MiB. **Toate patru împreună: nemăsurat** (socotit ~2.630 MiB = 2.402 + 228). De măsurat: R-8 + R-3 în același rând, pe forma de noapte (`--ferestre-pachet --faza-bucati`) și la 16 straturi.

*Scris de centru, 26 dec 07:05.*
