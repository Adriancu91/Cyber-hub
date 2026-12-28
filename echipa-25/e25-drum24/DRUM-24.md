# DRUM-24 — ce trebuie schimbat ca o PROBĂ la 20 × 768 și 24 × 768 să poată rula pe placă

`e25-drum24`, 28 dec 2026, 18:07–18:30 (ora României). Cloud, fără placă. Comanda C-216 (Adrian, 28 dec 17:45).
**Tot ce e aici e citire de cod, CALCUL sau SIMULARE pe procesor. Nimic n-a rulat pe placă, nimic n-a intrat în depozitul OS.**
Cod citit: OS `main` `e34476c`; biblioteca plăcii la revizia pe care o folosește nucleul, `367721c` (`kernel/Cargo.toml` r. 37).
„sigur” = drumul urmărit de două ori (funcția și locul care o cheamă, sau codul și o rulare); „probabil” = citit o dată.
Predicția, scrisă înainte: `PREDICTIE.md`. Diff-urile: `diff/` (cu `diff/CITESTE.md`). Proba: `proba/` → `IESIRE.txt` (30 de verificări, toate DA).

## 1. Pe scurt
- **Forma mare doar ca probă se poate face cu trei schimbări mici, toate scrise ca diff și verificate aici:** (01) lista formelor primește 20 și 24 de straturi doar pe un rând-probă; (02) la forma de probă un lot care nu încape oprește rândul, nu coboară la lotul vechi; (03) cuvântul nou `--mareste-24`, doar în probă, care crește pachetul de azi la 24 de straturi.
- **Lotul 3 × 8 e primit deja azi** de lista de rânduri, de `--lot-513`, de lista de ferestre a pachetului și de poartă. Aici nu trebuie schimbat nimic (sigur). Biblioteca plăcii nu trebuie schimbată deloc: primește până la 24 de straturi și știe deja hărțile 12 → 24 și 16 → 24 (sigur).
- **Sunt două drumuri până la un model de 24 de straturi pe disc:** (M) pachetul de azi, crescut de OS cu `--mareste-24` — nu cere nimic nou de la Kronos; (P) un pachet de 24 de straturi făcut de Kronos în Windows („de la zero”) — nu cere cuvântul nou, doar diff-urile 01 și 02. 20 de straturi se poate doar pe drumul P.
- **Ce spune poarta pe hârtie (CALCUL, pe drumul pe care îl cheamă OS-ul):** 24 × 768 la 3 × 8 ÎNCAPE cu marja 833 MiB pe simboluri și 2.707 MiB pe bucăți; 20 × 768 la 3 × 8: 1.811 și 3.398 MiB. La 6 × 4 ambele sunt refuzate curat.
- **Înaintea probei de 24:** în `rezultate/` nu am găsit niciun pas 3 × 8 măsurat pe placă (probabil nemăsurat). Proba DP brațul (a), deja cerută, ar trebui să treacă întâi.

## 2. Pasul 2 — lista formelor (diff 01)
**Ce e azi (sigur):** forma unei rulări din pachet se citește într-un singur loc: `shell/antrenare_mini.rs` r. 1193–1209 (`recipe_arch_513`), chemată din `package_arch_513` (r. 1213–1234), chemată o singură dată, din `drivers/gpu_i14.rs` r. 15532–15549, doar pe placă și doar cu `--start-pachet`. Lista e `RECIPE_LAYERS_513 = [12, 16]` (r. 1188); refuzul e la r. 1202–1207. Testul `recipe_arch_513_self_test` (r. 1238–1253) rulează în SIMULARE și e așteptat de scenariul `kronos-gpu-antrenare-513-start`.

**Ce e „rând-probă” (sigur):** o rulare lungă de cel mult `TRAIN_513_PROBE_MAX` pași; pe placă 26.000 (`gpu_tur.rs` r. 755, `ciclu.rs` r. 2550), schimbat doar în build-ul de test (`shell/mod.rs` r. 1935). Aceeași expresie stă în `gpu_i14.rs` la r. 15639, 16422 și 18519. Din ea ies: locul punctului (`punct-proba.ck`, r. 18520 și r. 23632–23639) și lipsa modelului de la capăt (r. 21493: `if !probe && …`; e singurul loc din rulare care scrie un model).

