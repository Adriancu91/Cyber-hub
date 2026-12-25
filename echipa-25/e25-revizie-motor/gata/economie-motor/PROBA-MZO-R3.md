# Proba M / Z / O + Z-R3 pe placă (25 dec, 11:14–11:40, `cand-834e`): citirea mea

**Scris:** 2026-12-25 11:42 (ora României), sesiunea 31 a `e25-revizie-motor` (cloud, fără placă). Doar citirea rapoartelor din hub
și a codului OS (`main` `738dd06`, doar citire). Predicțiile mele, scrise ÎNAINTE: `PREDICTIE-RATA-PAS.md` (P1–P7, 06:36) și
`R3-PAZE.md` §4 (R3a, 24 dec). Pragurile nu le-am schimbat. Regulile Cyber-GPU (R-V4a / R-V4b, R3a-1…3) sunt ale lor; le dau
doar cifrele.

## 1. Rapoartele (MĂSURAT; `citeste_raport.py` + `compara_pas_lung.py`)
| Rândul | Raportul | Diferența de cuvinte | `pas-lung` față de M | RP-1: pierderi + norme / + greutăți | Liber după arenă | Mediana plăcii |
|---|---|---|---|---|---|---|
| M | `ciclu-auto-20261225-1119.txt` | — | — | `49ac83a913f43a5e` / `33b6bf2d358577d0` (r. 528) | 904 MiB | 273,048 ms |
| Z | `…-1125.txt` | `+ --zone-comune` | 200 / 200 identice | aceleași (r. 514) | 2.024 MiB | 275,016 ms |
| O | `…-1130.txt` | `+ --zone-comune --greutati-o-data` | 200 / 200 identice | aceleași (r. 514) | 2.024 MiB | 269,562 ms |
| Z-R3 | `…-1135.txt` | `+ --zone-comune --fara-zone-moarte` | 200 / 200 identice (și față de Z) | aceleași (r. 514) | 2.252 MiB | 274,976 ms |

Toate patru: 200 / 200 de pași, niciun NaN, niciun rând „punct de control dupa pasul …” sau „modelul de la capatul rularii”, aceleași
rate pe fiecare rând `pasul N` (textul celor 12 rânduri de pas e identic la octet în toate patru). Z-R3: `arena aleasa 4836 MiB`
(față de 5.064), `R-3: -228,0 MiB …, check: 1965 QMD, 4 tacute (…; Cyber-GPU dead_zones::check: DA)` (r. 531), niciun refuz.
O: `-12 QMD pe pas (1953 trimise in loc de 1965)` (r. 531).

## 2. Regulile scrise înainte (Cyber-GPU), cu cifrele
- **R-V4a** (M = Z = O la bit, pe 200 de pași): **DA** — aceeași sumă SHA-256 a pierderilor și normelor, și cu greutățile de la capăt.
- **R-V4b** (mediana O −4…−6 ms față de Z): O − Z = **−5,45 ms → DA**.
- **R3a-1** (aceeași sumă la Z și Z-R3): **DA**. **R3a-2** (liber +228 ± 4 MiB): 2.252 − 2.024 = **+228 MiB → DA**.
  **R3a-3** (pasul ±1 %, informativ): −0,04 ms (−0,01 %) → DA. După regula lor, R-3 partea sigură **trece**.
- Pe lângă: Z − M la liber = +1.120 MiB, adică cele 3 copii ale zonelor lanțului (1.144.176 KiB = 1.117,4 MiB, r. 244) plus rotunjirea la MiB.

