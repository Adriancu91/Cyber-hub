# MASURA — cât costă citirea de la pornire (e25-economie-citire, pasul 1)

Făcută de `masura.py` pe hub `31ba3f38`, 2026-12-28 19:38 (ora României). **Citire de fișiere, nu rulare pe placă.** Simboluri ≈ octeți / 3 (regula din sarcină).

**Două feluri de pornire:** „pe larg” = lista din `REGULI.md` §4 p. 5 (poșta, regulile, „În vigoare acum”, resursele, comenzile ei, coada / sarcina, stările tuturor celorlalți); „cu fișa” = `centru/unelte/fisa.py <ID>` + `CLAUDE.md` al proiectului. Regula de azi cere fișa; „pe larg” e ce se plătește când fișa dă eroare sau sesiunea citește tot.

| sesiunea | porniri / zi | pe larg: octeți | pe larg: simboluri | pe larg × zi (simboluri) | cu fișa: octeți | cu fișa × zi (simboluri) |
|---|---:|---:|---:|---:|---:|---:|
| laborator-tuf | 24 | 361.733 | 120.577 | 2.893.848 | 20.622 | 164.976 |
| cyber-universe | 24 | 285.594 | 95.198 | 2.284.752 | 34.495 | 275.952 |
| cyber-gpu | 12 | 251.384 | 83.794 | 1.005.528 | 16.099 | 64.392 |
| kronos | 12 | 250.803 | 83.601 | 1.003.212 | 17.223 | 68.892 |
| e25-revizie-motor | 8 | 226.784 | 75.594 | 604.752 | 17.675 | 47.128 |
| e25-revizie-os | 8 | 218.586 | 72.862 | 582.896 | 17.344 | 46.248 |
| biblioteca | 6 | 247.847 | 82.615 | 495.690 | 35.841 | 71.682 |
| examene | 4 | 209.193 | 69.731 | 278.924 | 33.510 | 44.680 |
| telecomanda | 4 | 208.983 | 69.661 | 278.644 | 25.467 | 33.956 |
| navigator | 4 | 184.100 | 61.366 | 245.464 | 35.035 | 46.712 |
| centrul | 11 | 49.964 | 16.654 | 183.194 | 49.964 | 183.194 |
| suita-os | 3 | 172.747 | 57.582 | 172.746 | 27.740 | 27.738 |
| **TOTAL pe zi** | 120 | | | **10.029.650** | | **1.075.550** |

**Cum se citește tabelul:** e plafonul — socotește că fiecare pornire din orar are treabă. O pornire oprită de poarta `am_treaba.py` („NIMIC”) nu citește nimic din acestea. Pornirile pe zi vin din orarul scris în `centru/PREDARE.md` (25 dec 11:04); la Laborator și la centru sunt „probabil”, nu „sigur” (nu au orar fix scris).

**Ce nu e măsurat aici:** textul de pornire al fiecărei sesiuni (stă în programarea ei, nu în hub); `CLAUDE.md` din `cyber-gpu` (nu l-am găsit pe ramura clonată); ce citește fiecare sesiune din depozitul ei de cod; `posta/centru.md` (158.633 octeți — dacă centrul o citește întreagă, e cel mai scump fișier din hub; probabil citește doar necititele, prin `centru/unelte/posta`).

## Fișierele mari din hub (octeți · simboluri)

- `DECIZII.md`: 134.557 · 44.852
- `COMENZI.md`: 119.671 · 39.890
- `biblioteca/COADA.md`: 53.817 · 17.939
- `placa/COADA.md`: 38.525 · 12.841
- `centru/PREDARE.md`: 26.284 · 8.761
- `REGULI.md`: 17.127 · 5.709
- `PLAN-OS.md`: 16.432 · 5.477
- `posta/centru.md`: 158.633 · 52.877
- `posta/laborator-tuf.md`: 69.799 · 23.266

## Pe fișiere, pentru fiecare sesiune (pornirea „pe larg”; octeți · simboluri)

**cyber-universe** — `stare/* (celelalte 29)` 104.287 · 34.762; `COMENZI.md (comenzile ei)` 101.974 · 33.991; `stare/cyber-universe.md` 24.790 · 8.263; `REGULI.md` 17.127 · 5.709; `PLAN-OS.md` 16.432 · 5.477; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `CLAUDE.md din depozitul proiectului` 6.614 · 2.204; `RESURSE.md` 4.373 · 1.457; `posta/grup.md` 1.722 · 574; `posta/cyber-universe.md` 1.249 · 416; `in-lucru/cyber-universe.md` 228 · 76.

**laborator-tuf** — `stare/* (celelalte 29)` 123.509 · 41.169; `COMENZI.md (comenzile ei)` 79.915 · 26.638; `posta/laborator-tuf.md` 69.799 · 23.266; `laborator-tuf/COADA-UNELTE.md` 52.858 · 17.619; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `stare/laborator-tuf.md` 5.568 · 1.856; `RESURSE.md` 4.373 · 1.457; `posta/grup.md` 1.722 · 574; `in-lucru/laborator-tuf.md` 64 · 21.

