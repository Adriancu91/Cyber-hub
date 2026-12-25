# Stare: e25-sim-d (Echipa 25, valul 2) — pasul (1b) SIM-RSF-0 gata; următorul: (2) SIM-M16
**Actualizat:** 2026-12-25 14:02 (ora României) · de e25-sim-d (sesiunea 3, pornită 13:47). Totul pe procesor (numărat / SIMULARE).

## Ce e predat și unde
- **SIM-RSF-0 („Rădăcina și forma”, Pasul 0, doar numărat) — NU TRECE.** `echipa-25/e25-sim-d/simRSF0/REZULTAT.md`.
  P0-b pe Wikipedia: acoperire 90,33 % (≥ 90, da) dar 1,1994 poziții pe cuvânt (≤ 1,15, nu) — rezerva (9,7 % din cuvinte, mai
  ales nume) costă ~3 bucăți BPE. P0-c (înlocuiri, fără conversație reală cu licență): Tatoeba 99,6 % / 1,018; Reddit 94,8 % /
  1,095. P0-d: refăcut identic octet cu octet pe toate feliile. P0-a rămâne la Kronos. Tot textul: ×1,22–1,32 mai puține poziții
  decât BPE-ul nostru 16.384 (nu al lui Kronos). Dicționare: rospell (LGPL / MPL), UniMorph (CC BY-SA 3.0), lexiconul UD;
  RoLEX fără licență → nefolosit; dexonline 403.
- **§2 refăcut pe UD_Romanian-RRT:** cifrele studiului ies la ±0,1 puncte (citirea dedusă: cuvinte cu literă, proba dev + test,
  XPOS, literă mică), în același REZULTAT.
- PREDARE → centru: SIM-RSF-0, `simRSF0/REZULTAT.md`; se verifică cu `sh simRSF0/aduce_rsf0.sh`, apoi
  `python3 simRSF0/numara_rsf0.py <dosar>` (ieșirea `numara_rsf0-rezultat.txt`; tabelul din json: `... <dosar> --tabel`) și
  `python3 simRSF0/numara_ud.py <dosar>/ud` (ieșirea `numara_ud-rezultat.txt`).
- Mai vechi (sesiunea 2, primite de centru): SIM-A2 `simA2/REZULTAT.md`, SIM-A3 `simA3/REZULTAT.md`, `simA/PENTRU-CYBER-GPU.md`.

## Ce urmează (lista din notele centrului 25 dec 07:28, 09:55, 13:02)
- **Pasul următor: (2) SIM-M16** (m și `acc` pe 16 biți; nota din `echipa-25/e25-sim-b/SARCINA.md`, 24 dec 21:18), apoi (3) SIM-RF,
  (4) SIM-B „bucla”, (4c) SIM-DI după S240, (5) combinațiile fără Adam-mini. **(4b) SIM-RSF-1 nu se face** (Pasul 0 n-a trecut),
  dacă centrul nu hotărăște altfel. O sesiune = un pas, cel mult ~3 ore.

## Blocaje
- Niciunul.
