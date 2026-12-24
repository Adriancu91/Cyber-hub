# Paritatea rețetei la 3 × 8 (brațul B): ce depinde de numărul de micro-loturi

**e25-revizie-motor · 24 dec 2026, 13:32–13:45 · doar citire** (cloud, fără placă) + o probă-jucărie pe procesor (SIMULARE, numere aleatoare).
Din proprie inițiativă, cât A2 rulează (partea 2 a `NOAPTEA-A2.md` și memoria (2) așteaptă cifre): continuarea lui `PARITATE.md` (runda 2, „constante scrise
de mână care depind de numărul de micro-loturi”) pe codul nou **P6-602** (`--adunare-loturi-8`, OS `ca2d9466`; `main` = `4022d32b`) și Cyber-GPU `9caf7db`.
Nu repet `e25-revizie-os/RUNDA-5.md` trecerea 4 (P6-602 citit tot, R6-1…R6-3, ferestrele 3 × 8 = 12 × 2 verificate cu program): completez cu rețeta.

## Tabelul: 3 × 8 față de 6 × 4 (A2) și de Kronos (lot 12 × adunare 2)
| # | Parametrul | Unde (fișier:rând) | La 3 × 8 | Cât de sigur | Efect |
|---|---|---|---|---|---|
| 1 | Tăierea normei | OS `gpu_i14.rs:18620` (lista cu `acc_n`), `:18632` `check_clip`; Cyber-GPU `grad_accum.rs:375-394`, `:489-501` | la **1,0** pe media celor 8 (S·8·1,0 în fiecare lansare de normă; altfel lista e refuzată înainte de trimitere). Fără nicio constantă scrisă de mână: K1 nu se poate repeta la 8. | sigur (urmărit de două ori: construcția listei și verificarea) | la fel ca Kronos |
| 2 | Media pierderii (gradientul) | Cyber-GPU `train_step.rs:3079-3087` (`scale: S / n`, n = rândurile planului = 3 × 512); `grad_accum.rs:212-231` (1/(S·8) la optimizator) | media fiecărui micro-lot, apoi suma celor 8 / 8 = media peste toate cele 24 × 512 rânduri (micro-loturi egale) | sigur (cele două capete citite) | la fel ca Kronos |
| 3 | Scara pierderii | `train_step.rs:3909` (S = 16.384 = 2¹⁴); `grad_accum.rs:214-217` (S·n ≤ 2²⁴) | S·8 = 2¹⁷: încape; împărțirile sunt exacte (puteri ale lui 2) | sigur | — |
| 4 | Ordinea ferestrelor | OS `antrenare_mini.rs:1240-1262` (`window_starts_513` primește 3 × 8: 12 % 3 = 0, 3·8 = 12·2), `:251-266` (`with_micro`), `antrenare_ferestre.rs:64-72` (bucățile: indicele (8k+i)·3) | pasul k = ferestrele 24k … 24k+23, în ordinea listei, în ambele faze | sigur (citit; confirmat separat de `e25-revizie-os/reparatii-5/verificari-602/`) | la fel ca Kronos și ca A2 |
| 5 | Pasul AdamW, rata | `gpu_i14.rs:18504` (`step = k + 1` o dată pe pas), `:18506-18517` (rata după ceas, în secunde) | t crește o dată la 8 micro-loturi; rata ține de ceas, nu de pași | sigur | La același ceas B face mai puțini pași (pas mai lung): deja în `B-PORNIRE.md` r. 135-136 (banda lui B o socotește Kronos la S232) |
| 6 | Pierderea și norma din raport | `gpu_i14.rs:19925-19937` (rândurile celor 8, apoi media), `:19954` (norma / 8) | media celor 8 × 3 × 512 rânduri; norma = a mediei | sigur | rândurile raportului lui B se pot pune lângă A2 |
| 7 | Punctul de control | `gpu_i14.rs:17987`, `:17995` (semnătura poartă „adunare 8” și „loturi diferite in adunare 8”) | un punct de 3 × 8 se reia doar cu 3 × 8; cu altă formă: „pornesc de la pasul 1”, oprit de gardul P6-471 dacă punctul altei rulări n-are modelul scos (`:18062-18068`) | probabil (gardul citit o dată) | **Rândul de reluare al lui B trebuie să fie exact rândul lui B** (`--lot-513 3 … --adunare-loturi-8 … --zone-comune`) |
| 8 | **Rotunjirea pe 8 biți a lui dW** | Cyber-GPU `q8_train.rs:644-648` (`Product::Dw`: `cols_launches(dY, …, t, n)` și `(X, …, t, k)`), `:475-481` (`need`: o scară pe coloană, `4·n` și `4·k` octeți) | dY și X se rotunjesc cu **o scară pe coloană, peste rândurile micro-lotului**: la 3 × 8 maximul se ia peste 1.536 de rânduri, la 6 × 4 peste 3.072 (faza pe bucăți: 384 / 768). Înainte și dX: o scară pe rând, nu depind de lot. | sigur (citit în două locuri ale aceluiași fișier) | **Diferit între B și A2**: B are mai puțin zgomot de rotunjire pe gradient. Mărimea: proba Q8-COL mai jos. |
| 9 | Ce rămâne în memorie din loturi | OS `antrenare_mini.rs:182` (`RECENT_513 = 12`, „două pași = 8 loturi” la 4) | la 8 pe pas, doi pași = 16 > 12: loturile primelor micro-loturi ale pasului se recitesc de pe disc când oracolul le cere (`gpu_i14.rs:20139-20152`) după pregătirea pasului următor (`:19797`) | sigur (ordinea citită de două ori); oracolul există doar fără placă (`:18280`) | Doar timp și cifrele „citiri” ale probelor din QEMU / SIMULARE; pe placă nimic (citirea dă oricum aceleași ferestre). Propunerea: `RECENT_513 = 2 × 8 + 4 = 20` |