**Diff 01** (`diff/01-forma-proba.diff`, 2 fișiere, +67 / −14, din care ~35 sunt testul nou):
- `RECIPE_LAYERS_513_PROBE = [20, 24]`; `recipe_arch_513` și `package_arch_513` primesc `probe: bool`; 20 și 24 trec doar cu `probe`.
- În `gpu_i14.rs`, `probe_row` e socotit cu aceeași expresie ca la r. 18519 și dat mai departe. Nu e o regulă nouă.
- **Pe un rând care nu e probă textul refuzului e cel de azi, octet cu octet** (proba A1). Pe un rând-probă, la altă formă (28, 32): textul de azi + „; intr-o proba si 20 sau 24 (C-216)”.
- Rândul din raport al formei de probă spune `DOAR PROBA (C-216)`.
- Testul vechi rămâne neschimbat (scenariul QEMU îl așteaptă la literă); lângă el un test nou, `recipe_arch_513_probe_self_test`, cu rândul lui.

**Proba pe procesor (A, B din `IESIRE.txt`):** codul de azi și codul propus, amândouă scoase de program din fișierele OS (nu rescrise de mână), rulate pe aceleași rețete: pe rând obișnuit răspunsul e identic la toate formele; pe rând-probă trec 12, 16, 20, 24 și sunt refuzate 28, 32, alte capete, alt context, alt E. De câte ori 24 e primit, punctul e `punct-proba.ck`; la 26.001 pași e refuzat.

**Ce nu acoperă proba:** drumul formei din rețetă există doar pe placă (`board && pkg_start`); în QEMU se vede doar prin rândul testului, ca azi la 12 / 16.

## 3. Pasul 3 — lotul 3 × 8
| Locul | Azi | Cum am verificat |
|---|---|---|
| Lista de rânduri (`ciclu.rs`: `--lot-513 N` 1–16, `--adunare-loturi-8` r. 421–426, doar cu `--zone-comune`) | **primit** (sigur) | rândul probei dat uneltei OS-ului `tools/verifica-rand.py` pe codul de azi: PRIMIT |
| Lista de ferestre a pachetului (`antrenare_mini.rs` r. 1313–1315: lotul împarte lotul pachetului, aceleași 24 de ferestre pe pas) | **primit** la 3 × 8; refuzat la lotul vechi 2 (sigur) | proba C4 |
| Verificarea `--lot-513` (`gpu_i14.rs` r. 15574–15585) | 24 × 768: lot 3 × 128 = 3.348 MiB, 3 × 512 = 5.687 MiB → încap; lot 6 × 512 = 8.580 → nu (CALCUL) | proba C1; martori: 12 straturi, lot 3 × 512 = 3.093 MiB + 1.088 KiB = rândul plăcii din 24 dec (MĂSURAT); 16 straturi 2.713 / 5.986 MiB = `LISTA-NOPTII` |
| Poarta (`gpu_i14.rs` r. 16348–16436, `model_mare::budget` + `preflight` + `may_start`) | 24 × 768 la 3 × 8: simboluri 6.384 MiB → ÎNCAPE +833; bucăți 4.510 → +2.707. 20 × 768: +1.811 / +3.398 (CALCUL) | proba C2, C3; martori: 16 × 768 la 6 × 4 dă +1.035 (așteptatul nopții) și +3.631 pe bucăți (rândul plăcii A4, MĂSURAT) |
| Biblioteca (`model_mare.rs` la `367721c`: `MAX_LAYERS = 24` r. 45, `check_shape` r. 93–103) | 24 primit, 28 refuzat (sigur) | proba C2e |

