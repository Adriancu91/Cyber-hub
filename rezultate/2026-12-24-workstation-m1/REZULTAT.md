# Proba M-1 „starea optimizatorului în RAM” pe placă — 24 dec 2026, 18:44–20:44 (tăiată de ceas la ultima formă)

**Versiunea:** `cand-834a` (`fa2e17d`). **Lista:** `ceas 120` · `antrenare punct-513` · `test-placa --ram-vram --stare-ram` · `antrenare punct-513`. **Raportul:** `raport-20261224-1843.txt` (pe stick, citit de centru; 88 de rânduri, 71 „pe parcurs”). Toate cifrele de mai jos sunt MĂSURATE pe placă, afară de porți (DEDUSE de OS înaintea rulării). Loturile sunt sintetice, pasul e cel al probei (nu pasul rapid al antrenării), deci timpii nu se compară cu cei 279 ms ai nopților.

## Porțile (DEDUS de OS; VRAM liber 7.372 MiB)
| Forma | starea pe placă | v în RAM | m și v în RAM | „P comun” (M-2) |
|---|---|---|---|---|
| 12 × 768, 6 × 4 | 5.430 MiB — ÎNCAPE (+1.686) | 5.106 — ÎNCAPE (+2.010) | 4.781 — ÎNCAPE (+2.335) | — |
| **26 × 768 (197 M greutăți), 3 × 8** | 7.398 — **NU ÎNCAPE** (lipsesc 282) | 6.695 — LA LIMITĂ (+421) | 5.992 — ÎNCAPE (+1.124) | 6.498 — ÎNCAPE (+618) |

## Ce a rulat
| Forma | pași | pierderea la capăt | pasul (timpul plăcii, median) | liber pe placă | RAM folosit |
|---|---|---|---|---|---|
| model mic, starea pe placă | 50 | 6,3950033 | 33,1 ms | 7.341 MiB | 0 |
| model mic, v în RAM | 50 | 6,3950033 | 33,9 ms | 7.341 | 4 MiB |
| model mic, m și v în RAM | 50 | 6,3950033 | 34,6 ms | 7.341 | 8 MiB |
| **12 × 768, starea pe placă** | 200 | 4,639295 | 7.173,5 ms | 2.309 MiB | 0 |
| **12 × 768, v în RAM** | 200 | 4,639295 | 7.235,0 ms (+61,5) | 2.633 (+324) | 373 MiB |
| **12 × 768, m și v în RAM** | 200 | 4,639295 | 7.297,5 ms (+124,0) | 2.958 (+649) | 747 MiB |
| **26 × 768, v în RAM** | 175 din 200 (tăiat de ceas) | 1,7765 la pasul 175 (de la 9,861) | ~14.558 ms | — | 752 MiB |
| 26 × 768, m și v în RAM | nu a mai ajuns | — | — | — | — |

## Ce spun cifrele
- **Aceleași numere cu starea pe placă sau în RAM:** pierderea e aceeași la 7 cifre în toate cele trei forme, la modelul mic și la 12 × 768 (rândul de verdict „IDENTICE bit cu bit” vine la capătul probei, unde n-a mai ajuns).
- **Memoria eliberată pe placă, măsurată la 12 × 768:** +324 MiB cu v în RAM, +649 MiB cu m și v în RAM.
- **Prețul, măsurat:** ~61,5 ms pe pas pentru fiecare 373 MiB duși și aduși la fiecare pas. La pasul probei (7,2 s) e +0,9 % / +1,7 %; **la pasul rapid al antrenării (~279 ms) același drum ar însemna ~+22 % / ~+44 %** (SOCOTEALA centrului, nemăsurat pe pasul rapid). Deci „RAM-ul ajută placa fără s-o încetinească” NU e dovedit: ajută cu loc, dar costă timp. De judecat de Cyber-GPU față de regulile lui scrise dinainte.
- **Un model de două ori cât Kronos a rulat pe aceeași placă:** 26 × 768 (197 de milioane de greutăți) nu încape cu starea pe placă (lipsesc 282 MiB), dar cu v în RAM a făcut 175 de pași, cu pierderea scăzând lin, fără niciun număr stricat, până l-a tăiat ceasul.
- **Predicții ratate:** primul rând „pe parcurs” a venit după 62 s (prezis ≤ 10 s); toată proba cere ~2 h 20 min (prezis ≤ 30 min); ceasul de perete al pasului e cât timpul plăcii (7.254 față de 7.177 ms), nu de 3 ori mai mare cum prezisese revizia de motor.
- **Punctul 88.000:** la începutul listei sha256 `e01eb2b4…` (neschimbat). Rândul de la capăt n-a mai rulat (lista tăiată de ceas); îl arată primul rând al listei următoare (diagnosticul NaN, pornit 20:52).

## Ce urmează
Cyber-GPU și revizia de motor: verdictele pe regulile scrise dinainte și de ce pasul probei ține 7,2 s. Pentru forma de 26 de straturi cu m și v în RAM și pentru M-2 („P comun”, +618 MiB fără RAM): o listă cu ceasul potrivit duratei (forma de 26 de straturi singură cere ~50 de minute) sau cu mai puțini pași — rândul îl dă sesiunea OS.
