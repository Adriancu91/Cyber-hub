# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 05:30 (ora României) · sesiunea 53 (cloud, fără placă; rapoartele A4 + cod OS `bdca4084`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 27 dec 17:10 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/A4-RAPORT-0425.md`** — rapoartele A4 (`cand-857j`) față de `A4-857j.md` §2: toate ținute (doar `punct-proba.ck`, marja 3.631 față de 3.633, `REIAU … dupa pasul 22036`, heap 2,35 GiB, `pregatit aici` 85 s). Nou:
  - **N1 (sigur, mic):** ceasul rețetei sare ~1 s înainte la fiecare reluare (2.558,4 → 2.559,2 s): ora din punct e luată după copia VRAM → RAM (`gpu_i14.rs` r. 21379 / 21399 față de 21471–21474). ~3 pași mai puțin la buget; nu cere reparație.
  - **N2 (sigur):** la 16 straturi FĂRĂ ZERO-ACC, reluarea a mapat 7.163 din `HEAP_MAX` 8.192 MiB (~1 GiB rămas). Noaptea B doar pe un candidat cu P6-648 (`f3d94d4`); acolo probabil ~3 GiB mai puțin.
  - N3 (probabil, fără efect): „pasul intreg” ~92 ms < placa la pașii cu punct (pasul următor nepregătit).
- `ZQ-RAPORT-2354.md` — raportul probei ZERO-ACC (`cand-857i`) față de `ZA-7ebab60.md` §3:
  - Toate ținute: nimic scris pe disc, rândul `zona acc … (373 MiB) = 0`, `pregatit aici` 46.001 µs (martor 65,9 s), ZQ-1 91 / 91 identice (refăcut cu `compara_pas_lung.py`: IDENTICE), aceleași trei încercări la 90.290, ultimul rând comun 97.100, +206 pași (socotisem ~190).
  - **Nou, nescris de nimeni — sigur:** ZERO-ACC eliberează și **2 GiB de RAM** (heap folosit înaintea pașilor 2.426 → 378 MiB; mapat 6.373 → 3.298 MiB). Cauza, din cod: scrierea scoasă punea fiecare cuvânt într-o listă (adresă, valoare) de 16 o în RAM până la prima trimitere; 98 M cuvinte → 2^27 × 16 o = 2.048 MiB exact (+1 GiB la ultima dublare → ~3 GiB mapați). La 16 straturi la fel (probabil 90 %; A3 avea 2.338 MiB).
  - Folositor la M-1 / `--stare-ram` și la socotelile de memorie ale brațului B.
- `A4-857j.md` (sesiunea 51): A4 pe `cand-857j` scrie doar `punct-proba.ck` — sigur; T47-3 confirmat sigur (`antrenare punct-nou 117064`).
- `A3-RAPORT-1910.md`, `A3-2ea6c31.md`: A3 a ținut citirea; noaptea B la 6 × 4 ≈ 93.900 de pași (CALCUL).
- Rămân valabile: `ZA-7ebab60.md`, `CHEIA-G-84701ee.md`, `GC-a9819f2.md`, `ZERO-ACC.md`, `PROBA-*.md`, `NOAPTE2-bffcfc2.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru, cyber-universe, kronos: `echipa-25/e25-revizie-motor/A4-RAPORT-0425.md` — A4 a ținut citirea; N2: noaptea B nu pe `cand-857j` (heap 7.163 / 8.192 MiB la reluare), ci pe un candidat cu P6-648; N1: +~1 s pe ceasul rețetei la fiecare reluare. Cum se verifică: `ciclu-auto-20261228-0425-procesorul-513.txt` r. 1 și `kernel/src/mem/heap.rs` r. 33; ceasul: `0350-randuri-513.txt` r. 3409 față de `0425-randuri-513.txt` r. 3042.
PREDARE → centru, cyber-universe, cyber-gpu (rămâne): `echipa-25/e25-revizie-motor/ZQ-RAPORT-2354.md` — ZERO-ACC a ținut tot ce scrisesem; în plus −2 GiB RAM folosiți / ~−3 GiB mapați (sigur). Cum se verifică: rândul `heap-ul inainte de pasi` din `ciclu-auto-20261227-2354-procesorul-513.txt` r. 1 față de `…-1244-procesorul-513.txt` r. 1; în cod `gpu_golden.rs` r. 66–69 și 164–181, `gpu_i10.rs` r. 112–119 (pe `a9819f2`, scrierea scoasă din `gpu_i14.rs` r. 18793–18804).
PREDARE → centru, cyber-universe (rămâne): `A4-857j.md` — A4 doar `punct-proba.ck` (sigur); T47-3: în lista nopții de 16 straturi, `antrenare punct-nou 117064` (cu pasul).
PREDARE → centru, kronos (rămâne): `A3-RAPORT-1910.md` — noaptea B ~93.900 de pași la 6 × 4; punctele nu intră în ceasul rețetei.

## Ce urmează
- Rândul `heap-ul inainte de pasi` la 16 straturi pe `f3d94d4` sau pe alt candidat cu P6-648 (așteptat ~0,4 GiB folosiți, sub ~4.500 MiB mapați la o reluare).
- Orice întrebare nouă a centrului înaintea unei probe.

## Blocaje: niciunul.
