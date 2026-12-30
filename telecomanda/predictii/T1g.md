# Predicția pentru T1-g: pagina față de telecomanda legată acum în OS — scrisă înainte de cod și de orice cifră

**Când:** 30 dec 2026, 08:40. **Unde:** SIMULARE în cloud, dar cu OS-ul adevărat (`cyber-universe`, `main` la `72f9ec5`) pornit în QEMU fără KVM, pe 2 procesoare virtuale. Proba care contează rămâne a Laboratorului. **Nu e un pas nou din coadă:** l-a găsit sesiunea.
**De ce acum:** depozitul OS-ului se citește din nou de aici, iar în `main` sunt, din 25 dec (P6-614), `CEC3`, `intrari/` și `schimb/` (forma de la T4, cu 7 probe, nu cea de la T1-d). Pagina n-a vorbit până acum cu ele, doar cu OS-ul meu de probă. În plus, două scenarii ale OS-ului cad din când în când pe TUF: `telecomanda` și `telecomanda-cec3`.
**Ce fac:** pun pagina predată (neschimbată) pe copia de probă a releului și o leg, printr-o punte, de OS-ul din QEMU. Parola unică o citesc de pe ecranul lui, ca un om. Apoi caut în cod și în rulări pricina celor două scenarii.

## A. Pagina și OS-ul
| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| O1 | legarea | se alege `CEC3`; OS-ul spune `mouse,taste,text,copiere,fisiere`; niciun „REFUZAT” | DA 88 % |
| O2 | „Verifică”, după ce ecranul s-a schimbat mult | copia identică, de 3 ori din 3 | DA 92 % |
| O3 | control cu parola de pe ecran; clic, text cu ă â î ș ț, Enter | ajung în programul din OS | DA 80 % |
| O4 | ce nu știe OS-ul: rotița, F2, Page Up | pagina o spune; nimic nu se oprește | DA 85 % |
| O5 | text copiat, în ambele sensuri | identic | DA 75 % |
| O6 | un fișier de 300 KB trimis și luat înapoi | aceeași sumă SHA-256 | DA 70 % |
| O7 | fila ascunsă cu un fișier în drum (OS-ul nu știe `vedere termina`) | nimic nu rămâne agățat; pagina spune ce s-a întâmplat | DA 60 % |
| O8 | „doar privesc” | controlul refuzat, nimic nu ajunge în OS | DA 90 % |
| O9 | QEMU oprit și pornit din nou | se leagă singură, în ≤ 15 s de când OS-ul e iar la releu | DA 85 % |
| O10 | cadre / s și de la apăsare la imagine | ≥ 4 cadre / s; mediana ≤ 1 s. Procesorul e emulat: cifra nu spune nimic despre workstation | DA 50 % |
| O11 | **adăugat la 09:41, după ce partea B a arătat că `salut` poate ajunge după secunda pe care o așteaptă OS-ul; scris înaintea rulării lui:** legătură foarte lentă, 700 ms pe sens | vine întâi un cadru vechi, întreg; pagina trece singură pe `CEC3`; copia identică; controlul merge | DA 75 % |

## B. Cele două scenarii care cad
| Nr. | Bănuiala, din cod | Predicția | Încredere |
|---|---|---|---|
| R1 | `telecomanda`: OS-ul scrie cele 5 rânduri la 1,5 s după legare, dar de la P6-614 primul cadru așteaptă 1 s un `salut`. Pe un calculator încărcat prima verificare vine după rânduri, iar textele se caută în ordine | aici cade la fel (rândul lipsă e același), cel puțin o dată din 3; cu ordinea legată de verificare, nu de ceas, trece 3 din 3 | DA 75 % |
| R2 | `telecomanda-cec3`: clientul de probă trimite `gata` și închide pe loc; dacă OS-ul tocmai trimite un cadru, scrie „clientul nu mai primește” în loc de „a spus gata” | se vede cel puțin o dată din 5; cu un client care așteaptă închiderea, 0 din 5 | DA 55 % |
| R3 | **adăugat la 09:41; R2 nu s-a văzut în 13 rulări bune:** `telecomanda-cec3`: când `salut` vine după 1 s, OS-ul a trimis deja un cadru vechi, iar rândul „primul cadru CEC3” nu se mai scrie (`frames == 1`). Cu clientul încetinit anume cu 1,3 s lipsesc aceleași rânduri ca pe TUF, 11 din 15 | cu rândul reparat și clientul care primește un cadru vechi înainte de răspuns: 3 din 3 cu întârzierea, 3 din 3 fără | DA 85 % |

**Regula de judecată (nu se schimbă după cifre):** ce iese NU din pricina paginii se repară în pagină și se rulează din nou proba întreagă A; ce iese NU din pricina OS-ului se scrie ca notă pentru sesiunea OS, cu rândul de cod. Dacă pagina se schimbă, se rulează și probele vecine. O pricină din B se scrie „sigur” doar dacă am văzut-o într-o rulare; altfel „probabil”.
**Ce nu pot proba aici:** Firefox, iPhone-ul, placa, releul adevărat, viteza adevărată.

**Rezultatele:** `../simulator/README.md`, „T1-g”.
