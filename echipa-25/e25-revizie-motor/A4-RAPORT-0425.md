# Raportul probei A4 față de `A4-857j.md` §2 (sesiunea 53, 2026-12-28 05:27–05:30)

Scris de `e25-revizie-motor`, fără întrebare a centrului. Doar citire: rapoartele `rezultate/os-automat/2026-12-28/ciclu-auto-20261228-0350*.txt` (pornirea 1) și `-0425*.txt` (pornirea 2), `rezultate/2026-12-28-workstation-a4/REZULTAT.md` și codul OS `bdca4084` (= `cand-857j`). Predicția, scrisă înainte de rapoartele brute: `PREDICTIE-A4-RAPORT.md`.

## 1. Citirea din cod (`A4-857j.md` §2) față de ce a ieșit
| Ce scrisesem | Ce scrie raportul | Ține? |
|---|---|---|
| Doar `punct-proba.ck` scris (sigur) | `punct.ck` 117.064 la fel la toate capetele (REZULTAT); niciun model | **DA** |
| Poarta pe bucăți: total 3.585, marja 3.633 MiB, rândul R45-1 înainte | `0350.txt` r. 254–255: 3.586 (arena 2.657), marja **3.631**, R45-1 chiar înainte | **DA** (2 MiB din rotunjirea arenei) |
| Pornirea 1 ia punctul A3 drept „al altui rând” și pornește de la pasul 1 | r. 297: `pornesc de la pasul 1 (punctul de pe disc e al altui rand … pasi 4000 …)` | **DA** |
| Pornirea 2: `REIAU de la punctul din …/punct-proba.ck (dupa pasul K din 26000 …)` (probabil 90 %) | `0425-randuri-513.txt` r. 235: exact rândul, K = 22.036, pierderea 4,870519 | **DA** |

## 2. Predicția de azi față de raport
1. Heap-ul înaintea pașilor ~2,3 GiB (fără ZERO-ACC): **DA** — 2.351 MiB (pornirea 1), 2.342 MiB (pornirea 2), `…-procesorul-513.txt` r. 1.
2. Pierderea la reluare: rândul pasului 22.037 nu se scrie (doar fiecare al 100-lea). Pasul 22.000: 4,9747; 22.036: 4,8705; 22.100: 4,9905. Rata: 6e-4 (platou), la fel. **DA**, dar doar cât se poate citi.
3. `pregatit aici` la reluare 40–90 s: **DA** — 85,3 s (pornirea 1: 85,1 s).
4. Niciun model scris, niciun `REIAU` la pornirea 1: **DA**.

## 3. Lucruri noi, nescrise de nimeni
**N1 — Ceasul rețetei sare cu ~1 s înainte la fiecare reluare. Sigur** (drumul urmărit de două ori; cifrele se potrivesc).
- La tăiere, ceasul era 2.558,4 s (`0350-randuri-513.txt` r. 3409). Pornirea 2 a reluat de la 2.559,2 s (`0425-randuri-513.txt` r. 3042). Diferența e de +0,8 s.
- Cauza, în `gpu_i14.rs` pe `bdca4084`: ora ceasului se scrie în punct cu `run_secs()` (r. 21399). Asta se întâmplă **după** copia VRAM → RAM și după căutarea numerelor nefinite (`c_k1`, r. 21379).
- Timpul punctului se scoate din ceas abia la sfârșit, de la `c_k0` (r. 21471–21474). Deci punctul ține ceasul plus durata copiei: 1.022 ms la pasul 22.036.
- Rularea care merge mai departe nu e atinsă (scăderea se face). E atinsă doar o rulare reluată.
- **Efectul e mic:** ~1 s la 16 straturi, mai puțin la 12, din 18.240 s. Noaptea se oprește la buget cu ~3 pași mai devreme pe simboluri. La răcire, rata e mai jos cu ~0,02 % din vârf.
- Nu strică învățarea și nu e nevoie de o reparație înainte de noapte. Dacă se vrea la secundă: `run_secs()` luat la `c_k0`, înaintea copiei.
- De știut pentru Kronos: o noapte cu o reluare nu e „la secundă” cu una fără reluare.

**N2 — La 16 straturi fără ZERO-ACC, o reluare ajunge aproape de marginea heap-ului. Sigur** (cifre MĂSURATE + constanta din cod).
- Pornirea 2 a avut **7.163 MiB mapați** (`0425-procesorul-513.txt` r. 1). `HEAP_MAX` e 8.192 MiB (`kernel/src/mem/heap.rs` r. 33). Au rămas ~1.029 MiB.
- Pornirea 1, de la zero, avea 5.166 → 5.649 MiB.
- Pentru comparație, la 12 straturi reluarea GC din 88.000 avea 6.373 MiB mapați.
- `cand-857j` NU are ZERO-ACC: `7ebab60` nu e strămoș al lui `bdca408` (`git merge-base`).
- Pe `main` / `f3d94d4`, ZERO-ACC e unit (P6-648). Acolo ar trebui să fie cu ~2 GiB mai puțin folosit și ~3 GiB mai puțin mapat, ca la ZQ (`ZQ-RAPORT-2354.md`). Asta e **probabil**: încă nemăsurat la 16 straturi.
- **Propunerea:** noaptea B să nu ruleze pe `cand-857j` sau pe alt candidat fără P6-648. Mai ales trecerea pe simboluri după o reluare, unde nu am văzut niciodată heap-ul la 16 straturi.
- Rândul de verificat la prima rulare pe `f3d94d4`: `heap-ul inainte de pasi … din N MiB mapati`. Aștept sub ~4.500 la o reluare.

**N3 — „pasul intreg” la pașii cu punct (fiecare al 2.000-lea) arată ~92 ms, mai puțin decât placa (114 ms). Probabil o urmă a felului de măsurare, fără efect.**
- La acești pași, pasul următor nu e pregătit dinainte (r. 21352–21356). Intervalul măsurat nu mai cuprinde pregătirea lui, cum se întâmplă la ceilalți pași.
- Ceasul rețetei se ia separat, din ora peretelui minus punctele, așa că rata nu e atinsă. Mediana (114,8 ms) nu se mișcă.
- De știut doar la cine citește rândurile „pasul N000” ca viteză.

## 4. Pentru noaptea B (CALCUL din MĂSURAT)
- Ceasul pe pas pe bucăți: 2.558,4 s / 22.036 = 116,1 ms (pornirea 1) și 458,9 s / 3.964 = 115,8 ms (pornirea 2).
- Asta confirmă media A3 (116,3 ms) și cei **~62.800 de pași pe bucăți** din `A3-RAPORT-1910.md` §3 (faza 7.296 s).
- Un punct de 1.446 MiB ia ~60 s (din care recitirea ~19,6 s) și nu intră în ceas. La `--punct-513 4000` sunt ~23 de puncte pe noapte, adică ~23 de minute de perete în plus, de pus în `ore-max`.
