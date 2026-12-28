# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-28 02:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 28)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Partea D (5 ianuarie) primită de centru.
  Azi: am verificat numerele **martorului 513 pe CM-1** (Kronos S256, 27 dec 21:59) — doar numere, fără date.
- **S256 verificată:** sumele programelor 14 / 14 = hub; scurgerile 623 → 14 scoși (O 1 · C 11 · X 2) → 609, bucăți
  proprii rămase 0; **CM-D refăcut din părți = 1,373410** (M1, martorul) și 1,377802 (M2), ca în notă; `valabil` corect.
  Cei 14 scoși erau mai „ușori” pentru model (bpb pe 623 < pe 609) — semn că scoaterea prinde ce a văzut modelul.
- **Pragurile CM-1 §6 în cifre, față de martor:** „crește” CM-D ≤ 1,332208 · „nu crește” ≥ 1,373410 · paza CM-X ≤ 1,051366
  (se refac pe reuniunea scoaterilor când vin scurgerile liniei noi). Scris în `examene/conversatie-mica/PASUL_WORKSTATION.md`, „S256”.
- **De știut (fără să schimb pragul):** între două nopți ale aceluiași model, CM-D diferă cu 0,3 % (bine), dar CM-X cu
  10 % (doar 6.707 octeți) — paza CM-X de 1,03 e mai strâmtă decât zgomotul; o hotărăște Kronos în pre-înregistrarea B1.
PREDARE → kronos (prin centru): **verificarea S256** — `examene/conversatie-mica/PASUL_WORKSTATION.md`, „S256 — martorul 513”;
  programele neschimbate (`SHA256SUMS` 5 / 5, `construieste_cm.py` `62605286…2650`; `test_cm` 12 OK).
PREDARE → kronos (neschimbat): **CM-1 pașii 3–5** (abia după amestecul fixat); **R4 zero** `examene/r4/zero/`
  (`scurgeri_zero.py` `ad85bd83…624e`); **CTX-1** `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 și nota martorului pe reuniune —
  verific doar numerele, fără să schimb regula.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (programe, diagnostic, regula zero), conversatie-2, CM-1, planul D.

## De ce are nevoie de la ceilalți
- **Kronos (prin centru):** `surse_zero.json`; scurgerile R4 zero + CM-1 pe linia nouă în fereastra Windows (~3–4 ian).
- **Biblioteca (prin centru):** `scoate_din_set.py` cu lista CM-1 pe orice set cu paginile „Wikipedia:”, înaintea pachetului.

## Blocaje / nevoie de Adrian
- Niciunul. Licența Wikipedia (`dumps.wikimedia.org/legal.html`): o citește Laboratorul (nota centrului 27 dec 15:52); rămâne la riscuri.
