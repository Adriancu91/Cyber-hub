# os-534 — E11 reparat (P6-289) + pașii în fereastra de viteză (P6-288)

- Pornit 30 nov 10:38, `ceas 70`, nucleul os-534 (`86e4f90`). Sursa: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-1053/1108…`, `gpu-jurnal-285/286…`.
- **E11 REPARAT:** primul rând al pornirii (P3p, lot 6, `--date-reale`) a rulat: „RAM contiguă sub 4 GiB … luată la început: 73728 KiB, DA”. Pasul: **108,94 ms = 28 198 simb/s**, aceleași numere ca S141.
- Rândul 2 (martor `dw-lat`, date reale): 109,21 ms = 28 130 simb/s, = S141.
- Rândul 3 (P3p, date reale): 109,09 ms = 28 160 simb/s, = S141; din nou 0 / 10 pași în fereastră.
- Rândul 4 (P3p sintetic, rândul os-532): **E10** (`I6: WPR2 deja ridicat … trebuie pornire rece`, `gpu-jurnal-288.txt`). Rândul `kt tablou pas-513 sub-sarcina` deci nemăsurat.
- Citirile P3p pe date reale de până acum, toate în afara ferestrei: 108,99 / 108,82 / 108,79 / 108,94 / 109,09 → media **108,93 ms**; martorul 109,46 / 109,22 / 109,33 / 109,21 → **109,31**.
- **Descoperire (P6-288): toți cei 10 pași #513 au rulat ÎN AFARA ferestrei de viteză maximă** (`kt pas-513 pasi in fereastra de viteza maxima = 0`, `… in afara … = 10`): rândul cere 600 s la începutul lanțului, dar pașii #513 vin după ~743 s. **Toate recordurile de pas (~109 ms) sunt măsurate fără viteza maximă a plăcii.** Cât s-ar câștiga în fereastră: nemăsurat (la înmulțiri, ieșirea din fereastră a dat de ~9× mai lent în os-521, dar acolo era altă situație — nu extrapolez).
