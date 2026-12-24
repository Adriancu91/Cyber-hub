# Predicția pentru runda a patra (scrisă înainte de testele pe procesor, 24 dec 2026, ~08:00)

Baza: `cyber-universe` `main` la `bb77acc6`. Testele din `reparatii-4/teste/` portează de mână logica de azi și pe cea reparată.

- **R4-1 (faza rândului `--faza-bucati` cu amprenta K5):** azi, un punct de pe disc din faza pe simboluri, tăiat la mijloc
  (pasul 300 din 400, semnătura cu amprenta datelor) → rândul se citește „faza pe BUCĂȚI”, apoi „REFUZAT: ambele faze sunt
  gata”; pașii 301–400 nu se mai fac. Reparat: „faza pe SIMBOLURI”, reia de la 301. Prezic: **azi pică, reparat trece**;
  cazurile fără amprentă (cele 8 din testul de pornire) dau același răspuns azi și reparat.
- **R4-2 (fișierul „pe parcurs” al rândurilor, Z5-1):** rularea 1 scrie 2 000 de rânduri în fișierul pe parcurs, apoi se
  oprește cu o eroare (fără `save`); rularea 2, în aceeași pornire, scrie 3 000 de rânduri și termină. Azi: rândurile rulării 1
  **nu mai sunt nicăieri** pe disc (fișierul ei e șters de `save`-ul rulării 2), iar fișierul pe parcurs al rulării 2 a avut doar
  rândurile ei de la 2 001 încolo. Reparat: fișierul rulării 1 rămâne cu 2 000 de rânduri, al rulării 2 e al ei și se șterge
  după fișierul întreg. Prezic: **azi pică, reparat trece**.
- Pragurile nu se schimbă după rulare: un test trece doar dacă azi pică ȘI reparat merge.