## Proba-jucărie Q8-COL (rândul 8): cât contează scara pe coloană peste mai puține rânduri
- **Predicția** e în `PREDICTIE-8.md` (scrisă la 13:37, înainte). Programul: `sim-q8-coloane/q8col.py` (scris de noi după regula din `q8_train.rs`; numpy); ieșirea: `sim-q8-coloane/IESIRE.txt`.
- **Ce face:** dW = dYᵀ·X peste 24 × 512 = 12.288 de rânduri, 768 × 768, adunat pe micro-loturi rotunjite la int8 (scară = maximul coloanei / 127, rotunjire la par, ±127), față de produsul exact. 3 semințe.
- **Rezultat (SIMULARE, date aleatoare, nu activări reale):**

| Date | 12 × 2 (Kronos) | 6 × 4 (A2) | 3 × 8 (B) | 3 × 8 față de 6 × 4 |
|---|---|---|---|---|
| Gauss | 1,26 % | 1,20 % | 1,15 % | **−4,8 %** (−4,74 … −4,82) |
| Student, 3 grade (cozi grele) | 7,2 % | 5,7 % | 4,5 % | **−20,8 %** (−20,4 … −21,2) |

- **Față de predicție:** toate trei punctele s-au potrivit (1: 1,15–1,26 % la Gauss; 2: −4,8 % în 3–6 %, −20,8 % în 10–25 %; 3: același ordin de mărime). Pragul de 10 % la Gauss **nu** e atins.
- **Ce înseamnă:** la B, gradientul fiecărui pas e rotunjit ceva mai fin decât la A2, mai ales dacă activările au valori mari rare (cum au de obicei). Efectul probabil e mic, dar e
  **o a doua diferență între B și A2** pe lângă adâncime (12 → 16 straturi) — `B-PORNIRE.md` r. 133-134 spune „singura diferență e forma și împărțirea lotului”: împărțirea aduce și asta.
  Nu se poate despărți de adâncime din perechea B / A2. Pe procesor nu pot spune cât cântărește la pierderea de la capăt (cere activări reale).

## Propunerile
- **P8-a → kronos (prin centru), la citirea perechii B / A2 (S233):** o propoziție lângă verdict: B rotunjește dW peste micro-loturi de 3 ferestre (A2: 6), deci are ceva mai puțin zgomot
  pe 8 biți (Q8-COL: −5 % la Gauss, −21 % la cozi grele, jucărie). Dacă B câștigă la limită, aceasta e o explicație de verificat; pragurile nu se schimbă.
- **P8-b → cyber-gpu (opțional):** dacă vrea să despartă efectul: aceeași probă pe activările reale ale pasului 1 (dY și X citite din proba DP sau din SIMULARE-a lui #513), 6 × 4 față de 3 × 8.
- **P8-c → cyber-universe:** rândul 9 (`RECENT_513` = 20), mărunt; și rândul de reluare al lui B scris în coadă la fel cu rândul lui B (rândul 7).
- Nimic de schimbat în rețetă: rândurile 1–6 sunt la fel ca la Kronos.
