# SIM-A2 — Adam-mini la mai mare și mai lung, cu rețeta lui Kronos — predicția (scrisă 2026-12-24 20:10, ÎNAINTEA cifrelor probei)

Cerută de centru în nota din 24 dec 19:15 (`../SARCINA.md`). Totul e **SIMULARE pe procesor** (2 fire), pe mașina comună
(`../cod/model.py`, PyTorch), nu pe placă și nu pe oracolul din `gpu-compute` (motivul: `../simA/PREDICTIE.md`, „De ce nu pe oracol”).

Singurele cifre văzute înainte: verificările (`verifica_reteta.txt`: Adam-mini cu toate blocurile pe element = AdamW cu rețeta
lui Kronos până la 1,2e-7 după 20 de pași; `verifica_reluare.txt`: reluarea din stare dă aceleași greutăți, la zero) și viteza
pe 30 de pași la sămânța 9 (nefolosită în probă): ~1,0 s pe pas la AdamW și ~0,8 s la Adam-mini, la 8 × 256. Nicio pierdere.

## Ce rulez
- **Modelul:** 8 × 256 (4 capete), fereastră 128, vocabular 16.384 (același vocabular și aceeași probă nevăzută ca la SIM-A,
  `MANIFEST.json`): 10.545.664 greutăți. Adam-mini: 58.048 de v-uri în loc de 10.545.664.
- **Textul:** Wikipedia în română (CC BY-SA 4.0, scris de oameni), același fișier și amestec ca la SIM-A, dar **28 MB** de
  antrenare (7,25 mil. simboluri) ca să nu repet textul de două ori; 0,5 MB ținuți deoparte (133 de articole, 997 de ferestre).
- **Bugetul:** **4.000 de pași** (de 2 ori SIM-A), fiecare cu **4 micro-loturi × 4 ferestre × 128** = 2.048 de simboluri pe pas
  (8,2 mil. simboluri, ~1,1 treceri prin text).
- **Bucățile rețetei lui Kronos** (citite, doar citire, în `Adriancu91/cyberspace` și `Adriancu91/cyber-gpu`; `../PROVENIENTA.md`):
  vârful ratei **6e-4**; **încălzire 5 % / palier 70 % / răcire 25 %, liniară până la 0** (ca 912 / 18.240 s și 4.560 s la noaptea A);
  **tăierea normei la 1,0** pe media celor **4 micro-loturi**; AdamW cu un singur grup: betas (0,9; 0,999), eps 1e-8,
  scăderea greutăților 0,1 pe toate greutățile. Adam-mini primește exact aceleași (rată, program, betas, eps, scădere, tăiere).
- **Ceasul:** pe pași, nu pe secunde (abatere hotărâtă acum): pe un procesor împărțit și cu rulări în bucăți, secundele sunt
  zgomotoase și ar da brațelor bugete diferite; la o rulare egală, ceasul lui Kronos e aproape proporțional cu pașii. Comparația
  pe secunde e chiar întrebarea SIM-A3.
- **Semințe:** 1, 2, 3 pe braț; la aceeași sămânță aceleași greutăți de pornire și aceleași loturi. Bucăți de ~18 minute
  cu starea păstrată local; după fiecare bucată, fișierul mic în `rezultate/` + commit.
- **Ordinea:** AdamW-8 s1 → **paza** (AdamW 4 × 256, sămânța 1, aceeași rețetă și același buget) → Adam-mini-8 s1 → AdamW-8 s2 →
  Adam-mini-8 s2 → AdamW-8 s3 → Adam-mini-8 s3.

## Paza liniei de bază (înaintea comparației)
- La AdamW-8: pierderea pe textul nevăzut scade lin (la fiecare 250 de pași), fără NaN și fără salturi mari.
- Două mărimi: AdamW 8 × 256 trebuie să ajungă și să întreacă AdamW 4 × 256 **până la pasul 4.000** (același buget, aceeași
  rețetă). Dacă nu, mă opresc și caut greșeala înainte de orice comparație.

## Pragul (același ca la SIM-A, copiat neschimbat din `e25-cercetas/fise/M-adam-mini.md`)
**Pierderea pe textul ținut deoparte la Adam-mini ≤ AdamW + max(0,005; 2 × zgomotul dintre semințe).**
Citit ca la SIM-A: nats pe simbol la pasul 4.000 pe cele 997 de ferestre, media celor 3 semințe; zgomotul = abaterea standard
(n − 1) a lui AdamW între semințe. Biții pe octet doar informativ.

## „E stabil la vârf?” — ce măsor (informativ, fără prag)
Pe fiecare fereastră de 250 de pași: norma medie și cea mai mare (înainte de tăiere), câți pași au fost tăiați (normă > 1),
saltul cel mai mare al pierderii pe lot peste media ei mișcătoare. Citesc „instabil” dacă pe palier apare un NaN, un salt de
peste 1 nats sau o fereastră a notei care urcă cu peste 0,05 față de cea dinainte. Dacă rămâne timp, după cele 6 rulări:
o rulare informativă la vârf dublu (1,2e-3), sămânța 1, la ambele brațe (nu intră în verdict).

## Ce cred că iese
- AdamW-8 la pasul 4.000: **4,85–5,15 nats pe simbol** (≈ 1,80–1,91 biți pe octet); zgomotul între semințe 0,004–0,02.
- Paza: 8 × 256 trece sub 4 × 256 pe la pașii 1.000–2.000 și termină cu 0,08–0,20 mai jos.
- Adam-mini − AdamW: între **−0,02 și +0,04**; ca la SIM-A, în urmă pe palier și recuperat în răcire.
- Stabilitatea: niciun NaN la 6e-4; tăiați mulți pași în încălzire, sub 10 % pe palier; nicio fereastră a notei care urcă.
- **Verdict prezis: TRECE**, încredere ~60 %. Riscul: cu β2 = 0,999, v-ul pe bloc se mișcă încet și un bloc mare (înglobarea,
  un v pe simbol) poate primi pași prea mari la simbolurile rare.
