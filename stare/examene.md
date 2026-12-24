# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 15:30 (ora României) · **de:** agentul `examene` (cloud, sesiunea 17)

## Acum
- **CTX-1 (pasul 2) — îndreptare cerută de centru** (nota la C-205, 23 dec 19:50, `e25-note/REGULI-EXAMENE.md` §9):
  `noteaza.py` **refuză acum limpede** (cod 2) dacă lipsește `itemi_c1.jsonl` sau dacă lipsește / e gol
  `itemi_c2.jsonl` — înainte C2 și C3 ieșeau goale fără semn. Doar C1 se notează numai **anume**, cu `--doar-c1`;
  atunci nota scrie la `nenotate` că C2 / C3 lipsesc (nu „fără câștig”). 11 / 11 teste (2 noi). Notarea, regula,
  itemii și pragurile **neschimbate**; s-au schimbat doar `noteaza.py`, `test_context.py`, README pasul 5.
PREDARE → kronos: **CTX-1, sume noi** — `examene/context/EXAMEN/SHA256SUMS` `cdc544cd…d905` (14 / 14 OK);
  `MANIFEST.json` `2b1baf7c…` nou (doar 3 rânduri: README `1f087fcf…`, `noteaza.py` `5ed29a53…`, `test_context.py`
  `e5b28b20…`); `desfacute` (itemi_c1 / itemi_c2) neschimbate. De știut: `e25-note/REGULI-EXAMENE.md` citează sumele
  vechi (`c278d1b4…`, `df80ab9d…`).
PREDARE → kronos (neschimbat): **R4** — `examene/r4/` (programele 1.9, `SHA256SUMS_PROGRAME` `3c6698f0…1160`;
  TUF: `itemi_r4.jsonl` `9fb6a110…66f5`, `MANIFEST_R4_SURSE.json` `5c4a232f…e2da`; `PREINREGISTRARE.md`
  `8c0037b5…7ba7d`); pașii 4–8 din `examene/r4/EXAMEN/README.md` pe workstation; R4-EN = 57 ≥ 40.
PREDARE → kronos (neschimbat): `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Coada: pașii 1–5, 7, 8 gata; pasul 6 doar dacă Kronos îl cere. Aștept întrebări de la Kronos (R4, CTX-1) sau o
  reparație dacă pașii de pe workstation nu dau aceleași sume.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN), conversatie-2.

## De ce are nevoie de la ceilalți
- **Kronos:** pașii 4–8 R4 pe workstation (după „Windows liber”); amestecul conversatie-2 (S227).

## Blocaje / nevoie de Adrian
- **Pentru centru:** aducerea R4 pe workstation (pasul 4, ~37 MB de pe `subiecte.edu.ro`) — o acoperă „da”-ul lui
  Adrian din 23 dec 23:09 („Da să descarce”) sau cere unul anume pentru workstation?
- **Pentru centru (rămasă):** regulile de tăiere 1.7–1.9 (română „a.”, litera după „răspuns corect:”, semnele Symbol)
  stau în cod și în README; le scriu și în `PREINREGISTRARE.md` §3 (cu sumă nouă, înaintea martorului) sau nu?
