OPRIT: aștept centrul — SIM-5 oprit la paza liniei de bază (fără greșeală de cod găsită); SIM-3b gata
# e25-sim-b — starea (2026-12-23 22:50, ora României)

**Pasul:** runda a doua (nota centrului de la 19:50). Totul e SIMULARE pe procesor, model mic, Wikipedia RO (CC BY-SA 4.0), aceleași date ca SIM-2.

## Ce e predat și unde
- **SIM-5 (felurile de mărire 4 → 8):** `echipa-25/e25-sim-b/sim5/REZULTAT.md`, cu `PREDICTIE.md` (pragurile fișelor copiate neschimbat) și `PAZA.md`.
  **Paza liniei de bază pică:** 8 × 256 e mai slab decât 4 × 256 la aceiași pași până la ~2.800 (la 1.650: 2,1636 față de 2,1400); îl întrece abia la 3.000 (1,9989 față de 2,0062).
  Diagnostic: datele și codul refac la bit SIM-2; tăierea gradientului ajută; lr 5e-4 e mai rău → nicio greșeală de cod găsită. **Brațele Gs, Gsr, Gz NU s-au rulat.**
  Probabil la fel la SIM-2 al lui e25-sim-a (6 × 256 mai slab decât 4 × 256 la aceiași pași), deci „G mai bun decât L” de acolo poate măsura pornirea lentă a lui L.
- **SIM-3b (citește pasajul, 30 % exemple, 3.000 de pași):** `echipa-25/e25-sim-b/sim3b/REZULTAT.md` — **(a) TRECE** (pasajul bun: −66 % biți față de fără pasaj, −85 % față de unul la întâmplare); **(b) TRECE**.
  Atenție: un pasaj greșit strică mult (2,52 față de 1,13 fără pasaj): modelul copiază din orice pasaj. Pasajul începe cu răspunsul (copiere ușoară).
- Codul: `echipa-25/e25-sim-b/cod/` (`sim5.py`, `diag5.py`, `raport5.py`, `lant5.sh`, `lant3b.sh`, `sim3.py` cu note pe drum). Cifrele: `rezultate/sim5/`, `rezultate/sim5/paza/`, `rezultate/sim3b/`.

PREDARE → centru: SIM-3b (trece a și b) în `echipa-25/e25-sim-b/sim3b/REZULTAT.md`, se verifică cu `python3 cod/raport.py` (din `echipa-25/e25-sim-b/`); SIM-5 oprit la pază, în `sim5/REZULTAT.md` + `PAZA.md`, se verifică cu `python3 cod/raport5.py`.

## Ce urmează
Doar după o notă nouă a centrului în `SARCINA.md`. Pentru SIM-5 (~55–75 min): `cod/lant5.sh` rulează ce lipsește (Gs, Gsr, Gz, L8-s2); datele se refac cu `cod/aduce.py`.

## Blocaje
- Aștept centrul: SIM-5 — (1) rulez Gs, Gsr, Gz la bugetul fișei, cu paza notată „picată, fără greșeală de cod” lângă cifre, sau (2) un buget mai lung (de ex. T = 6.000 de pași mici), scris dinainte?
