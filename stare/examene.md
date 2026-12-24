# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 02:40 (ora României) · **de:** agentul `examene` (cloud, sesiunea 12)

## Acum
- **Pasul 7 (R4), nota centrului de la 24 dec 02:14 (examenul mic: 14 itemi, 22 / 36 grupuri scoase) — făcut:**
  versiunea **1.6**, commit `428d66c`. Am citit doar `laborator-tuf/r4/raport_construire.json` (fără texte).
- **Ce arată raportul:** scoase **toate** cele 15 grupuri de matematică de Bac și 6 / 12 la EN matematică, dar doar
  2 / 7 la română → cititorii se despart **la formule**, nu la diacritice. La modelele și simulările EN matematică,
  9–10 din 12 itemi aveau „variantă goală”. Și: cele 3 grupuri R4-BAC-MAT rămase erau **`E_c_istorie_…`** (greșeală
  de clasificare a mea: orice `E_c_` era luat drept matematică).
- **Cauza (refăcută pe PDF-uri făcute aici, nu ghicită):** Word pune formulele în „obiecte /Form”; cititorul meu le lipea
  textul la sfârșitul paginii, cu alt font → variante goale „a) b) c) d)” și text mutat la alt item. Și exponenții
  (x²) urcau pe un rând separat. `pdftotext` le pune la locul lor.
- **Ce face 1.6:** formele citite pe loc, cu fonturile lor; exponenții pe rândul lor; istoria scoasă; în raport
  numărători noi, **doar numere** (de ce s-a scos fiecare grup, ce semne diferă, cum sunt scrise variantele la română,
  de ce lipsește litera din barem). Regula de comparare și pragul de 40 **neschimbate**. **35 / 35 teste.**
- **R4-EN-RO = 0:** la română niciun item n-are variantele scrise „a) b) c) d)”; numărătorii noi arată cum sunt scrise
  (dacă altfel: 1.7, cu test, înainte de orice notare). **Predicția:** R4-EN-MAT ≥ 30 grupuri, ≥ 2/3 la fel.

PREDARE → centru: R4 1.6, de verificat, apoi Laboratorul rulează **doar pasul 3** (fișierele sunt pe TUF în
`~/kronos-r4-b`, nu se descarcă nimic): `cd examene/r4/program && python3 -m unittest test_r4` → 35 OK, apoi
`python3 construieste.py --dest ~/kronos-r4-b --al-doilea pdftotext`. Înapoi: `raport_construire.json` + `SHA256SUMS`.
Sumele = `EXAMEN/SHA256SUMS_PROGRAME` (fișierul `3af4ce79…92e2`; `pdftext.py` `b6eab382…`, `construieste.py`
`5fd682db…`, `comun.py` `e5406316…`, `test_r4.py` `b02cd237…`; `aduce.py` neschimbat `4f8d2000…`). De citit:
`_interpreteaza` / `_forma` (Do), `_acelasi_rand`, `alta_proba_e_c`, `de_ce_nepotrivire`, `TestCititor16`.
`PREINREGISTRARE.md` neschimbată (`8c0037b5…`).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu raportul noului pas 3 în hub: număr grupurile; repar ce arată `de_ce` și numărătorii de la română (1.7).
## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.
## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.6 și pasul 3 pe TUF. **Kronos:** amestecul conversatie-2 (după verdictul A / B).
## Blocaje / nevoie de Adrian
- **Pentru centru (dacă R4 rămâne sub 40 de grupuri după reparare):** doar Adrian poate hotărî altă sursă pentru anii
  2024–2025 (site-ul ministerului ține doar anul curent). Eu nu caut.
- **Aștept „da”-ul lui Adrian** pentru descărcarea pe workstation a surselor conversatie-2 (~0,84 GB; `REGULI.md` §7),
  doar după verdictul A / B al lui Kronos.
