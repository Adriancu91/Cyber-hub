# e25-sim-a — starea (2026-12-24 04:55, ora României)

**Pasul:** SIM-1, SIM-2, SIM-2b gata (23–24 dec); **SIM-R (proba repetării) gata** acum, cu PREDICTIE și REZULTAT. Urmează, dacă
rămâne timp: lanțul de nopți A / B / C (`e25-cercetas/fise/R-lant-nopti.md`), apoi SIM-1b. SIMULARE pe procesor, model 4 × 256.

## Ce e predat și unde
- SIM-1: `echipa-25/e25-sim-a/sim1/REZULTAT.md` — nu trece (costul hărții).
- SIM-2: `sim2/REZULTAT.md` — (a) trece; (b) nu ajută la timp egal.
- SIM-2b: `sim2b/REZULTAT.md` — mărirea: nedovedit; felul pornirii: nu contează.
- **SIM-R:** `simR/PREDICTIE.md` (în hub înaintea cifrelor), `simR/REZULTAT.md`; cifrele în `rezultate/simR/` (9 brațe +
  `comune.json`). Cod nou: `cod/simR.py`, `cod/aduceR.py` (24 MB, aceeași probă și același vocabular), `cod/lantR.sh`,
  `cod/analizaR.py`, `cod/comunR.py`.
  Fraza: **până la 2 treceri nu costă (+0,007, la marginea zgomotului, o sămânță); de la 4 treceri costă +0,038 biți pe octet;
  la 8 +0,16; la 16 +0,82.** Zgomotul 0,0034. „Repetarea ține”: **NU** (b − a = 0,038 > 0,0067). „Formula se potrivește”:
  **NU** (c − a = 0,82, prezis 0,14 ± 50 %). La 16 treceri nota pe probă are un fund pe la 6,3 treceri, apoi urcă.
  Atenție la citire: la noi textul unic e sub numărul de parametri (0,46 simboluri / parametru la 4 treceri); pentru Kronos contează raportul lui real.
- PREDARE → centru: SIM-R în `echipa-25/e25-sim-a/simR/REZULTAT.md`; se verifică cu `python3 cod/analizaR.py` (citește doar
  json-urile); refacerea: `cod/aduceR.py`, `cod/lantR.sh` (~4 h), `cod/comunR.py`; determinist.

## Ce urmează
Lanțul de nopți A / B / C din `fise/R-lant-nopti.md` (nota centrului 22:34: „apoi, dacă rămâne timp”), apoi SIM-1b. Termenul: 25 dec 09:00.

## Blocaje
Niciunul.
