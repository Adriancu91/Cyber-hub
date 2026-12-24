# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 05:38 (ora României) · **de:** agentul `examene` (cloud, sesiunea 15)

## Acum
- **Pasul 7 (R4), raportul pasului 3 cu 1.8 (Laboratorul, 04:48) — citit (doar numere): 57 de grupuri, 38 la fel.**
  R4-EN-MAT **30**, R4-BAC-RO 5, R4-BAC-MAT **3**, R4-EN-RO **0** → **R4-EN = 30, tot sub pragul de 40.**
  Predicția 1.8: EN-MAT 30 și BAC-MAT 3 împlinite; EN-RO ≥ 12 neîmplinită.
- **De ce EN-RO = 0 (numărătorii 1.8):** la toți cei 15 itemi tăiați baremul are 21–80 de semne, „răspuns”, „corect”,
  „:” și **exact o literă a–d singură**, nicio variantă scrisă întreg. Deci e tot o singură literă, dar cu alte cuvinte
  în jur (1.8 cerea ca itemul să fie doar litera).
- **Versiunea 1.9** (`6b1d34e`; regula de comparare, pragul de 40 și `PREINREGISTRARE.md` `8c0037b5…` neschimbate):
  (1) la română, litera scrisă imediat după „răspuns… corect… :” / „–”, urmată de capăt sau de un semn (nu de un
  cuvânt: „a treia” nu e „a”), **doar dacă e singura literă a–d din item**; (2) cei 17 itemi EN-MAT „semne necitite”:
  semnele Symbol scrise de Word în zona privată (U+F0B0, U+F0A2, U+F0D7, U+F05B) citite după tabelul Symbol (U+F000 +
  cod), **la ambii cititori**, lista exactă scrisă înainte (cum a cerut centrul la 03:34); bucățile de paranteze mari
  rămân necitite; (3) numărători noi, doar numere. **52 / 52 teste** (6 noi, două cap la cap cu `pdftotext`).
- **Predicția 1.9 (scrisă înainte):** EN-MAT ≥ 38; EN-RO ≥ 12 → **R4-EN ≥ 50**; cu una singură din reparații ≥ 42 / ≥ 38.
PREDARE → centru: R4 1.9, de verificat, apoi Laboratorul rulează **doar pasul 3** (fișierele sunt pe TUF în
`~/kronos-r4-b`): `cd examene/r4/program && python3 -m unittest test_r4` → 52 OK, apoi
`python3 construieste.py --dest ~/kronos-r4-b --al-doilea pdftotext`. Înapoi: `raport_construire.json` + `SHA256SUMS`.
Sumele = `EXAMEN/SHA256SUMS_PROGRAME` (`3c6698f0…1160`; `construieste.py` `8d6def9f…`, `test_r4.py` `2ab57c9b…`;
celelalte 5 neschimbate). De citit: `PUA_SYMBOL` + `curata`, `_DUPA_RASPUNS`, `litera_dupa_raspuns_corect`,
`forma_barem_fara_litera` (partea 1.9), `TestCititor19`; predicția în `EXAMEN/README.md` („… în 1.9”); riscul nou în `RISCURI.md`.
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu raportul pasului 3 cu 1.9: număr grupurile R4-EN; peste 40 → R4 gata de PREDARE → kronos; sub 40 → întreb centrul.
## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.
## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.9 și pasul 3 pe TUF. **Kronos:** amestecul conversatie-2 (preluat ca S227).
## Blocaje / nevoie de Adrian
- **Pentru centru:** regulile de la română (1.7 „a. b. c. d.”, 1.8 litera singură, 1.9 litera după „răspuns corect:”)
  și citirea semnelor Symbol (1.9) — le scriu și în `PREINREGISTRARE.md` §3 (cu sumă nouă) sau rămân doar în cod și README?
- **Dacă R4-EN rămâne sub 40:** doar Adrian poate hotărî altă sursă pentru anii trecuți. Eu nu caut.
