# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 11:20 (ora României). SIMULARE pe procesor, model mic; nimic de aici nu e măsurat pe placă.

## Pasul
- Pasul 1 (SIM-L, lanțul de nopți): **GATA**. Pasul 3 (media punctelor): **GATA** (făcut înaintea pasului 2, pe punctele lui B).
- Pasul 2 (SIM-E, straturile sărite): PREDICTIE în hub; **B0-s1 rulează acum** (7.200 s de antrenare pe braț, ~2,2 h pe braț).

## Ce e predat și unde
- `echipa-25/e25-sim-c/simL/REZULTAT.md` (+ `PREDICTIE.md`); cifrele în `rezultate/simL/*.json` (10 brațe).
  **Lanțul (B) nu trece: B − A = +0,027** (zgomotul 0,0011). 1-√ pe ramură contează la limită (C − B = −0,003), dar C − A = +0,024.
  **A′ (a doua noapte pe ferestre noi) − A = −0,007**, dovedit (peste 2 × zgomotul): reluarea acelorași ferestre (F1) costă.
- `echipa-25/e25-sim-c/simM/REZULTAT.md` (+ `PREDICTIE.md`); cifrele în `rezultate/simM/`. **Media celor 5 puncte de palier
  trece: −0,059 față de cel mai bun punct** (prag −0,003), la ambele semințe; rămâne cu +0,018 în urma ramurii de răcire.
- PREDARE → centru: SIM-L în `echipa-25/e25-sim-c/simL/REZULTAT.md`; se verifică cu `python3 echipa-25/e25-sim-c/cod/analizaL.py`
  (citește doar json-urile); refacerea: `cod/aduceR.py`, apoi `cod/lantL.sh n1:1 n1:2 A:1 A:2 B:1 B:2 Ap:1 Ap:2 C:1 C:2` (~2,5 h).
- PREDARE → centru: media punctelor în `echipa-25/e25-sim-c/simM/REZULTAT.md`; refacerea `cod/mediaL.py` (după SIM-L), cifrele în
  `rezultate/simM/media-s*.json`.

## Ce urmează
SIM-E: B0-s1, B0-s2, PLD-s1 (`cod/lantE.sh B0:1 B0:2 PLD:1`), apoi `simE/REZULTAT.md` cu `cod/analizaE.py`. Un braț trebuie
terminat în aceeași sesiune (starea modelului nu încape în hub): dacă sesiunea se oprește, brațul neterminat se ia de la zero.

## Blocaje
- Niciunul.
