# Probele P626 + P626b: rândul nopții cu economiile și paza — pe placă, 26 dec 2026, 12:53–13:41

**Versiunea:** `cand-834m` (`9cc7bec`). **Cererile:** `9cc7bec` #2 (P626) și #1 (P626b) ale sesiunii OS. **Lista:** a e25-revizie-os (`gata/economie/PROBA-9cc7bec.txt`, varianta A, 781 de octeți, sha256 `4c3ba7de…ed9fd`). Ambele revizii: „sigur”.

**Rapoartele:** `D:\auto\raport-20261226-1253.txt` — `REZULTAT: 5 rulate, 0 refuzate, 2830 s; teste pe placa pornite: 3`; `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-1307` (martorul), `-1320` (cu paza).

## P626 — faza pe bucăți, de la zero, 4.000 de pași, puncte la 2.000 și 4.000 (doar `punct-proba.ck`)
| | Martorul (economiile, fără pază) | Cu `--garda-scara` (două locuri) |
|---|---|---|
| Pași | 4.000 / 4.000 | 4.000 / 4.000, 0 refaceri, S = 16.384 |
| Puncte | 2.000, 4.000 (1.121 MiB, recitite) | la fel, cu `cheile pazei (GR-3, P6-626): scara 16384, garda_buni 2000` / `4000` |
| R-3 | `-57,0 MiB … check: 1949 QMD … dead_zones::check: DA`, liber după arenă 4.786 MiB | la fel |
| `ms pe pas` | 88,491 / 88,544 | 88,401 / 89,305 |
| Pierderea medie, pașii 3.501–4.000 | 5,0169 | 5,0356 (+0,37 %) |

→ **P626-1, -2, -3 DA.** P626-4 (informativ): costul pazei în zgomot; pierderea în ±1 %. **Nu e comparație la bit și nu trebuia să fie:** `--rata-kronos` merge după ceas — rata la pasul 2: 4,37e-5 la martor, 5,4e-8 la rândul cu paza (ceasul martorului e cu ~63 s înainte; prima fereastră 5,7177 față de 6,2748). De lămurit de sesiunea OS de ce diferă pornirea ceasului între cele două rânduri (nu ține noaptea: după încălzire ratele se întâlnesc).

## P626b — rândul nopții din 88.000 cu R-8 + R-3, `--nefinit-unde` (nimic scris)
- `PRIMIT DOAR pentru --nefinit-unde (R14-1)`; `REIAU … dupa pasul 88000`; pașii 88.001–90.289 numere (89.000: 2,5463 / 0,4638; 90.000: 2,3469 / 0,4480; rata 6e-4);
- **R-8 pe faza a doua:** `12 zone P impaturite pe placi 64 x 64 … = -378,0 MiB din arena`, cele 3 programe împăturite cu SHA-256 verificate; **R-3:** `(faza pe simboluri, dupa bucati) … = -228,0 MiB` → **împreună −606 MiB pe rândul nopții**;
- NaN la **90.290**, ca la toate rulările fără pază (primul nefinit: `straturi.1.atentie.in_proj_bias`; apoi stratul 0) — „proba oprita, fara reincercare”; rândurile de capăt (`check`, `p-impaturit: DA`) lipsesc pentru că oprirea la NaN iese înaintea lor (revizia motorului, §1);
- pasul întreg, mediana pe pașii 2..2290: **335,3 ms** (L3-B, fără R-8: 324,7 ms; +3 % — de lămurit de Cyber-GPU: pe forma de bază R-8 costa 0 ms);
- `puncte de control scrise in aceasta rulare: 0`.

## Punctul nopții A2
`punct.ck`, pasul 88000 din 170000, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la ambele citiri. Windows înapoi, `laborator-ocupat` LIBER; pe stick `cand-834m`.

*Scris de centru, 26 dec 13:48.*
