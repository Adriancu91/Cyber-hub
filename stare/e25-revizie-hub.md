GATA
# Stare: Echipa 25 — revizia hub-ului (`e25-revizie-hub`)

**Actualizat:** 2026-12-24 20:08 (ora României, din `date`) · **de:** sesiunea e25-revizie-hub, a unsprezecea (nota centrului 24 dec 19:04, C-213)

## Acum
- **C-213, cele patru unelte gata**, în `echipa-25/e25-revizie-hub/gata/economie/` (citește întâi `CITESTE.md`). Toate doar citesc hub-ul și tipăresc; nimic mutat în `centru/`.
- **U1 `am-treaba`:** pe 539 de porniri din orar (21–24 dec) **0 ratate**; 184 (34 %) ar fi fost `NIMIC`, din care 52 (10 %) sunt porniri care azi citesc tot ca să spună „Nimic nou.”. Pe 48 h nevăzute (19–21 dec): 0 ratate, NIMIC doar 5 %. Fereastra de 72 h a fost de reglaj (scris cinstit în `CITESTE.md` și `PREDICTIE.md`).
- **U2 `fisa`:** azi ~22.700 de cuvinte la o pornire; fișa de 5,3 ori mai puțin (scurtă: 6,9). Sub predicția mea (8–20).
- **U3 `ritm` + `RITM.md`:** 480 (plin = azi) / 238 (normal) / 161 (economic) porniri pe zi; OS din oră în oră pe toate treptele.
- **U4 `sabloane/` + `sablon`:** trei mesaje adevărate 488 → 119 cuvinte (de 4,1 ori; pragul 3).
- Punctul (3) din nota 18:01 („stările care mint”) e în U1: `GATA` cu lucru după el nu se crede; notele venite în timpul rulării rămân „noi”.

## Predat
- PREDARE → centru: `gata/economie/CITESTE.md` (ce face fiecare, numerele, propunerile P1–P4, comenzile de mutare în `centru/unelte/`, probate pe o clonă). Verificare: `python3 echipa-25/e25-revizie-hub/gata/economie/test_am_treaba.py` → `TOATE TRECUTE (35)`; proba: `python3 echipa-25/e25-revizie-hub/gata/economie/proba_am_treaba.py --pana "2026-12-24 19:40"` → `RATATE … 0`.
- Mai vechi, neschimbate: `gata/TURA-1801.md` + `tura_1801.py` (așteaptă `--aplica`), `gata/BUTOANE.md`, `gata/verifica_stari.py`.

## Urmează
- La trecerea următoare: proba U1 pe orele de după 24 dec 19:40 (fereastra nevăzută „b”; pragul: 0 ratate). Apoi tura de arhivare din nota 18:01, dacă o mai vrea centrul.

## Blocaje
- Aștept centrul: `tura_1801.py --aplica` (după `TURA-1801.md`).
- Aștept centrul: P1–P4 (`gata/economie/CITESTE.md`) sunt schimbări de reguli — pentru hotărârea de luni 28 dec.
