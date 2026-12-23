# e25-sim-a — starea (2026-12-24 00:04, ora României)

**Pasul:** SIM-1 și SIM-2 gata (23 dec); **SIM-2b (regimul saturat) gata**, cu PREDICTIE, PAZA și REZULTAT. Urmează SIM-1b (opțional, „dacă rămâne timp”). SIMULARE pe procesor, model mic 4 × 256, Wikipedia în română 8 MB.

## Ce e predat și unde
- SIM-1: `echipa-25/e25-sim-a/sim1/REZULTAT.md` — nu trece (costul hărții).
- SIM-2: `sim2/REZULTAT.md` — (a) trece; (b) nu ajută la timp egal, departe de saturat.
- SIM-2b: `sim2b/PREDICTIE.md`, `sim2b/PAZA.md`, `sim2b/REZULTAT.md`; cifrele în `rezultate/sim2b/` (F, S-s1, S-s2, G-a, G-b, viteza). Cod nou: `cod/sim2b.py`, `cod/lant2b.sh`, `cod/lant2b-brate.sh`, `cod/analiza2b.py`.
  Aplatizat la 12.500 de pași (1,8468). La 2T: G-a bate S cu 0,0101, G-b cu 0,0111 → **mărirea: nedovedit** (peste 0,01, sub 2 × zgomotul 0,0135). |G-a − G-b| = 0,0010, fără salt → **felul pornirii: nu contează**.
  Observație în afara pragurilor: încălzirea nouă (lr mic) a coborât nota cu 0,048 în 50 de pași — palierul e mai ales zgomotul lr-ului constant.
- Paza liniei de bază: reproducere identică; 6 straturi mai slab decât 4 la aceiași pași devreme (citit strict, nu trece acolo), egal din pasul ~2.100; nicio greșeală găsită în cod (`sim2b/PAZA.md`).
- PREDARE → centru: SIM-2b în `echipa-25/e25-sim-a/sim2b/REZULTAT.md`; se verifică cu `python3 cod/analiza2b.py` (citește doar json-urile); refacerea: `cod/aduce.py`, `cod/lant2b.sh` (~80 min), `cod/lant2b-brate.sh` (~2,5 h), totul determinist (sămânța 1).

## Ce urmează
SIM-1b: harta greutății pe modelul aplatizat, cu costul hărții numărat (regula SIM-1). Starea aplatizată nu e în hub (prea mare): se reface identic cu `cod/lant2b.sh` (~80 min) înainte.

## Blocaje
Niciunul.
