# Predicția mea pentru proba M / Z / O cu `--rata-pe-pas` (cererea `8da513c`), scrisă ÎNAINTEA cifrelor

**Scrisă:** 2026-12-25 06:36 (ora României), sesiunea 26 a `e25-revizie-motor`, doar din cod (OS `8da513c4`) și din rețeta
din rapoartele V4 (`ciclu-auto-20261224-2144.txt`: vârf 6e-4, încălzire 912 s, răcire 4.560 s, buget 18.240 s).
Nicio cifră a probei nu exista când am scris. Regula Cyber-GPU (R-V4a, R-V4b) rămâne a lor; acestea sunt doar ale mele.

| # | Ce prezic | Cât de sigur |
|---|---|---|
| P1 | Ratele tipărite sunt aceleași la M, Z și O, la fiecare pas, egale cu socoteala: pasul 1 `0.000000e0`, pasul 2 `1.809211e-7`, pasul 3 `3.618421e-7`, pasul 4 `5.427632e-7`, pasul 100 `1.791118e-5`, pasul 200 `3.600329e-5`; rândul de la capăt „cea mai mare 3.600329e-5 (pasul 200)” și „ceasul pe pasi (--rata-pe-pas) la sfarsit 55.0 s din bugetul 18240 s” | 95 % |
| P2 | Ratele sunt **mult mai mici** decât la proba V4 (acolo pasul 2 avea 4,33–4,45e-5, adică de ~240 de ori mai mult; pasul 200 avea 7,8–8,0e-5, de ~2,2 ori mai mult) | 99 % (e aritmetică) |
| P3 | Pierderea la pasul 200 iese **mai mare** decât 9,7132 de la V4 (suma ratelor pe 200 de pași e de ~3,5 ori mai mică: 3,6e-3 față de ~1,27e-2) | 75 % |
| P4 | Cele 200 de rânduri `pas-lung` (pierdere și normă, 6 zecimale) sunt identice ca text la M, Z și O | 85 % |
| P5 | Niciun rând „punct de control dupa pasul …” și niciun „modelul de la capatul rularii”; sha256 al punctului 88.000 la fel la `antrenare punct-513` de la început și de la sfârșit | 97 % |
| P6 | Mediana pasului la M, Z, O în ±1 % de cea de la V4 (272,8 / 275,0 / 269,3 ms): rata e doar alt număr în argumentele AdamW | 90 % |
| P7 | Raportul **nu** conține biții pierderilor de la pașii 2–200, nici biții normelor, nici o sumă SHA-256 a lor (deci „la bit” nu se poate citi din el; vezi `RATA-PE-PAS.md` §2) | 95 % |
