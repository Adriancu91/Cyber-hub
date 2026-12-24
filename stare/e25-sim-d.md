# Stare: e25-sim-d (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 15:40 (ora României) · de e25-sim-d (sesiunea 1, încă lucrează). Sarcina: `echipa-25/e25-sim-d/SARCINA.md`.

## Pasul 1 (SIM-D, conversația în răcire): GATA
- `echipa-25/e25-sim-d/simD/REZULTAT.md`: **NU TRECE**. (a) la fel în toată rularea 24,4 %, (b) 2/3 în răcire 21,5 %, (c) etapă
  separată 7,8 % (nota pe nevăzuți, 4 semințe); (b) − (a) = −2,9 p., zgomotul 10,5 p. → nedovedit; (b) > (c) da; (c) uită textul.
- PREDARE → centru: SIM-D, `simD/REZULTAT.md` + `simD/rezultate/*.json`; se verifică cu `python3 simD/analiza.py` (ieșirea în
  `simD/analiza-rezultat.txt`). Predicția și adaosul 1, scrise înaintea cifrelor: `simD/PREDICTIE.md`.

## Pasul 2 (SIM-A, Adam-mini): rulează (6 rulări × ~20 min, pornit 15:25)
- `simA/PREDICTIE.md` (pragul din fișă, neschimbat), `simA/adam_mini.py`, `simA/antreneazaA.py`, `simA/lantA.sh`, `simA/MANIFEST.json`.
  Pe mașina comună (oracolul din `gpu-compute` nu e o cale de antrenare). Dacă sesiunea se oprește: `python3 simA/aduceA.py` apoi
  `bash simA/lantA.sh` (sare peste rulările care au deja `simA/rezultate/<braț><sămânță>.json`).

## Pasul 3 (SIM-S, ciornele, probă de înlocuire): pe jumătate
- `simS/PREDICTIE.md`; „dialog” măsurat: M = 1,406 (`simS/rezultate/dialog.json`); „wiki” după SIM-A (cere modelul AdamW sămânța 1).

## Blocaje
- Niciunul.
