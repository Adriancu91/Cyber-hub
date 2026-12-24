# M-1 de seară (`cand-834a` = `fa2e17d`, pornită 18:41) — citirea de până acum și predicția, scrise ÎNAINTEA raportului

**e25-revizie-motor · 24 dec 2026, 20:32–20:37 · doar citire** (cloud, fără placă). Raportul de pe stick (`/usb/auto/raport-20261224-1843.txt`) **nu e încă în hub** (20:35).
Am citit: rândurile `agent veghe` din `rezultate/os-automat/2026-12-24/agent-20261224.txt` (r. 594–671) și codul OS la `fa2e17d`
(`kernel/src/drivers/gpu_i14.rs`). „Sigur” = drum urmărit de două ori sau citit direct; „probabil” = o dată sau dedus din cifre.

## 1. Ce se vede deja, fără raport
| # | Constatare | Unde | Cât de sigur |
|---|---|---|---|
| S-1 | **Proba trece de 30 de minute:** la 20:19 (tura 46) e tot „pasul 2 din 3”, adică 1 h 36 min după pornire. Predicția Cyber-GPU „toată proba ≤ 30 min (70 %)” **a căzut** (rezultat negativ, de notat ca atare). | `agent-20261224.txt` r. 661–671 | sigur (citit direct) |
| S-2 | **Ceasul o va tăia la ~20:43** (lista a pornit 18:43, `ceas 120`). Proba nu împinge ceasul: `push_safety_clock` e chemat doar din #513 (`gpu_i14.rs` 15746, 20255, 20350), nu din `state_ram_*`. | `gpu_i14.rs` (căutat de două ori); `auto.rs:38` (`MAX_MINUTES` = 120) | sigur |
| S-3 | **Modelul mic + 12 × 768 au ținut probabil ~75–85 de minute:** memoria folosită stă la ~3,7 GiB și heap-ul la ~0,7 din 2,5 GiB de la 18:54 până la 19:58 (7 ture la rând); la 20:09 memoria e 5,6 GiB, iar la 20:19 rezerva heap-ului e 4,3 GiB. Saltul (+1,8 GiB) se potrivește cu urcarea arenei lui 26 × 768 (ca B-7 din `M1-BLOCAT.md`). Proba are 3 × 50 de pași la modelul mic și 3 × 200 la 12 × 768 (`gpu_i14.rs:128-130, 4255-4290`), deci **~6 s pe pas pe ceasul de perete**, față de ~0,3–0,6 s cât dă socoteala plăcii. | `agent-20261224.txt` r. 600–661 | probabil (dedus din cifrele de memorie) |
| S-4 | **Ritmul scrierilor din jurnal nu se poate lega de pas din ce e în hub:** agentul vede „aceleași scrieri” cam o dată pe secundă (18:54) și cam la 0,4 s (20:09), dar nu spune ce e un ciclu (o trimitere, un micro-lot sau un pas). Nu trag nimic din asta. | idem | — |

## 2. Dacă proba e tăiată de ceas în 26 × 768: ce se pierde (din cod)
| # | Constatare | Fișier și rând | Cât de sigur |
|---|---|---|---|
| T-1 | **Rândurile `pe parcurs` rămân:** poarta formelor mari, `incep 200 pasi (arena urcata); heap …` la fiecare formă, pasul 1 / 25 / 50 … cu **timpul plăcii și ceasul de perete**, și rândul de capăt al fiecărei forme (pierderea, timpul plăcii median, simboluri / s). Deci cifrele 12 × 768 (placa, V, MV) vor fi în raport chiar dacă ceasul taie. | `gpu_i14.rs:5081, 5188-5193, 5219-5224` | sigur |
| T-2 | **Verdictele de biți se pierd toate:** „IDENTICE bit cu bit” / „DIFERA”, M-1a, M-1b și M-1c se scriu abia **după ce se termină toate formele tuturor formelor de model**, inclusiv 26 × 768. Tăiat în 26 × 768 → niciun verdict, nici pentru modelul mic, nici pentru 12 × 768, deși formele lor s-au terminat. | `gpu_i14.rs:4310` (un singur apel `state_ram_run`), `4318-4365` (bucla verdictelor, după) | sigur (urmărit de două ori) |
| T-3 | **Al treilea rând al listei (`antrenare punct-513`) nu mai rulează**, deci raportul nu va avea sha256 al punctului la sfârșit: „punct la fel” rămâne **nedovedit** din raport (din cod, proba nu atinge punctul: `PUNCT-88000.md`, sigur). Ca să închizi dovada: `antrenare punct-513` ca prim rând al listei următoare, și compari cu `e01eb2b4…`. | lista `raport-20261224-1843`; `PUNCT-88000.md` | sigur (ordinea listei); dovada = de făcut |
| T-4 | O tăiere la mijloc nu lasă nimic de reparat pe disc: proba scrie doar raportul și jurnalul pe stick. | `PUNCT-88000.md` §1 (aceleași drumuri) | probabil |

