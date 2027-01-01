# Predicția pentru SIM-B2 și pentru primul pas pe simboluri al nopții 2 (e25-revizie-motor, sesiunea 85, 1 ian 2027 ~11:50)

Scrisă ÎNAINTE de simulare și înainte de rândul 2 al nopții 2 (pierderea lui vine abia la capăt, ~22:10).
Ce știu acum: rândul 1 (faza pe bucăți, 518 pași, `ciclu-auto-20270101-0942-randuri-513.txt` r. 264 și 334) a dus pierderea pe bucăți de la 7,9861 la 6,4188.
Rata a crescut de la 0 la 8,3e-6 (2,78 % din vârf), iar m și v au pornit de la zero. Pierderea lui N1 pe simboluri, pe 2 ferestre noi: 2,7950 (S267).

Întrebarea: cele 518 pași pe bucăți, cu rată mică dar cu m și v noi (Adam împinge fiecare greutate cam cu rata, oricât de mic e gradientul), strică vorbirea pe simboluri?
Rândul 2 pornește din greutățile acestea, cu m și v ale fazei pe bucăți.

## SIM-B2 (model mic pe procesor, octeți, text public; doar mecanismul, nu cifrele plăcii)
- P1: pierderea pe simboluri (set deoparte) după faza scurtă pe bucăți crește față de N1-mic cu **cel mult +0,05** (aștept ~+0,01 … +0,03).
- P2: pierderea pe bucăți scade vizibil (se reface o parte din ce s-a uitat), deși rata e mică.
- P3: creșterea de la P1 se șterge în cel mult ~200 de pași pe simboluri (sub 0,005 față de martorul fără bucăți).
- P4: cu rata fazei pe bucăți de 4 ori mai mare, creșterea pe simboluri e cam de 4 ori mai mare (crește cam liniar).

## Noaptea 2, rândul 2, primul pas pe simboluri (pasul 519)
- P5: pierderea între **2,5 și 3,0** (cel mai probabil 2,7–2,9). Peste 3,0: ~10 %. Peste 9: sub 1 %.
