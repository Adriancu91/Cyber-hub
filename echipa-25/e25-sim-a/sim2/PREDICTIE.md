# SIM-2 · Mărit din mers — PREDICȚIE (scrisă înaintea oricărei rulări SIM-2, 23 dec 2026, ~18:15)

SIMULARE pe procesor (2 nuclee), model mic. Nu spune nimic despre placă sau despre Kronos.

## Ce se rulează (fixat acum)
- Același text, vocabular, lot (16), optimizator și rată constantă 1e-3 ca la SIM-1 (`sim1/PREDICTIE.md`).
- **T = timpul a 3.000 de pași ai modelului 4 × 256** (aceeași limită ca bugetul SIM-1, aleasă din viteza mașinii; dacă modelul mic nu s-a aplatizat până la T, o scriu ca limită, nu schimb T).
- Timpul egal se face prin raportul vitezelor: înaintea brațelor G și L măsor pe rând, pe aceeași mașină, secundele pe pas ale modelului cu 4 straturi și ale celui cu 6 (`r = t4 / t6`, cu câte 3 măsurări alternate). Un pas de 6 straturi costă `1/r` pași de 4 straturi. Notele nu intră în timp.
- **S** = 4 × 256, 3.000 de pași. Configurația e exact cea a lui B0 din SIM-1, deci **S-s1 = B0-s1 și S-s2 = B0-s2** (aceleași rulări, nu se repetă).
- **G** = pornește din starea lui B0-s1 la pasul 1.500 (T/2), se adaugă 2 straturi transparente la capătul stivei (ieșirea lor pornește de la zero), momentele AdamW ale straturilor vechi se păstrează, apoi încă `1.500 × r` pași cu 6 straturi.
- **L** = 6 × 256 de la zero, sămânța 1, `3.000 × r` pași.
- Proba (a): nota imediat după mărire vs. imediat înainte (aceleași 640 de ferestre).

## Ce cred că iese
- **(a) trece:** diferența e 0 (sub 1e-6), fiindcă straturile noi adaugă exact zero la început.
- `r` în jur de 0,70.
- **(b) nu trece:** la T, G e în zgomot față de S sau puțin mai slab. Motivul: la bugetul acesta modelul e departe de saturat, iar un model mai mic, care face mai mulți pași în același timp, câștigă de obicei când datele/timpul sunt puține.
- **G față de L:** G mai bun decât L (pornește de la un model deja învățat).
- **L față de S:** L mai slab decât S la T.
- Verdictul pe care îl aștept: „nu ajută la timp egal” în această simulare.
