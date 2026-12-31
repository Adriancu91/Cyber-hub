# Predicția pentru T1-i: textul derulat lângă și sub o fereastră trasă — scrisă înainte de cod și de orice rulare cu el

**Când:** 31 dec 2026, 20:37. **Unde:** SIMULARE în cloud: codorul din hub, OS-ul de probă și pagina în Chromium. Nu e un pas nou din coadă: e punctul 2 de la „Urmează” din stare.
**De ce acum:** sesiunea OS a legat `T1h-mutare.diff` (P6-728), apoi a schimbat codorul (P6-730, găsit de `e25-revizie-os`, RO80-1): textul derulat se caută și în cadrele cu o fereastră mutată. `codec/` din hub a rămas la forma veche, deci OS-ul de probă nu mai joacă ce face OS-ul.
**Ce nu pot acum:** depozitul OS-ului nu e în drepturile acestei rulări. Deci probele cu OS-ul adevărat (`proba_t1h.py`, T1-g, T2-g, T3-b, T3-c pe `main`-ul de azi) **nu se fac azi**, iar varianta OS-ului o refac din descrierea ei din hub (o numesc „A”), nu din cod.
**Ce fac în plus:** cifrele P6-730 par a fi pentru o fereastră trasă **lângă** terminalul care curge. Cazul scris de revizie e cu fereastra trasă **peste** el. Varianta mea („B”): dacă bucățile schimbate înconjoară fereastra, derularea se caută pe rând la stânga, la dreapta, deasupra și dedesubtul ei.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| Z1 | lângă, codorul de azi din hub, octeți pe cadru (media), 1280 × 720 / 1920 × 1080 | 12 000 – 20 000 / 25 000 – 42 000 (OS-ul scrie 16 153 / 33 938) | DA 75 % |
| Z2 | lângă, A și B | cel mult 2 500 / 3 500 | DA 85 % |
| Z3 | peste, codorul de azi | 10 000 – 25 000 / 20 000 – 45 000 | DA 65 % |
| Z4 | peste, A | câștigă de cel mult 2 ori față de Z3 | DA 65 % |
| Z5 | peste, B | de cel puțin 3 ori mai puțin decât Z3 | DA 70 % |
| Z6 | toate scenele vechi din `masura`, cu B | la octet ca înainte | DA 95 % |
| Z7 | timpul codorului, median, 1920 × 1080, peste, cu B | cel mult 8 ms | DA 75 % |
| Z8 | `cargo test`: cele 9 probe vechi trec; probele noi pică pe codorul de azi | da | DA 90 % |
| Z9 | decodorul din pagină pe aceleași cadre, acum și cu mutare + derulare | 0 diferențe | DA 95 % |
| Z10 | pagina în Chromium cu OS-ul de probă, scenă nouă (fereastra trasă peste textul care curge): copia | identică | DA 92 % |
| Z11 | probele vecine: `proba.py`, `proba_t1.py`, `proba_t2.py fara-ecran`, `proba_t3.py`, `proba_t6.py` | „OK” (C11 din T0-d rămâne NU, știut) | DA 80 % |

**Regula de judecată (nu se schimbă după cifre):** B se predă sesiunii OS doar dacă Z5, Z6, Z8, Z9 și Z10 sunt DA **și** B nu e nicăieri mai slab decât A cu peste 5 %. Dacă nu, `codec/` primește varianta A și scriu ce a ieșit. Orice imagine diferită de cea adevărată = nu se predă nimic.
