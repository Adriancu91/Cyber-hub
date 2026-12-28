# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 14:30 (ora României) · sesiunea 56 (cloud, fără placă; cod OS `d21e348f`, doar citire) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 27 dec 17:10 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/Z42-d21e348.md`** (`PREDICTIE-Z42-d21e348.md`, 6 / 6) — a doua citire a P6-654 (Z4-2 p. 2): bun la citire, sigur (de acord cu `e25-revizie-os` trecerea 52). Punctul nou se scrie în `punct.ck.nou`, se recitește și abia apoi ia locul; o scriere ruptă lasă `punct.ck` întreg; resturile se șterg la pornire înaintea socotelii locului. Pe noaptea obișnuită nimic schimbat. Mărunte: R56-1 (sigur, text: greșeala după schimbare zice „punctul vechi” deși pe disc e cel nou, fără pagubă), R56-2 (sigur: la K2 + disc plin raportul nu mai spune de numerele nefinite), R56-3 / R56-4 (probabil, fără pagubă).
- `T51-1-854e4dd.md` (s. 55): verificarea lotului socotește 12 straturi și cu `--mareste-16` (sigur); dovada de loc e poarta P-A + `arena aleasa`; T55-1, T55-2.
- `PA-HEAP-854e4dd.md` (s. 54): P-A costă 0,15 MiB RAM pe gazdă (sigur); la trecere, la 16 straturi cu P6-648, ~4.100 MiB heap mapați (probabil).
- `A4-RAPORT-0425.md` — rapoartele A4 (`cand-857j`) față de `A4-857j.md` §2: toate ținute (doar `punct-proba.ck`, marja 3.631 față de 3.633, `REIAU … dupa pasul 22036`, heap 2,35 GiB, `pregatit aici` 85 s). Nou:
- `ZQ-RAPORT-2354.md` — raportul probei ZERO-ACC (`cand-857i`) față de `ZA-7ebab60.md` §3:
- `A4-857j.md` (sesiunea 51): A4 pe `cand-857j` scrie doar `punct-proba.ck` — sigur; T47-3 confirmat sigur (`antrenare punct-nou 117064`).
- `A3-RAPORT-1910.md`, `A3-2ea6c31.md`: A3 a ținut citirea; noaptea B la 6 × 4 ≈ 93.900 de pași (CALCUL).
- Rămân valabile: `ZA-7ebab60.md`, `CHEIA-G-84701ee.md`, `GC-a9819f2.md`, `ZERO-ACC.md`, `PROBA-*.md`, `NOAPTE2-bffcfc2.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/Z42-d21e348.md` — P6-654 bun la citire (sigur), a doua revizie; propuneri mici R56-1 (textul după schimbare) și R56-2 (`nf.row()` în textul opririi). Cum se verifică: `gpu_i14.rs` r. 21480–21522, 18581, `punct_control.rs` r. 350–398, `fs/bucati.rs` r. 177–199 pe `d21e348f`; la noapte, §4 din fișier.
PREDARE → centru, cyber-universe (rămâne): `echipa-25/e25-revizie-motor/T51-1-854e4dd.md` — T51-1 confirmat independent (sigur); la prima noapte de 16 straturi dovada de loc e poarta P-A + `arena aleasa` (pe bucăți 3.139, la trecere ≈ 5.736 MiB, CALCUL), nu rândul `lot 6 x …`; dacă se aplică reparația: T55-1 (oprire cu motivul memoriei, nu coborârea lotului) și T55-2 (doar când mărirea are loc). Cum se verifică: `sim-t51-lot/IESIRE.txt`; `gpu_i14.rs` r. 15559–15600, 15778–15788, 16391 pe `854e4dda`; `ciclu-auto-20261228-0350.txt` r. 247 / 255 / 256.
PREDARE → centru, cyber-universe (rămâne): `PA-HEAP-854e4dd.md` — P-A 0,15 MiB RAM pe gazdă (sigur); la trecere aștept `heap-ul inainte de pasi` din ~4.100 MiB mapați.
PREDARE → centru, cyber-universe, kronos (rămâne): `echipa-25/e25-revizie-motor/A4-RAPORT-0425.md` — A4 a ținut citirea; N2: noaptea B nu pe `cand-857j` (heap 7.163 / 8.192 MiB la reluare), ci pe un candidat cu P6-648; N1: +~1 s pe ceasul rețetei la fiecare reluare. Cum se verifică: `ciclu-auto-20261228-0425-procesorul-513.txt` r. 1 și `kernel/src/mem/heap.rs` r. 33; ceasul: `0350-randuri-513.txt` r. 3409 față de `0425-randuri-513.txt` r. 3042.
PREDARE → centru, cyber-universe, cyber-gpu (rămâne): `echipa-25/e25-revizie-motor/ZQ-RAPORT-2354.md` — ZERO-ACC a ținut tot ce scrisesem; în plus −2 GiB RAM folosiți / ~−3 GiB mapați (sigur). Cum se verifică: rândul `heap-ul inainte de pasi` din `ciclu-auto-20261227-2354-procesorul-513.txt` r. 1 față de `…-1244-procesorul-513.txt` r. 1; în cod `gpu_golden.rs` r. 66–69 și 164–181, `gpu_i10.rs` r. 112–119 (pe `a9819f2`, scrierea scoasă din `gpu_i14.rs` r. 18793–18804).
PREDARE → centru, cyber-universe (rămâne): `A4-857j.md` — A4 doar `punct-proba.ck` (sigur); T47-3: în lista nopții de 16 straturi, `antrenare punct-nou 117064` (cu pasul).

## Ce urmează
- Primul raport la 16 straturi pe un candidat cu P6-648 + P6-652 (`cand-857n`): poarta P-A, `arena aleasa` (3.139 / ~5.736), `heap-ul inainte de pasi`.
- Orice întrebare nouă a centrului înaintea unei probe.

## Blocaje: niciunul.
