# SIM-C „ordinea treptelor” — PREDICȚIA și pragul (scrise 2026-12-24 22:20, înaintea oricărei rulări)

Întrebarea (nota centrului din 24 dec, 20:40): la aceleași date și același număr de pași, ajută dacă textul vine „ușor → greu”?
SIMULARE pe procesor, model 4 × 256 (forma comună), fereastra 128, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0, `cod/aduce.py`, 8 MB).

## Montajul (scris înainte)
- O noapte de **T = 1.200 de pași**, lot 16 ferestre de 129 de simboluri, rețeta de azi: încălzire 5 %, vârf 1e-3 până la 75 %,
  răcire liniară la 0; AdamW (0,9 / 0,95), wd 0,1, tăiere 1,0. Toate brațele văd **exact aceleași 19.200 de ferestre** (primele
  16·T dintr-o amestecare după sămânță), fiecare o singură dată; diferă doar ordinea. Semințele 1 și 2 (pornirea și ferestrele).
- **Măsura greutății** (se socotește prin program, fără alt model): pentru fiecare fereastră, media lui −log₂ p(simbol) pe cele
  129 de simboluri, unde p = frecvența simbolului în tot textul de antrenare. Mare = multe simboluri rare = greu.
- **(A)** totul amestecat, ca azi. **(B)** ferestrele sortate după greutate, tăiate în 3 trepte egale (ușor, mediu, greu), fiecare
  amestecată în ea; 400 de pași pe treaptă. **(C)** = B, apoi în treapta 2 se aleg la întâmplare 20 % din locuri și fiecare se
  schimbă cu un loc întâmplător din treapta 1; în treapta 3, 20 % din locuri se schimbă cu locuri din treptele 1–2. Așa C are
  aceleași ferestre, o singură dată, dar fiecare treaptă nouă are ~20 % text din treptele trecute.
- Nota: biți pe octet pe proba nevăzută (640 de ferestre, aceleași ca la SIM-L / SIM-T), la sfârșitul nopții.

## Pragul (scris înainte, nu se schimbă)
Zgomotul z = |A(s1) − A(s2)|. **B (sau C) bate A** dacă media lui pe cele 2 semințe ≤ media lui A − 2 × z. Dacă nici B, nici C nu
bat A: „treptele” rămân doar o ordine de strâns datele, nu de învățat (cum scrie nota). Paza liniei de bază: pierderea lui A
scade lin (pe câte 25 de pași).

## Ce cred că iese
- **B pierde față de A**, cu +0,01 … +0,04: răcirea cade toată pe treapta grea, iar proba e text obișnuit, amestecat; modelul
  termină „acordat” pe textul rar. **C** iese între B și A, aproape de A, dar **nu bate A** peste 2 × zgomotul.
- Pe parcurs (la mijlocul nopții), B poate arăta mai bine pe probă decât A cât e în treapta ușoară? Cred că nu: textul ușor
  e mai repetitiv și învață mai puțin. Verdictul probabil: **„treptele” sunt o ordine de strâns datele, nu de învățat.**
