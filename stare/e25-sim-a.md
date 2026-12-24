GATA

# e25-sim-a — starea (2026-12-24 11:30, ora României)

**Pasul:** toți pașii gata: SIM-1, SIM-2, SIM-2b, SIM-R, SIM-N (23–24 dec) și acum **SIM-R2 (felia repetată)**, cerută de centru
în locul lui SIM-1b (nota din 24 dec, 05:18). SIMULARE pe procesor, model 4 × 256, Wikipedia în română 24 MB + felie din Tatoeba.

## Ce e predat și unde
- SIM-1: `echipa-25/e25-sim-a/sim1/REZULTAT.md` — nu trece (costul hărții).
- SIM-2: `sim2/REZULTAT.md` — (a) trece; (b) nu ajută la timp egal.
- SIM-2b: `sim2b/REZULTAT.md` — mărirea: nedovedit; felul pornirii: nu contează.
- SIM-R: `simR/REZULTAT.md` — până la 2 treceri nu costă; 4 treceri +0,038; 8 +0,16; 16 +0,82.
- SIM-N: `simN/REZULTAT.md` — la calcul egal lanțul e mai rău (+0,016); 1-√ ajută pe ramură (−0,004).
- **SIM-R2:** `simR2/PREDICTIE.md` (în hub la 08:50, înaintea cifrelor; §6 brațul m la 09:47), `simR2/REZULTAT.md`; cifrele în
  `rezultate/simR2/` (a-s1/s2, f16-s1/s2, f4-s1, f16r-s1, m-s1). Cod nou: `cod/simR2.py`, `cod/aduceT.py`, `cod/lantR2.sh`,
  `cod/analizaR2.py`; manifestul feliei `date/MANIFEST-T.json`.
  Felia (10 %, conversație Tatoeba, 16 treceri) **strică textul mare: da** (+0,025, prag 0,0067) și **se învață pe de rost: da**
  (+0,668, prag +0,213). Diagnosticul m (felia scoasă din pierdere): +0,027 → costul vine din Wikipedia înlocuită, nu din repetare.
  f4 (text de felie de 4 ori mai mare): +0,014 pe Wikipedia, +0,122 pe de rost (sub prag), cea mai bună pe proba feliei.
  f16r (felia doar la final): cea mai rea, +0,051 și +0,97. Paza: a reface SIM-R a la ultima cifră. Zgomotul 0,0034.
- PREDARE → centru: SIM-R2 în `echipa-25/e25-sim-a/simR2/REZULTAT.md`; se verifică cu `python3 cod/analizaR2.py` (citește doar
  json-urile); refacerea: `cod/aduceR.py`, `cod/aduceT.py`, `cod/lantR2.sh` (~25 min pe braț); determinist.

## Ce urmează
Nimic: toți pașii din `SARCINA.md` sunt gata. Aștept o notă nouă a centrului, dacă e cazul.

## Blocaje
Niciunul.
