# Runda a patra (1) — Noaptea M-A față de rețeta Kronos (brațul A, datele V1, `cand-801k`)

**e25-revizie-motor · 24 dec 2026, 07:33–07:46 · doar citire de rapoarte și de cod (cloud, fără placă).**
- **Rapoartele (MĂSURAT):** faza pe bucăți `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-0007.txt` (+ `-randuri-513`, `-procesorul-513`),
  faza pe simboluri `ciclu-auto-20261224-0324.txt` (+ cele două), lista întreagă Q-20 `ciclu-20261224-0325.txt`, notele Q-21 `ciclu-20261224-0513.txt`.
  Reperul K-C1: `2026-12-23/ciclu-auto-20261223-0757*.txt`, `ciclu-20261223-1115.txt`, `ciclu-auto-20261223-1114-*.txt`.
- **Codul nopții:** OS `36dee32` (P6-593, scris în rândul „banc antrenare”), Cyber-GPU `f4cc9ec`. **Kronos:** `cyberspace` la `5ffca5d`.
- „Sigur” = citit în raport și urmărit în cod (sau în două rapoarte). „Probabil” = citit o dată sau dedus. Socotelile: Python, scrise aici.

## Pe scurt
1. **Rețeta e respectată** la tot ce se vede în rânduri: rata (forma, cifrele, vârful, răcirea la ~0), trecerea bucăți → simboluri după ceas,
   oprirea la buget, **tăierea la 1,000** pe media celor 4 micro-loturi, AdamW gol la start, m / v / contorul continuate în faza a doua. Sigur.
2. **O abatere de mărime, nu de regulă (D1, sigur):** pasul 1 al fiecărei rulări durează **68,3 s** (faza 1) și **72,3 s** (faza 2), iar ceasul
   rețetei e deja pornit. Încălzirea pierde 7,5 % din rampa ei (rata sare din 0 la 4,50e-5 la pasul 2), iar bugetul pierde ~141 s ≈ **~990 de pași** pe noapte.
3. **De ce 116.964 și nu 117.204 (−240):** faza 1 **−259** (pașii mai lungi în medie cu 0,33 ms, deși mediana e aceeași), faza 2 **+19**
   (pașii mai scurți cu 0,26 ms, pasul de pornire cu 5 s mai lung). Nu e o schimbare de cod: aceeași mediană, același cod de pas. Sigur (cifrele).
4. **F1 din runda a treia se schimbă:** pachetul S225 are alt `ferestre.bin`. A a consumat ferestrele 0 … 2.807.135; dintre ele, probabil
   **~59 %** sunt aceleași ferestre, la aceeași poziție, ca la K-C1 (adică văzute a doua / a treia oară), iar **~41 % sunt noi** (V1).
5. **A față de K-C1 diferă prin DOUĂ lucruri, nu unul:** K1 (tăierea) **și** datele V1. Pierderile și notele A − K-C1 nu se pot pune pe seama
   unuia singur. Comparația A / B (regula S222) nu e atinsă: B ia aceleași ferestre S225.

## 1. Rata pe pași: încălzirea, palierul, răcirea
Rata din raport e cea a fiecărui pas; din ea am scos ceasul rețetei (încălzire: t = r / 6e-4 × 912; răcire: t = 18.240 − r / 6e-4 × 4.560).

