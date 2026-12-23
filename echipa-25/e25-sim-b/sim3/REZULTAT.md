# SIM-3 — rezultatul: cititul pasajului (SIMULARE pe procesor, model mic)

**Verdictul după pragurile scrise: (a) „citește” PICĂ; (b) „merge și fără” TRECE** — dar (b) nu spune mare lucru, pentru că modelul L1 aproape nu folosește pasajul.

## Tabelul (biți pe octet ai răspunsului bun, pe 600 de perechi din articole nevăzute; mai mic = mai bine)
| Brațul | cu pasajul bun | fără pasaj | cu pasaj la întâmplare | text obișnuit (proba) |
|---|---|---|---|---|
| B0, sămânța 1 | 1,8367 | 1,7567 | 1,8636 | 2,1822 |
| B0, sămânța 2 | 1,8608 | 1,7460 | 1,8876 | 2,1846 |
| **L1**, sămânța 1 | **1,7385** | **1,7506** | **1,7733** | **2,1863** |

- **(a):** la L1, pasajul bun scade biții răspunsului cu doar **0,7 %** față de fără pasaj și cu **2,0 %** față de pasajul la întâmplare. Pragul cerea **cel puțin 20 %** față de ambele → **pică**. Câștigul de 0,7 % e chiar sub zgomotul măsurat la B0 (0,6 %, vezi mai jos): **nedovedit**.
- **(b):** zgomotul B0 (diferența dintre semințe): 0,0107 la răspunsuri (0,6 %), 0,0024 la text (0,1 %). L1 fără pasaj față de media B0: −0,0008 la răspunsuri, +0,0029 la text; ambele sub de două ori zgomotul (0,0214 / 0,0048) → **trece**.
- **Ce a învățat totuși L1:** să nu fie încurcat de pasaj. La B0 (care n-a văzut pasaje), pasajul pus în față strică răspunsul (+5–7 %); la L1, nu. Dar de folosit, nu-l folosește.
- **Predicția mea** (`PREDICTIE.md`): (a) −50 % și „trece” (~75 %); (b) la limită la răspunsuri. Am greșit la (a): modelul nu a învățat să copieze.

## Așezarea
Model 4 × 256, fereastra 128, vocabular 4.096 (ca la SIM-4 și e25-sim-a), 1.500 de pași × lot 16, AdamW lr 1e-3 (încălzire 100, cosinus). 10 % din ferestre sunt întrebare/răspuns (~2.400 la antrenare); la L1, 70 % din ele au pasajul în față (~1.680 de exemple cu pasaj). Perechile sunt făcute de program, după tipar (`cod/sim3.py`): pasajul = primele ≤ 70 de simboluri ale articolului (începe chiar cu răspunsul), întrebarea „Ce este <titlu>?”, răspunsul = prima propoziție. 7.666 de perechi de antrenare, 600 de probă din articole nevăzute. Pasajul la întâmplare: al altui articol nevăzut, tăiat la aceeași lungime, același pentru toate brațele.
Rezultatele brute: `rezultate/sim3/*.json`; verdictul se reface cu `python3 cod/raport.py`.

## Ce n-a mers (după părerea mea, **probabil**, nemăsurat)
- Prea puține exemple cu pasaj și prea puțini pași pentru ca un model de 4 straturi, de la zero, să învețe copierea la cerere: ~1.680 de exemple în 1.500 de pași. Răspunsul fără pasaj e deja ușor (1,75 biți/octet, mai jos decât textul obișnuit), pentru că propoziția repetă titlul din întrebare.
- O singură sămânță la L1 (cum cere sarcina).

## Ce NU spune proba
- Nu spune că un model mare nu poate citi un pasaj: spune că **acest** model mic, cu **acest** buget, nu a învățat-o. Cu mai mulți pași sau mai multe exemple cu pasaj, rezultatul poate fi altul (nerulat).
- (b) „trece” doar pentru că L1 a rămas aproape ca B0; nu e o dovadă că „ajutorul, nu înlocuitorul” merge când modelul chiar folosește pasajul.
- Nimic despre Kronos sau despre placă. Totul e SIMULARE pe procesor.
