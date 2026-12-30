# Predicția pentru T3-b: telefonul (emulat) față de OS-ul adevărat — scrisă înainte de cod și de orice cifră

**Când:** 30 dec 2026, 12:38. **Unde:** SIMULARE în cloud, cu OS-ul adevărat (`cyber-universe`, `main` la `48e9b5b`, cu reparația T1-g legată în P6-693) pornit în QEMU fără KVM, pe 2 procesoare virtuale. „Telefonul” = Chromium care se dă drept telefon (390 × 844, 3 pixeli la unu, doar degete), ca la T3. **Nu e un pas nou din coadă:** l-a găsit sesiunea.
**De ce acum:** la T1-g pagina a vorbit cu OS-ul adevărat doar ca un calculator. Rândurile 8–11 din foaia Laboratorului (`../predare/T1g-laborator-tuf.md`) n-au fost rulate de nimeni, iar T3 cere tocmai asta: „deschide un program și scrie un rând de pe telefon”. Între timp fereastra lui Kronos din OS s-a schimbat (răspunsul pe parcurs, mărire, derulare).
**Ce fac:** aceeași copie a releului și aceeași punte ca la T1-g; pagina predată, neschimbată; parola unică citită din poza ecranului.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| F1 | legarea pe telefon, „Verifică” | `CEC3`, niciun „REFUZAT”, copia identică | DA 92 % |
| F2 | controlul cu parola de pe ecran, doar cu degetul | „conectat, cu control” | DA 90 % |
| F3 | **proba etapei T3:** deschis editorul din căutarea OS-ului și scris un rând cu ă â î ș ț, un cuvânt corectat de tastatură și unul șters, cu tastatura telefonului; citit înapoi cu butoanele Ctrl + A, Ctrl + C | textul întreg, literă cu literă | DA 75 % |
| F4 | mărit cu două degete, plimbat cu unul | în OS nu se schimbă nimic; o atingere în imaginea mărită nimerește butonul „×” al unei ferestre | DA 75 % |
| F5 | ținut apăsat pe fondul desktopului | meniul de clic dreapta al OS-ului | DA 70 % |
| F6 | fereastra trasă de titlu cu degetul (ecranul încape tot) | se mută cu cât s-a tras, ± 4 puncte ale OS-ului | DA 70 % |
| F7 | două degete împreună (rotița, pe care OS-ul n-o știe încă) | pagina o spune; controlul rămâne | DA 85 % |
| F8 | fereastra lui Kronos cu un model mic de probă: întrebarea scrisă de pe telefon, răspunsul pe parcurs | bula crește pe telefon în cel puțin 3 cadre; la sfârșit copia e identică | DA 65 % |
| F9 | „Încape” apăsat o dată, cu fereastra Kronos; culcat; „Tot ecranul” | literele Kronos ≥ 9 pixeli de pagină înălțime la „Citeț”; culcat, „Tot ecranul” arată doar imaginea | DA 70 % |
| F10 | sertarul cu oprirea și repornirea | amândouă cer 4 cifre; cu cod greșit nu pleacă nimic la OS | DA 90 % |
| F11 | apare `auto/teste.txt` pe stick cât am controlul (scris chiar de pe telefon, din editor) | OS-ul ia controlul în ≤ 3 s, pagina spune motivul; „Cere control” din nou: refuzat, cu motivul, fără câmp de parolă; privitul merge mai departe | DA 80 % |
| F12 | 11 minute adevărate în spatele altei file, cu control, fereastră adevărată de Chromium | la 10 minute pagina închide ea; la întoarcere se leagă singură, fără control, și spune cât a stat ascunsă | DA 80 % |
| F13 | de la atingere la imagine, pe telefon | mediana ≤ 250 ms. Procesorul e emulat: cifra nu spune nimic despre workstation | DA 60 % |
| F14 | `proba_t1g.py`, întreagă, pe `main` de acum | O1–O11 trec din nou | DA 85 % |
| F15 | **adăugat la 12:49, după prima rulare (F8 s-a oprit aici) și înainte de reparație:** cu tastatura telefonului deschisă, O SINGURĂ atingere pe „Comenzi”, în picioare și culcat | pagina de acum: panoul nu se deschide (bara se rearanjează sub deget, atingerea se pierde); reparată: se deschide din prima și tastatura se închide; „Închide” merge și el din prima | DA 90 % |
| F16 | **adăugat la 12:49, înainte de reparație** (rămas de la T1-g): cinci fișiere alese deodată, cel mare primul | pleacă în ordinea din listă, 10 din 10; pagina dinainte: nu mereu | DA 85 % |

**Regula de judecată (nu se schimbă după cifre):** ce iese NU din pricina paginii se repară în pagină și se rulează din nou proba întreagă și probele vecine; ce iese NU din pricina OS-ului se scrie ca notă pentru sesiunea OS, cu rândul de cod; ce iese NU din pricina probei se repară în probă și se spune. T3 **nu** se închide de aici: rămân telefonul adevărat, Laboratorul și workstation-ul.
**Ce nu pot proba aici:** iPhone-ul (Safari), degetele și tastatura adevărate, Firefox, placa, releul adevărat, viteza adevărată.

**Rezultatele:** `../simulator/README.md`, „T3-b”.

**Îndreptare la F5, 12:49, după ce am citit codul OS-ului:** predicția e greșită din capul locului. În OS clicul dreapta nu ajunge la niciun program (serverul de ferestre se uită doar la butonul stâng; scris încă din `../predare/T2b-cyber-universe.md`), deci niciun meniu nu poate apărea. Rămâne scrisă și se judecă NU; proba verifică doar că pagina o spune.