| Ce | Brațul A (MĂSURAT) | K-C1 | Rețeta Kronos | La fel? |
|---|---|---|---|---|
| Rețeta (din `reteta.json`) | vârf 6e-4, încălzire 912 s, răcire 4.560 s, buget 18.240 s, bucăți 7.296 s (`0007` r. 288–289) | aceleași | `model_trepte.py:153-161`, `laborator_date.py:309, 338-341, 353` | la fel, sigur |
| Pasul 1 | rata 0 (`0007` r. 340) | 0 | t = 0 → rata 0 (aceeași formulă) | la fel |
| Pasul 2 | rata **4,498e-5** ⇒ ceasul 68,37 s (`0007` r. 344) | 4,568e-5 ⇒ 69,43 s | ceasul = timpul de la începutul buclei | **regula la fel, mărimea diferită (D1)** |
| Pașii 3 … 9.000 | ceasul crește cu 91–98 ms pe pas (media pasului) | la fel | la fel | la fel |
| Vârful atins | pasul **9.008** (`0007` r. 2210) | pasul 9.060 | după 912 s | la fel (o dă ceasul) |
| Faza 2, primul pas | 77.165, rata 6e-4, ceasul reluat la 7.296,8 s; „m, v, pasul AdamW și ceasul merg mai departe” (`0324` r. 342, 2103) | 77.424, la fel | o singură buclă, nimic oprit | la fel (efectul) |
| Începutul răcirii | ceasul 13.680 s ≈ pasul **~100.275** (CALCUL din pasul 102.000: r = 5,380e-4 ⇒ 14.151,1 s, la 273,1 ms pe pas) | ~100.525 | ultimele 4.560 s | la fel |
| Răcirea, pe pași | ~16.690 de pași, ceasul crește cu 273,1–273,4 ms pe pas (pașii 102.000 … 116.000) | la fel | la fel | la fel |
| Ultimul pas | 116.964, rata **1,21e-8** (`0324` r. 2103) | 117.204, 1,61e-8 | → 0 | la fel |
| Oprirea | „înaintea unui pas, oprire când ceasul ≥ bugetul”: după 116.964, ceasul 18.240,7 s (`0324` r. 2102) | 18.240,6 s | `laborator_date.py:338-340` | la fel, sigur |
| Punctele de control | 20 + 11 puncte, **974 s + 565 s scoși din ceas** (`0007` r. 2211, `0324` r. 2104) | 980 s + 573 s | Kronos nu salvează în buget (`gpu_i14.rs:18010-18014` la `36dee32`) | la fel (ales așa) |

**D1 — pasul de pornire în ceas (sigur în cod, MĂSURAT în cifre).** Ceasul pornește la pregătirea pasului 1 (`gpu_i14.rs:18054-18059` la `36dee32`;
`18346-18355` pe `main`). Pasul 1 stă apoi **68.319.313 µs** în „părțile lui trimise aici” (faza 1) și **72.322.486 µs** (faza 2), față de ~0,09 s / 0,27 s
cât durează un pas obișnuit (`0007-procesorul-513`, `0324-procesorul-513`, rândul „procesorul în pasul 1”). Probabil sunt lucrurile de o singură dată
ale pasului 1 (tabelele scrise o dată, QMD-urile de pornire, alegerile verificate; `gpu_i14.rs:17940-18004` la `36dee32`); arena urcă în 212 ms, deci nu ea.
- **La Kronos** regula e aceeași (`start = perf_counter()` înaintea buclei, `laborator_date.py:311, 338`): și acolo pasul 1 intră în ceas. Diferă
  mărimea (n-am găsit scris cât durează pasul 1 în Windows) și faptul că la Kronos e **o singură** pornire, nu două (faza a doua din OS e o rulare nouă).
- **Efectul (CALCUL):** încălzirea sare 68,4 s din 912 (7,5 %): rampa are ~9.008 pași în loc de ~9.740. Bugetul: 68,3 s ≈ 729 de pași pe bucăți
  (la 93,667 ms) + 72,3 s ≈ 265 de pași pe simboluri (la 273,148 ms) = **~994 de pași ≈ 0,85 % din noapte** fără învățare.
  La fel a fost și la K-C1 (69,4 s + 67,3 s), deci A și K-C1 sunt comparabile între ele; B va avea pornirea lui (alt număr de straturi).
- **Propunerea (hotărăște Kronos, apoi OS):** fie ceasul pornește după ce pasul 1 a plecat (sau timpul pornirii se scoate ca la punctele de control,
  `clock_paused_us`), în ambele rulări; fie se lasă așa și se scrie în pre-înregistrare („pasul 1 al fiecărei faze, ~70 s, intră în buget”).
  Dacă se schimbă, se schimbă la A și la B deodată, altfel A / B nu mai sunt la fel.

## 2. Tăierea normei (K1)
- Raportul: „tăierea normei la **1,000** pe media celor 4 micro-loturi (Cyber-GPU clip_threshold; Kronos: 1,0); check_clip: DA (2 lansări de normă)”
  (`0007` r. 2237, `0324` r. 2119). Verdictul R-K1a al Cyber-GPU (`docs/C-210_K1_VERDICT_M-A.md`): DA. **Sigur.**
- **Cât a tăiat de fapt (nou, MĂSURAT, din seria `pas-lung`, un pas din 100, fără pașii 1–10):**

