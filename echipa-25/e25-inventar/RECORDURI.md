# RECORDURILE MĂSURATE — la 28 dec 2026 (sesiunea `e25-inventar`, pentru centru)

Doar cifre **MĂSURATE pe placă** (sau în rulări, la Navigator), fiecare cu fișierul din care am luat-o. Nimic măsurat de mine: doar citire. Ce e depășit de un record mai nou stă **pe același rând**, în coloana „Înainte”. „Fără dovadă găsită” = n-am găsit raportul în ce am citit. Recordul oficial de viteză se declară doar în `placa/record.json` (`stare/cyber-gpu.md`); restul rândurilor sunt „cea mai bună cifră măsurată găsită”, nu declarații.

## 1. Viteza
| Ce | Recordul | Data, versiunea | Înainte (depășit) | Dovada |
|---|---|---|---|---|
| **Viteza oficială** (lot 9 × 512, date sintetice) | **46.016 simboluri / s = 117,6 % din Windows**; 100,138 ms pe pas | 7 dec 16:41, `os-620` | 43.720 (111,8 %), `os-595`, lot 6; cu opțiune: 44.049 (112,6 %), `-pmax2` | `placa/record.json`; `rezultate/os-automat/2026-12-07/ciclu-auto-20261207-1641.txt`; `rezultate/2026-12-05-workstation-os596-pmax2/REZULTAT.md` |
| Reperul de bătut: Windows + PyTorch | 39.115 simboluri / s | 20 nov | — | `placa/record.json`; `rezultate/2026-11-20-workstation-kronos513-windows-viteza/REZULTAT.md` |
| Martorul pe date reale, lot 6 | 70,334 ms = 43.675 simboluri / s | `os-630` (data: fără dovadă găsită) | — | `stare/cyber-gpu.md`, „Lanțul implicit”; raportul: fără dovadă găsită |
| **Pasul de antrenare la 12 × 768, lot 6 × 4, 200 de pași** | **269,111 ms** (cu toate economiile, „triunghiul” inclus) | 26 dec, `cand-834j` | 269,257 ms (24 dec, `cand-834b`); 269,368 (25 dec, `cand-834e`); fără economii: 272,754–272,853 | `rezultate/2026-12-26-workstation-r8p/REZULTAT.md`; `rezultate/2026-12-24-workstation-v4/REZULTAT.md`; `rezultate/2026-12-25-workstation-r3/REZULTAT.md` |
| Pasul nopții întregi la 12 × 768 (29.064 de pași, cu paza) | 271,95 ms | 26 dec, `cand-857a` | ~273 ms (noaptea din 24 dec) | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` |
| Costul pazei erorii de calcul | +0,67 % (275,307 față de 273,472 ms), la bit | 26 dec, `cand-834l` | — | `rezultate/2026-12-26-workstation-p624/REZULTAT.md` |
| **Pasul la 16 × 768**, faza pe simboluri | **349,1 ms** | 28 dec, `cand-857q` | 349,5 ms = 8.790 simboluri / s (27 dec, `cand-857e`) | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md`; `rezultate/2026-12-27-workstation-i16/REZULTAT.md` |
| Pasul la 16 × 768, faza pe bucăți | 114,7 ms | 28 dec, `cand-857q` | la fel la A3 / A4 | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` |
| Revenirea pazei după o eroare | 750 de pași sub plafon (urcare la 250 de pași buni) | 27 dec, `cand-857g` | 6.000 de pași (urcare la 2.000) | `rezultate/2026-12-27-workstation-gc/REZULTAT.md` |

## 2. Memoria plăcii (8 GB)
| Ce | Recordul | Data, versiunea | Înainte (depășit) | Dovada |
|---|---|---|---|---|
| **Liber după arenă la 12 × 768, lot 6 × 4** | **2.631 MiB** (toate patru economiile, pe o noapte întreagă) | 26 dec, `cand-857a` | 2.402 (26 dec, 200 de pași); 2.252 (25 dec, trei economii); 2.024 (25 dec, zonele comune); **904 fără economii** | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`; `…-r8p/`; `rezultate/2026-12-25-workstation-reluare/REZULTAT.md`; `…-r3/` |
| Zonele comune | +1.120 MiB (1.117 MiB la prima măsurătoare) | 25 dec (24 dec) | — | `rezultate/2026-12-25-workstation-r3/REZULTAT.md`; `rezultate/2026-12-24-workstation-v4/REZULTAT.md` |
| Zonele moarte (R-3) | −228,0 MiB pe simboluri; −57,0 MiB pe bucăți | 25 dec; 27 dec | — | `rezultate/2026-12-25-workstation-r3/REZULTAT.md`; `rezultate/2026-12-27-workstation-a3/REZULTAT.md` |
| „Triunghiul împăturit” (R-8) | −378,0 MiB la 12 straturi; −504,0 MiB la 16 | 26 dec; 27 dec | — | `rezultate/2026-12-26-workstation-r8p/REZULTAT.md`; `rezultate/2026-12-27-workstation-i16/REZULTAT.md` |
| **Cel mai mare model rulat pe placă: 16 × 768**, faza pe simboluri | încape cu marja 1.035 MiB; liber după arenă **1.280 MiB** | 27 dec `cand-857e`; din nou 28 dec `cand-857q` | — | `rezultate/2026-12-27-workstation-i16/REZULTAT.md`; `rezultate/2026-12-28-workstation-pf4/REZULTAT.md` |
| 16 × 768, faza pe bucăți | marja 3.631 MiB; liber după arenă 4.020 MiB | 28 dec, `cand-857j` | marja 360 MiB, „la limită” (27 dec, `cand-857h`, cu poarta veche) | `rezultate/2026-12-28-workstation-a4/REZULTAT.md`; `rezultate/2026-12-27-workstation-a3/REZULTAT.md` |
| Starea optimizatorului în RAM (M-1) | măsurată doar parțial; 26 × 768 = porți DEDUSE, nu rulate | 24 dec, `cand-834a` | — | `rezultate/2026-12-24-workstation-m1/REZULTAT.md` |