**O singură gaură (diff 02), sigur:** dacă lotul cerut nu încape, `--lot-513` coboară azi la lotul vechi 2 și rândul merge mai departe (`gpu_i14.rs` r. 15605–15608); doar forma mărită cu `--mareste-16` oprește rândul (T55-1, r. 15598–15604). La o formă de probă luată din rețetă, un rând greșit (de exemplu lot 6) ar ajunge la lotul 2: cu `--ferestre-pachet` e refuzat mai târziu ca „alt lot”, fără el ar rula la un lot necerut. **Diff 02** (+9 rânduri): la 20 / 24 de straturi din rețetă rândul se oprește acolo, cu memoria ca motiv, `NU A RULAT, nimic trimis`. La 12 și 16 nimic nu se schimbă.
Aceeași coborâre există azi și pentru o rețetă de 16 straturi fără `--mareste-16` (probabil); n-am atins-o (nu e a sarcinii) — de văzut de `e25-revizie-motor`.

## 4. Pasul 4 — mărirea
**Ce e azi (sigur):** ținta e scrisă în două locuri din `gpu_i14.rs`: r. 15573 (verificarea lotului) și r. 15835 (mărirea): `12 → 16, altfel dublul`. Pe placă o rețetă deja mărită e refuzată (r. 15825–15827). Deci 16 → 24 nu se poate azi: OS-ul ar ținti 32 și oricum refuză.
**Biblioteca știe deja (sigur, proba D):** `model_mare::grow_map` printre: 12 → 24 (un strat nou după fiecare strat vechi), 16 → 24 (unul după fiecare două), 16 → 20, 20 → 24. Nu știe 12 → 20 (împărțirea nu e exactă).
**Funcția se păstrează și la hărțile noi (SIMULARE pe procesor, proba F):** pe un model mic, pierderea aceluiași lot înainte și după mărire: diferența 0 la 12 → 24 și 16 → 24 (pragul bibliotecii 1e-5), ca la martorul 12 → 16.

**Diff 03** (`diff/03-mareste-24-doar-proba.diff`, 4 fișiere, +122 / −30) — nu e mic, dar e întreg:
- `ciclu.rs`: cuvântul `--mareste-24` stă exact unde stă `--mareste-16` (niciodată amândouă), primit doar într-un rând de cel mult 26.000 de pași; motivul refuzului pentru unealtă; teste de pornire noi.
- `gpu_tur.rs` + `shell/mod.rs`: comutatorul `TRAIN_513_GROW24` și `gpu mareste24-sim <0|1>` pentru QEMU.
- `gpu_i14.rs`: o singură funcție pentru țintă (`grow_to_513`), folosită în ambele locuri; `--mareste-24` crește 12 → 24 sau 16 → 24; refuzat în afara probei, împreună cu `--mareste-16`, sau peste o rețetă de 20 / 24; rândul din raport spune `DOAR PROBA`; rândul DP nu mai compară pasul cu cifra de la 16 straturi când e `--mareste-24`; în SIMULARE poarta raportează forma de 24 (nu 16) când e pornit comutatorul nou.
- `--mareste-16` rămâne cum e, cu textele lui (proba E1, E3).

**Cum am verificat diff 03:** cele trei diff-uri se aplică în ordine pe `e34476c` (`git apply`); nucleul trece `cargo check --release` cu și fără `test-gpu-sim`, 0 erori, același număr de avertismente ca înainte (45 / 108); unealta OS-ului `verifica-rand.py`, rulată pe codul propus: 8 rânduri primite și 7 refuzate, exact cele așteptate, rândurile nopții și PF-4 neschimbate (`VERIFICA-RAND-propus.txt` față de `VERIFICA-RAND-azi.txt`); textul I9 se termină cum cer testele de pornire noi. **Nevăzut:** n-am rulat QEMU. Partea care citește textul I9 înapoi și pune comutatorul (`ciclu.rs` r. 3385–3388 și r. 4329) e doar citită și compilată.

**Drumul P („24 de la zero pe bucăți”):** un pachet Kronos cu rețeta `--straturi 24` și `start_f32.kgr` de 24 de straturi (732 MB). Cu diff-urile 01 + 02 OS-ul îl primește pe un rând-probă, fără niciun cod de mărire. Costul e la Kronos (pachetul) și la copierea lui pe disc. Pentru 20 de straturi e singurul drum.

