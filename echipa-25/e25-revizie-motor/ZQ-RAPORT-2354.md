# Proba ZERO-ACC (`cand-857i` = `7ebab60`): raportul față de ce am scris înainte (`ZA-7ebab60.md` §3, `PREDICTIE-ZA-7ebab60.md`)

e25-revizie-motor, sesiunea 52, 2026-12-28 02:27–02:45 (ora României). Cloud, fără placă: citire de rapoarte și de cod (OS `7ebab605`).
Rapoartele: `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-2354*.txt`; martorul GC: `…-1244*.txt`.
**Cinstit:** am citit întâi `rezultate/2026-12-27-workstation-zq/REZULTAT.md` al centrului (verdictul TRECE), apoi rapoartele. Predicțiile sunt cele de ieri, 14:27, neschimbate.

## 1. Ce am scris față de ce a ieșit (MĂSURAT)
| Ce am scris (`ZA-7ebab60.md`) | Pe placă | Rândul |
|---|---|---|
| §1: nimic scris în `/disk/antrenare/` — sigur | `puncte de control scrise in aceasta rulare: 0`; `OPRITA DE URGENTA … (--nefinit-unde: niciun punct de control scris)`; `punct.ck` 117.064 `20a67755…` la primul `antrenare punct-513` (din raportul listei, citit de centru) | `-2354.txt` r. 458, 1446 |
| §2: rândul `zona acc a adunarii (373 MiB) = 0 din urcarea arenei …` | exact, 373 MiB | r. 300 |
| §3 ZQ-2: `pregatit aici` sub 1 s (martor 65.934.569 µs) | **46.001 µs** | `-2354-procesorul-513.txt` r. 3 |
| §3 ZQ-1: toate rândurile comune la bit, și după 90.600 | **91 / 91 identice** (88.100 … 97.100); refăcut de mine cu `compara_pas_lung.py`: `REZULTAT: IDENTICE` | `-randuri-513.txt` |
| §3: la 90.290 trei încercări NaN (16.384 / 8.192 / 4.096), bun la 2.048 | exact (2,7153902 la toate trei) | r. 331–341 |
| §3: ultimul rând comun cu GC = 97.100; ~190 de pași în plus | 97.100; **+206** (97.325 față de 97.119) | r. 1446 |
| §3 ZQ-3: `cuvinte VRAM negolite` ~10 (GC: 98.032.138) | 10 | r. 1451 |
| ZP-5 (80 %) | DA | |

Toate ținute. Cei ~13 pași peste socoteala mea (~4,5 s) se explică probabil prin §2 de mai jos (alocarea și maparea a 3 GiB de memorie care nu mai au loc).

## 2. NOU, nescris de nimeni: proba a eliberat și **2 GiB de RAM** (heap-ul nucleului) — sigur
- **Ce se vede:** `heap-ul inainte de pasi: folosit 378 MiB din 3298 MiB mapati` la ZQ, față de **`folosit 2426 MiB din 6373 MiB`** la GC (`-procesorul-513.txt` r. 1 în ambele). La GC, după pași: 378 MiB. Toate rulările cu adunarea din 18–27 dec au 2.300–2.500 MiB înaintea pașilor (43 de rapoarte, inclusiv A3 la 16 × 768: 2.338 MiB); o rulare fără adunare (`-20261219-1122`): 323 MiB.
- **De ce (urmărit în cod de două ori):** scrierea scoasă trecea prin `put_bytes` (`gpu_i10.rs` r. 112), care pentru fiecare cuvânt de 4 octeți **pune o pereche (adresă, valoare) într-o listă din RAM** (`PendingVram::write_u32`, `gpu_golden.rs` r. 66–69: `Vec<(u64, u32)>`, 16 octeți pe pereche), golită abia la prima trimitere (`flush`, r. 164–181). `acc` = 98.032.128 cuvinte → lista crește prin dublare până la 2^27 locuri × 16 o = **2.048 MiB exact** (2.426 − 378 = 2.048). La ultima dublare stau o clipă și lista veche (1 GiB) și cea nouă (2 GiB): de aici **~3 GiB mapați în plus** (6.373 − 3.298 = 3.075), care rămân mapați toată rularea.
- La 16 × 768: `acc` = 126.383.616 cuvinte (CALCUL: 98.032.128 + 4 × 7.087.872), tot sub 2^27 → aceeași listă de 2 GiB (A3: 2.338 MiB înaintea pașilor). Deci ZERO-ACC eliberează **2 GiB folosiți / ~3 GiB mapați și la 16 straturi** — probabil 90 % (cifra se citește în primul raport cu `cand-857i` sau mai nou la 16 straturi).
- **De ce contează:** pentru proba M-1 / `--stare-ram` (m și v în RAM: 2 × 374 MiB la 12 straturi, ~2 × 482 MiB la 16) și pentru orice mutare din VRAM în RAM, rezerva de RAM a nucleului crește cu ~2–3 GiB. Pentru socotelile de memorie din `MEMORIA.md` / `NOAPTEA-B.md`: „heap-ul înaintea pașilor” nu mai e ~2,4 GiB, ci ~0,4 GiB.
- Alte scrieri prin aceeași listă în pasul #513 (`put_bytes`): doar zone mici (înregistrări de lansări, 1/(S·n), `res`); m și v ale reluării merg pe drumul de copiere prin bucata de RAM (`gpu_i14.rs` r. 18750–18770), nu prin listă — sigur. N-am găsit altă listă mare.

## 3. Ce nu știu
- Închiderea lanțului plăcii a durat 24 s (23:54:07 → 23:54:31), față de 5 s la GC (`-randuri-513-semne.txt` r. 6–7). Copia pe stick: 460 ms față de 3.600 ms. Nu știu de ce; nu ține de diferența de cod (doar `gpu_i14.rs` r. 18790–18817 și o sumă doar în SIMULARE). Nu schimbă verdictul.

## 4. Propunere (în cuvinte, fără numere schimbate)
- În `PREDARE`-ul ZERO-ACC să intre și câștigul de RAM (2 GiB folosiți / ~3 GiB mapați), cu rândul `heap-ul inainte de pasi` ca dovadă — e un câștig pe care nu l-a socotit nimeni, folositor la M-1 și la brațul B.
- La orice drum nou care scrie zone mari prin `put_bytes`: lista din RAM costă 16 octeți la fiecare 4 octeți scriși (×4, cu dublarea până la ×5,5). Pentru zone mari, drumul de copiere prin bucata de RAM (ca la m / v) e cel bun.

Nu e o slăbiciune de siguranță.
