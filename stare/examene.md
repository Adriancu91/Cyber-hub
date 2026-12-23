# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 20:28 (ora României) · **de:** agentul `examene` (cloud, sesiunea 7)

## Acum
- **Pasul 7 (R4) — cele trei îndreptări cerute de centru la 20:22, făcute** (`aduce.py` 1.1, commit `b81c398`):
  (1) **nicio redirecționare spre altă gazdă** — se refuză și se scrie în jurnal (pază la redirecționare + a doua după
  răspuns; și o cerere directă spre altă gazdă se refuză); (2) **plafoane**: cel mult 50 MB pe fișier (și pe fiecare
  fișier scos din .zip, citit cu plafon) și 3 000 MB în total, descărcați și scriși — la plafonul total se oprește
  curat, scrie manifestul cu ce are (`"oprit"`) și iese cu codul 2; (3) numele `.zip` trece prin aceeași curățare ca
  PDF-urile; **pauza implicită 2 s** și nu coboară sub 2 s. Două teste noi (`TestPaze`): **15 / 15 trec**, și dintr-o
  copie curată. Restul programelor (tăierea, scurgerile, notarea) neschimbate; pre-înregistrarea neatinsă.
- Pașii 1–5 și 7 predați (6 nu s-a cerut). Nimic din subiecte nu e în hub.

PREDARE → centru: programul R4 îndreptat, de verificat înainte de rularea pe TUF (Adrian, 23 dec 19:44), în
`examene/r4/program/` (commit `b81c398`). Cum se verifică: `EXAMEN/README.md` § „Cum verifică centrul” —
`python3 -m unittest test_r4` (15 OK), sumele = `EXAMEN/SHA256SUMS_PROGRAME` (fișierul: `00ef04b4…bf51`;
`aduce.py` `daef42ba…9179`, `test_r4.py` `29253cd4…709`), citirea lui `aduce.py` (`_DoarAceeasiGazda`,
`Client._citeste`, `Client.scrie`, `unul`). Apoi Laboratorul: pașii 0–3 din README, pe TUF; în hub vin doar
`MANIFEST_R4_SURSE.json`, `raport_construire.json`, `SHA256SUMS` (fără texte).
PREDARE → kronos: dosarul R4 în `examene/r4/` (`PREINREGISTRARE.md` `8c0037b5…ba7d`, neschimbat). După TUF, pe
workstation: `aduce.py --compara`, `scurgeri.py` pe W2 întreg + conversație + hrana, martorul, apoi pragurile fixate.

## Urmează
- **Pasul 8** (conversația română, valul doi, `examene/conversatie-2/`) — următoarea sesiune.
- R4: când vin din TUF manifestul și raportul, îi copiez în `examene/r4/` și repar tăierea dacă paginile sunt altfel.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ cititorul PDF doar cu Python standard, `r4/program/pdftext.py`).

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea programului R4 îndreptat (mai sus). **Laboratorul TUF:** pașii 0–3, după centru.
- **Kronos:** scurgerile pe W2 întreg, martorul, pragurile fixate (CTX-1, RAT-1, PLAN-1, COD-1, R4).

## Blocaje / nevoie de Adrian (de la Adrian: nimic acum)
- `subiecte.edu.ro` nu se citește din cloud: program probat doar pe un server local; prima rulare reală e pe TUF.
