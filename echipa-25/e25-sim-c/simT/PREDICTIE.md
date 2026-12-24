# SIM-T · A treia noapte — PREDICȚIA (scrisă 2026-12-24 17:36, înaintea oricărei cifre)

**SIMULARE pe procesor**, model 4 × 256, același montaj ca SIM-L (o noapte = 1.500 de pași × 16 ferestre = 24.000 de ferestre;
în total 60.811 ferestre de antrenare). Cerută de nota centrului din 24 dec, 11:16, p. (3). Codul: `cod/simT.py`, `cod/lantT.sh`.
Cum citesc nota (alegerea mea, scrisă dinainte): „un singur braț nou peste A′” = **Ap3**; „față de noaptea 3 pe ferestre văzute de două
ori” = **A3**, care stă peste A (doar după A există ferestre văzute de două ori). Ambele „ca azi”: din modelul răcit, încălzire nouă.
- **A3:** din R2 al lui A, aceleași 24.000 de ferestre ca n1 și A, în aceeași ordine (a treia trecere; așa e azi pe placă, F1).
- **Ap3:** din R2 al lui A′; întâi cele 12.811 ferestre încă nevăzute, apoi 11.189 văzute o dată (alese la întâmplare din cele 48.000
  ale lui n1 și A′, fără repetare).
- **Măsura:** biți pe octet pe proba nevăzută, la capătul nopții 3; 2 semințe. **Zgomotul:** z = |A3-s1 − A3-s2| (linia de bază, „ca azi”).
  O diferență sub 2 × z = „nedovedit”. Paza: n1, A, A′ refăcute = cifrele SIM-L la cel mult 0,002; A3 − A și Ap3 − A′ trebuie să fie < 0.
- **Ce raportez (fără prag de trecere, nota cere „cât”):** (1) cât aduce noaptea 3: A3 − A și Ap3 − A′; (2) cât costă repetarea:
  Ap3 − A3, și cât s-a adăugat în noaptea 3 peste diferența deja făcută în noaptea 2: (Ap3 − A3) − (A′ − A).
- **Ce cred că iese:** noaptea 3 încă ajută mult (modelul e departe de capăt): A3 − A ≈ −0,08 … −0,12, Ap3 − A′ ≈ −0,10 … −0,14.
  Repetarea costă mai mult a treia oară: Ap3 − A3 ≈ −0,015 … −0,030 (față de −0,007 după noaptea 2), deci (Ap3 − A3) − (A′ − A) ≈ −0,01 … −0,02.
  Probabilitatea ca Ap3 − A3 să fie peste 2 × z (dovedit): ~85 %.
