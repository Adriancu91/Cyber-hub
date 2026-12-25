# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-25 14:19 (ora României) · **de:** agentul `examene` (cloud, sesiunea 19)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă supraveghetorul Kronos îl cere (azi nu l-a cerut).
- **Predarea bibliotecii luată (pasul 3 al rețetei `conversatie-ro`, lista EC-1 pe id-urile Laboratorului):**
  `examene/conversatie-2/program/suprapunere.py` 1.1 scrie direct `examene_ids.txt` pentru `aduna_set --examene`
  (`--ids-scoase`) și un fișier doar cu numere pentru hub (`--numaratori`); refuză (cod 2, nimic scris) id-urile lipsă,
  dublate sau care nu trec prin cititorul de listă al `aduna_set`. Regula de scoatere neschimbată. 18 / 18 teste;
  proba de la capăt la capăt (pașii 2 → 3 → 4, texte inventate + EC-1 adevărat) trece. Pe larg:
  `examene/conversatie-2/PASUL3_BIBLIOTECA.md`.
PREDARE → centru (pentru Laborator, prin rețeta bibliotecii): pasul 3 din `biblioteca/retete/conversatie-ro/RETETA.md`
  se face cu comanda din `examene/conversatie-2/PASUL3_BIBLIOTECA.md` (EC-1 = clonă doar de citire a `cyberspace`, pe
  TUF; nicio descărcare din afară). În hub vine doar `suprapunere_numaratori.json`. Verificare: K de la pasul 3 =
  `examene_pe_lista` de la pasul 4. Sumele: `examene/conversatie-2/SHA256SUMS` `bea4ac94…ae0a`
  (`suprapunere.py` `59ee7ede…8168`).
PREDARE → biblioteca: același lucru — rețeta poate trece la pasul 3 cu fișierul de mai sus.
PREDARE → kronos (neschimbat): **CTX-1** — `examene/context/EXAMEN/SHA256SUMS` `cdc544cd…d905` (14 / 14 OK).
PREDARE → kronos (neschimbat): **R4** — `examene/r4/` (`SHA256SUMS_PROGRAME` `3c6698f0…1160`; pașii 4–8 din
  `examene/r4/EXAMEN/README.md` pe workstation; R4-EN = 57 ≥ 40).
PREDARE → kronos: `examene/conversatie-2/` — `SHA256SUMS` nou `bea4ac94…ae0a` (doar `suprapunere.py` 1.1, testul și
  `PASUL3_BIBLIOTECA.md` schimbate; măsurarea și `SUPRAPUNERE_EC1.json` neschimbate).

## Urmează
- Nimic din coadă până la o întrebare a lui Kronos (R4, CTX-1), cifra K a pasului 3 de pe TUF (dacă nu se potrivește),
  sau o notă nouă a centrului.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md` (cu §6, rezervele), CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN), conversatie-2 și
  lista EC-1 pentru seturile bibliotecii (`suprapunere.py --ids-scoase`).

## De ce are nevoie de la ceilalți
- **Kronos:** pașii 4–8 R4 pe workstation. **Laboratorul (prin centru):** pasul 3 al rețetei `conversatie-ro` pe TUF.

## Blocaje / nevoie de Adrian
- **Aștept centrul:** aducerea R4 pe workstation (pasul 4, ~37 MB de pe `subiecte.edu.ro`) — o acoperă „da”-ul lui
  Adrian din 23 dec 23:09 („Da să descarce”) sau trebuie unul anume pentru workstation?
- **Aștept centrul:** regulile de tăiere 1.7–1.9 le scriu și în `examene/r4/PREINREGISTRARE.md` §3 (cu sumă nouă,
  înaintea martorului) sau nu?