| Rularea | Pragul | Pași cu norma peste prag | Mediana normei | Cea mai mare |
|---|---|---|---|---|
| K-C1 faza 1 (`0757-randuri`) | 0,5 | **31,5 %** (din 775) | 0,488 | 1,088 |
| A faza 1 (`0007-randuri`) | 1,0 | **0,1 %** (din 772) | 0,516 | 1,090 |
| K-C1 faza 2 (`1114-randuri`) | 0,5 | 0,8 % (din 399) | 0,389 | 0,598 |
| A faza 2 (`0324-randuri`) | 1,0 | 0 % (din 399) | 0,442 | 0,660 |

  Deci K1 a contat mai ales în faza pe bucăți: la K-C1 aproape o treime din pași erau tăiați, la A practic niciunul (în afară de pașii 1–5,
  cu norme 2,7–6,8). Probabil norma din raport e cea a mediei, înainte de tăiere (cum spune nota Cyber-GPU pentru N = 2).

## 3. Ferestrele și bucățile consumate
- **Pachetul:** `S225_A_v1_t304`, `SHA256SUMS` `6d28bd4b…` (`0325` r. 25) = cel scris de executant în `plan/coada.md` S225; `ferestre.bin`
  36.720.108 o, „SHA-256 bun” (r. 28); `start_f32.kgr` `cf929935…` = K-C1 (`0007` r. 291). Șirul: 28 de bucăți (1 lângă pachet, 27 din
  `/disk/antrenare/date`), 1.350.104.642 de simboluri, `sha256_tot 79ee50f0…`, verificate (`0007` r. 293). Sigur.
- **Grupele din `ferestre.bin`** (`0324` r. 2150, față de `1115` la K-C1): `en` 1.506.361 → **0**; `ro_alt` 143.871 → 44.033; `cod` 642.240 → 592.610;
  wiki / web / cărți +756.974 / +708.519 / +190.336. Suma mutată = **1.655.829 = 40,58 %**, exact cât a scris executantul. Sigur.
- **Faza 1:** pașii 1 … 77.164 × 24 = ferestrele **0 … 1.851.935**, fiecare de 516 simboluri (`0007` r. 290). **Faza 2:** de la `inceput[1851936]`
  (`0324` r. 342) până la 116.964 × 24 − 1 = **2.807.135**, ferestre de 513. Total **2.807.136 din 4.080.000 (68,8 %)**; 1.272.864 (= 53.036 de pași) nefolosite.
- **F1 corectat:** în runda a treia scriam că A vede aceleași ferestre ca K-C1 (pachetul S224 avea același `ferestre.bin`). Cu S225 nu mai e așa:
  2.424.171 de ferestre (59,4 %) sunt „S218 la poziție și grupă” (`plan/coada.md` S225). Dacă cele înlocuite sunt răspândite peste tot șirul
  (probabil, scoaterea e pe surse, nu pe poziții), ~1,67 milioane din ferestrele lui A sunt cele ale lui K-C1, în aceeași ordine. Restul de ~41 % sunt noi.

## 4. Viteza și puterea, din rânduri
| | A faza 1 | K-C1 faza 1 | A faza 2 | K-C1 faza 2 |
|---|---|---|---|---|
| Pasul, mediana | **92,637 ms** | 92,616 ms | **273,149 ms** | 273,425 ms |
| Pasul, media (= timpul real) | **93,667 ms** | 93,341 ms | **273,148 ms** | 273,403 ms |
| Cel mai lung | 240,6 ms | 248,4 ms | 393,5 ms | 359,5 ms |
| Simboluri / s (mediana) | 132.646 | 132.676 | **44.986** | 44.941 |
| Pasul 1 (pornirea) | 68,32 s | 69,38 s | 72,32 s | 67,35 s |
| Pași | 77.164 | 77.423 | 39.800 | 39.781 |
| Puterea plăcii (mediana / cea mai mare) | 259 / 261 W din 290 | 260 / 262 W | **282 / 284 W** | 280 / 282 W |
| Ceasul nucleului (mediana) | 1.950 MHz | 1.950 | **1.920** | 1.920 |
| Motivele încetinirii | 0 (niciunul) | 4 (plafonul de putere, cel puțin o dată) | **4 = plafonul de putere** (în majoritatea citirilor) | 4 |
| Temperatura cea mai mare | 66 °C | 67 | 68 | 68 |

