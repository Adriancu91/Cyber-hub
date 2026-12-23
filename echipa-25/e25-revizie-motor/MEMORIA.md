# Pasul 4 — Memoria plăcii la 12 × 768 (forma lui Kronos 6 × 4) și ce s-ar putea muta sau micșora

**e25-revizie-motor · 23 dec 2026.** Cifrele MĂSURATE sunt din `rezultate/os-automat/2026-12-23/ciclu-auto-20261223-1114.txt`
(rândurile 298, 302, 334, 336, 341, 345) și din `docs/C-198_1.4_LOT6_ADUNARE4.md` (Cyber-GPU, tabelul de la §2).

## 1. Ce ocupă placa azi (8 GiB = 8 192 MiB)

| Ce | MiB | Eticheta |
|---|---|---|
| Ce nu vede OS-ul (firmware, rezervat) | ~718 | CALCUL: 8 192 − 7 474 liberi înaintea arenei |
| **Arena** (o bucată, urcată o dată) | **5 064** | MĂSURAT |
| … greutățile w (f32) | 374 | CALCUL: 98 032 128 × 4 B |
| … gradientul g | 374 | CALCUL |
| … m și v ale AdamW | 747 | MĂSURAT (urcate din punct: 747 MiB) |
| … `acc` al adunării | 373 | MĂSURAT |
| … activările lotului și restul planului (6 ferestre × 512) | ~3 193 | CALCUL: 4 689 − 4 × 374 (~532 MiB pe fereastră) |
| Zona lansărilor | ~3 | MĂSURAT (2 956 KiB) |
| **Zonele lanțului G** (7 zone) | **372,5** | MĂSURAT (381 392 KiB) |
| … zona pe 8 biți (din care copiile int8 ale greutăților 162) | 181 | MĂSURAT |
| … dY f16 al capului | 96 | MĂSURAT |
| … restul (copii f16 v10, `-wq`, `-wqa`, `-cst`, `-pmax`) | ~95 | CALCUL |
| **3 copii ale zonelor pentru lanțurile A** | **1 117** | CALCUL: 3 × 372,5 |
| **Liber după toate** | **~907** | CALCUL: 2 024 (MĂSURAT înaintea copiilor) − 1 117 |
| … din care rezerva ținută de OS | 256 | MĂSURAT (regula din DECIZII 25 nov) |

Pe scurt: **activările (~3,2 GiB) și copiile zonelor lanțului (~1,1 GiB)** sunt cele mai mari bucăți. Starea modelului
(w, g, m, v, acc) are ~1,9 GiB.

## 2. Ce s-ar putea muta sau micșora (în ordinea câștigului pe risc)

| # | Ce | Câștig | Costul în viteză | Risc | Stare |
|---|---|---|---|---|---|
| a | **Zonele comune** (un singur set pentru cele 4 lanțuri) | **−1 117 MiB** | ~+2 ms (copia `acc = g`) | mic, dar vezi K4 | gata la Cyber-GPU (C-205), așteaptă legarea în OS |
| b | **v în RAM** (forma V din M-1) | −374 MiB | ~82 % din viteză (DEDUS Cyber-GPU) | mic (aceiași biți) | gata la Cyber-GPU, proba M-1 |
| c | **m și v în RAM** (forma MV) | −747 MiB | ~69 % (DEDUS) → pică M-1b | mic | la fel |
| d | **Fără `g` separat**: adunarea în coada produselor (locul 5 din `VITEZA.md`) | −374 MiB | **câștig** ~−1,6 % | mediu | idee |
| e | Activările păstrate pentru drumul înapoi în f16, nu în f32 (unde cititorii rotunjesc oricum la 8 biți) | ~−0,8…−1,5 GiB (DEDUS) | mic sau câștig | mediu (biți schimbați) | idee, cere oracolul Q3 |
| f | GELU și LayerNorm recalculate înapoi, nu păstrate | ~−0,5…−1 GiB (DEDUS) | +2…+5 % | mediu | idee |
| g | Capul pe 2 felii de simboluri (dY f16 96 → 48 MiB) | −48 MiB | ~0 | mic | idee mică |

Copiile int8 ale greutăților (162 MiB) nu se pot scoate. Locul 4 din `VITEZA.md` nu câștigă memorie, ci timp, după (a).

## 3. Legătura cu proba M-1 (`studiu/2026-12-23_programul-x10/PROBE-1.md`)

- M-1 întreabă dacă încape un model de ≥ 196 M greutăți, cu ≥ 300 MiB liberi (M-1c), la ≥ 75 % din viteză (M-1b).
  Cyber-GPU a socotit 26 × 768 în forma 3 × 8 cu V: **+523 MiB** (DEDUS). Cu MV: +1 226 MiB, dar viteza ~69 % pică M-1b.
- **Ce adăugăm noi:**
  1. **(a) e condiția de bază, nu un bonus:** fără zonele comune, 3 × 8 ar avea 7 copii ale zonelor lanțului. Socoteala lui
     Cyber-GPU pentru 26 × 768 presupune deja zonele comune (C-205). Deci **K4** (copia `acc = g`) e pe drumul probei M-1 și al
     probei DP. Paza: gradientul pasului 1 = suma oracolului pe toate micro-loturile, nu doar pierderea.
  2. **(d) ar putea înlocui (b) la M-1:** −374 MiB ca forma V, dar cu câștig de viteză în loc de pierdere. Nu e gata. Rămâne
     varianta pentru o probă M-2, nu pentru M-1 (pragurile M-1 nu se schimbă).
  3. **K1 contează la M-1:** forma 3 × 8 trece prin același rând `gpu_i14.rs:17856` (probabil), deci tăierea ar fi la 0,25 din
     norma mediei. M-1a compară două rulări cu aceeași tăiere, deci nu e afectată. Dar M-1c („pierderea în scădere” la 26 × 768,
     3 × 8) și comparația 6 × 4 cu 3 × 8 din proba DP ar avea **altă rețetă** decât Kronos. Ar fi bine ca K1 să fie corectat
     înaintea probelor.
- **Predicția noastră** (scrisă înaintea oricărei cifre a probei, doar pentru jurnalul nostru): cu (a) + (b), la 12 × 768 6 × 4
  rămân ~2,3 GiB liberi (CALCUL: 907 + 1 117 + 374 = 2 398 MiB; copia `acc = g` nu cere loc nou).
