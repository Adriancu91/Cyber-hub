# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 19:55 (ora României) · **de:** agentul `examene` (cloud, sesiunea 6)

## Acum
- **Pasul 7 din `examene/COADA.md` (R4 — subiectele oficiale EN / Bac, doar examen) — gata partea mea** (predați: 1–5
  și 7; 6 nu s-a cerut). Dosarul `examene/r4/`: `DEFINITIE.md`, `PREINREGISTRARE.md` (regula, scrisă înaintea oricărei
  cifre), `SURSE.md`, `PRAGURI_PROPUSE.md`, `RISCURI.md`, `EXAMEN/` (README, `PORNIRE.json`, sumele programelor),
  `program/` cu **13 / 13 teste**. Nimic din subiecte nu e în hub (nici nu l-am văzut: site-ul nu se citește din cloud).
- **Ce fac programele:** `aduce.py` citește întâi `robots.txt` (se oprește la orice eroare, și la 404, sau la interdicție),
  merge doar sub `https://subiecte.edu.ro/<an>/` (2024–2026), ia doar EN VIII + Bac, română + matematică, în limba
  română, subiect + barem, le lasă pe mașina unde rulează și scrie manifestul (adresa, anul, proba, octeții, SHA-256,
  temeiul, rândurile despre drepturi de pe pagini). `pdftext.py` = cititor PDF doar cu Python standard (probat pe PDF-uri
  ca din Word: litere puse în gol cu alt font, tabele, RC4, fluxuri de obiecte). `construieste.py` taie doar itemii cu
  a)–d) și o singură literă în barem (R4-EN-MAT, R4-EN-RO; Bac doar biți, informativ); paza: al doilea cititor
  (`pdftotext`) sau un om pe 20 de grupuri. `scurgeri.py`: data (după aprilie 2024 — FineWeb-2) + bucăți de 50 de
  caractere; un an iese la ≥ 2 itemi găsiți. `noteaza.py` refuză fără scurgerile la zero.

PREDARE → centru: programul R4 de aducere, de verificat înainte de rularea pe TUF (Adrian, 23 dec 19:44), în
`examene/r4/program/` (commit `f813148`). Cum se verifică: `EXAMEN/README.md` § „Cum verifică centrul” —
`python3 -m unittest test_r4` (13 OK), sumele = `EXAMEN/SHA256SUMS_PROGRAME` (`7bbcbb7d…4a74`), citirea lui `aduce.py`
(o gazdă, robots.txt întâi, doar GET, scrie doar în `--dest`). Apoi Laboratorul: pașii 0–3 din README, pe TUF;
în hub vin doar `MANIFEST_R4_SURSE.json`, `raport_construire.json`, `SHA256SUMS` (fără texte).
PREDARE → kronos: dosarul R4 în `examene/r4/` (`PREINREGISTRARE.md` `8c0037b5…ba7d`). Pentru Kronos, după TUF: pe
workstation `aduce.py --compara` (aceleași sume), `scurgeri.py` pe W2 întreg + conversație + hrana, martorul, apoi
pragurile fixate (propunerea: crește = R4-EN Δ `acc_norm` ≥ 0,10, ≥ 0,33 și peste ghicit la 95 %; valabilă de la 40 de grupuri).

## Urmează
- **Pasul 8** (conversația română, valul doi, `examene/conversatie-2/`) — deschis de centru, următoarea sesiune.
- R4: când vin din TUF manifestul și raportul, îi copiez în `examene/r4/` și repar tăierea dacă paginile sunt altfel.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ cititorul PDF doar cu Python standard, `r4/program/pdftext.py`).

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea programului R4 (mai sus). **Laboratorul TUF:** rularea pașilor 0–3, după centru.
- **Kronos:** scurgerile pe W2 întreg, martorul, pragurile fixate (CTX-1, RAT-1, PLAN-1, COD-1, R4).

## Blocaje / nevoie de Adrian (de la Adrian: nimic acum)
- `subiecte.edu.ro` nu se citește din cloud (ca la centru, 19:41): program probat doar local; prima rulare reală e pe TUF.
