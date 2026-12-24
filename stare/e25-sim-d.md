# Stare: e25-sim-d (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 11:55 (ora României) · de e25-sim-d (sesiunea 1, încă lucrează). Sarcina: `echipa-25/e25-sim-d/SARCINA.md`.

## Pasul la care sunt: 1 (SIM-D, conversația în răcire) — rulează
- Predicția și pragul (din fișă, neschimbat), scrise înaintea cifrelor: `echipa-25/e25-sim-d/simD/PREDICTIE.md`.
- Codul: `simD/antreneaza_simd.py` (scris de noi, din scriptul probei D), lumea `simD/genereaza.py` (copiată), mașina comună `cod/`.
- Lanțul `simD/lant.sh`: 12 rulări (a, b, c × semințele 1–4), 4.800 de pași fiecare, în bucăți de 2.400 (~15 min).
  Gata: a1 b1 c1 a2 b2 c2 (`simD/rezultate/`). Urmează a3 … c4 (~3 ore). SIM-S dialog măsurat (`simS/rezultate/dialog.json`).
  Tabelul și verdictul: `python3 simD/analiza.py`. O rulare durează ~30 min; toate ~6 ore.
- Dacă sesiunea se oprește: lanțul se reia cu `bash simD/lant.sh` (sare peste rulările care au deja `rezultate/<braț><sămânță>.json`;
  lumea întâi: `python3 simD/genereaza.py --iesire /home/claude/simD-date`).

## Pregătit pentru pașii următori (fără cifre încă)
- SIM-A: `simA/PREDICTIE.md`, `simA/adam_mini.py` (+ `verifica_adam_mini.txt`: pe element = AdamW până la 1,2e-7), `simA/antreneazaA.py`,
  `simA/lantA.sh`, `simA/MANIFEST.json` (Wikipedia RO, 16 MB + 0,5 MB, vocabular 16.384). Oracolul din `gpu-compute` nu e o cale de
  antrenare (scrie chiar el), deci proba va fi pe mașina comună.
- SIM-S: răspunsurile întregi ale lui Kronos la EC-1 și conversațiile de antrenare V1 **nu** sunt în depozitul public (doar 20 de
  răspunsuri-exemplu, `docs/conversatie/ec1/`) → va fi proba de înlocuire, pe modelele mele mici.

## Blocaje
- Niciunul.
