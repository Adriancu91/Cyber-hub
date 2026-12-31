# Predicția pentru T2-g: rotița mouse-ului și două degete, cu OS-ul adevărat — scrisă înainte de cod și de orice cifră

**Când:** 31 dec 2026, 08:37. **Unde:** SIMULARE în cloud, cu OS-ul adevărat (`cyber-universe`, `main` la `7c21077`) pornit în QEMU fără KVM, pe 2 procesoare virtuale. **Nu e un pas nou din coadă:** l-a găsit sesiunea.
**De ce acum:** T2 cere rotița, iar pagina o știe din 24 dec, dar OS-ul nu avea ce face cu ea. Din 30 dec seara (P6-706) OS-ul are rotiță: fereastra de sub cursor o primește, iar în fereastra lui Kronos derulează discuția. Telecomanda din OS a rămas însă pe „OS-ul nu are inca rotita” (`kernel/src/net/telecomanda_intrari.rs`), deci de pe telefon discuția nu se poate derula.
**Ce fac:** un `diff` mic pentru OS (`r` ajunge la rotița lui, `SAL ` spune `rotita`), cu pași noi în scenariul `telecomanda-intrari`, și o probă a paginii, `simulator/proba_t2g.py`. Codul paginii nu-l schimb decât dacă iese ceva NU din pricina ei.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| W1 | OS-ul nereparat, pagina de azi: rotița peste fereastra Kronos | nimic nu se mișcă; pagina spune o dată că OS-ul nu știe rotița; controlul rămâne | DA 95 % |
| W2 | OS-ul reparat: legarea | `SAL ` are `rotita`; pagina, neschimbată, nu mai spune că OS-ul n-o știe | DA 92 % |
| W3 | calculator: o treaptă de rotiță în sus peste discuție, apoi una în jos | OS-ul: „1 bule mai sus”, apoi „inapoi la cele noi”: sensul e cel obișnuit | DA 85 % |
| W4 | calculator: 5 trepte repede în sus | 5 bule în total (adunate sau nu), dacă discuția are atâtea | DA 80 % |
| W5 | mișcări mici, ca de la un touchpad: 12 mișcări de câte 20 (o treaptă = 120, deci 2 trepte) | exact 2 bule; resturile nu se pierd | DA 80 % |
| W6 | rotița cu mouse-ul peste altă fereastră decât cea din față | o primește fereastra de sub mouse; cea din față nu se schimbă | DA 80 % |
| W7 | rândul `r` și, lipit de el, un clic în altă fereastră | rotița ajunge la prima, clicul la a doua (scenariul OS-ului) | DA 80 % |
| W8 | telefon (imitat): două degete trase în jos cu 90 de pixeli peste discuție, apoi în sus | 3 bule mai sus, apoi înapoi; un deget singur nu derulează | DA 75 % |
| W9 | telefon, mărit la „Citeț”: două degete derulează discuția, un deget plimbă imaginea, depărtarea degetelor mărește | da, toate trei | DA 70 % |
| W10 | `r` fără control, sau cu câmpuri greșite | refuzat ca orice rând; nimic nu se mișcă | DA 95 % |
| W11 | scenariile OS-ului cu diff-ul: `telecomanda-intrari`, `telecomanda-cec3`, `telecomanda`, `usb-mouse`, `kronos-fereastra` | trec; pasul nou pică pe OS-ul nereparat | DA 80 % |
| W12 | `proba_t1g.py`, `proba_t3b.py`, `proba_t3c.py` pe `main` de azi, nereparat | „proba: OK” la toate trei, deci foaia Laboratorului rămâne bună | DA 75 % |
| W13 | aceleași trei pe OS-ul reparat | trec, după ce probele nu mai cer să fie refuzată rotița | DA 75 % |
| W14 | **adăugat la 09:07, după W12 și înainte de reparație.** La W12 proba T3-c a dat S12 NU de 3 ori din 7 rulări întregi: fereastra Kronos mărită a rămas desenată la mărimea veche. Măsurat pe OS-ul de azi: 30 de măriri / micșorări, 5 nedesenate după 8 secunde, până la următoarea mișcare a mouse-ului. Cauza, citită în `kernel/src/ui/mod.rs` (`wait_event`): programul trezit găsește lacătul ferestrelor luat de alt fir și adoarme la loc, fără ca acela să-l mai trezească. Reparație: așteaptă lacătul și se uită din nou | nedesenate: 0 din 60 | DA 88 % |
| W15 | aceeași reparație: `proba_t3c.py` întreagă, de 3 ori la rând | „proba: OK” de 3 ori | DA 80 % |
| W16 | **adăugat la 09:19, după ce W6 a ieșit NU de 2 ori, înainte de reparație:** după un touchpad, prima treaptă în sens invers se pierde. Pagina taie zecimalele (trimite 119 în loc de 120), iar `diff`-ul meu păstrează restul și când sensul se schimbă. Reparație: pagina rotunjește, OS-ul uită restul la schimbarea sensului | W6: 2 bule; cu fiecare reparație scoasă pe rând, proba sau scenariul pică | DA 85 % |

**Regula de judecată (nu se schimbă după cifre):** ce iese NU din pricina paginii se repară în pagină și se rulează din nou proba întreagă și cele vecine; ce iese NU din pricina OS-ului intră în `diff`, dacă e în drumul telecomenzii, altfel în notă; ce iese NU din pricina probei se repară în probă și se spune.
**Ce nu pot proba aici:** iPhone-ul, touchpadul și mouse-ul adevărate, Firefox, releul adevărat, placa.