## 5. Pasul 5 — ce rulează sesiunea OS înaintea cererii de probă, și lista probei
**În QEMU / pe gazdă, în ordinea asta:**
1. `tools/verifica-rand.py` pe rândurile din `gata/` și `--din docs/LISTA-NOPTII.md` (rândurile nopții rămân PRIMIT).
2. `tools/test.sh boot` — testele de pornire din `ciclu.rs` (cu cele noi din diff 03).
3. `kronos-gpu-antrenare-513-start` — rândul vechi al formei neschimbat + rândul nou `forma din reteta pe un rand-proba (C-216, SIMULARE): … MERGE` (de adăugat în scenariu).
4. `kronos-gpu-antrenare-513-lot`, `-513-lot-marit`, `-513-mareste` (rândul DP rămâne `bratul (b) 6 x 4`), `-513-adunare-8`.
5. `--lungi`: `-513-bucati-mareste`, `-513-trecere-proba`, `-513-mareste-impaturit`.
6. Scenariu nou, propus: `kronos-gpu-antrenare-513-mareste-24` — (a) `gpu mareste24-sim 1` fără `gpu proba513-sim` → `--mareste-24 (C-216) REFUZAT inainte de primul pas: merge doar intr-o proba`; (b) cu `gpu proba513-sim 4` → `marit (--mareste-24, C-216, DOAR PROBA; …): 2 -> 4 straturi`, `ACEEASI FUNCTIE`, `poarta (model_mare::preflight, SIMULARE: forma de placa, doar raportata): 24 x E 768`, punctul în `/tmp/punct-513/punct-proba.ck`, niciun rând `modelul de la capatul rularii`; (c) ambele comutatoare → `nu impreuna cu --mareste-16`.
7. `antrenare-513-punct-pazit`, `antrenare-model-513` (neschimbate).

**Lista probei** (gata de pus în `teste.txt`; ambele rânduri PRIMIT la unealtă pe codul propus): `gata/LISTA-PROBA-24-marire.txt` (drumul M) și `gata/LISTA-PROBA-24-pachet.txt` (drumul P; rândul ei e PRIMIT și azi). Forma: `ceas 30` · `ore-max 2` · `antrenare punct-513` · rândul de două ori · `antrenare punct-513`. Rândul (M):
```
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 3 --pasi-513 4000 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-8 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --mareste-24 --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250 --trecere-proba 300
```
E rândul nopții cu lotul 3 × 8, 4.000 de pași și `--trecere-proba 300` (ca la PF-4): prima pornire merge pe bucăți până la 300 s, a doua trece pe simboluri — faza strâmtă la memorie. Fără `--trecere-proba` cei 4.000 de pași ar sta toți pe bucăți și marja de 833 MiB n-ar fi văzută.

**Ce se așteaptă în raport (scris înainte; CALCUL din `IESIRE.txt`):**
| Unde | Rândul așteptat |
|---|---|
| mărirea (M) | `marit (--mareste-24, C-216, DOAR PROBA; …): 12 -> 24 straturi x E 768, 98032128 -> 183086592 greutati; harta: 1 nou(1) 2 nou(2) … 12 nou(12)` |
| forma (P) | `forma din reteta pachetului (L2, P6-605): 24 straturi … — DOAR PROBA (C-216)` |
| E11 | `RAM contigua sub 4 GiB … 131072 KiB, DA` (MĂSURAT la 8 adunări, 24 dec) |
| lotul, pornirea 1 | `lot 3 x 128 (--lot-513 3): arena 3348 MiB (± 1) + zona lansarilor 2140 KiB … incap` (M: `socotit pe forma marita, 24 straturi (T51-1)`) |
| poarta, pornirea 1 | `poarta pe ambele faze (P-A, P6-652)`: simboluri `6384 MiB -> INCAPE (marja 833 ± 40 MiB)`, bucăți `4510 MiB -> INCAPE (marja 2707 ± 40)`, cea mai rea = simbolurile |
| punctele | în `punct-proba.ck`, `2095 MiB fiecare`; niciun rând `modelul de la capatul rularii` |
| lotul, pornirea 2 | `lot 3 x 512 … arena 5687 MiB (± 1) … incap`; poarta `6384 MiB -> INCAPE (marja 833 ± 40)` |
| `antrenare punct-513` la capăt | `punct.ck` cu aceeași sumă ca la primul; `proba: …/punct-proba.ck: pasul 4000` |
| pasul | DEDUS de studii, nu de mine: ~165 ms pe bucăți, ~597 ms pe simboluri; proba ține ~35–45 min |
`NU INCAPE` la o fază = `NU A RULAT`, nimic mapat — e un rezultat, nu o stricăciune.

