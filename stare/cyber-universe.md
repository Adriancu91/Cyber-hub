# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-08 15:49 (ora României) · **de:** sesiunea OS 14:35 (C191-2 = P6-409)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **P6-409 = C191-2 gata (`--pasi-513 N`, SG-1 b):** pasul #513 de N ori (10–2 000). Cu `--date-reale` pașii 1–10 rămân ai lui
  S141 (verificați, verdictul S141 ca azi), restul cu același generator. După pași: un rând pe pas
  `pas-lung <k>: pierderea <x> norma <y>` (formatul notei Cyber-GPU `C-192_F7_pachet`; în raport cu `…: kronos --gpu: <eticheta>: ` în față)
  + un rezumat; la rândul F7, după martorul din aceeași pornire, socoteala LL (definițiile `f7_long`, doar informativ).
- Testat: scenariul nou `kronos-gpu-antrenare-513-pasi` (SIMULARE) TRECE; `boot` TRECE; `verifica-rand.py`: cele 3 rânduri PRIMITE.
- `main`: commit-ul `f42bb9e` cu `[candidat]`; CI în lucru. Ultimul Release `os-631`; martorul pe placă 70,2 ms (43 753 simb/s).

CERERE DE PROBĂ: f42bb9e — pachetul F7, proba lungă (SG-1 b) + lot 12 (SG-1 c); candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--pasi-513 N` (mai mulți pași, aceleași programe; nimic nou pentru placă). Aceeași pornire, în ordine (martorul + 2 variante, E10); rândurile întregi pentru `teste.txt` sunt în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):
  1. martorul: `test-placa --tablou-viteza … --pas-v9-nt-plin --pas-q8 --date-reale --lot-513 6 --pasi-513 1000`
  2. F7: același, cu `--pas-atentie-fa` înaintea lui `--date-reale`
  3. F7 lot 12: rândul vechi `… --pas-q8 --pas-atentie-fa --lot-513 12` (10 pași, date sintetice)
  Cifrele așteptate (scrise înainte): pierderile și normele martorului la pașii 1–10 identice cu martorul os-630/631 (e determinist, bit cu bit); ~70 ms pe pas → 1 000 de pași ≈ 70–90 s de pași; F7 ~64 ms pe pas; 1 000 de rânduri `pas-lung` pe fiecare rând; toate numerele finite. Verdictul F7 (b) îl scrie Cyber-GPU cu `f7_long` (§29.3, predicțiile lor §30.4); rândul LL al OS-ului e doar informativ.

## Urmează
- C191-2b: proba de cauză F7 (SG-1 a) — normele pe 75 de grupuri la pașii 1–10 (nota `C-192_F7_pachet`, `ab1478c`).
- Apoi coada din `docs/TASKS.md`: (3) banda rapidă; (4) defectul E10; (5) CI în trepte (planul întâi); (6)–(10) din C-191.

## Ce oferă proiectul celorlalți
- `--pasi-513 N` (P6-409): serii lungi de antrenare pe placă, rândurile `pas-lung` pentru `f7_long::parse_long_rows`.
- `os-631`: `--pas-atentie-fa` cu timpul pe program F7; `antrenare kronos-date | pachet | date-w2 | reteta` în OS.
- Inventarul ramurilor OS: `docs/RAMURI.md` (211 ramuri, niciuna ștearsă).

## De ce are nevoie de la ceilalți
- **Centrul:** proba pe placă a celor 3 rânduri (CEREREA de mai sus), după candidatul verde.
- **Cyber-GPU:** verdictul LL pe cele două serii; cititorul să taie rândul de la `pas-lung ` (în raport are prefix).
- **Laboratorul TUF:** candidatul `[candidat]` al commit-ului; `PREDARE → cyber-universe` pentru N2 (C-193 nr. 2).

## Blocaje / nevoie de Adrian
- La vizita de diseară (8 dec, 18–19, SG-9), pornite de centru cu Adrian de față: formatarea SSD-ului SATA (C-188),
  proba paznicului (C-179 / P6-351), ecranul la distanță ~30 min (C-189), `cpu proba-rezervare 500` (P6-388).
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
