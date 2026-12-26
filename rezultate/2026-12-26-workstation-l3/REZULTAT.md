# Probele L-3: economiile pe rândul nopții (faza pe bucăți + faza pe simboluri) — pe placă, 26 dec 2026, 04:08–04:48

**Versiunea:** `cand-834i` (`dec23d7`; cuprinde P6-619, R-3 pe faza pe bucăți). **Cererea:** `ca7f5cf`, îndreptată (fără `antrenare punct-nou`). **Listele:** ale reviziei (`e25-revizie-motor/CITIRE-L3-ca7f5cf.md` §3), puse într-o singură listă: `ceas 30` · `ore-max 2` · `antrenare punct-513` · martorul pe bucăți · rândul R-3 pe bucăți · rândul nopții A2 + economiile + `--nefinit-unde` · `antrenare punct-513`. Pornită de centru la 04:05 (`DECIZII.md` 04:04).

**Rapoartele:** `D:\auto\raport-20261226-0408.txt` — `REZULTAT: 5 rulate, 0 refuzate, 2363 s; teste pe placa pornite: 3`; `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-0418` (martorul), `-0429` (R-3 pe bucăți), `-0447` (L3-B).

## L3-A — faza pe bucăți (2.000 de pași fiecare, date din pachetul S230)
| | Martorul (`--zone-comune --greutati-o-data`) | Cu R-3 (`… --fara-zone-moarte`) |
|---|---|---|
| Pași | 2.000 / 2.000 | 2.000 / 2.000 |
| Mediana pasului | 88,656 ms | 88,439 ms |
| R-3 | — | `R-3 (faza pe bucati): -57,0 MiB (dlogits + dwide)`, `check: 1949 QMD, 4 tacute (liber dupa arena 4786 MiB … dead_zones::check: DA)` |
| Punctele | `pornesc de la pasul 1 (punctul de pe disc e al altui rand …)`; `proba: punctele ei stau separat, punct.ck neatins` | `pornesc de la pasul 1 (… al unei rulari terminate (pasul 2000 din 2000))`; la fel |

→ **Zonele comune și „greutățile o dată” merg cu `--faza-bucati`** (martorul a rulat curat) și **R-3 merge pe bucăți** (−57 MiB aici, 0 ms).

## L3-B — faza pe simboluri după bucăți, rândul adevărat al nopții A2, din punctul 88.000
- `REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 88000 din 170000, pierderea 2.319762)`.
- `R-3 (… faza pe simboluri, dupa bucati): dlogits 201326848 B + dwide 37748992 B scoase din arena = -228,0 MiB`.
- A rulat pașii 88.001–90.289; la **90.290 NaN** (prezis, PL-5: fără pază, la S = 16.384), cu același loc ca la probele (a) și a pazei; rândul s-a oprit; `puncte de control scrise in aceasta rulare: 0`.
- Mediana pasului **324,745 ms** pe 2.289 de pași. Se compară doar cu proba (b), tot cu `--nefinit-unde` (care nu trimite pasul următor înainte): 327,393 ms → **−0,8 %**. Nu se compară cu 272,9 ms (forma de noapte).
- **De lămurit:** în raportul L3-B nu apare rândul `check … DA` și nici `liber dupa arena` (la L3-A apar). Rularea s-a oprit la NaN, nu la capăt; dacă verificarea se scrie doar la capăt, lipsa e firească — o spun reviziile și Cyber-GPU. Până atunci: R3b pe faza a doua = **−228 MiB anunțat, verificarea nevăzută**.

## Punctul nopții A2
`punct.ck`, pasul 88000 din 170000, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` **la ambele citiri** — asta închide și proba pazei de la 02:53 (a doua ei citire nu rulase). Stick curat.

## Ce înseamnă
Economiile nu mai sunt oprite de forma rândului de noapte: merg și pe bucăți, și pe faza a doua reluată din punct. Pentru noapte mai trebuie: rândul de noapte cu economiile **și** paza în forma cu două locuri de lot (sesiunea OS), cu puncte care țin cheile pazei, și regula lui Kronos.
