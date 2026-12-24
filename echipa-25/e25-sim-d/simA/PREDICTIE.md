# SIM-A — Adam-mini față de AdamW — predicția (scrisă 2026-12-24 08:15, ÎNAINTEA oricărei cifre din rulările probei)

Singurele cifre văzute: verificarea optimizatorului (`verifica_adam_mini.txt`: cu toate blocurile „pe element”, AdamMini dă
greutățile lui AdamW până la 1,2e-7 după 20 de pași, la același gradient) și o încercare de cod de 40 de pași (sămânța 9,
nefolosită). Totul e **SIMULARE pe procesor pe mașina comună (PyTorch)**, nu pe oracolul din `gpu-compute`.

## De ce nu pe oracol
Fișa cere oracolul f32 din `gpu-compute` (`Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`, citit la e90974f). Documentația
lui (`crates/gpu-compute/src/train.rs`, capul fișierului) spune că e unealta de verificare a unui pas, cu sumele în f64,
„nu o cale de antrenare pe procesor”; e scris pe elemente, fără înmulțiri de matrice rapide. Socoteala mea (DEDUSĂ, nerulată):
un pas 4 × 256 cu vocabular 16.384 și lot 16 × 128 are ~9e10 operații; pe un fir scalar, zeci de secunde pe pas → 2.000 de
pași × 6 rulări ar lua zile. Deci, cum permite sarcina, **proba e pe mașina comună** și scriu asta și în rezultat.

## Ce rulez
- Mașina comună (`../cod/model.py`), 4 × 256, fereastră 128, **vocabular 16.384** (`aduceA.py`: făcut doar din 6 MB din textul
  de antrenare), lot 16, **2.000 de pași**, rata 1e-3, programul WSD 5 / 70 / 25 % (răcire liniară până la 0,1 × rata),
  tăierea gradientului la 1,0, β 0,9 / 0,95, eps 1e-8, scăderea greutăților 0,1 (aceleași grupe la amândouă).
- Text: Wikipedia în română (CC BY-SA 4.0, scris de oameni), același fișier și același amestec ca la e25-sim-a; **16 MB de
  antrenare** (4,11 mil. simboluri ≈ o trecere la 2.000 × 16 × 128) și **0,5 MB ținuți deoparte** (133 de articole întregi,
  997 de ferestre fixe). Manifestul: `MANIFEST.json`.
- Brațele: **AdamW** (`optimizator` din mașina comună) și **Adam-mini** (`adam_mini.py`, scris de noi): un v pe rând la
  înglobare (pe simbol, legată de ieșire) și la poziții, Q și K un v pe cap, V / proiecția / MLP un v pe neuron de ieșire;
  abaterile și LayerNorm păstrează v pe element (fișa nu le pomenește). v-uri: 7.386.624 → 37.536.
- **3 semințe** (1, 2, 3); la aceeași sămânță ambele brațe pornesc din aceleași greutăți și văd aceleași loturi.
  Ordinea: adamw1 mini1 adamw2 mini2 adamw3 mini3; fiecare ~15–20 min, rezultatul în `rezultate/` + commit.

## Pragul (copiat neschimbat din `e25-cercetas/fise/M-adam-mini.md`)
**Pierderea pe textul ținut deoparte la Adam-mini ≤ AdamW + max(0,005; 2 × zgomotul dintre semințe).**
Cum îl citesc, hotărât acum: pierderea = entropia încrucișată în **nats pe simbol** la pasul 2.000 pe cele 997 de ferestre,
media celor 3 semințe; zgomotul = abaterea standard între semințe (n − 1) la AdamW (linia de bază). Biții pe octet îi scriu doar
informativ. Paza: la AdamW pierderea scade lin, fără salturi; dacă nu, mă opresc și caut greșeala.

## Ce cred că iese
- AdamW: ~5,0–5,8 nats pe simbol la pasul 2.000 (≈ 1,6–1,9 biți pe octet); zgomotul 0,003–0,015.
- Adam-mini: între AdamW − 0,02 și AdamW + 0,05. Riscul principal: înglobarea legată de ieșire, cu un singur v pe simbol,
  la un model mic unde ea e jumătate din greutăți.
- **Verdict prezis: TRECE** cu încredere ~55 %.

## Adaos 1 — 2026-12-24 15:40 (pragul și predicția NU se schimbă)
- Mașina merge acum ~1 pas pe secundă la vocabularul 16.384, deci o rulare durează ~34 min, peste limita de 20 de minute. Am oprit
  prima rulare (adamw1) după 8 minute și am trecut la **2 bucăți de 1.000 de pași** cu starea păstrată local între ele (reluarea
  verificată pe 20 de pași: aceleași cifre, la toate zecimalele). Rulările pornesc de la capăt; bugetul și ordinea rămân.
- Cinstit: din rularea oprită am văzut pierderea AdamW sămânța 1 la pașii 250 și 500 (6,71 și 6,29 nats pe simbol), nimic de la Adam-mini.