- **De ce −240 de pași (CALCUL):** faza 1: 77.163 × (93,667 − 93,341) ms ≈ 25,2 s ≈ 269 de pași mai puțin, pasul 1 cu 1,1 s mai scurt ≈ +11 → **−258**
  (măsurat −259). Faza 2: 39.799 × 0,255 ms ≈ 10,1 s ≈ +37, pasul de pornire cu 5,0 s mai lung ≈ −18 → **+19** (măsurat +19). Mediana e aceeași:
  diferența vine din coada pașilor mai lungi (media − mediana: 1,03 ms la A, 0,73 ms la K-C1). Cauza cozii nu se vede în rânduri (citirea loturilor
  a fost chiar mai rapidă la A: 9.953 µs față de 10.148 µs pe lot). Nu e o diferență de cod.
- **Puterea:** faza pe bucăți merge sub plafon (259 W, 1.950 MHz, fără încetinire); faza pe simboluri stă **în plafonul de putere** (282 W din 290,
  ceasul coboară la 1.920 MHz). Deci faza 2 e mărginită de putere, nu de temperatură (68 °C, departe de 85). Probabil.
- **Timpul de perete:** Q-20 a luat 20.452 s pentru un buget de 18.240 s (+12 %): punctele de control 1.539 s (31 × ~49 s, din care recitirea ~15,7 s),
  pornirile lanțului ~490 s, copierea pachetului 96 s. Punctele nu iau pași (sunt scoase din ceas), doar timp de dimineață.

## 5. Notele OS ale lui A (doar ca informație; notele oficiale le dă Kronos în Windows, S228)
`ciclu-20261224-0513.txt` r. 11 (Q-21, 6.148 s): română **1,144051** · examen_bpb **1,509128** · cod 0,884885 · numere 0,482244 · fabule **0,844168**.
K-C1 (`2026-12-23/ciclu-20261223-1303.txt`, `cand-801d`): 1,239636 · 0,417149 · 0,877144 · 0,483047 · 0,099995. Paza (română ≤ 1,2601): trece.
Mișcările mari (examen_bpb, fabule) merg în direcția scoaterii TinyStories / `fabule_ro` (probabil); **nu le judec**: cu două schimbări deodată (D2),
nicio notă A − K-C1 nu se poate pune pe seama lui K1 sau a datelor. Verdictul vine de la A / B (S222), al lui Kronos.

## 6. Abateri și mărunțișuri
| # | Ce | Unde (rândul) | Cât de sigur | Efectul | Propunerea |
|---|---|---|---|---|---|
| D1 | pasul 1 al fiecărei rulări (~68–72 s) intră în ceasul rețetei | `0007` r. 344, `0007-procesorul-513` „pasul 1”; cod `gpu_i14.rs:18054-18059` (`36dee32`) | sigur | −7,5 % din rampa încălzirii; ~994 de pași mai puțin pe noapte | ceasul de după pasul 1, sau scris în pre-înregistrare; la A și B deodată |
| D2 | A schimbă față de K-C1 și tăierea, și datele | `0324` r. 2150 față de `1115`; `ANTRENARI_OS.md` M-A „un singur lucru nou” | sigur | A − K-C1 nu are o singură cauză | de scris în citirea lui A (Kronos) |
| D3 | F1 corectat: ~59 % din ferestre la fel ca la K-C1, ~41 % noi | § 3 | proporția: probabil | mai puțină repetiție decât credeam | — |
| M1 | texte vechi în antet: „AdamW lr 1e-3” (r. 293), „restul rețetei NU e încă al lui Kronos (P6-435 b-e)” (r. 288), „date sintetice” în semnătură (r. 331) | `0007` | sigur | niciunul (doar înșelător la citire) | OS: textele aduse la zi |
| M2 | punctul final are „ceasul rulării 18.258 s”, rularea spune 18.240,7 s (la K-C1: 18.259 / 18.240,6); la capătul fazei 1 diferența e 0,4 s | `0325` r. 2144; `gpu_i14.rs:19553` (`run_secs()` luat la scrierea punctului) | probabil | niciunul (punctul e „terminat”, nu se mai reia) | — |

## Ce e în regulă (verificat în rânduri)
Pachetul și sumele, startul (doar greutățile; m = v = 0, „pornesc de la pasul 1”), K1 la 1,000, trecerea după 7.296 s, faza 2 din punctul fazei 1,
oprirea la buget, toate pierderile și normele finite, 98.032.128 de greutăți finite la capăt, modelul scos (`98c154eb…`) și copiat pe stick cu aceeași sumă.
