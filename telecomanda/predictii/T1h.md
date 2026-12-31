# Predicția pentru T1-h: probele pe OS-ul care are predările legate și fereastra trasă, mai ușoară — scrisă înainte de orice rulare și înainte de cod

**Când:** 31 dec 2026, 12:38. **Unde:** SIMULARE în cloud, cu OS-ul adevărat (`cyber-universe`, `main` la `027f6cf8`) pornit în QEMU fără KVM, pe 2 procesoare virtuale. **Nu e un pas nou din coadă:** e punctul 2 de la „Urmează” din stare.
**De ce acum:** azi, 12:06–12:34, sesiunea OS a legat neschimbate cele trei `diff`-uri ale mele (P6-722, P6-723, P6-724). Până acum toate trei împreună au rulat doar pe copia mea. Unealta „am-treaba” spune NIMIC, fiindcă se uită doar în hub; ce aștepta semnul s-a întâmplat în depozitul OS-ului.
**Partea a doua:** la o fereastră trasă, OS-ul trimite azi mult mai mult decât trebuie: codorul știe să primească „fereastra s-a mutat de aici aici” (indiciul), dar OS-ul nu i-l dă (`&[]` în `telecomanda_cadre.rs`). Fac un `diff` mic: serverul de ferestre ține minte unde erau ferestrele când a copiat ultima dată imaginea pe ecran; telecomanda compară cu cadrul dinainte.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| X1 | `proba_t1g.py --rotita` pe `main` de azi | „proba: OK” din prima | DA 85 % |
| X2 | `proba_t2g.py` (fără `--azi`) | „proba: OK” din prima | DA 88 % |
| X3 | `proba_t3b.py --rotita` | „proba: OK” din prima | DA 85 % |
| X4 | `proba_t3c.py --meniu`, de 3 ori la rând (S12 pica înainte în 3 din 7) | „proba: OK” de 3 ori | DA 82 % |
| X5 | `proba_t3c.py --mare --meniu` (1920 × 1080) | „proba: OK” | DA 85 % |
| X6 | **neprobat până acum:** meniul Start peste fereastra Kronos mărită, la 1920 × 1080 | se vede; o atingere alături îl închide | DA 85 % |
| X7 | 11 minute adevărate în spatele altei file, de pe telefon (`proba_t3b.py --minute 11`), cu pagina din 31 dec | închisă la 10 minute, legată singură, fără control | DA 90 % |
| X8 | scenariile OS-ului pe `main`: `telecomanda`, `telecomanda-cec3`, `telecomanda-intrari` | trec | DA 88 % |
| Y1 | OS-ul de azi, fereastra Kronos trasă cu mouse-ul, 1280 × 800: octeți pe cadru, mediana | 6 000 – 30 000 | DA 70 % |
| Y2 | același tras, OS-ul cu `diff`-ul | mediana cel mult 2 500; de cel puțin 5 ori mai mică decât Y1 | DA 72 % |
| Y3 | copia, după tras, cu `diff`-ul („Verifică”) | identică, de fiecare dată | DA 95 % |
| Y4 | fereastra trasă peste alta și până dincolo de marginea ecranului | copia identică; niciun cadru refuzat | DA 88 % |
| Y5 | la 1920 × 1080, aceeași fereastră | mediana cu `diff`-ul de cel puțin 5 ori mai mică | DA 70 % |
| Y6 | cadre pe secundă la tras, cu și fără `diff` | la fel, ± 15 % (procesorul emulat e limita, nu legătura) | DA 65 % |
| Y7 | mouse-ul mișcat, fără tras; scris | octeții la fel ca fără `diff`, ± 10 % | DA 88 % |
| Y8 | pas nou într-un scenariu al OS-ului: o fereastră mutată → cadrul are o mutare | trece cu `diff`-ul, pică fără | DA 80 % |
| Y9 | scenariile `telecomanda`, `telecomanda-cec3`, `telecomanda-intrari`, `desktop`, `windows`, `appwindow`, `ecran-antrenare` cu `diff`-ul | trec | DA 80 % |

**Regula de judecată (nu se schimbă după cifre):** ce iese NU din pricina paginii se repară în pagină și se rulează din nou proba întreagă și cele vecine; ce iese NU din pricina OS-ului intră într-un `diff` sau în notă; ce iese NU din pricina probei se repară în probă și se spune. **`Diff`-ul indiciului se predă doar dacă** Y2, Y3, Y4 și Y9 sunt DA; altfel scriu ce a ieșit și nu-l predau.
**Ce nu pot proba aici:** iPhone-ul, viteza adevărată (KVM, workstation), releul adevărat, placa.
