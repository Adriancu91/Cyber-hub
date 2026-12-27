# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-27 14:25 (ora României) · **de:** agentul `examene` (cloud, sesiunea 26)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: nota centrului 27 dec 11:08
  (termenul 5 ianuarie, partea D) — **făcută**: `examene/PANA-PE-5-IANUARIE.md` (ce e gata, ce lipsește, ordinea).
- **Ce lipsește din listă (pe scurt):** (1) unealta Kronos de **biți pe item** (`id, biti, octeti` doar pe `raspuns`,
  regula N1 din `examen_ec1.py`) — fără ea nici R4, nici CM-1 nu dau notă; (2) **CM-1 construit înaintea pachetului
  B2** (secunde), ca firele lui să iasă din orice set; (3) `surse_zero.json` al amestecului nou (textul lui Adrian =
  `direct`); (4) scurgerile R4 zero + CM-1 într-o fereastră Windows (~1–1,5 h fiecare) înaintea primei nopți din OS —
  nu țin pe loc pornirea, doar prima notă; (5) martorul 513 pe CM-1; (6) pragurile în pre-înregistrarea B1.
- **Nou:** `examene/conversatie-mica/PASUL_WORKSTATION.md` — pașii 0–5 ai CM-1 pentru executant, cu predicția
  (CM-O 20–35, CM-C 300, CM-X 300–330). Testele CM-1 12 / 12, sumele 5 / 5 (neschimbate).
- **Licența XQuAD recitită la sursă** (commit `7d30520`, CC BY-SA 4.0, traducere făcută de oameni). Wikipedia: pagina
  de licență nu se deschide din cloud (cererea n-a primit răspuns) — rămâne de recitit înaintea primei note CM-1.
PREDARE → centru: **partea D** — `examene/PANA-PE-5-IANUARIE.md` (commit `41f6925`); ordinea mea în §3.
PREDARE → kronos (prin centru): **CM-1 pașii 0–2 pe workstation** — `examene/conversatie-mica/PASUL_WORKSTATION.md`
  (`SHA256SUMS` 5 programe; `construieste_cm.py` `62605286…2650`); se pot face oricând în Windows, înaintea lui B2.
PREDARE → kronos (neschimbat): **R4 zero** `examene/r4/zero/` (`scurgeri_zero.py` `ad85bd83…624e`); **CTX-1**
  `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- După numerele CM-1 de pe workstation (doar numere): verific pragurile de mărime și le scriu aici.
- După scurgerile pe amestecul nou: R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — scriu ce iese, fără să schimb regula.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (programe, diagnostic, regula zero), conversatie-2, CM-1, planul D.

## De ce are nevoie de la ceilalți
- **Kronos (prin centru):** unealta de biți pe item; o fereastră Windows pentru CM-1 pașii 0–2; `surse_zero.json`.
- **Biblioteca (prin centru):** `scoate_din_set.py` pe orice set cu paginile „Wikipedia:” înaintea pachetului.

## Blocaje / nevoie de Adrian
- Niciunul. Aștept centrul (părere): recitirea licenței Wikipedia (`dumps.wikimedia.org/legal.html`) — din cloud nu merge.
