# SIM-4 — predicția (scrisă 2026-12-23 17:57 (commitul 7601d8a67), înainte de orice rulare lungă)

**Pragul (din SARCINA.md, neschimbat):** C1 la cel mult 1 % de F (sau sub de două ori zgomotul), calculând cel mult 10 % din rândurile ieșirii. C2 fără prag.

**Așezarea (fixată acum):** același model 4 × 256, fereastra 128, vocabular 4.096; 1.500 de pași, lot 16, AdamW lr 1e-3 (încălzire 100 de pași, apoi cosinus până la 10 %); aceleași date și aceeași ordine a loturilor la sămânța 1. F rulat cu semințele 1 și 2 (zgomotul); C1 și C2 cu sămânța 1. Nota: biți pe octet pe toată proba nevăzută (133 de articole), cu ieșirea întreagă. Tabelul: istorii de 1–3 simboluri, numărate pe textul de antrenare, prag 2, primele 64 de la istoria cea mai lungă găsită, completate cu cele mai dese simboluri. Rânduri calculate: C1 = 1 + 64 + 256 = 321, C2 = 1 + 320 = 321, adică 7,8 % din 4.096.

**Ce cred că iese:**
- C1 e puțin mai slab decât F: **+1,5 %** (între +0,5 % și +4 %). Cred că pragul de 1 % e la limită și **mai degrabă pică** (șanse ~40 % să treacă).
- C2 e clar mai slab: **+8 %** (între +4 % și +20 %): fără candidații tabelului, modelul nu e împins jos tocmai pe simbolurile care îl încurcă.
- Ținta e printre cei 64 din tabel în ~70 % din pozițiile probei.
- Zgomotul F între semințe: ~0,5–1 %.
- Rezultatul poate ieși negativ; se scrie așa cum iese.

## Adăugat 2026-12-23 ~18:30, după C1 (+15,9 % față de F s1, adică pragul pică) și înainte de brațul de diagnostic C1k
C1k = C1 + corectura simplă a eșantionului (`cod/sim4.py`). E doar diagnostic: **nu schimbă verdictul** după pragul scris. Predicția mea: C1k la **+4 %** de F (între +1 % și +8 %), adică mult mai aproape decât C1, dar tot peste 1 %.