## 6. Alte locuri atinse de forma mare (ce am mai găsit)
- **Rândul `proba:` din `antrenare punct-513` nu arată semnătura** (`antrenare_model513.rs` r. 889–906): se văd pasul și suma, nu și „straturi 24”. Sigur. Nu e în diff; ar fi un rând în plus, mic.
- **`antrenare model-513 <cale>` tastat de mână** cu calea lui `punct-proba.ck` ar scoate un model din punctul probei (`antrenare_model513.rs` r. 63–84). Lista automată primește comanda doar fără cale (`auto.rs` r. 692), deci citește doar `punct.ck`. Probabil. Dacă „niciun model de peste 16 straturi” trebuie ținut și la tastatură, aici e locul.
- **Textul refuzului de la r. 15827 spune „(16 straturi)”** oricare ar fi forma rețetei. Doar text. Sigur.
- **O probă de altă formă nu reia punctul alteia** (sigur): semnătura punctului are numărul de straturi (`gpu_i14.rs` r. 23872) și `; marit A -> B printre` (r. 18532–18533), iar `ckpt_513_find` (r. 23923–23945) reia doar un punct cu aceeași semnătură; altfel `punctul de pe disc e al altui rand` și proba pornește de la pasul 1, rescriind `punct-proba.ck`.
- **Poarta judecă pe liberul întreg, verificarea de dinaintea mapării pe cea mai lungă bucată liberă** (r. 16353 față de r. 16438). Probabil. La a doua antrenare dintr-o pornire liberul e mai fărâmițat: proba ar trebui să fie prima antrenare a pornirii, ca în lista de mai sus.

## 7. Nevăzut
- Nicio cifră de aici nu e măsurată pe placă. Un pas 3 × 8 n-am găsit măsurat nicăieri în `rezultate/` (căutat după lotul 3 și cele 8 adunări: două rapoarte din 24 dec, în amândouă rândul n-a rulat).
- Locul liber pe disc pentru puncte de 2.095 MiB; ce pachet e acum pe disc (drumul M cere unul de 12 sau 16 straturi).
- QEMU nu a rulat aici. Diff-urile sunt compilate, verificate cu unealta de rânduri și cu proba pe procesor.
- Fără constatare de siguranță.

## 8. Predicția față de ce a ieșit
D-1 **NU** (diff 01 are 81 de rânduri schimbate, nu sub 60; proba lui a ieșit cum am prezis) · D-2 DA · D-3 **greșit**: prezisesem că lotul 3 × 8 nu e primit de lista de rânduri; e primit · D-4 DA · D-5 DA · D-6 **NU**: OS-ul nu poate 16 → 24, dar biblioteca are deja harta · D-7 DA · D-8 DA (§6) · D-9 DA. **6 din 9.** Pragurile n-au fost schimbate.
Greșeli ale programului de probă, reparate pe drum (nu ale codului OS): la prima rulare martorul porții dădea 303 în loc de 1.035 MiB — lanțul meu de plan nu avea `with_fused_back` / `with_fused_gelu`, deci R-3 ieșea 0; pragul martorului (1.035 ± 40) a rămas cel scris. O verificare a mea despre 16 → 20 era scrisă pe dos; planul pe bucăți cerea alt număr de simboluri.
