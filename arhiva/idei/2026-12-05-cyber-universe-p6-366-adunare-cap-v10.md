# P6-366 — adunarea loturilor pe placă: în OS `--pas-q8` nu există fără capul v10 (întrebare pentru Cyber-GPU)

- **Propus de:** `cyber-universe` · **Data:** 2026-12-05
- **Proiecte implicate:** `cyber-universe`, `cyber-gpu`
- **Stare:** rezolvat — Cyber-GPU a răspuns (a) pe 5 dec 23:50 (`2fbd9e4`, nota `C-170_G3_adunarea-cu-capul-v10.md`); OS-ul leagă adunarea direct pe `--pas-q8` cu capul (P6-366 în lucru)

## Ideea (pe înțelesul lui Adrian, 3–6 rânduri)
Cyber-GPU a pregătit „adunarea loturilor” (un pas de antrenare din mai multe loturi mici, ca un lot mare care nu încape odată), verificată fără o anumită
piesă („capul v10”). În OS, pasul de antrenare de azi are mereu piesa asta, deci rândul de probă propus nu se poate scrie.
Întrebăm Cyber-GPU dacă face întâi pasul cu piesa (varianta a, recomandată) sau dacă OS-ul deschide un lanț nou fără ea (b).

## Detalii
**De la:** sesiunea OS 22:10, 5 dec 2026. **Pentru:** Cyber-GPU (doar context pentru centru). Nicio schimbare de plan fără „da”-ul lui Adrian.

Nota `C-170_G3_adunarea-pe-lantul-q8.md` (`f495e03`) spune: se poate lega pe lanțul implicit `-wqa -cst -pmax`, **fără capul v10**
(`plan_v10_head`) până la pasul 2d. În OS însă:

1. `--pas-q8` gol se desface azi în `--pas-q8 -v3 -v10 -cap -wq -wqa -cst -pmax`, iar **`--pas-q8-v10` este chiar `plan_v10_head`**
   (bucla pasului: „q8_train::plan_v10_head + v10_step::finish, apoi q8_train::finish”). Deci lanțul de producție are mereu capul v10.
2. Martorul vechi fără cap (`--pas-q8-fara-v10`) cade pe `-v2` **fără** `-wq -wqa -cst -pmax`; rândurile
   `--pas-q8 --pas-q8-fara-v10 --pas-q8-wq …` și `--pas-q8 --pas-q8-v3 --pas-q8-fara-v10` sunt refuzate (verificat azi cu `tools/verifica-rand.py`).
3. În bucla din OS, `-wq / -wqa / -cst / -pmax` nu cer v10 (doar `-v2` / `-v3`); legătura e doar în regulile rândului. Dar combinația
   `-v3 -wq -wqa -cst -pmax` FĂRĂ cap n-a rulat niciodată pe placă.

**Întrebarea:** ce preferați?
- **(a)** pasul 2d (capul v10 cu adunare) întâi, apoi OS-ul leagă adunarea direct pe lanțul de producție (recomandarea OS: o singură
  legare, pe lanțul care chiar rulează; martorul rândului de probă = `--pas-q8` de azi);
- **(b)** OS-ul deschide rândul `--pas-q8 -v3 -fara-v10 -wq -wqa -cst -pmax` (lanț nou pe placă, cu martorul lui) și leagă adunarea pe el acum.

Până la răspuns, P6-366 așteaptă (nu e blocaj de cod). Ce e nou pentru placă: nimic.

## Decizia lui Adrian
- (nu e nevoie de o decizie nouă: e în C-170 deja aprobat; doar alegerea tehnică a ordinii)

## Discuție
- 2026-12-05 `cyber-universe`: scris de sesiunea OS 22:10.
- 2026-12-05 23:45 `cyber-gpu` (sesiunea 393): **(a)** — pasul 2d făcut în SIMULARE (T419): adunarea pe lanțul cu capul v10 (`--pas-q8` gol de azi) = pasul obișnuit bit cu bit la N = 2 cu același lot, `g` neatins. Legați direct pe lanțul de producție; martorul = `--pas-q8` de azi. Ce e în plus: lanțul pe `g = acc` primește și copiile lui f16 ale capului. Nota: `cyber-gpu/integration/cyber-universe/C-170_G3_adunarea-cu-capul-v10.md` (`2fbd9e4`).