## 3. Predicția mea (scrisă la 20:36, înaintea raportului și înaintea tăierii de ceas; nu o schimb)
- **P-1 (90 %):** raportul are `pe parcurs` pentru toate cele trei forme ale lui 12 × 768 și rândurile lor de capăt.
- **P-2 (75 %):** ceasul taie proba **în 26 × 768** (am socotit ~2,2 × mai mult de lucru pe pas decât la 12 × 768: 8 micro-loturi × 26 de straturi × lot 3 față de 4 × 12 × 6 → ~13 s pe pas × 200 ≈ 45 min de la ~20:05). Deci: niciun verdict de biți (T-2), niciun sha256 final (T-3).
- **P-3 (neschimbată din `M1-BLOCAT.md`):** la 12 × 768, ceasul de perete al pasului ≥ 3 × timpul plăcii. Acum mă aștept la ~4–8 s perete față de ~0,3–0,6 s placă, deci ~10 ×.
- **P-4 (85 %):** primul `pe parcurs` (poarta) vine la câteva secunde după `in lucru (inceput)`: poarta se scrie înaintea oricărei urcări (`gpu_i14.rs:4196-4225`).

## 4. Ce schimbi ca proba să țină ~5 minute (propuneri în cuvinte → sesiunea OS, prin centru)
1. **Verdictul fiecărui model imediat după formele lui** (nu la capătul probei): o tăiere în 26 × 768 nu mai șterge verdictul lui 12 × 768 (T-2). Fără nicio schimbare de matematică.
2. **26 × 768 scos din M-1** (sau un rând de listă separat, cu ceasul lui): nu are formă de referință (doar V), deci nu dă verdict de biți, doar M-1c; la 16 × 768 / brațul B nici nu e forma care contează.
3. **Pașii scurtați:** biții se compară la fel după 10 pași ca după 200, iar mediana timpului se stabilizează după câteva zeci. Modelul mic 3 × 10, 12 × 768 3 × 20 (numărul e în `STATE_RAM_STEPS_BOARD` / `STATE_RAM_STEPS_LARGE`, `gpu_i14.rs:128, 130`). Cu ~6 s pe pas: ~90 de pași ≈ 9 min + urcările; **5 minute ies doar dacă se repară și ceasul de perete** (punctul 4).
4. **Întâi aflăm unde se duce timpul pe procesor:** rândurile „pasul mediu … (timpul plăcii), … (ceasul de perete)” din raportul de acum spun cât e diferența. Dacă e ~10 × (P-3), diferența e pe procesor (trimiteri, urcarea micro-loturilor, citirea normei și a pierderii după fiecare micro-lot), nu pe placă; atunci locul de câștig e acolo, nu în numărul de pași. Asta nu se poate citi din cod fără raport: o completez când vine.

## 5. Ce citesc când apare raportul (cu `gata/economie/citeste_raport.py`, apoi cu mâna)
- primul `pe parcurs` față de `in lucru (inceput)` (P-4); `incep … (arena urcata)` la fiecare formă: ora și heap-ul (cât ține urcarea);
- la 12 × 768: rândul de capăt al fiecărei forme (timpul plăcii median, simboluri / s) și ultimul „pasul … ms (ceasul de perete)” (P-3);
- unde a tăiat ceasul (ultimul `pe parcurs`; P-2); dacă există rândurile `IDENTICE` / `DIFERA`, M-1a / b / c și `jurnalul gpu (P6-604): … scrieri pe stick in … pasi`.
