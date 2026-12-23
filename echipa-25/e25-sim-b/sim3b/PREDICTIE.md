# SIM-3b · „Citește pasajul” cu mai multe exemple și mai mulți pași — PREDICȚIE și PRAG (scrise 2026-12-23 ~20:00, înaintea oricărei rulări SIM-3b)

SIMULARE pe procesor. Același cod, aceleași perechi (făcute de program, după tipar), aceleași 600 de perechi de probă din articole
nevăzute și aceeași notă ca SIM-3 (`cod/sim3.py`, `sim3/REZULTAT.md`). Se schimbă doar două lucruri (cerute de centru):
- **mai multe exemple cu pasaj:** ferestrele întrebare/răspuns = **30 %** din lot (la SIM-3: 10 %); pasajul scos tot în 30 % din ele;
- **mai mulți pași:** **3.000** (la SIM-3: 1.500), lr 1e-3, încălzire 100, cosinus până la 0,1 (ca la SIM-3, întins pe 3.000).
Socoteala: ~3.000 × 16 × 0,30 × 0,70 ≈ 10.000 de ferestre cu pasaj (de ~6 ori mai multe ca la SIM-3), din 7.666 de perechi.

## Brațele (pe rând, în ordinea asta)
1. **L1b** (sămânța 1): ca L1, cu setările de mai sus. Pe drum, la pașii 500, 1.000, 1.500, 2.000, 2.500: biții răspunsului cu pasajul
   bun și fără pasaj (ca să se vadă dacă și când apare copierea).
2. **B0b** (sămânța 1): ca B0 (fără pasaj), cu aceleași 30 % ferestre întrebare/răspuns și aceiași pași.
3. **B0b** (sămânța 2), dacă încape în sesiune. Dacă nu: zgomotul se ia din SIM-3 (B0: 0,0107 la răspunsuri, 0,0024 la text) și scriu asta.

## Pragurile (aceleași ca la SIM-3, ale centrului, neschimbate)
- **(a) „citește”:** la L1b, cu pasajul bun, biții răspunsului sunt cu **cel puțin 20 %** mai puțini decât fără pasaj **și** decât cu
  pasajul la întâmplare.
- **(b) „merge și fără”:** L1b fără pasaj nu e mai slab decât B0b cu mai mult de două ori zgomotul, nici la răspunsuri, nici la textul obișnuit.
- În plus, scris acum, fără prag: „copierea a apărut” dacă la vreun punct de pe drum câștigul pasajului bun trece de 10 %.

## Ce cred că iese
- Copierea începe să apară: la L1b, pasajul bun scade biții răspunsului cu **10–30 %** față de fără pasaj (la SIM-3: 0,7 %).
  Șansa să treacă (a) întreg (≥ 20 % față de ambele): **~35 %**. Pe drum, câștigul crește mai degrabă brusc decât lin, după pasul ~1.500.
- (b) la răspunsuri: trece; la text obișnuit: trece (cele 30 % de ferestre sunt aceleași la ambele brațe, doar pasajul diferă).
- Textul obișnuit va fi puțin mai slab decât la SIM-3 la pași egali (mai puțin text în lot), dar mai bun la final (de două ori mai mulți pași).

## Ce nu va spune
Nimic despre Kronos, despre pasajele reale din rezerva lui Adrian sau despre modele mari; perechile sunt după tipar, nu întrebări adevărate.
O singură sămânță la L1b.
