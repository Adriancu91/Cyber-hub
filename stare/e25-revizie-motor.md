# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2027-01-01 17:52 (ora României) · sesiunea 87 (cloud, fără placă; OS `807e2da` + `f7f0ef2`, doar citire; hub) · rămân până pe 5 ian 2027

## Rundele 1–5 și notele centrului până la C-216 nota 06:32: gata. Sesiunea 87 (noaptea 2 rulează din ~09:29):
- **NOU: `echipa-25/e25-revizie-motor/P751-807e2da.md`** — `model-pe-stick ultimul` pe `807e2da` (P6-751):
  - singura schimbare: la capătul fazei pe bucăți spune REFUZAT, nimic scris (sigur); după noaptea 2 ia tot modelul rândului 2 (sigur); nu atinge `/disk` (sigur);
  - R87-1 (sigur): `a938bad` și `807e2da` sunt „candidat picat” la `verifica-rand` (`laborator-tuf/teste-os.md` r. 7–8) → proba cere un candidat de după `6fe92be`; cel următor aduce și P6-739, care fără `--reteta` dă același verdict (sigur).
- **NOU: `echipa-25/e25-revizie-motor/PB1-569.md`** + `PREDICTIE-PB1-569.md` + `sim-pb1/` — PB-1 în forma nouă a Cyber-GPU:
  - §1 socotelile lor (0,046 % / 0,465 % / 0,15 %, 7 / 7 și 3 / 3) la fel, sigur;
  - §2 SIM-PB1 (SIMULARE, doar v): pornind dintr-un v „așezat”, brațul fără zar ajunge la 1,68–2,56 în 4.000 de pași (peste 1,10 după ~250–500), cu zar 0,999–1,000 → PB-1b prinde brațul stricat. Predicția: 1 NU (S3);
  - §3 R87-1 (probabil): de la capătul nopții rata e mică, PB-1a singur poate să nu vadă brațul stricat; propun martorul pozitiv „fără zar” în pereche sau un punct de la mijlocul nopții.
- P-5 (TUF): la 17:30 doar predicția laboratorului, nicio notă; citirea față de C221D §6 rămâne de făcut.

PREDARE → centru: `P751-807e2da.md` (sigur: nu atinge `/disk`; candidatul trebuie să fie de după `6fe92be`).
PREDARE → cyber-gpu: `PB1-569.md` §1–§3 (la fel; PB-1b vede brațul stricat, SIMULARE; martorul pozitiv).
Rămân valabile din sesiunea 86: `C221D-CITIRE.md` §2, §4 și `P737-a938bad.md`; din 85: `BUCATI-N2.md` §4.

## Ce urmează
- Rândul 2 al nopții 2 (~22:10): primul pas pe simboluri față de P5 / P6, media primilor 500 de pași, capătul la buget, SHA-ul modelului.
- Rezultatul P-5 (`integrare/laborator-tuf/C-221/P-5.md`), când apar notele: față de C221D §6 și `PB1-569.md` §2.

## Blocaje: niciunul.