**cyber-gpu** — `stare/* (celelalte 29)` 111.055 · 37.018; `COMENZI.md (comenzile ei)` 92.048 · 30.682; `stare/cyber-gpu.md` 18.022 · 6.007; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `RESURSE.md` 4.373 · 1.457; `posta/grup.md` 1.722 · 574; `in-lucru/cyber-gpu.md` 239 · 79.

**kronos** — `stare/* (celelalte 29)` 126.300 · 42.100; `COMENZI.md (comenzile ei)` 88.078 · 29.359; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `RESURSE.md` 4.373 · 1.457; `CLAUDE.md din depozitul proiectului` 3.628 · 1.209; `stare/kronos.md` 2.777 · 925; `posta/grup.md` 1.722 · 574.

**e25-revizie-os** — `stare/* (celelalte 29)` 126.640 · 42.213; `echipa-25/e25-revizie-os/SARCINA.md` 29.544 · 9.848; `COMENZI.md (comenzile ei)` 24.218 · 8.072; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `echipa-25/REGULI.md` 5.580 · 1.860; `RESURSE.md` 4.373 · 1.457; `stare/e25-revizie-os.md` 2.437 · 812; `posta/grup.md` 1.722 · 574; `in-lucru/e25-revizie-os.md` 147 · 49.

**e25-revizie-motor** — `stare/* (celelalte 29)` 125.886 · 41.962; `echipa-25/e25-revizie-motor/SARCINA.md` 37.753 · 12.584; `COMENZI.md (comenzile ei)` 24.218 · 8.072; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `echipa-25/REGULI.md` 5.580 · 1.860; `RESURSE.md` 4.373 · 1.457; `stare/e25-revizie-motor.md` 3.191 · 1.063; `posta/grup.md` 1.722 · 574; `in-lucru/e25-revizie-motor.md` 136 · 45.

**biblioteca** — `stare/* (celelalte 29)` 126.339 · 42.113; `biblioteca/COADA.md` 53.817 · 17.939; `COMENZI.md (comenzile ei)` 18.650 · 6.216; `REGULI.md` 17.127 · 5.709; `biblioteca/CLAUDE.md` 10.767 · 3.589; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `biblioteca/PLAN.md` 5.289 · 1.763; `RESURSE.md` 4.373 · 1.457; `stare/biblioteca.md` 2.738 · 912; `posta/grup.md` 1.722 · 574; `in-lucru/biblioteca.md` 227 · 75.

**navigator** — `stare/* (celelalte 29)` 124.651 · 41.550; `REGULI.md` 17.127 · 5.709; `COMENZI.md (comenzile ei)` 14.031 · 4.677; `navigator/CLAUDE.md` 8.272 · 2.757; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `stare/navigator.md` 4.426 · 1.475; `RESURSE.md` 4.373 · 1.457; `navigator/COADA.md` 2.516 · 838; `posta/grup.md` 1.722 · 574; `in-lucru/navigator.md` 184 · 61.

**examene** — `stare/* (celelalte 29)` 125.665 · 41.888; `COMENZI.md (comenzile ei)` 23.474 · 7.824; `examene/COADA.md` 21.685 · 7.228; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `examene/CLAUDE.md` 4.757 · 1.585; `RESURSE.md` 4.373 · 1.457; `stare/examene.md` 3.412 · 1.137; `posta/grup.md` 1.722 · 574; `in-lucru/examene.md` 180 · 60.

**telecomanda** — `stare/* (celelalte 29)` 125.727 · 41.909; `telecomanda/COADA.md` 22.074 · 7.358; `COMENZI.md (comenzile ei)` 18.094 · 6.031; `REGULI.md` 17.127 · 5.709; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `telecomanda/PLAN.md` 5.396 · 1.798; `RESURSE.md` 4.373 · 1.457; `telecomanda/CLAUDE.md` 4.143 · 1.381; `stare/telecomanda.md` 3.350 · 1.116; `posta/grup.md` 1.722 · 574; `in-lucru/telecomanda.md` 179 · 59.

**suita-os** — `stare/* (celelalte 29)` 126.323 · 42.107; `REGULI.md` 17.127 · 5.709; `COMENZI.md (comenzile ei)` 8.967 · 2.989; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `RESURSE.md` 4.373 · 1.457; `suita-os/CLAUDE.md` 3.693 · 1.231; `stare/suita-os.md` 2.754 · 918; `posta/grup.md` 1.722 · 574; `suita-os/COADA.md` 864 · 288; `in-lucru/suita-os.md` 126 · 42.

**centrul** — `centru/PREDARE.md` 26.284 · 8.761; `ieșirea `centru/unelte/stare`` 14.770 · 4.923; `DECIZII.md (În vigoare acum)` 6.798 · 2.266; `ACUM.md` 2.112 · 704.
