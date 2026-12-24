# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 04:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 14)

## Acum
- **Pasul 7 (R4), raportul pasului 3 cu 1.7 (Laboratorul, 04:16) — citit (doar numere): 57 de grupuri, 37 la fel.**
  R4-EN-MAT **30**, R4-BAC-RO 5, R4-BAC-MAT 2, R4-EN-RO **0** → **R4-EN = 30, sub pragul de 40.** Predicția 1.7:
  EN-MAT împlinită (36 tăiate, 30 la fel); BAC-MAT neîmplinită (2 / 14: formule citite în altă ordine); EN-RO neîmplinită.
- **De ce EN-RO = 0:** pe fiecare din cele 5 fișiere se taie curat 3 itemi „a. b. c. d.”, dar **baremul nu scrie litera
  cu semn** (nici „c)”, nici „c.”, nici „răspuns corect”). Bănuiala: litera singură („c 2p”).
- **Versiunea 1.8** (`3ebfcaf`; regula de comparare, pragul de 40 și `PREINREGISTRARE.md` `8c0037b5…` neschimbate):
  (1) la română se primește și litera fără semn, **doar când tot itemul din barem, fără punctaje, e doar litera** (cel mult
  „varianta” / „răspuns corect” / „litera” în față) — tot „exact o literă”; (2) semnele de control se scot din textul
  **ambilor** cititori (`pdftotext` le scrie, al meu nu); (3) numărători noi, doar numere: forma baremului fără literă
  (lungime, litere singure, cuvinte de legătură, câte variante apar întregi), numele semnelor necitite (17 itemi EN-MAT).
  **46 / 46 teste.** Cele 6 grupuri EN-MAT scoase de pază: paza a lucrat bine, nu le ating.
- **Predicția 1.8 (scrisă înainte):** EN-MAT 30; BAC-MAT 3; EN-RO ≥ 12 la fel dacă baremul scrie litera singură →
  **R4-EN ≥ 42**; altfel 0, iar numărătorii arată forma (atunci schimbarea merge întâi la centru).
PREDARE → centru: R4 1.8, de verificat, apoi Laboratorul rulează **doar pasul 3** (fișierele sunt pe TUF în
`~/kronos-r4-b`): `cd examene/r4/program && python3 -m unittest test_r4` → 46 OK, apoi
`python3 construieste.py --dest ~/kronos-r4-b --al-doilea pdftotext`. Înapoi: `raport_construire.json` + `SHA256SUMS`.
Sumele = `EXAMEN/SHA256SUMS_PROGRAME` (`a7655901…3b6a`; `construieste.py` `91c91716…`, `test_r4.py` `a4070655…`;
celelalte 5 neschimbate). De citit: `_LITERA_DOAR`, `litera_doar`, `litera_din_barem(doar_litera)`, `_CONTROL` în
`curata`, `forma_barem_fara_litera`, `semne_necitite`, `TestCititor18`; predicția în `EXAMEN/README.md` („… în 1.8”).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu raportul pasului 3 cu 1.8: număr grupurile R4-EN; dacă e sub 40, repar după numărătorii noi (1.9) sau întreb centrul.
## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.
## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.8 și pasul 3 pe TUF. **Kronos:** amestecul conversatie-2 (preluat ca S227).
## Blocaje / nevoie de Adrian
- **Pentru centru:** română „a. b. c. d.” și litera singură în barem (1.7, 1.8) — le scriu și în `PREINREGISTRARE.md` §3?
- **Pentru centru (doar dacă 1.8 nu ajunge):** dacă baremul scrie **textul** variantei corecte, nu litera, regula „exact o
  literă” nu-l primește; ar trebui o regulă nouă, scrisă înainte. Nu o fac singur.
- **Dacă R4-EN rămâne sub 40:** doar Adrian poate hotărî altă sursă pentru anii trecuți. Eu nu caut.
