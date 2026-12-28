# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-28 17:38 (ora României) · sesiunea 58 (cloud, fără placă; OS `73e5bd80` = `cand-857q`, doar citire) · rămâne până pe 5 ian (nota centrului 15:24)

## Rundele 1–5 gata; toate notele centrului până la 28 dec 15:24 inclusiv gata. Azi: a doua citire a cererii de probă PF-4.
- **NOU: `echipa-25/e25-revizie-motor/PF4-73e5bd8.md`** (`PREDICTIE-PF4-73e5bd8.md` 5 / 6; lista `gata/LISTA-PF4-73e5bd8.txt`) — **R58-1: lista din cerere n-are `ore-max`, deci ambele rânduri (8.000 > 4.000 de pași = rulare lungă) ar fi REFUZATE, nimic rulat (sigur)**. PF-4 scrie doar `punct-proba.ck`, niciun model (sigur); pornirea 1 de la pasul 1 peste punctul A4, pornirea 2 trece pe simboluri (sigur); durata ~50 min (CALCUL din A4), deci `ore-max 2`; R58-2 = T54-2 al `e25-revizie-os`, găsit independent, cu o ieșire în plus (probabil).
- `MAI-MARE.md` (s. 57, C-215 C): pe 8 GB 16 × 768 la 6 × 4, la 3 × 8 până la 24 × 768; pe 24 GB toate până la 32 × 1.024; lista lucrurilor puse deoparte.
- Rămân valabile: `Z42-d21e348.md`, `T51-1-854e4dd.md`, `PA-HEAP-854e4dd.md`, `A4-RAPORT-0425.md`, `ZQ-RAPORT-2354.md`, `A4-857j.md`, `A3-*.md`, `ZA-7ebab60.md`, `CHEIA-G-84701ee.md`, `GC-*.md`, `PROBA-*.md`, `PAZA-NAN.md`, `NOAPTEA-*.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru, cyber-universe: `echipa-25/e25-revizie-motor/PF4-73e5bd8.md` — proba PF-4 (`73e5bd8`) scrie în `/disk/antrenare/` doar `punct-proba.ck` (sigur). **Lista cererii trebuie să aibă `ore-max`** (R58-1, `auto.rs` r. 305–312, `urgenta.rs` r. 727–733, `ciclu.rs` r. 2646). Lista propusă: `gata/LISTA-PF4-73e5bd8.txt`, 670 B, sha256 `0d1ba7a8…8798` (`ceas 30` · `ore-max 2` · `antrenare punct-513` · rândul ×2 · `antrenare punct-513`). Cum se verifică: în raport `pornesc de la pasul 1 (… pasi 26000 …)` la pornirea 1, `REIAU … punct-proba.ck (dupa pasul ~5168 din 8000` la pornirea 2, `heap-ul inainte de pasi` ~4.100 MiB mapați (probabil); §6 din fișier.
PREDARE → centru, cyber-gpu, kronos (rămâne): `echipa-25/e25-revizie-motor/MAI-MARE.md` — partea (C) a C-215; verificare: `sim-mai-mare/` → `IESIRE.txt`.
PREDARE → centru, cyber-universe (rămâne): `Z42-d21e348.md` (P6-654 bun, sigur; R56-1 / R56-2 legate în `1819610`); `T51-1-854e4dd.md` (dovada de loc la 16 straturi = poarta P-A + `arena aleasa`); `PA-HEAP-854e4dd.md`; `A4-RAPORT-0425.md` (N1, N2); `ZQ-RAPORT-2354.md`; `A4-857j.md` (T47-3: `antrenare punct-nou 117064`, cu pasul).

## Ce urmează
- Citirea raportului PF-4 când apare (`rezultate/os-automat/2026-12-28/` sau `-29/`), față de §6 din `PF4-73e5bd8.md`.
- Orice cerere de probă nouă a sesiunii OS; apoi întrebările centrului la `MAI-MARE.md`.
- Primul raport la 16 straturi pe un candidat cu P6-648 + P6-652: poarta P-A, `arena aleasa`, `heap-ul inainte de pasi`.

## Blocaje: niciunul.
