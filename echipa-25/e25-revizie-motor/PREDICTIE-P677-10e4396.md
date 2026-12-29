# PREDICTIE-P677-10e4396 — cererea OS `10e4396` (proba a doua R-4: I16, V-R4, V-R4LN), scrisă înaintea citirii codului

`e25-revizie-motor`, sesiunea 68, 29 dec 2026, ~20:29 (ora României). Când am scris, nu citisem încă diff-ul `032deedc..10e4396` (nici `579ea67..10e4396`) și proba nu rulase (nicio pornire în `DECIZII.md` după 18:02; niciun raport după `ciclu-auto-20261229-1818.txt`). Pragurile nu se schimbă după ce citesc. Am citit înainte doar lista (`integrare/cyber-gpu/C-216/LISTA-PROPUSA-R4-impreuna.txt`, 843 o., sha256 `b32bd62a…614c3ae`, verificat) și rezultatul R-4 de la 17:28.

## A. Ce scrie pe disc (întrebarea pentru „sigur”)
| # | Ce | Predicția |
|---|---|---|
| D-1 | niciun rând al listei nu scrie, mută sau șterge ceva în `/disk/antrenare/` (fără `--punct-513`, fără `punct-nou`) — nici `punct.ck` 117.064, nici `punct-proba.ck` (8000) | DA, 92 % |
| D-2 | diff-ul nu adaugă niciun drum nou de scriere pe disc | DA, 90 % |

## B. Ce e nou pentru placă
| # | Ce | Predicția |
|---|---|---|
| P-1 | singurul lucru nou: zona de comenzi de 1 MiB pe rândul cu AMBELE cuvinte; aceeași cale ca `--mareste-24` (P6-666), nicio comandă / registru / program nou | DA, 85 % |
| P-2 | I16 și V-R4 rămân la 128 KiB, octet cu octet ca la `579ea67` | DA, 85 % |
| P-3 | alegerea mărimii zonei se face o dată, înainte de primul pas, pe procesor | DA, 80 % |

## C. Ce cred că iese pe placă (informativ; regula e a Cyber-GPU, R4P′ / RL)
| # | Ce | Predicția |
|---|---|---|
| Q-1 | I16 și V-R4: aceleași sume RP-1 ca la 17:28 (`b1e75b68…`, `e212f0c1…`) | DA, 85 % |
| Q-2 | V-R4LN: aceleași sume (la bit cu martorul) | DA, 80 % |
| Q-3 | `liber dupa arena` V-R4LN = martor + 827 ± 3 MiB (557 + 270) | DA, 70 % |
| Q-4 | V-R4LN pornește (nu `NU A RULAT`), 200 / 200 pași, rândul `zona de comenzi 1024 KiB` | DA, 85 % |
| Q-5 | `punct.ck` 117.064 la fel la capete, `punct-proba.ck` neatins | DA, 97 % |
| Q-6 | pasul V-R4LN între +5 % și +9 % față de martor | 55 % |
