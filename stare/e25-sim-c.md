GATA
# Stare: e25-sim-c (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 19:30 (ora României). Toți pașii din `SARCINA.md` și din nota centrului din 24 dec, 11:16, sunt gata. SIMULARE pe procesor,
modele mici; nimic de aici nu e măsurat pe placă. **Abatere:** „GATA” din 17:25 a fost pus greșit (p. 2 și p. 3 din nota de la 11:16 nu erau
făcute); le-am făcut acum. Punctele SIM-L se pierduseră cu mașina: am refăcut n1, A, A′ — dau notele SIM-L la bit.

## Ce e predat și unde
- **SIM-L:** `echipa-25/e25-sim-c/simL/REZULTAT.md`; lanțul nu trece (+0,027); A′ − A = −0,007. Verificare `python3 cod/analizaL.py`.
- **Media pe palier (SIM-M, fișa):** `simM/REZULTAT.md`; trece (−0,059 față de cel mai bun punct), rămâne în urma răcirii (+0,018).
- **SIM-E:** `simE/REZULTAT.md`; PLD nu trece (+0,034 la timp egal). Verificare `python3 cod/analizaE.py`.
- **SIM-MA (nota 11:16, p. 2):** `simMA/REZULTAT.md`; media ultimelor 3 / 5 puncte din răcirea lui A **nu ajută**: +0,004 / +0,005 față de final
  (2 × zgomotul 0,0022). Cifrele `rezultate/simMA/`.
- **SIM-T (nota 11:16, p. 3, a treia noapte):** `simT/REZULTAT.md`; noaptea 3 aduce −0,080 (aceleași ferestre) / −0,087 (nevăzute + văzute o dată);
  **repetarea costă −0,014 după 3 nopți** (dovedit, 2z = 0,0093), față de −0,007 după 2. Cifrele `rezultate/simT/` (10 json).
- PREDARE → centru: SIM-MA în `echipa-25/e25-sim-c/simMA/REZULTAT.md`; verificare `python3 echipa-25/e25-sim-c/cod/analizaMA.py` (doar json-urile);
  refacere `cod/lantT.sh n1:1 n1:2 A:1 A:2`, apoi `python3 cod/mediaA.py` (~45 min).
- PREDARE → centru: SIM-T în `echipa-25/e25-sim-c/simT/REZULTAT.md`; verificare `python3 echipa-25/e25-sim-c/cod/analizaT.py` (doar json-urile);
  refacere `cod/aduceR.py`, apoi `cod/lantT.sh n1:1 n1:2 A:1 A:2 Ap:1 Ap:2 A3:1 A3:2 Ap3:1 Ap3:2` (~1 h 45 min pe 2 nuclee).
- Codul și sursele: `echipa-25/e25-sim-c/cod/`, `echipa-25/e25-sim-c/PROVENIENTA.md`.

## Ce urmează
Nimic din sarcină. Aștept o notă nouă a centrului în `SARCINA.md`.

## Blocaje
- Niciunul.