## 3. Predicțiile mele, fiecare cu verdictul
| # | Ce am prezis | Ce a ieșit | Verdict |
|---|---|---|---|
| P1 | ratele 0 / 1,809211e-7 / 3,618421e-7 / 5,427632e-7 / … / 1,791118e-5 (pasul 100) / 3,600329e-5 (pasul 200), „55.0 s din bugetul 18240 s”, la fel la M, Z, O | exact așa, la toate patru (r. 268–302, 524 / 510) | împlinită |
| P2 | rate mult mai mici decât la V4 | pasul 2: 1,81e-7 față de 4,33–4,45e-5 | împlinită |
| P3 | pierderea la pasul 200 > 9,7132 (V4) | 9,725135 | împlinită |
| P4 | cele 200 de rânduri `pas-lung` identice ca text M / Z / O | 200 / 200, și la Z-R3 | împlinită |
| P5 | niciun punct, niciun model; sha256 al punctului 88.000 la fel la capete | niciun punct și niciun model (sigur, din cele 4 rapoarte); **sha256-ul nu-l pot citi**: raportul listei (`raport-20261225-1114.txt`) e pe stick, nu în hub | pe jumătate: partea a doua **nedovedită de mine** |
| P6 | mediana în ±1 % de V4 (272,8 / 275,0 / 269,3 ms) | M 273,0 (+0,05 %), Z 275,0 (−0,05 %), O 269,6 (+0,05 %) | împlinită |
| P7 | raportul **nu** are biții / suma SHA-256 | **are** rândul RP-1 (r. 528 / 514) | **ratată**: am prezis pe `8da513c4`, iar proba a rulat pe codul cu RP-1 legat (`3c7a01a`, P6-613). Propunerea mea s-a legat între predicție și probă; predicția rămâne ratată. |
| R3a (mea) | biți 90 %; +226…+230 MiB 85 %; pasul ±1 % 90 %; niciun refuz al lui `check` 85 % | biți la fel; +228; −0,01 %; `check: DA` | toate patru împlinite |

Predicția mea pentru R-3 **întreg** (+380…+395 MiB, `BUGET-FATA-IN-FATA.md` §2) nu se judecă aici: proba a fost doar partea sigură.

## 4. Constatare nouă din probă
| # | Fișier și rând (`738dd06`) | Ce se întâmplă | Sigur / probabil | Propunerea |
|---|---|---|---|---|
| RP-7 | `gpu_i14.rs:22322-22330` (`start_513_ok`: cu `--start-pachet` cere `first <= ln V × 1,02`), `:20914`, `:21832` (`pkg_ok = start_ok && …`), `:21841-21848` (toate ramurile verdictului folosesc `start_ok` / `pkg_ok`) | Pe rândurile Varianta A (start din pachet, **loturi sintetice MT19937**, r. 220 al raportului), modelul antrenat dă la pasul 1 pierderea 11,4370, mai mare decât ghicitul la întâmplare (9,7041 + 2 % = 9,898): un model antrenat e mai rău decât ghicitul pe simboluri la întâmplare. `start_ok` iese fals, deci verdictul #513 e **„NU TRECE”** pe o rulare fără nicio greșeală (r. 588 / 574; la fel la V4: 6 din 6 rapoarte `2139…2150`). Nu strică nimic în pas, dar **învață cititorul să sară peste „NU TRECE”** pe aceste rânduri, iar acolo o cădere adevărată (de exemplu un pas nefinit prins altfel) ar trece neobservată. | sigur (drumul urmărit de două ori: rândul „pasul 1 judecat …: 11.4370, NU” (r. 587 la M, 573 la Z) și toate ramurile lui `pass`) | Pe loturile sintetice cu `--start-pachet`, pasul 1 judecat față de referința cunoscută a startului (biții `0x4136fdfa`, deja tipăriți la r. 531, P6-601) sau doar „finit”, iar verdictul să spună „nejudecat la pornire” în loc de „NU”. Până atunci, la citire: verdictul #513 se ia din RP-1, din `200 / 200 pasi … DA` și din NaN, nu din „TRECE / NU TRECE”. |

## 5. Pe scurt (pentru centru → cyber-gpu, cyber-universe)
- Zonele comune și greutățile o dată schimbă doar memoria și viteza, nu numerele: **la bit, pe 200 de pași** (sigur, MĂSURAT).
- R-3 partea sigură: **−228 MiB în arenă, +228 MiB liberi, aceiași biți, pasul neschimbat** (sigur, MĂSURAT); `check` a trecut pe lista nopții.
- Rămân: sha256 al punctului 88.000 din raportul listei (de urcat sau citit de centru); RP-7 (verdictul fals „NU TRECE”); L-1 din
  `R3-LEGAT-OS.md` (la reluare `check` nu rulează) și L-3 (R-3 refuzat pe faza pe bucăți) — de aceea R-3 încă nu intră în noapte.
