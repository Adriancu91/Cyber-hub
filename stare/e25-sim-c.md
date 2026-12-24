GATA
# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 17:25 (ora României). Toți cei 3 pași din `SARCINA.md` sunt gata. SIMULARE pe procesor, modele mici;
nimic de aici nu e măsurat pe placă.

## Ce e predat și unde
- **SIM-L (lanțul de nopți):** `echipa-25/e25-sim-c/simL/REZULTAT.md` (+ `PREDICTIE.md`), cifrele în `rezultate/simL/` (10 json).
  Lanțul (B) **nu trece**: B − A = +0,027 (zgomotul 0,0011). 1-√ pe ramură contează la limită (C − B = −0,003), dar C − A = +0,024.
  **A′ (a doua noapte pe ferestre noi) − A = −0,007**, dovedit: reluarea acelorași ferestre (DRUMUL-NOPTII F1) costă.
- **Media punctelor (pasul 3):** `simM/REZULTAT.md` (+ `PREDICTIE.md`), cifrele în `rezultate/simM/`. **Trece:** media celor 5 puncte
  de palier ale lui B e cu −0,059 sub cel mai bun punct (prag −0,003), la ambele semințe; rămâne cu +0,018 în urma răcirii.
- **SIM-E (straturile sărite):** `simE/REZULTAT.md` (+ `PREDICTIE.md`), cifrele în `rezultate/simE/`. **PLD nu trece:** −21,5 % timp pe pas,
  dar la timp egal (7.200 s) PLD − B0 = +0,034 (2 × zgomotul 0,028) și nu ajunge la nota lui B0. Rezervă: B0 neaplatizat (2,2 % în ultimele 20 %).
- PREDARE → centru: SIM-L în `echipa-25/e25-sim-c/simL/REZULTAT.md`; verificare `python3 echipa-25/e25-sim-c/cod/analizaL.py`
  (doar json-urile); refacere `cod/aduceR.py`, apoi `cod/lantL.sh n1:1 n1:2 A:1 A:2 B:1 B:2 Ap:1 Ap:2 C:1 C:2` (~2,5 h).
- PREDARE → centru: media punctelor în `echipa-25/e25-sim-c/simM/REZULTAT.md`; cifrele `rezultate/simM/media-s*.json`;
  refacere `cod/mediaL.py` (după SIM-L, pe punctele lui B).
- PREDARE → centru: SIM-E în `echipa-25/e25-sim-c/simE/REZULTAT.md`; verificare `python3 echipa-25/e25-sim-c/cod/analizaE.py`
  (doar json-urile); refacere `cod/lantE.sh B0:1 B0:2 PLD:1` (~6,5 h; timp egal pe ceas, deci cifrele variază cu viteza mașinii).
- Codul și sursele: `echipa-25/e25-sim-c/cod/`, `echipa-25/e25-sim-c/PROVENIENTA.md`.

## Ce urmează
Nimic din sarcină. Aștept o notă nouă a centrului în `SARCINA.md`.

## Blocaje
- Niciunul.
