# Predicția pentru runda a cincea (2): memoria lui 16 × 768 din probele de azi (M-1, M-2, V4 pe `cand-801n`)

**e25-revizie-motor · scrisă 24 dec 2026, 10:40, ÎNAINTE de orice cifră a probelor Q-23 / Q-24 / Q-25** (Q-23 pornit 10:29; niciun raport în hub la 10:39).
Pragurile de mai jos nu se schimbă după ce apar cifrele (`REGULI.md` Echipa 25 §3). Totul e socoteală pe procesor sau citire de raport.

## Pe ce se sprijină
- **Măsurat la A (faza 2, 12 × 768, lot 6 × 512, 4 micro-loturi, fără zonele comune; `ciclu-auto-20261224-0324.txt`):** VRAM liber 7.474 MiB înaintea arenei (r. 298);
  „VRAM liber inainte 2397 MiB” la zona pe 8 biți (r. 334); „VRAM liber inainte 2024 MiB” înaintea celor 3 copii ale zonelor lanțului, 381.392 KiB fiecare (r. 341).
  Deci după copii rămân ≈ 2.024 − 3 × 372,45 ≈ **907 MiB** (DEDUS din rânduri; raportul nu scrie un rând „după”). Folosit ≈ 7.474 − 907 = **6.567 MiB**.
- **CALCUL Cyber-GPU pentru aceeași formă** (rulat de mine, doar pe procesor, `model_mare::budget(arch(12), 6, 4, false)` la `ec9ead9`, test de unică folosință, nescris în niciun depozit):
  arena 4.689 + `acc` 374 + zonele 367 + 3 × 372 = **6.547 MiB**. Față de cel dedus din rânduri: CALCUL mai mic cu **~20 MiB (0,3 %)**.
  La 16 × 768 (aceeași funcție): 6 × 4 fără zonele comune 8.309, cu zonele comune 6.915, 3 × 8 cu zonele comune 4.793 MiB (= tabelul din `raspuns_C-210_nota0744_B16.md` § 3, la 1 MiB).
- Observație de cod (sigur, citit de două ori): în OS „arena” scrisă în raport **cuprinde deja** `acc` și zonele micro-lotului 0 (`gpu_i14.rs:15975-15983`, „the arena also holds `acc`”),
  iar în `model_mare::budget` `arena` = `Plan::bytes()` și `acc` se adună separat (`model_mare.rs:213-216`). Faptul că ambele dau 4.689 la 12 × 768 îl las ca întrebare
  (probabil planul OS-ului cu pasul pe 8 biți e mai mic decât `Plan::new_tiles3` cu exact cât ocupă `acc` + zonele; nu am urmărit). Totalul e cel care contează și se potrivește (−20 MiB).

## Ce prezic (P1–P6)
| # | Ce se citește | Predicția | Încrederea |
|---|---|---|---|
| P1 | liberul înaintea arenei azi, în fiecare probă (M-1, M-2, V4) | între 7.350 și 7.480 MiB (ca 23 dec 18:35: 7.372, la A: 7.474) | 85 % |
| P2 | V4 rândul M (12 × 768, 6 × 4, fără zone comune): „VRAM liber inainte” la zona pe 8 biți și la adunare | liberul − 5.077 ± 40 și liberul − 5.450 ± 40 MiB (ca la A) | 80 % |
| P3 | V4 rândurile Z și O: copiile zonelor nu se mai fac | „copii ale zonelor NU se mai fac (≈ 1.117 MiB = 3 × 372 …)”; deci la Z liberul de după ≈ liberul − 5.450 ± 40 | 80 % |
| P4 | abaterea totalului MĂSURAT/DEDUS față de CALCUL, la 12 × 768 6 × 4 (M și Z) | CALCUL mai mic cu 0 … 60 MiB (sub 1 %) | 75 % |
| P5 | 16 × 768 cu zonele comune la 6 × 4, cu liberul de azi și abaterea P4 dusă la 16 / 12 | rămâne **LA LIMITĂ** (marja 100 … 350 MiB), nu trece în ÎNCAPE | 75 % |
| P6 | 16 × 768 la 3 × 8 cu zonele comune | ÎNCAPE cu marjă > 2.000 MiB | 90 % |
| P7 | M-1: 26 × 768 la 3 × 8, starea pe placă | „NU INCAPE”, lipsesc 150 … 400 MiB (OS: ~282) | 70 % |
| P8 | M-2: 26 × 768 la 3 × 8, starea pe placă, P comun | „INCAPE”, +400 … +800 MiB (OS: ~618) | 65 % |

„P comun” și „fără `acc`” la 16 × 768: doar CALCUL (nu sunt în bucla nopții); M-2 dă cifra măsurată doar la 12 × 768 (un P pe strat față de P comun) și la 26 × 768.