## 3. Mărimea modelului
| Ce | Recordul | Data | Înainte (depășit) | Dovada |
|---|---|---|---|---|
| **Cel mai mare model ANTRENAT** | **98.032.128 de greutăți** (12 × 768), până la pasul 117.064 | 26 dec | punctul 88.000 al aceleiași linii | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`; `centru/ANALIZA-2026-12-25.md` §2 |
| **Cel mai mare model RULAT pe placă** (probe, nu antrenare întreagă) | **126.383.616 de greutăți** (16 × 768); cea mai lungă probă: 8.000 de pași, toți numere | 28 dec | 4.000 de pași (27 dec, A3); 200 de pași (27 dec, I16) | `rezultate/2026-12-28-workstation-pf4/REZULTAT.md`; `…-a3/`; `…-i16/` |
| Fișierul modelului nopții 2 | 374 MiB (392.361.952 octeți), copiat pe stick la octet | 27 dec | — | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`, adaosul „Modelul pe stick” |
| 20 / 24 de straturi (155 / 183 mil.) | **doar SOCOTIT, nimic măsurat** | 28 dec | — | `studiu/2026-12-28_mai-mare/REZUMAT.md` |

## 4. Pierderea și examenele (biți pe octet, mai mic = mai bine; model 12 × 768, notat în OS)
| Nota | Recordul | Al cui | Înainte (depășit) | Dovada |
|---|---|---|---|---|
| **Româna** | **1,135127** | noaptea 2 (117.064), 26 dec — verdictul lui Kronos: „informativă” | 1,144051 (noaptea 1, 24 dec — cel mai bun model **valid**); 1,244087 (proba 1.9, pragul 1,2601) | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`, adaosul „Notele”; `centru/ANALIZA-2026-12-25.md` §2; `stare/cyber-gpu.md` „Închise” |
| — Wikipedia / web / cărți | 0,9313 / 1,2333 / 1,2777 | noaptea 2 | 0,9401 / 1,2418 / 1,2872 | același adaos |
| `examen_bpb` | **1,509128** | **noaptea 1** (rămâne recordul) | noaptea 2 a ieșit mai slab: 1,524170 (+1,0 %) | același adaos |
| Cod | 0,883112 | noaptea 2 | 0,884885 | același adaos |
| Numere | 0,482244 | noaptea 1 | noaptea 2: 0,482253 (la fel) | același adaos |
| Fabule | 0,830535 | noaptea 2 | 0,844168 | același adaos |
| Pierderea medie pe 4.000 de pași, noaptea 2 | 2,3938 → 2,1005 (la 117.064) | noaptea 2 | — | `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`, „Cifrele” |
| Cel mai lung drum fără eroare după pasul 90.290 | până la 117.064 (cu paza: un singur pas refăcut din 29.064) | 26 dec | 97.927 (25 dec, scara la jumătate); căderea la 90.290 (24 dec) | același; `rezultate/2026-12-25-workstation-nefinit-b/REZULTAT.md` |
| Model de 16 straturi: note | **nu există încă** (niciun model de 16 straturi scris) | — | — | `stare/cyber-universe.md`, „A5 pe placă” |

## 5. Alte recorduri măsurate (nu pe placa video)
| Ce | Recordul | Data | Înainte (depășit) | Dovada |
|---|---|---|---|---|
| Motorul JavaScript, test262 | 48.954 / 48.974 = 99,96 % | 28 dec | — (neschimbat față de predarea dinainte) | `stare/navigator.md`; `stare/cyber-universe.md` („Navigator 76”) |
| Un obiect al motorului JavaScript | 104 octeți | 28 dec | 184 octeți | `stare/navigator.md` |
| Pagina „multe lumi”, pe ceas | 3,35–3,37 s | 28 dec | 3,65–3,70 s | `stare/navigator.md` |
| Biblioteca, rafturi „gata” | 132.107.742 de cuvinte (38.171.584 română) — MĂSURAT pe TUF, adunat de sesiunea bibliotecii | 28 dec | la 25 dec: fără o cifră de cuvinte găsită | `biblioteca/GATA-PENTRU-KRONOS.md` |
| Nopți bune la rând | 7 din 7 | — | — | `stare/cyber-gpu.md` („Nopți: 7 din 7 bune”); lista nopților: fără dovadă găsită |

## De știut când citiți tabelul
- Recordul de 46.016 simboluri / s e pe **date sintetice, lot 9**; pe date reale, lot 6, cifra găsită e 43.675. Nu sunt aceeași măsură.
- Vitezele de la 16 × 768 sunt din **probe scurte** (200–8.000 de pași), nu dintr-o noapte.
- Româna 1,135127 e cea mai mică notă, dar noaptea ei e „informativă” după regula scrisă dinainte; modelul valid rămâne cel cu 1,144051.
- Recordurile dinainte de 24 dec (în afară de `placa/record.json`) nu le-am căutat prin cele peste 150 de dosare vechi din `rezultate/`.
