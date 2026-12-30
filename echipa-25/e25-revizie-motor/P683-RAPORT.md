# P683-RAPORT — proba P6-680 pe forma nopții (`cand-908f` = `b976dc1`, 30 dec 05:42–05:54) față de predicția mea

`e25-revizie-motor`, sesiunea 72, 30 dec 2026, 08:28 (ora României). Cloud, fără placă; doar citire de rapoarte și de cod.
Surse (date): `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0554-randuri-513.txt` (r. 194, 241–254, 262–296, 315, 524),
`rezultate/2026-12-30-workstation-n680/REZULTAT.md`, `integrare/cyber-gpu/C-216/verdict_C-216_P6-680_noapte.md`; cod Cyber-GPU
`g0-g2-fundatie` @ `61b75ce` (doar citire). Predicțiile: `PREDICTIE-P683-b976dc1.md` (scrisă la 05:29, înaintea probei) și
`PREDICTIE-P683-RAPORT.md` (scrisă la 08:27, înaintea socotelii din §2). Pragurile nu s-au schimbat.

## 1. Predicția de la 05:29 față de raport — 9 / 10 DA (Q-3 NU)

| # | Predicția | Ce scrie raportul (rândul) | |
|---|---|---|---|
| D-1 | nimic nou de scriere pe disc în diff | — (citire de cod, sesiunea 71) | DA |
| D-2 | rândul nu scrie nimic în `/disk/antrenare/` | `punct.ck` 117.064 `20a67755…1c8c` la ambele capete; `punct-proba.ck` 4.000 neatins (REZULTAT §Disc) | **DA** |
| P-1 | doar locul micro-loturilor se schimbă | r. 241: `spatiul fiecaruia 77824 B`; aceleași 18 programe (r. 194) | **DA** — dar cifra veche scrisă de mine („în loc de 61.440”) e greșită pentru rândul acesta: aici era **73.728 B** (vezi §2) |
| P-2 | partea A doar pe procesor, înaintea pasului 1 | r. 242–254 stau înaintea r. 262 (pasul 1) | **DA** |
| P-3 | singura schimbare de nucleu = textul părții A | r. 242 `(lungimea listei dst, RO66-1)`, r. 254 `micro-lotul 2 (fara vecin dupa el, RO67-2)` | **DA** |
| Q-1 | sumele RP-1 neschimbate | r. 524: `b1e75b686157278d` / `e212f0c14e9f9797` | **DA** |
| Q-2 | `spatiul fiecaruia 77824 B`, verificarea DA | r. 241: `verificarea pe pas: DA` | **DA** |
| Q-3 | niciun micro-lot 0…2 peste 61.440 B pe pașii 1–12 (75 %) | r. 242–253: toate 48 la 71.936…72.448 B | **NU** |
| Q-4 | N-3b nu se poate citi aici | r. 194: fără faza pe bucăți | **DA** |
| Q-5 | pasul 3–10 în ±1 % de I16 (347,9 ms) | r. 269–290: 345,9…347,3 ms (−0,6…−0,2 %); mediana 2–200 348,1 ms (r. 315) | **DA** |

**Q-3 NU, cu motivul:** am luat pragul de 61.440 B din calculul Cyber-GPU 552 fără să întreb pe ce date era făcut — aceeași
greșeală pe care Cyber-GPU 554 o recunoaște pentru N-1. Pragul acela e al **datelor nopții** (~1.300 de simboluri distincte pe
micro-lot); rândul I16 rulează pe **loturi sintetice** (r. 194: MT19937, sămânța 0x164), cu ~2.800 de distincte. N-1 nu se
judecă pe rândul acesta, și nici Q-3. Rezultat negativ, notat ca atare.

## 2. Lămurirea 73.728 / 61.440 B, refăcută independent din cod — 5 / 5 DA (sigur)

Am refăcut socoteala Cyber-GPU (T554) **pe alt drum**: nu cu testul lor, ci cu o formulă citită de mine din cod și pusă față în
față cu rândurile măsurate. Drumul (urmărit de două ori):
- `batch_ram.rs` `staged` (r. 117–162): fiecare zonă urcată și fiecare rezultat ocupă în tranzit lungimea lui rotunjită la 256 B;
- `train_step.rs` r. 2896–2904: urcările unui lot pe simboluri sunt `tok`, `tgt`, `rows` (câte 3.072 de numere pe 4 octeți) și
  listele `off` (d + 1 numere) și `dst` (d numere), cu d = simbolurile distincte (`gpu-compute/src/layer.rs` r. 1268–1300);
- ies: pierderile pe rând (3.072 × 4 B), apoi norma (4 B → 256).

Deci, pentru un micro-lot 6 × 512: **tranzit(d) = 49.408 + 256 · (⌈d/64⌉ + ⌈(d+1)/64⌉)**, iar capătul pierderilor = tranzit − 256.
Programul `sim-tranzit/tranzit.py` (scris de noi; rulat pe raport):

| # | Predicția (08:27) | Ieșit | |
|---|---|---|---|
| F-1 | formula reface toate 48 de perechi din r. 242–253 | 48 / 48 la octet | **DA** |
| F-2 | d = 3.072 → 74.240 B (r. 241, `staging_len_max`) | 74.240 | **DA** |
| F-3 | tranzit > 73.728 de la d = 3.009; > 61.440 de la d = 1.473 | 3.009; 1.473 | **DA** |
| F-4 | capătul pierderilor > 61.440 de la d = 1.536 (T553-5) | 1.536 | **DA** |
| F-5 | media celor 48 de d în valoarea așteptată ± 3σ/√48 | 2.802,3 față de 2.801,3 ± 6,3 | **DA** |

**Concluzia (sigur):** calculul 552 și rândul plăcii nu se contrazic. Spațiul vechi = tranzitul **primului** lot rotunjit la
4 KiB: 71.936 → 73.728 B pe loturile sintetice, 59.648 / 60.160 → 61.440 B pe datele nopții. Spațiul nou (77.824 B) ține de formă,
nu de date: cel mai mare lot posibil (3.072 de distincte) are 74.240 B, cu 3.584 B rezervă. Pe simboluri, P6-680 acoperă orice lot.

## 3. Ce rămâne pentru noaptea de 5 ianuarie (pe datele reale)
- **R72-1 (sigur, din formulă):** pe simboluri, la noapte, un micro-lot ar fi trecut peste spațiul vechi de 61.440 B de la 1.473
  distincte (pierderile de la 1.536). Cu P6-680 nu mai contează; rândul N-1 al nopții rămâne doar informativ.
- **R72-2 (probabil):** N-3b (`spatiul fiecaruia 53248 B` pe bucăți) și N-1b (niciunul peste 40.960 B) se citesc în primele
  minute, în rândurile `tranzitul micro-loturilor` / `tranzitul pe procesor` ale fazei pe bucăți. O greșeală acolo oprește
  rularea (verificarea pe pas), nu trece în tăcere (R71-1). N-am refăcut formula pe bucăți (`batch_uploads_patches`); T553 al
  Cyber-GPU a făcut-o.
- **De acum, la mine:** la orice prag luat din primul lot scriu și pe ce date (sintetice / ale nopții).
