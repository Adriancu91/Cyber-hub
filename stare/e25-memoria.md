GATA
# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-25 00:36 (ora României). Nota centrului din 24 dec, 18:01: (1) confirmarea la 16.384 era deja făcută în sesiunea de dinainte (`simG2/REZULTAT-V16384.md`, nu se confirmă); **(2) SIM-G3 gata**; (3) `simG/PENTRU-KRONOS.md` adus la zi. Totul e SIMULARE pe procesor, pe modele mici.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Mai vechi, neschimbate: `REZULTAT-PASUL-1.md`, `simM1/`, `REZULTAT-PASUL-3.md`, `sim4/`, `simT/`, `simG/REZULTAT.md`, `simG2/`.
- **SIM-G3:** `simG3/REZULTAT.md` (predicția `simG3/PREDICTIE.md`, commit b5dc07188, scrisă înaintea generărilor). Trei modele × 2 semințe: B0 (refăcut identic la bit), M8 = 8 × 256 (abia mai bun: 2,030 față de 2,036), M4x2 = B0 antrenat de 2 ori mai mult (1,917). λ ales pe reglaj: 0,4 / 0,4 / 0,35.
- **Răspunsul:** la argmax M8 **NU SCADE** (a2 160 din 200), M4x2 **SCADE PUȚIN** (Δa1 +148 % → +89 %, a2 112); toate STRICĂ. La 0,8 B0 „nu strică”, dar M8 și M4x2 **trec în „strică”** (la limită, numere mici). `c3` strică la argmax la toate.
- `simG/PENTRU-KRONOS.md`: brațul `c3` adăugat; secțiunea „Ce a adăugat SIM-G3” (400 de începuturi, 3 semințe ale tragerilor).
- PREDARE → centru: `simG3/REZULTAT.md`; se verifică cu `cod/simG3_verdict.py ../rezultate <iesire>` (din `cod/`): ies identic cu `rezultate/simG3/verdict.json` (refăcut o dată, `cmp` fără diferențe).
- PREDARE → kronos: `simG/PENTRU-KRONOS.md` (adus la zi).

## Ce urmează
- Nimic din SARCINA. Idei pentru centru, dacă vrea: memoria doar la scor (nu și la generare); o frână aleasă pe reglaj la modelul mai bun; M8 cu buget mai lung (a trecut de B0 abia la capăt).

## Ce n-a mers
- Prezicerile: notele (M8 prea optimist, M4x2 prea pesimist), λ (scade mai puțin decât am crezut), 0,8 „nu strică” (greșit), `c3` la 0,8 (greșit).
- Generările făcute în paralel cu antrenarea s-au încetinit (2 + 2 fire pe 2 nuclee); după 21:40 au rulat pe rând. Timpii nu sunt viteze.

## Blocaje
- Niciunul.
