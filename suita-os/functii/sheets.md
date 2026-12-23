# Funcțiile modulului Sheets (Cyber Office Studio), în ordinea folosirii

Scris de agentul `suita-os`, 23 dec 2026 (pasul 4 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026), și inventarele lui interne. Doar descriere scrisă de noi; niciun rând de cod din suită.
Formatul fișierului: `suita-os/formate/sheets.md` (registrul `.ssheet`); formulele și cele 527 de funcții de calcul: `suita-os/formate/sheets-formule.md`. Probele: `suita-os/formate/probe/sheets/`.

## Pe scurt
- 217 funcții, în 14 etape, așezate cum le folosește un om: întâi ce face în prima oră, apoi în prima săptămână, apoi restul. Cele 527 de funcții de calcul nu sunt luate una câte una: stau pe grupe în etapele 3 și 10, cu trimitere la `sheets-formule.md`.
- În suită azi: da 193, parțial 14, nu 10 (scor (da + 0,5 × parțial) / total = 92,2 %).
- Treapta 1 (prima oră): 33 de funcții · Treapta 2 (prima săptămână): 77 · Treapta 3 (restul): 107 (cu cele 11 din „Ce nu se cere în OS”).
- Greul pentru OS e **motorul de formule**: fișierul nu ține rezultatele, deci aplicația din OS trebuie să calculeze singură, la deschidere, tot ce arată (proba `formule.ssheet` → `formule.asteptat.json`, 197 de celule).
- **Scrisul românesc**: virgula zecimală, punctul de mii, datele „23.12.2026”, „;” între argumente, numele românești ale funcțiilor (SUMĂ, DACĂ, CĂUTAREV), comparațiile și literele mari după alfabetul românesc (ș → Ș). Greșelile de aici se văd din prima oră.
- **Fișierele altora**: în prima oră omul deschide un .csv de la bancă și un .xlsx primit; ambele trebuie citite înainte de formatarea fină.

## Cum se citește
- **Cod**: stabil, nu se renumerotează niciodată (FOI-001 …). O funcție nouă primește următorul număr liber.
- **În suită**: da / parțial / nu — cum e azi în suită (după inventarele interne, verificat în cod unde era îndoială).
- **Treapta**: 1 = prima oră (fără ea omul se oprește), 2 = prima săptămână, 3 = restul.
- **Proba**: cum verifici în OS că funcția merge, într-o propoziție măsurabilă (ce faci, ce trebuie să vezi). Fișierele numite (`minim.ssheet`, `bogat.ssheet`, `formule.ssheet`…) sunt în `suita-os/formate/probe/sheets/`; valorile afișate sunt cele din `sheets.md` §9 și `formule.asteptat.json`.
- Foaia Buget din `bogat.ssheet` e protejată (parola `proba-123`): probele care schimbă celule pe ea se fac după ce scoți protecția.

## Etapa 1 — Deschiderea și primul registru
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-001 | Registru nou | Deschide un tabel gol, cu o foaie, gata de scris | Acasă → Sheets; Fișier → Nou | Ctrl+N | da | 1 | Ctrl+N arată „Foaia 1” goală, cu A1 aleasă; salvat fără nimic scris, are conținutul din `gol.ssheet` (fără `updatedAt`). |
| FOI-002 | Deschide un registru .ssheet | Alege un fișier salvat de suită și îl vede cum l-a lăsat | Fișier → Deschide; Acasă → Deschide | Ctrl+O | da | 1 | Deschizi `minim.ssheet`: A1 arată „Bună ziua!”, iar A4 arată 5. |
| FOI-003 | Fișiere recente | Redeschide dintr-un clic tabelele folosite de curând | Acasă → Fișiere recente |  | da | 2 | După ce deschizi `minim.ssheet` și închizi, el e primul în lista de recente și se redeschide dintr-un clic. |
| FOI-004 | Import .csv și text | Aduce un .csv, .txt, .tsv de la bancă sau contabilitate; codificarea, separatorul și zecimalele se ghicesc | Fișier → Import CSV; Date → Preluare date → Din text/CSV |  | da | 1 | Un .csv cu „;”, „1.234,56” și diacritice, în UTF-8 și în codificarea veche 1250: numere adevărate și ș, ț corecte, cu previzualizare. |
| FOI-005 | Deschide .xlsx (și .xls, .xlsb, .xlsm) | Deschide tabelele primite de la alții, cu foile, formulele și formatarea; și paginile web salvate ca .xls | Fișier → Import .xlsx; Date → Preluare date → Din registru |  | da | 1 | Un .xlsx cu două foi, formule și format lei se deschide cu aceleași valori afișate și aceleași nume de foi. |
| FOI-006 | Deschide .ods și .fods | Deschide tabelele făcute cu programele libere de birou | Fișier → Import .xlsx (alegi .ods) |  | da | 2 | Un .ods cu formule și o foaie ascunsă se deschide cu aceleași valori și foaia tot ascunsă. |
| FOI-007 | Tabelele dintr-un document | Aduce tabelele dintr-un .docx, .odt, .doc sau .rtf ca foi, cu numerele ca numere | Fișier → Import .docx (tabele) |  | da | 3 | Un .docx cu două tabele dă două foi; celulele unite rămân unite, iar „1.234,5” e număr. |
| FOI-008 | Registru .xlsx cu parolă | Deschide un .xlsx criptat, după ce scrie parola | Fișier → Import .xlsx (fereastra cere parola) |  | da | 3 | Un .xlsx criptat cu parolă cere parola; cea greșită o cere din nou, cea bună deschide tabelul. |
| FOI-009 | Tabele gata făcute (șabloane) | Pornește de la unul din cele 92 de tabele românești cu formule: facturi, casă, buget, stocuri, salarii, evidențe | Fișier → Șabloane |  | da | 2 | Alegi un șablon de buget: se deschide un registru nou, cu formulele lui calculate și fără nicio eroare în celule. |
| FOI-010 | Mesaj clar la fișierul greșit | Află de ce nu se deschide un fișier, fără ca programul să cadă | la Deschide |  | da | 2 | `refuzat-nu-e-json.ssheet`, `refuzat-fara-format.ssheet` și `refuzat-alt-format.ssheet` dau mesaj și aplicația merge mai departe; `ciudat.ssheet` se deschide. |
| FOI-011 | Mai multe registre în taburi | Ține deschise mai multe tabele deodată și trece de la unul la altul | taburile de sus |  | da | 2 | Deschizi `minim.ssheet` și `bogat.ssheet`: două taburi; schimbarea din unul nu apare în celălalt, iar Ctrl+Z anulează doar în tabul lui. |

## Etapa 2 — Mișcarea prin celule și scrisul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-012 | Mutarea prin celule | Alege o celulă cu clic sau cu săgețile, Tab și Enter | grila | săgeți, Tab, Enter | da | 1 | Din A1: → duce la B1, Enter la A2, Shift+Tab înapoi; caseta de nume arată mereu adresa celulei alese. |
| FOI-013 | Scrisul în celulă și bara de formule | Scrie direct, sau schimbă ce e scris cu dublu-clic, F2 ori în bara de sus; Esc renunță | grila; bara de formule | F2, Esc | da | 1 | Scrii „abc”, Enter: A1 arată abc; F2, adaugi „d”, Esc: rămâne abc. |
| FOI-014 | Numere cu virgulă zecimală | Scrie numere românește: 950,5 sau 1.234,56; procentul și „lei” se recunosc singure | grila |  | da | 1 | Scrii „1.234,5”: număr 1234,5 cu format cu mii; „12%” devine 0,12 cu format procent; „5,5” + 1 dă 6,5. |
| FOI-015 | Date și ore românești | Scrie 23.12.2026 sau 13:30 și primește o dată sau o oră adevărată | grila |  | da | 1 | Scrii „23.12.2026”: celula arată 23.12.2026, iar salvat, fișierul are „46379” cu format de dată. |
| FOI-016 | Text cu zerouri în față | Scrie coduri ca 00123, cu apostrof în față, fără să piardă zerourile | grila |  | da | 2 | Scrii „'00123”: celula arată 00123, aliniat ca text; =A1+1 dă 124. |
| FOI-017 | Data de azi și ora de acum | Pune în celulă data sau ora, ca valoare fixă | grila | Ctrl+; și Ctrl+Shift+: | da | 2 | Ctrl+; scrie data zilei (de exemplu 23.12.2026), care nu se schimbă mâine. |
| FOI-018 | Rând nou în aceeași celulă | Scrie pe mai multe rânduri în aceeași celulă | grila | Alt+Enter | da | 2 | Scrii „a”, Alt+Enter, „b”: celula are două rânduri, iar rândul foii se face mai înalt. |
| FOI-019 | Același text în toată selecția | Scrie o dată și umple toate celulele alese | grila | Ctrl+Enter | da | 2 | Alegi A1:C3, scrii 7, Ctrl+Enter: toate cele 9 celule au 7. |
| FOI-020 | Anulează și refă | Întoarce greșelile pas cu pas, apoi le refă | bara de sus: Anulează / Refă | Ctrl+Z, Ctrl+Y | da | 1 | Scrii în trei celule, Ctrl+Z de trei ori: foaia e goală; Ctrl+Y de trei ori: valorile revin. |
| FOI-021 | Selectarea unei zone | Alege mai multe celule, bucăți care nu se ating, un rând, o coloană sau toată foaia | grila; literele și numerele de pe margini | Shift+săgeți, Ctrl+clic, Ctrl+A, Shift+Space, Ctrl+Space | da | 1 | Tragi de la B2 la D4, Ctrl+clic pe F1: cele 10 celule sunt evidențiate, iar Ctrl+B le face aldine pe toate. |
| FOI-022 | Salturi la capătul datelor | Sare la marginea tabelului sau la ultima celulă folosită | grila | Ctrl+săgeți, Ctrl+Home, Ctrl+End | da | 2 | În `minim.ssheet`, din A1 Ctrl+↓ duce la A4; Ctrl+End duce la A4. |
| FOI-023 | Caseta de nume și „Salt la” | Scrie o adresă, o zonă sau un nume și ajunge acolo | caseta de nume, din stânga barei de formule | F5, Ctrl+G | da | 2 | Scrii „XFD1048576” în caseta de nume, Enter: e aleasă ultima celulă a foii. |
| FOI-024 | Selectare specială | Alege doar celulele goale, cu formule, cu note, cu erori, doar cele vizibile | Pornire → Găsire și selectare → Salt la special | Ctrl+[, Ctrl+Shift+O | da | 3 | În `minim.ssheet`, „doar formulele” alege numai A4. |
| FOI-025 | Completare din coloană | Când scrie un text, primește restul unui text deja scris mai sus | grila (pornit din Opțiuni) |  | da | 2 | Sub „Popești” scrii „Po”: apare „pești” selectat; Enter primește, Backspace refuză. |
| FOI-026 | Ștergerea conținutului | Golește celulele alese, păstrând formatarea | grila | Delete | da | 1 | Alegi A1:A4 din `minim.ssheet`, Delete: celulele sunt goale, iar salvat fișierul nu le mai are. |
| FOI-027 | Golire pe feluri | Scoate doar formatarea, notele sau legăturile celulelor, sau totul | Pornire → Editare → Golire |  | da | 2 | Pe o celulă aldină cu notă, „Golire formate” scoate aldinul și lasă nota și valoarea. |
| FOI-028 | Copiere, tăiere, lipire | Mută sau copiază celule; formulele copiate își mută adresele, formatarea vine cu ele | Pornire → Clipboard; clic dreapta | Ctrl+C, Ctrl+X, Ctrl+V | da | 1 | Copiezi A4 (=A2+A3) în B4: B4 conține =B2+B3; tăiat și lipit, formula rămâne =A2+A3. |
| FOI-029 | Lipire din alte programe și de pe web | Lipește un tabel copiat dintr-o pagină sau alt program, cu formatarea lui | Ctrl+V | Ctrl+V | da | 2 | Un tabel HTML de 3 × 3 copiat dintr-o pagină intră în 9 celule, cu numerele ca numere și aldinul păstrat. |
| FOI-030 | Lipire specială | Lipește doar valorile, doar formulele, doar formatul, transpus sau cu adunare | Pornire → Clipboard → Lipire; clic dreapta | Ctrl+Alt+V | da | 2 | Copiezi A4 (=A2+A3), Lipire specială → Doar valorile în B1: B1 conține 5, fără formulă. |
| FOI-031 | Mutarea celulelor cu mouse-ul | Trage selecția de margine ca s-o mute; cu Ctrl o copiază | grila | tragere, Ctrl+tragere | da | 2 | Tragi A2 peste C2: A4 devine =C2+A3 și arată tot 5. |
| FOI-032 | Suma, media și numărul selecției | Vede imediat suma și media celulelor alese, fără formulă | bara de jos |  | da | 2 | Alegi A2:A3 în `minim.ssheet`: bara de jos arată suma 5, media 2,5 și numărul 2. |
| FOI-033 | Foaia mare | Lucrează pe 1.048.576 de rânduri și 16.384 de coloane (A … XFD) | grila |  | da | 3 | Pe o foaie goală, Ctrl+↓ apoi Ctrl+→ duc la ultima celulă: caseta de nume arată XFD1048576. |
| FOI-034 | Mărirea foii (zoom) | Vede foaia mai mare sau mai mică | bara de jos: − / procent / +; Vizualizare → Zoom | Ctrl+rotița | da | 2 | Zoom 150%: celulele se văd mai mari; clic pe procent revine la 100%. |

## Etapa 3 — Formulele de bază și umplerea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-035 | Formula cu „=” și calculul automat | Scrie =A2+A3 și vede rezultatul; când schimbă o valoare, totul se refă | grila; bara de formule |  | da | 1 | În `minim.ssheet` A4 arată 5; scrii 10 în A2: A4 arată 13 imediat. |
| FOI-036 | Operatorii și ordinea lor | Folosește + − * / ^ %, & pentru texte și comparațiile = < > | grila |  | da | 1 | `formule.ssheet`, foaia Calcule, rândurile 3–37: coloana C dă exact textele din `formule.asteptat.json` (de exemplu C3 = 4, C10 = #DIV/0!). |
| FOI-037 | Virgula zecimală și „;” în formule | Scrie formulele românește, cu „;” între argumente și virgulă zecimală | grila |  | da | 1 | =ROUND(2,5;0) și =ROUND(2.5,0) dau 3; =INT(-2,5) dă #N/A (`formule.ssheet`, Calcule!C11, C12, C52). |
| FOI-038 | Adresa pusă cu clic în formulă | După „=”, un clic sau o săgeată pune adresa celulei în formulă | grila | săgeți, Shift+săgeți | da | 2 | Scrii „=”, clic pe A2, „+”, clic pe A3, Enter: formula e =A2+A3. |
| FOI-039 | Referințe fixe cu $ | Blochează o adresă ca să nu se mute la copiere | bara de formule | F4 | da | 2 | În formula =A1, F4 de patru ori dă $A$1, A$1, $A1, A1; B1 = $A$1 copiat în B5 rămâne $A$1. |
| FOI-040 | Referințe la alte foi | Folosește în formulă celule de pe altă foaie | grila (clic pe altă filă în timp ce scrii) |  | da | 2 | `formule.ssheet`: Calcule!C27 (=Date!C2) arată 100; Calcule!C29 (foaie lipsă) arată #REF!. |
| FOI-041 | Însumare automată | Pune dintr-un clic suma (sau media, numărul, maximul, minimul) sub coloană | Pornire → Editare → Însumare automată; Formule | Alt+= | da | 1 | În A5 din `minim.ssheet` apeși Alt+= și Enter: A5 conține =SUM(A2:A4) (sau SUMĂ) și arată 10. |
| FOI-042 | Formulele de bază | Folosește SUMĂ, MEDIE, CONTOR, MIN, MAX, ROTUNJIRE, DACĂ, ȘI, SAU, DACĂEROARE (detalii: `sheets-formule.md` §9.1, §9.2, §9.5) | grila |  | da | 1 | `formule.ssheet`: Calcule!C47 (SUMA) = 900, C73 (MEDIE) = 150, C133 (DACA) = da, C136 (IFERROR) = eroare, ca în `formule.asteptat.json`. |
| FOI-043 | Numele românești ale funcțiilor | Scrie funcțiile cu numele românesc sau cel englezesc, cu sau fără diacritice (54 de nume) | grila |  | da | 2 | =SUMĂ(1;2), =SUMA(1;2) și =SUM(1;2) dau 3; =MAJUSCULE("ștefan") dă ȘTEFAN (Calcule!C93). |
| FOI-044 | Lista de funcții când scrie | După „=SU” vede funcțiile potrivite și argumentele, cu cel curent aldin | grila; bara de formule | Tab, Enter, Esc | da | 2 | Scrii „=SU”: lista arată SUM și SUMIF; Tab pune „SUM(”, iar indiciul arată argumentele. |
| FOI-045 | Inserare funcție (fx) și meniurile de funcții | Caută o funcție după nume sau după ce face, cu explicații în română, sau o alege pe categorii | butonul fx; Formule → Bibliotecă de funcții | Shift+F3 | da | 2 | Cauți „vârstă” în fereastra fx: apare o funcție de diferență între date, cu explicația și argumentele. |
| FOI-046 | Umplerea cu mânerul (trage în jos) | Trage colțul celulei ca să copieze formula; adresele se mută rând cu rând | grila (pătrățelul din colțul selecției) |  | da | 1 | B1 = A1*2, tragi mânerul până la B5: B5 conține =A5*2; cu $A$1, toate rămân $A$1. |
| FOI-047 | Serii la umplere | Trage 1, 2 sau ianuarie sau o dată și primește 3, 4… / februarie… / zilele următoare | grila (mânerul) |  | da | 2 | Scrii „ianuarie”, tragi 3 celule: februarie, martie, aprilie; din 1 și 2 tras: 3, 4, 5. |
| FOI-048 | Dublu-clic pe mâner | Umple formula în jos până unde se termină datele din coloana vecină | grila (mânerul) |  | da | 2 | A1:A10 au numere, B1 = A1*2; dublu-clic pe mânerul lui B1: B2:B10 primesc formula, B11 rămâne gol. |
| FOI-049 | Umplere în jos și la dreapta | Copiază prima celulă a selecției în jos sau la dreapta | Pornire → Editare → Umplere | Ctrl+D, Ctrl+R | da | 2 | Alegi A1:A5 cu A1 = 3, Ctrl+D: toate au 3. |
| FOI-050 | Fereastra Serie și listele proprii | Face serii cu pas ales, pe zile lucrătoare, luni, ani, sau după o listă a lui (filialele) | Pornire → Editare → Umplere → Serie… / Liste… |  | da | 3 | Din 23.12.2026, serie pe zile lucrătoare, 5 celule: 23.12, 24.12, 25.12, 28.12, 29.12; lista „Nord, Sud, Est” continuă după Nord cu Sud. |
| FOI-051 | Umplere rapidă după exemple | Scrie unul-două exemple (prenumele din „Ion Pop”), iar restul coloanei se completează | Date → Instrumente de date → Umplere rapidă | Ctrl+E | da | 3 | Lângă „Ana Pop”, „Dan Ilie” scrii „Ana”; Ctrl+E pune „Dan” dedesubt. |
| FOI-052 | Erorile explicate în română | Vede eroarea (#DIV/0!, #N/A, #REF!, #CIRC! la formula care se folosește pe ea însăși) și explicația ei | grila; Formule → Verificare erori |  | da | 2 | =1/0 arată #DIV/0! cu explicație în română la trecerea mouse-ului; `formule.ssheet`, Calcule!C200 (=C200+1) arată #CIRC!. |
| FOI-053 | Afișare formule | Vede în celule formulele în locul rezultatelor | Formule → Audit formule → Afișare formule | Ctrl+` | da | 3 | În `minim.ssheet`, Ctrl+`: A4 arată =A2+A3; încă o dată arată 5. |
| FOI-054 | Calcul manual, recalculare, calcul iterativ | Oprește calculul automat și reface totul la cerere; lasă referințele circulare să se calculeze pe treceri | Formule → Calcul; bara de jos (Calcul, Iterativ) | F9, Shift+F9 | da | 3 | Cu calcul manual, A4 rămâne vechi până la F9; iterativ, A1 = B1+1 și B1 = A1, cu 100 de treceri, dau 100 și 99. |

## Etapa 4 — Formatarea celulelor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-055 | Aldin, cursiv, subliniat | Scoate în evidență textul | Pornire → Font | Ctrl+B, Ctrl+I, Ctrl+U | da | 1 | În `bogat.ssheet`, A3 e aldin, F3 aldin, cursiv și subliniat; Ctrl+B pe A3 scoate aldinul. |
| FOI-056 | Tăiat, exponent, indice | Taie textul cu o linie sau îl face mai mic, sus (m²) ori jos (H₂O) | Pornire → Font | Ctrl+5 | da | 3 | În `bogat.ssheet`, D7 apare tăiat, mai mic și ridicat. |
| FOI-057 | Fontul și mărimea textului | Alege fontul și mărimea; rândul se face singur mai înalt | Pornire → Font; Mărire / Micșorare font |  | da | 2 | În `bogat.ssheet`, A1 are 16 puncte; D7 are fontul ales în fișier (sau unul apropiat, dacă OS-ul nu-l are). |
| FOI-058 | Culoarea textului și a fundalului | Colorează textul și celulele dintr-o paletă cu nuanțe, culori standard și recente | Pornire → Font (paletele) |  | da | 1 | În `bogat.ssheet`, A1 are textul albastru închis (#1f4e78), A3:E3 fundal albastru deschis (#ddebf7). |
| FOI-059 | Chenare | Trage linii în jurul celulelor sau între ele, cu felul și culoarea liniei | Pornire → Font → Borduri |  | da | 1 | În `bogat.ssheet`, A3 are chenar mediu albastru pe toate laturile, B3:E3 chenar subțire. |
| FOI-060 | Alinierea | Așază textul la stânga, centru, dreapta și sus, la mijloc, jos | Pornire → Aliniere |  | da | 1 | Fără aliniere, numerele stau la dreapta și textele la stânga; centrat, A1 stă la mijloc. |
| FOI-061 | Încadrare text | Rupe textul lung pe mai multe rânduri în celulă | Pornire → Aliniere → Încadrare text |  | da | 2 | În `bogat.ssheet`, E3 are încadrare: un text lung scris acolo se rupe pe rânduri, iar rândul crește. |
| FOI-062 | Îmbinare și centrare | Face din mai multe celule una singură (titlul tabelului); încă un clic le desparte | Pornire → Aliniere → Îmbinare și centrare |  | da | 2 | În `bogat.ssheet`, A1:D1 e o singură celulă, cu titlul în ea. |
| FOI-063 | Centrare peste selecție | Centrează un titlu peste coloane fără să le îmbine (sortarea rămâne bună) | Pornire → Aliniere → Îmbinare: variante |  | da | 3 | În `bogat.ssheet`, titlul din A1 e centrat peste A1:D1 (fiecare are centrarea peste selecție). |
| FOI-064 | Retragerea și rotirea textului | Depărtează textul de margine în trepte, sau îl înclină / pune vertical pentru capete înguste | Pornire → Aliniere → Mărire / Micșorare indent; ⟲ |  | da | 3 | În `bogat.ssheet`, B9 e retras cu două trepte și lipit sus, iar B11 e rotit cu 45 de grade. |
| FOI-065 | Formatul numerelor | Alege cum arată numărul: general, număr, monedă, procent, dată, oră, științific, fracție | Pornire → Număr → Formatul numerelor; scurtături | Ctrl+Shift+~ ! @ # $ % | da | 1 | În `bogat.ssheet`: C4 arată 950,5, A4 01.01.2026, A5 1 februarie 2026, A6 martie 2026. |
| FOI-066 | Monedă: lei și euro | Pune „lei” sau „€” cu puncte de mii și două zecimale | Pornire → Număr → lei / € |  | da | 1 | În `bogat.ssheet`, B4 arată 1.200,00 lei, iar C5 arată 1.100,00 €. |
| FOI-067 | Stil virgulă și procent | Arată numerele cu puncte de mii (1.234,50) sau ca procent | Pornire → Număr → Stil virgulă / Stil procent | Ctrl+Shift+% | da | 2 | Pe 0,125, Stil procent arată 13%; cu o zecimală în plus, 12,5%. |
| FOI-068 | Mai multe sau mai puține zecimale | Arată mai multe sau mai puține zecimale, fără să schimbe valoarea | Pornire → Număr → Mărire / Micșorare zecimale |  | da | 2 | Pe 1/3 cu format număr (0,33), Mărire zecimale de două ori arată 0,3333; =A1*3 dă tot 1. |
| FOI-069 | Format contabil | Pune lei aliniați, cu zeroul scris „- lei” | Pornire → Număr → format contabil |  | parțial | 2 | `pierdut-format-contabil-si-text.ssheet`: A1 (0) arată „- lei” și după redeschidere (în suită formatul se pierde la redeschidere). |
| FOI-070 | Format text | Ține tot ce scrie ca text, exact cum l-a scris (coduri, numere de telefon) | Pornire → Număr → Text |  | parțial | 3 | În `pierdut-format-contabil-si-text.ssheet`, A2 are format text și îl păstrează după salvare și redeschidere (în suită se pierde). |
| FOI-071 | Fereastra Formatare celule | Schimbă dintr-o fereastră numărul, alinierea, fontul, chenarul, umplerea și protecția, cu coduri de format proprii | Pornire → Număr → Formatare celule | Ctrl+1 | da | 2 | În `bogat.ssheet`, D4 (cod cu „[Red]”) arată 249,50 lei; un sold negativ ar apărea roșu, cu minus. |
| FOI-072 | Lățimea coloanelor și înălțimea rândurilor | Trage marginea, sau dublu-clic ca să se potrivească textului | literele coloanelor, numerele rândurilor; Pornire → Celule → Format |  | da | 1 | În `bogat.ssheet`, A are 120 px, F 200 px, rândul 1 are 40 px; dublu-clic pe marginea lui B o potrivește textului. |
| FOI-073 | Format pensulă | Copiază formatarea unei celule pe altele (dublu-clic o ține pornită) | Pornire → Clipboard → Format pensulă |  | da | 2 | Format pensulă de pe A3 al lui `bogat.ssheet` pe A9: A9 devine aldin, cu fundal albastru și chenar. |
| FOI-074 | Stiluri de celulă | Pune dintr-un clic un stil gata (Bun, Rău, Titlu, Total, Notă…) sau unul al lui | Pornire → Stiluri → Stiluri celulă |  | da | 3 | În `bogat.ssheet`, stilul „Evidențiat” se schimbă: B11, care îl are, se schimbă la fel. |
| FOI-075 | Teme de culori și fonturi | Schimbă paleta și fonturile întregului registru (48 de palete) | Aspect pagină → Teme; Fonturi |  | parțial | 3 | Altă temă: celulele colorate din paleta temei își schimbă culoarea; în `bogat.ssheet` tema din fișier se aplică la deschidere. |

## Etapa 5 — Salvarea și păstrarea muncii
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-076 | Salvează | Păstrează tabelul în fișierul lui .ssheet | Fișier → Salvează; bara de sus | Ctrl+S | da | 1 | `bogat.ssheet` deschis și salvat dă același conținut ca `bogat.salvat-de-suita.ssheet` (fără `updatedAt`). |
| FOI-077 | Salvează ca | Salvează sub alt nume sau în alt dosar | Fișier → Salvează ca… | F12, Ctrl+Shift+S | da | 2 | Salvezi `minim.ssheet` ca „copie.ssheet”: apar două fișiere, cu același conținut. |
| FOI-078 | Întrebarea la închidere | E întrebat dacă salvează când închide un tabel cu schimbări nesalvate | la închiderea tabului sau a ferestrei |  | da | 1 | Scrii ceva și închizi: apare întrebarea; „Nu” închide fără să schimbe fișierul de pe disc. |
| FOI-079 | Salvare automată | După prima salvare, tabelul se salvează singur în timp ce lucrează | Fișier → Opțiuni |  | da | 2 | După Ctrl+S, scrii în B1 și aștepți: fișierul de pe disc are B1 fără altă salvare. |
| FOI-080 | Recuperarea tabelelor nesalvate | Își recapătă munca după o închidere fără salvare sau o cădere | Fișier → Recuperează… |  | da | 2 | Scrii într-un registru nou, închizi forțat programul: la Recuperează… apare copia, cu ce ai scris. |
| FOI-081 | Versiunile mai vechi | Se întoarce la o variantă de dinainte a fișierului, păstrată la salvare | Fișier → Versiuni |  | da | 3 | Salvezi de două ori cu A1 diferit: Versiuni arată varianta veche, iar deschiderea ei arată A1 de atunci. |
| FOI-082 | Proprietățile registrului | Scrie titlul, subiectul, autorul, cuvintele de căutare și clasificarea (public… strict confidențial) | Fișier → Proprietăți…; eticheta din bara de jos |  | da | 3 | `bogat.ssheet` arată subiectul „Probă pentru OS”, cuvintele de căutare „probă, buget” și în bara de jos eticheta „Uz general”. |

## Etapa 6 — Foile, rândurile și coloanele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-083 | Foaie nouă | Adaugă încă o foaie în același registru | butonul + de lângă file | Shift+F11 | da | 1 | Clic pe +: apare „Foaia 2”, aleasă; salvat, registrul are două foi. |
| FOI-084 | Mutarea între foi | Trece de la o foaie la alta | filele de jos | Ctrl+PageUp, Ctrl+PageDown | da | 1 | În `bogat.ssheet` se văd filele Buget și Membri (Ascunsă nu); clic pe Membri arată foaia ei. |
| FOI-085 | Redenumirea foii | Dă foii un nume potrivit | dublu-clic pe filă; clic dreapta pe filă |  | da | 2 | Redenumești „Foaia 1” în „Buget”: formulele care o foloseau scriu acum Buget!… |
| FOI-086 | Ștergerea foii | Scoate o foaie de care nu mai are nevoie | clic dreapta pe filă → Șterge foaia |  | da | 2 | Ștergi Foaia 2: formula de pe altă foaie care o folosea arată #REF!; Ctrl+Z o aduce înapoi. |
| FOI-087 | Copierea și mutarea foii | Face o copie a foii sau îi schimbă locul între file | clic dreapta pe filă |  | da | 2 | Copia foii Membri din `bogat.ssheet` are tabelul și formula C5 = 140. |
| FOI-088 | Culoarea filei | Colorează fila ca să găsească foaia repede | clic dreapta pe filă |  | da | 3 | În `bogat.ssheet`, fila Buget e verde (#63be7b). |
| FOI-089 | Ascunderea foii | Ascunde o foaie cu date ajutătoare; formulele o folosesc mai departe | clic dreapta pe filă → Ascunde foaia / Afișează foaia ascunsă |  | da | 3 | În `bogat.ssheet`, foaia Ascunsă nu are filă, dar numele „Cotă” (de pe ea) e 0,19 în formule. |
| FOI-090 | Mai multe foi alese deodată | Alege mai multe file, iar ce scrie sau formatează apare în toate | Ctrl+clic, Shift+clic pe file |  | da | 3 | Alegi Foaia 1 și Foaia 2, scrii 5 în A1: ambele foi au 5 în A1. |
| FOI-091 | Inserare rânduri și coloane | Adaugă rânduri sau coloane între cele existente; formulele se mută | clic dreapta pe numărul rândului / litera coloanei; Pornire → Celule → Inserare | Ctrl++ | da | 1 | În `minim.ssheet` inserezi un rând deasupra lui 3: formula ajunge în A5, devine =A2+A4 și arată tot 5. |
| FOI-092 | Ștergere rânduri și coloane | Scoate rânduri sau coloane; formulele se mută, cele rupte arată #REF! | clic dreapta pe cap; Pornire → Celule → Ștergere | Ctrl+- | da | 2 | În `minim.ssheet` ștergi rândul 2: formula ajunge în A3, devine =#REF!+A2 și arată #REF!. |
| FOI-093 | Inserare și ștergere de celule | Inserează sau scoate doar câteva celule, mutând vecinele în jos, sus, la dreapta sau la stânga | Pornire → Celule → Inserare celule… | Ctrl++, Ctrl+- | da | 2 | Pe A2 din `minim.ssheet`, inserare cu mutare în jos: formula ajunge în A5, =A3+A4, și arată tot 5. |
| FOI-094 | Ascunderea rândurilor și coloanelor | Ascunde rânduri sau coloane, apoi le arată din nou | clic dreapta pe cap; Pornire → Celule → Format | Ctrl+9, Ctrl+0 (cu Shift: afișare) | da | 2 | În `bogat.ssheet`, rândul 12 și coloana J nu se văd; între 11 și 13 apare semnul rândului ascuns. |
| FOI-095 | Înghețarea panourilor | Ține la vedere capul de tabel și primele coloane când derulează (rândul de sus, prima coloană sau la celulă) | Vizualizare → Fereastră → Înghețare panouri |  | da | 2 | În `bogat.ssheet`, primele 3 rânduri și coloana A rămân pe loc la derulare; „Dezgheață” le eliberează. |
| FOI-096 | Scindarea ferestrei | Vede două sau patru părți ale aceleiași foi, derulate separat | Vizualizare → Fereastră → Scindare / Scindare stânga-dreapta / Patru panouri |  | da | 3 | Scindare: jos rândul 500, sus rândul 1; ce scrii sus apare și jos dacă e aceeași celulă. |
| FOI-097 | Gruparea rândurilor și coloanelor | Strânge și desface grupuri de rânduri cu + și −, pe niveluri | Date → Schiță → Grupare / Anulare grupare | Shift+Alt+→, Shift+Alt+← | da | 3 | În `bogat.ssheet`, rândurile 4–6 sunt un grup; „−” le strânge, „+” le arată. |

## Etapa 7 — Căutarea, sortarea și filtrarea
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-098 | Găsire | Găsește un text sau un număr în foaie | Pornire → Editare → Găsire și selectare | Ctrl+F | da | 2 | În `bogat.ssheet` cauți „șah”: duce la A1, apoi la B10. |
| FOI-099 | Înlocuire | Înlocuiește un text cu altul, pe rând sau peste tot | Pornire → Editare → Găsire și selectare | Ctrl+H | da | 2 | Înlocuiești „șah” cu „dame” peste tot: A1 și B10 se schimbă, mesajul spune 2 înlocuiri. |
| FOI-100 | Opțiunile căutării | Caută cu litere mari / mici, în toată celula, în formule sau valori, în tot registrul, cu * și ? | fereastra Găsire → ⚙ |  | da | 3 | Cauți „A?” doar în formule în `minim.ssheet`: găsește A4; „tot registrul” caută și pe celelalte foi. |
| FOI-101 | Sortare de la A la Z și invers | Așază rândurile după coloana aleasă, crescător sau descrescător | Date → Sortare și filtrare; Pornire → Editare |  | da | 2 | Pe Membri din `bogat.ssheet`, Z la A după Cotizație dă 50, 50, 40; „Ștefan, Sorin, Tudor” de la A la Z dă Sorin, Ștefan, Tudor. |
| FOI-102 | Sortare pe mai multe niveluri | Sortează după o coloană, apoi după alta, după culoare sau după zile și luni | Date → Sortare și filtrare → Sortare |  | da | 3 | După Grupă, apoi după Cotizație descrescător: grupa A întâi, în ordinea 50, 50; zilele „luni…duminică” stau în ordinea săptămânii. |
| FOI-103 | Filtru pe coloane | Pune butoane ▾ pe capul tabelului și bifează ce valori se văd, cu căutare | Date → Sortare și filtrare → Filtru | Ctrl+Shift+L | da | 2 | În `bogat.ssheet`, filtrul ascunde valoarea FALS din coloana E: rândurile 5 și 6 nu se văd. |
| FOI-104 | Filtre cu condiții și după culoare | Arată doar valorile mai mari, între, care conțin, primele N, sau cu o anumită culoare | meniul ▾ al filtrului; Date → Golire / Reaplicare |  | da | 2 | În `bogat.ssheet`, coloana B cere „mai mare decât 1000”: bifezi și FALS, rândul 5 (1350) apare, rândul 6 (980) nu. |
| FOI-105 | Filtru complex | Filtrează după condiții scrise într-o zonă de criterii, pe loc sau copiat în altă parte | Date → Sortare și filtrare → Complex |  | da | 3 | Criteriile Grupă = A pe Membri: copiate în altă parte apar doar cele două rânduri cu A. |
| FOI-106 | Butoane de filtrare și cronologie | Filtrează cu câte un buton pe fiecare valoare, sau pe ani, trimestre, luni, zile | Inserare → Filtre → Slicer / Cronologie |  | da | 3 | Pe Membri din `bogat.ssheet` apar butoanele A și B; clic pe B arată doar rândul cu B. |
| FOI-107 | Eliminare dubluri | Scoate rândurile care se repetă, după coloanele alese | Date → Instrumente de date → Eliminare dubluri |  | da | 2 | Un tabel cu 5 rânduri, dintre care 2 identice: rămân 4, iar mesajul spune că s-a scos 1. |
| FOI-108 | Text în coloane | Împarte „Pop;Ion;35” în trei coloane, după separator | Date → Instrumente de date → Text în coloane |  | da | 2 | „Pop;Ion;35” împărțit după „;”: trei celule, iar 35 e număr. |
| FOI-109 | Subtotaluri | Pune sub fiecare grup (de exemplu fiecare oraș) un rând cu suma, plus totalul general | Date → Schiță → Subtotal |  | da | 3 | Pe un tabel Oraș / Sumă sortat după oraș: sub fiecare oraș un rând cu suma lui, iar la capăt totalul general. |

## Etapa 8 — Graficele
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-110 | Grafic din selecție | Face un grafic din celulele alese, cu un clic | Inserare → Diagrame → Diagramă |  | da | 2 | În `bogat.ssheet` apare graficul „Venituri și cheltuieli” din A3:C6, cu trei luni și două serii. |
| FOI-111 | Coloane, bare, linie, plăcintă | Alege felurile cele mai folosite de grafic | Inserare → Diagrame; fila graficului |  | da | 2 | Pe A3:B6 din `bogat.ssheet`, plăcinta are trei felii cu procentele lor; linia are trei puncte. |
| FOI-112 | Schimbarea felului de grafic | Trece graficul la alt fel fără să-l facă din nou | Proiectare diagramă → Tip |  | da | 2 | Graficul din `bogat.ssheet` trecut la linie păstrează titlul și datele. |
| FOI-113 | Titlul, axele, legenda, valorile | Pune titlu graficului și axelor, mută legenda, arată valorile pe grafic | Proiectare diagramă → Aspecte; Adăugare element diagramă |  | da | 2 | În `bogat.ssheet`, graficul are titlurile „Luna” și „Lei”, legenda sus și valorile pe coloane. |
| FOI-114 | Graficul pe foaie | Pune graficul peste celule, îl mută și îl mărește cu mouse-ul sau pe o foaie separată | Proiectare diagramă → Locație → Mutare diagramă | săgeți, Delete | da | 2 | În `bogat.ssheet`, graficul stă de la rândul 14, coloana A, de 480 × 280 px. |
| FOI-115 | Alte feluri obișnuite de grafic | Stivuite și la 100 %, arie, inel, puncte X–Y, bule, radar, combinat cu a doua axă | Inserare → Diagrame |  | da | 3 | Coloane stivuite 100 % pe B3:C6 din `bogat.ssheet`: coloane la fel de înalte, axa în procente. |
| FOI-116 | Grafice speciale | Histogramă, Pareto, cutie cu mustăți, cascadă, pâlnie, bursier, hartă de suprafețe, soare | Inserare → Diagrame |  | da | 3 | Cascada pe +100, −30, +50 se termină la 120, cu bara de total. |
| FOI-117 | Diagrame recomandate | Vede cele mai potrivite 4 grafice pentru datele lui și pune unul cu un clic | Inserare → Diagrame → Diagrame recomandate |  | da | 3 | Pe A3:C6 din `bogat.ssheet`, primul propus e un grafic cu coloane pe luni. |
| FOI-118 | Stilul graficului și axa | Alege un stil, o paletă, umbre, fonturi, culori și minimul, maximul, pasul axei | Proiectare diagramă → Stiluri rapide; Stiluri forme; Formatare axă |  | da | 3 | Cu minimul 500 și pasul 250, axa graficului din `bogat.ssheet` arată 500, 750, 1.000…; paleta schimbată rămâne după redeschidere. |
| FOI-119 | Seriile graficului | Ascunde o serie, sau schimbă rândurile cu coloanele | Proiectare diagramă → Date → Serii; Comutare rând/coloană |  | da | 3 | Cu Comutare, graficul din `bogat.ssheet` are trei serii (lunile) pe două categorii. |
| FOI-120 | Graficul ca poză | Salvează graficul ca .png sau îl copiază ca imagine în alt document | fila graficului → Salvează PNG / Copiază ca imagine |  | da | 3 | Graficul din `bogat.ssheet` salvat ca .png arată titlul, legenda și coloanele. |
| FOI-121 | Minigrafice în celulă | Pune o linie sau coloane mici chiar în celula de lângă numere | Inserare → Minidiagrame; Minigrafic |  | da | 3 | În `bogat.ssheet`, F7 are o linie mică roșie din B4:B6, care coboară la ultima lună. |

## Etapa 9 — Tipărirea și exportul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-122 | Tipărește, cu previzualizare | Vede paginile înainte și le trimite la imprimantă | Fișier → Tipărește / PDF | Ctrl+P | da | 1 | Ctrl+P pe `minim.ssheet` arată o pagină cu cele patru celule, A4 cu 5. |
| FOI-123 | Salvare ca PDF | Face din tabel un PDF de trimis | Fișier → Tipărește / PDF → Salvează PDF |  | da | 1 | PDF-ul foii Buget din `bogat.ssheet`: o pagină culcată, cu 1.200,00 lei în B4 și virgula zecimală. |
| FOI-124 | Hârtia, orientarea, marginile, grila | Alege A4 / A3…, pagina culcată sau în picioare, marginile, și dacă tipărește grila | Aspect pagină → Inițializare pagină; Opțiuni foaie; fereastra Tipărește |  | da | 2 | În `bogat.ssheet`: A4 culcat, margini înguste, grila tipărită; fără bifă, grila nu iese pe hârtie. |
| FOI-125 | Potrivire pe pagină | Micșorează tabelul ca să încapă pe lățimea paginii, pe o pagină, sau la o scară aleasă | Aspect pagină → Scalare pentru a se potrivi |  | da | 2 | În `bogat.ssheet` e „potrivește pe lățime”: coloanele A–F încap pe lățimea paginii. |
| FOI-126 | Zonă de imprimare | Tipărește doar celulele alese | Aspect pagină → Zonă de imprimare |  | da | 2 | În `bogat.ssheet` zona e A1:F7: coloanele G–I nu ies pe hârtie. |
| FOI-127 | Rândurile de titlu pe fiecare pagină | Repetă capul de tabel (și primele coloane) pe fiecare pagină | Aspect pagină → Imprimare titluri |  | da | 2 | În `bogat.ssheet`, primele 3 rânduri se repetă pe fiecare pagină. |
| FOI-128 | Antet, subsol și numerele paginilor | Pune sus și jos text, data, numele foii și „Pagina 1 din N” | Inserare → Text → Antet și subsol; fereastra Tipărește |  | da | 2 | În `bogat.ssheet`, antetul arată numele foii și data, subsolul „Cercul de șah” și numărul paginii. |
| FOI-129 | Sfârșiturile de pagină | Pune o pagină nouă de la rândul ales și vede pe foaie unde se rup paginile, trăgând liniile | Aspect pagină → Întreruperi; Vizualizare → Examinare sfârșit de pagină |  | da | 3 | Întrerupere înaintea rândului 10: rândul 10 e primul pe pagina a doua; în examinare, ce e în afara zonei de imprimare e gri. |
| FOI-130 | Vederea Aspect pagină | Vede foaia pe paginile de hârtie și scrie direct pe ele | Vizualizare → Aspect pagină |  | da | 3 | În Aspect pagină, clic pe o celulă, scrii, Enter: pagina se reface cu textul nou. |
| FOI-131 | Export .xlsx | Trimite tabelul cu formule, formatare, grafice și poze celor care folosesc alte programe | Fișier → Export .xlsx |  | da | 1 | `bogat.ssheet` exportat .xlsx și redeschis: D7 = 459,5, B4 = 1.200,00 lei, graficul și filtrul sunt la locul lor. |
| FOI-132 | Export .csv | Salvează foaia ca .csv, cu „;” sau alt separator și codificarea aleasă | Fișier → Export CSV… |  | da | 2 | Foaia din `minim.ssheet` cu „;” în UTF-8: patru rânduri, al patrulea cu 5 (rezultatul formulei). |
| FOI-133 | Export .ods | Salvează tabelul pentru programele libere de birou, cu formule și formatare | Fișier → Export .ods |  | da | 3 | `minim.ssheet` exportat .ods și redeschis: A4 are tot formula și arată 5. |
| FOI-134 | Export .xlsx cu parolă sau semnătură | Salvează un .xlsx care se deschide doar cu parola, sau unul semnat digital cu certificatul lui | Fișier → Export .xlsx cu parolă (🔒) / semnat digital (🔏) |  | da | 3 | Exportat cu parolă: redeschis cere parola; cu ea, conținutul e cel din `minim.ssheet`. |
| FOI-135 | Celulele copiate ca imagine | Copiază o zonă ca poză, cu formatarea și grila | Pornire → Clipboard → Ca imagine; clic dreapta |  | da | 3 | A1:D7 din `bogat.ssheet` copiat ca imagine și lipit în Docs: o poză cu valorile afișate. |

## Etapa 10 — Formulele pe larg, numele definite și verificarea formulelor
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-136 | Criteriile | Adună, numără sau face media doar unde e îndeplinită o condiție (SUMĂDACĂ, CONTORDACĂ, MEDIEDACĂ, SUMIFS…) | grila |  | da | 2 | `formule.ssheet`, Calcule rândurile 39–45: de exemplu C39 (SUMIF „Nord”) = 225, C40 (COUNTIF „>100”) = 3. |
| FOI-137 | Căutarea în tabel | Găsește o valoare într-un tabel: CĂUTAREV, CĂUTAREX, INDEX, POTRIVIRE, ALEGE… (`sheets-formule.md` §9.6) | grila |  | da | 2 | `formule.ssheet`, Calcule rândurile 145–159: C145 (CAUTAREV) = 300, C146 = #N/A, ca în `formule.asteptat.json`. |
| FOI-138 | Textul | Lucrează cu texte: LUNGIME, MAJUSCULE, SUBSTITUIRE, CONCATENARE, TEXT, LEFT, MID, TEXTJOIN… (§9.3) | grila |  | da | 2 | `formule.ssheet`, Calcule rândurile 92–113: C92 (LUNGIME „Ștefan”) = 6, C93 = ȘTEFAN. |
| FOI-139 | Datele calendaristice | Socotește cu date: AZI, DATA, ZIUASĂPTĂMÂNII, EDATE, NETWORKDAYS, DATEDIF… (§9.4) | grila |  | da | 2 | `formule.ssheet`, Calcule rândurile 115–131: C115 (DATA 2026-12-23) = 46379, C124 (NETWORKDAYS) = 22. |
| FOI-140 | Matematica, ingineria, informațiile | Rotunjiri, puteri, trigonometrie, baze de numerație, ESTEEROARE, funcțiile D… (§9.1, §9.8, §9.10, §9.11) | grila |  | da | 3 | `formule.ssheet`, Calcule rândurile 47–71 și 183–193 dau exact textele din `formule.asteptat.json` (C189 = ADEVĂRAT). |
| FOI-141 | Logice, LET și LAMBDA | Alege între variante (IFS, SWITCH) și își face nume și funcții în formulă (§9.5) | grila |  | da | 3 | `formule.ssheet`, Calcule rândurile 133–143: C141 (LET) = 17. |
| FOI-142 | Rezultate care se varsă | Sortează, filtrează, scoate valorile unice într-o formulă care umple celulele vecine (SORT, FILTER, UNIQUE, SEQUENCE…; §6, §9.7) | grila |  | da | 3 | `formule.ssheet`, foaia Vărsare: A1 arată 50 și ocupă 6 rânduri, C1 = 100, E1 = #SPILL!. |
| FOI-143 | Statistica | Mediană, abatere standard, percentile, corelație, distribuții (§9.2) | grila |  | da | 3 | `formule.ssheet`, Calcule rândurile 73–90 dau exact textele din `formule.asteptat.json`. |
| FOI-144 | Financiare | Rata unui credit, dobânzi, valoarea în timp, amortizări (PLATĂ, FV, NPV, IRR…; §9.9) | grila |  | da | 3 | `formule.ssheet`, Calcule rândurile 172–181: C172 (PLATA pe 12 luni) = 85,61. |
| FOI-145 | Funcțiile pentru România | Verifică CNP, CUI, IBAN și scrie suma în litere (VALIDCNP, SUMAINLITERE, LITERE…; §9.13) | grila |  | da | 3 | `formule.ssheet`, Calcule!C197 (SUMAINLITERE(1234.5)) = „o mie două sute treizeci și patru de lei și cincizeci de bani”. |
| FOI-146 | Toate funcțiile de calcul | Folosește oricare din cele 527 de funcții ale motorului (lista: `sheets-formule.md` §9) | grila |  | da | 3 | `formule.ssheet` dă exact `formule.asteptat.json`: toate cele 197 de celule, textul semn cu semn. |
| FOI-147 | Nume definite | Dă un nume unei celule sau zone (TVA = E11), le face din capul de tabel și scrie =B2*TVA | Formule → Nume definite | Ctrl+F3, Ctrl+Shift+F3 | da | 2 | `formule.ssheet`: Calcule!C32 (=TVA*100) arată 19, C33 (=SUM(Sume)) arată 900. |
| FOI-148 | Referințe la tabele cu nume | Scrie Tabel[Coloană] în formule în loc de adrese | grila |  | da | 3 | Pe Membri din `bogat.ssheet`, =SUM(Membri[Cotizație]) dă 140. |
| FOI-149 | Legături spre alte registre | Ia în formule valori din alt fișier și le actualizează, schimbă sursa sau rupe legătura | Date → Interogări și conexiuni → Editare legături |  | da | 3 | =[Buget.xlsx]Foaie1!B2 arată valoarea păstrată; „Rupe legătura” o face valoare simplă, iar Ctrl+Z o întoarce. |
| FOI-150 | Urmărirea și evaluarea formulelor | Vede cu săgeți ce folosește o formulă și cine o folosește; vede calculul pas cu pas | Formule → Audit formule |  | da | 3 | Pe A4 din `minim.ssheet`: precedentele evidențiază A2 și A3; evaluarea arată =2+3, apoi 5. |
| FOI-151 | Verificare erori | Vede lista formulelor cu eroare, cu explicația, și semnul verde la numerele scrise ca text | Formule → Audit formule → Verificare erori; butonul ⚠ de pe celulă |  | da | 3 | Pe foaia Calcule din `formule.ssheet`, lista are C10 (#DIV/0!) și referința circulară C200. |
| FOI-152 | Fereastră de urmărire | Ține la vedere valorile unor celule de pe orice foaie cât lucrează | Formule → Audit formule → Fereastră de urmărire |  | da | 3 | Urmărești Buget!D7 din `bogat.ssheet`; schimbi B4 în 1300: în fereastră D7 devine 559,5. |

## Etapa 11 — Tabele, validare și formatare condiționată
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-153 | Tabel cu nume | Face din date un tabel cu cap colorat, filtru și rânduri alternate | Inserare → Tabele → Tabel; Pornire → Stiluri → Formatare ca tabel | Ctrl+T, Ctrl+L | da | 2 | În `bogat.ssheet`, foaia Membri are tabelul „Membri”, verde, cu rânduri alternate și filtru. |
| FOI-154 | Rândul de total al tabelului | Pune sub tabel totalul, cu funcția aleasă pe fiecare coloană | Proiectare tabel → Opțiuni stil tabel |  | da | 2 | În tabelul Membri din `bogat.ssheet`, C5 (SUBTOTAL 109) arată 140. |
| FOI-155 | Stilurile și creșterea tabelului | Alege din 58 de stiluri; ce scrie sub tabel intră în el, formula dintr-o coloană umple coloana | Proiectare tabel |  | da | 3 | Sub Membri scrii un rând nou: tabelul ajunge până la el și primește dunga; alt stil schimbă culorile. |
| FOI-156 | Listă derulantă | Alege dintr-o listă (Da / Nu, Încasat / Neîncasat) în loc să scrie | Date → Instrumente de date → Validare date | Alt+↓ | da | 2 | În `bogat.ssheet`, F4:F6 au lista „bun, de verificat, greșit”; altă valoare dă avertismentul. |
| FOI-157 | Reguli pentru valori și mesaje | Primește doar numere, date, texte scurte, formule sau CNP / CUI / IBAN corecte, cu mesaj la greșeală | Date → Instrumente de date → Validare date |  | da | 3 | În `bogat.ssheet`, în B4 scrii -5: mesajul „Sumă greșită” oprește valoarea; pe F4 apare „Alege din listă.” |
| FOI-158 | Încercuirea datelor nevalide | Vede cu un cerc roșu valorile deja scrise care nu respectă regula | Date → Validare date → Nevalide |  | da | 3 | În `bogat.ssheet` scrii „altceva” în F4 și primești avertismentul: Nevalide încercuiește F4. |
| FOI-159 | Evidențiere după valoare | Colorează singure celulele mai mari, mai mici, între, egale, care conțin un text sau sunt goale | Pornire → Stiluri → Formatare condiționată |  | da | 2 | În `bogat.ssheet`, D6 (−40) apare cu fundal roșu deschis, D4 și D5 nu. |
| FOI-160 | Primele, ultimele, dublurile | Evidențiază primele N, peste medie, valorile care se repetă sau cele unice | Pornire → Stiluri → Formatare condiționată |  | da | 3 | Pe 1, 2, 2, 3, „dubluri” colorează cei doi de 2. |
| FOI-161 | Bare, scale de culori, pictograme | Vede mărimea numerelor ca bare, nuanțe sau semafoare în celule | Pornire → Stiluri → Formatare condiționată |  | da | 3 | În `bogat.ssheet`, B4:B6 au bare verzi, cea mai lungă la B5 (1350). |
| FOI-162 | Regulă cu formulă și gestionarea regulilor | Colorează după o formulă proprie; vede regulile, le schimbă, le ordonează, le șterge | Pornire → Stiluri → Formatare condiționată |  | da | 3 | În `bogat.ssheet`, cu =$C4>1000, C5 și C6 apar aldine roșii, C4 nu; ștergi regula, Ctrl+Z o întoarce. |
| FOI-163 | Analiză rapidă | Pune dintr-un clic formatare, grafic, totaluri sau tabel pe zona aleasă, cu probă la trecerea mouse-ului | butonul ⚡ de lângă selecție | Ctrl+Q | da | 3 | Pe B4:C6, Analiză rapidă → Totaluri → Sumă pune 3530 și 3070,5 sub coloane. |
| FOI-164 | Casete de bifat în celulă | Bifează în celulă; valoarea e ADEVĂRAT sau FALS, de numărat în formule | Inserare → Controale → Casetă de selectare | Spațiu | da | 3 | În `bogat.ssheet`, E4 e bifată, E5 și E6 nu; =COUNTIF(E4:E6;ADEVĂRAT) dă 1. |

## Etapa 12 — Rezumate (tabele pivot), date aduse și analiză
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-165 | Rezumat (tabel pivot) | Face sume, numărări sau medii pe categorii, într-o foaie nouă | Inserare → Tabele → Tabel Pivot |  | da | 2 | Pe Membri, rezumat Grupă × suma Cotizației: A = 100, B = 40, Total 140. |
| FOI-166 | Rezumate recomandate | Vede câteva rezumate propuse pentru datele lui și pune unul dintr-un clic | Inserare → Tabele → Tabele Pivot recomandate |  | da | 3 | Pe Membri, prima propunere e suma Cotizației pe Grupă. |
| FOI-167 | Calculele rezumatului | Alege 11 calcule, procente din total, cumulat, rang, și adaugă câmpuri sau rânduri calculate | fereastra Rezumat |  | da | 3 | Pe Membri, „% din totalul general”: A arată 71,43%, B 28,57%. |
| FOI-168 | Gruparea, filtrul și aspectul rezumatului | Grupează pe luni, trimestre, intervale; pune filtru deasupra; alege aspectul și totalurile | fereastra Rezumat |  | da | 3 | Pe un tabel cu date din ianuarie–iunie, gruparea pe trimestre dă două rânduri: trimestrul 1 și trimestrul 2. |
| FOI-169 | Reîmprospătarea rezumatelor | Reface rezumatele după ce datele s-au schimbat sau au crescut | Date → Interogări și conexiuni → Reîmprospătare totală | Alt+F5, Ctrl+Alt+F5 | da | 3 | Adaugi sub Membri un rând cu grupa C: după reîmprospătare apare C în rezumat. |
| FOI-170 | Grafic pivot | Face un rezumat și un grafic din cifrele lui, care se reîmprospătează împreună | Inserare → Diagrame → Grafic pivot |  | da | 3 | Graficul pivot pe Membri are două coloane, A (100) și B (40). |
| FOI-171 | Consolidare | Adună mai multe tabele (câte unul pe lună, pe foi) într-unul | Date → Instrumente de date → Consolidare |  | da | 3 | Două foi cu același tabel, valorile 1 și 2 în B2: consolidarea cu sumă dă 3 în B2. |
| FOI-172 | Editorul de interogare | Curăță și transformă un tabel pe pași (filtrează, împarte, grupează, unește) și îi reface la nevoie | Date → Preluare date → Din tabel / zonă… |  | parțial | 3 | Pe Membri, pașii „Filtrează Grupă = A” și „Elimină coloana Grupă”: foaia Interogare are două rânduri, două coloane. |
| FOI-173 | Relațiile dintre tabele | Leagă tabelele după o coloană comună și face un tabel sau un rezumat cu coloane din toate | Date → Instrumente de date → Relații |  | parțial | 3 | Vânzări (Cod) legat de Clienți (Cod): tabelul din model are numele clientului pe fiecare vânzare. |
| FOI-174 | Tabelele dintr-un PDF | Aduce tabelele unui PDF într-o foaie, cu numerele ca numere | Date → Preluare date → Din PDF… |  | da | 3 | Un PDF cu un tabel de 3 × 4 dă 12 celule, cu capul aldin și numerele aliniate la dreapta. |
| FOI-175 | Tabelul dintr-o poză | Recunoaște pe calculator, fără internet, un tabel dintr-o poză sau o captură | Date → Preluare date → Din imagine… |  | parțial | 3 | Poza clară a unui tabel 3 × 3 cu cifre: 9 celule, numerele ca numere; celulele nesigure ies portocalii. |
| FOI-176 | Extrasul de cont ca tabel | Face din extrasul băncii (.pdf, .csv, .xlsx) un tabel cu încasări, plăți, sold și categorii | Fișier → Import extras de cont; Aplică regulile de categorii |  | da | 3 | Un .csv inventat cu 5 operațiuni: 5 rânduri, soldul final egal cu cel din fișier, rezumat pe luni. |
| FOI-177 | Factura electronică românească | Deschide sau scrie factura electronică românească (.xml) și face PDF-ul ei pentru client | Fișier → Import e-Factura (XML) / Export e-Factura (XML) / Factură PDF; Fișier → Șabloane |  | da | 3 | Factura inventată din șablon, exportată .xml și citită înapoi, are aceleași totaluri și aceeași TVA. |
| FOI-178 | Căutare rezultat | Află ce valoare de intrare dă rezultatul dorit | Date → Prognoză → Analiză circumstanțială → Căutare rezultat |  | da | 3 | În `bogat.ssheet`, I4 = 900 schimbând G4: G4 devine 6. |
| FOI-179 | Scenarii | Păstrează seturi de valori cu nume și le schimbă între ele, cu un rezumat | Date → Prognoză → Analiză circumstanțială → Scenarii |  | da | 3 | În `bogat.ssheet`, scenariul „Optimist” pune 1500 și 1600 în B4, B5: B7 devine 4080. |
| FOI-180 | Tabel de date | Vede rezultatul unei formule pentru mai multe valori de intrare, într-un tabel care se reface singur | Date → Prognoză → Analiză circumstanțială → Tabel de date |  | da | 3 | În `bogat.ssheet` scrii 1, 2, 3 în G7:G9 și =I4 în H6: H7:H9 arată singure 150, 300, 450. |
| FOI-181 | Rezolvitor | Găsește valorile mai multor celule care fac o formulă cea mai mare sau cea mai mică, cu condiții | Date → Analiză → Rezolvitor |  | parțial | 3 | În `bogat.ssheet` (cost maxim, cel mult 900, număr întreg): G4 = 6, I4 = 900. |
| FOI-182 | Foaie de prognoză | Face din datele pe zile sau luni o prognoză cu sezon, limite și grafic | Date → Prognoză → Foaie de prognoză |  | da | 3 | Pe 24 de luni cu creștere constantă, prognoza pe următoarele 3 continuă creșterea, cu grafic și limite. |
| FOI-183 | Statistici și analiza datelor | Primește statistici descriptive, regresie, teste, histogramă, medii mobile… într-o foaie nouă (19 instrumente) | Date → Analiză → Analiza datelor; Statistici descriptive |  | da | 3 | Statistici pe Membri!C2:C4: media 46,67, mediana 50, minimul 40, maximul 50, suma 140. |

## Etapa 13 — Obiecte peste foaie și controale
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-184 | Imagine | Pune o siglă sau o fotografie peste celule sau chiar în celulă | Inserare → Ilustrații → Imagini (Peste celule / În celulă) | săgeți, Delete | da | 2 | În `bogat.ssheet`, poza verde de 40 × 40 px stă la rândul 14, coloana H, cu textul ei alternativ. |
| FOI-185 | Link pe celulă | Pune pe celulă o adresă web, un e-mail sau un loc din registru | Inserare → Linkuri → Link | Ctrl+K; Ctrl+clic | da | 2 | În `bogat.ssheet`, Ctrl+clic pe B10 cere deschiderea paginii https://exemplu.ro/cerc. |
| FOI-186 | Forme, casete de text, text artistic | Pune peste celule forme cu text, casete de text și titluri cu degrade sau umbră | Inserare → Ilustrații → Forme; Inserare → Text |  | da | 3 | O săgeată cu textul „aici” se mută cu mouse-ul, dublu-clic o schimbă, Ctrl+Z o scoate. |
| FOI-187 | Scheme | Face din câteva rânduri de text un proces, ciclu, piramidă sau ierarhie (161 de feluri) | Inserare → Ilustrații → Schemă |  | parțial | 3 | Trei rânduri „Comandă, Livrare, Plată” ca proces cu săgeți: trei casete legate; dublu-clic o redeschide. |
| FOI-188 | Pictograme, capturi de ecran, modele 3D | Pune peste celule desene simple, o bucată din ecran sau un model 3D rotit | Inserare → Ilustrații → Pictograme / Captură de ecran / Modele 3D |  | da | 3 | O pictogramă de telefon roșie apare peste celule, de 96 px; un cub .obj apare ca poză transparentă. |
| FOI-189 | Desen de mână | Desenează cu creionul, markerul și radiera; desenul se pune peste celule | Inserare → Ilustrații → Desen |  | parțial | 3 | Un cerc desenat de mână, îndreptat cu „În formă”, devine formă adevărată, care se schimbă cu dublu-clic. |
| FOI-190 | Ecuații și simboluri | Scrie fracții, radicali, litere grecești sau un simbol special | Inserare → Simboluri → Ecuație / Simbol |  | da | 3 | Ecuația „x^2 + 1” apare ca poză peste celule; dublu-clic o redeschide cu textul ei. |
| FOI-191 | Buton rotativ și butoane de opțiune | Schimbă un număr cu ▲ ▼ sau alege o variantă din listă, chiar în celulă | Inserare → Controale → Buton rotativ / Butoane de opțiune | Alt+↑, Alt+↓ | parțial | 3 | În `bogat.ssheet`, ▲ în G4 îl face 3, iar I4 devine 450; H4 se alege din lista 100, 150, 200. |
| FOI-192 | Buton macro în celulă | Rulează dintr-un clic o macrocomandă înregistrată | Inserare → Controale → Buton macro | Spațiu | parțial | 3 | În `bogat.ssheet`, clic pe butonul „Rotunjește” din I4 îi pune formula de rotunjire; Ctrl+Z o anulează. |

## Etapa 14 — Lucrul cu alții, protecția și restul
| Cod | Funcția | Ce face omul | Unde e în suită | Tasta | În suită | Treapta | Proba |
|---|---|---|---|---|---|---|---|
| FOI-193 | Note pe celule | Lasă pe celulă o notă care apare la trecerea mouse-ului; le vede pe toate deodată | Inserare → Comentarii → Notă; Revizuire → Note | Shift+F2 | da | 2 | În `bogat.ssheet`, peste A7 apare „Totalul pe trei luni.”; colțul celulei e marcat. |
| FOI-194 | Comentarii cu răspunsuri | Discută pe o celulă, cu autor și oră, răspunde și marchează rezolvat | Revizuire → Comentariu nou; Comentariul anterior / următor | Ctrl+Alt+M | da | 3 | În `bogat.ssheet`, A7 are un fir cu două mesaje, marcat rezolvat (colțul gri). |
| FOI-195 | Afișarea modificărilor | Vede ce celule s-au schimbat, ce era înainte, când și cine | Revizuire → Modificări → Afișare modificări |  | da | 3 | Schimbi B4 în `bogat.ssheet`: lista arată B4 cu 1200 înainte și valoarea nouă, cea mai nouă sus. |
| FOI-196 | Ortografie și gramatică | Găsește cuvintele greșite, repetările, spațiile și punctuația în celulele cu text, cu dicționarul românesc | Revizuire → Verificare → Ortografie / Gramatică | F7 | da | 3 | O celulă cu „caietuul” e găsită, cu sugestia „caietul”; „și și” e găsit ca repetare. |
| FOI-197 | Verificare accesibilitate | Află ce e greu de citit: contrast slab, celule îmbinate, grafice fără titlu, foi ascunse | Revizuire → Accesibilitate → Verificare accesibilitate |  | da | 3 | În `bogat.ssheet` apar celula îmbinată A1:D1 și foaia ascunsă; clic duce la ele. |
| FOI-198 | Statistici registru | Vede câte foi, celule, formule, note, tabele, grafice și poze are registrul | Revizuire → Verificare → Statistici registru de lucru |  | da | 3 | Pe `minim.ssheet`: o foaie, patru celule cu date, o formulă. |
| FOI-199 | Protejarea foii și a registrului | Blochează celulele (cu parolă, cu câteva lăsate libere) sau adăugarea și ștergerea foilor | Revizuire → Protejare |  | da | 3 | În `bogat.ssheet`, B4 nu se poate schimba, H4 da; parola „proba-123” scoate protecția, una greșită nu. |
| FOI-200 | Macrocomenzi înregistrate | Înregistrează ce face în foaie și repetă apoi cu un clic sau o scurtătură | Vizualizare → Macrocomenzi → Înregistrează macrocomandă | Ctrl+Shift+literă | parțial | 3 | În `bogat.ssheet`, macrocomanda „Rotunjește” rulată pune în I4 =ROUND(G4*H4;-2), care arată 300. |
| FOI-201 | Editorul de cod pentru macrocomenzi | Scrie macrocomenzi ca program, cu limbajul aplicației de referință | nu există |  | nu | 3 | Un .xlsm cu cod de macrocomandă se deschide cu toate datele, iar un mesaj spune că acel cod nu rulează. |
| FOI-202 | Ce se vede pe foaie | Ascunde sau arată grila, literele și numerele de pe margini, bara de formule, zerourile | Vizualizare → Afișare; Fișier → Opțiuni |  | da | 3 | Foaia Membri din `bogat.ssheet` se arată fără grilă; pe Buget, o celulă cu =B4-B4 pare goală. |
| FOI-203 | Două tabele alăturate | Vede două registre unul lângă altul, derulate împreună, cu diferențele colorate | Vizualizare → Fereastră → Aranjează toate; Deschide alături |  | da | 3 | `bogat.ssheet` alături de `bogat.salvat-de-suita.ssheet`, „Compară”: nicio celulă colorată. |
| FOI-204 | Registrul în altă fereastră | Mută un tab într-o fereastră separată (nu și două ferestre pe același registru) | clic dreapta pe tab → Mută în fereastră nouă |  | parțial | 3 | Tabul mutat păstrează schimbările nesalvate; fereastra veche nu-l mai are. |
| FOI-205 | Opțiunile tabelului | Alege direcția după Enter, corectarea automată (ș / ț), completarea, salvarea automată | Fișier → Opțiuni |  | da | 3 | Cu „după Enter: la dreapta”, Enter din A1 duce la B1; „DOuă” scris devine „Două”. |
| FOI-206 | Tema și limba interfeței | Lucrează cu ecranul întunecat și cu butoanele în engleză | setările aplicației; butoanele RO / EN |  | da | 3 | Cu EN, fila „Pornire” devine „Home” și niciun buton al modulului nu rămâne în română. |

## Ce nu se cere în OS
Funcțiile care depind de cloud, de servicii străine, de AI sau de alte programe instalate. Au cod și intră în total (socotite la treapta 3); starea lor în suită e la sfârșitul fiecărui rând.
| Cod | Funcția | De ce nu |
|---|---|---|
| FOI-207 | Partajare, scris împreună și vederi pentru colegi în cloud | Cer un server și conturi; aplicația lucrează local. În suită: nu. |
| FOI-208 | Analiza datelor și asistentul cu inteligență artificială | Cer un serviciu de AI pe internet. În suită: nu. |
| FOI-209 | Suplimente dintr-un magazin online | Cer un magazin și programe străine. În suită: nu. |
| FOI-210 | Grafic pe hartă | Cere un serviciu de hărți pe internet. În suită: nu. |
| FOI-211 | Date de bursă și geografice în celule | Cer un serviciu de date pe internet. În suită: nu. |
| FOI-212 | Căutare inteligentă și traducere pe internet | Cer un motor de căutare sau de traducere. În suită: nu. |
| FOI-213 | Scripturi, fluxuri automate și programe în celule, rulate în cloud | Rulează pe serverele altei firme. În suită: nu. |
| FOI-214 | Formulare online legate de foaie | Cer un serviciu de formulare pe internet. În suită: nu. |
| FOI-215 | Preluare date dintr-o pagină web | Cere internet; în suită merge doar pe paginile simple, fără reîmprospătare. În suită: parțial. |
| FOI-216 | Funcțiile care aduc date de pe internet | WEBSERVICE, IMAGE cu adresă web: cer internet (fără el, se arată textul alternativ). În suită: da. |
| FOI-217 | Funcțiile pe servere de date și programe externe | Cele 12 funcții CUBE…, RTD, CALL, REGISTER.ID, STOCKHISTORY, TRANSLATE cer servere sau programe străine. În suită: nu. |

## Ținta pentru aplicația din OS
- **Treapta 1 trecută** = toate probele cu treapta 1 trec. Lista codurilor (33): FOI-001…002, FOI-004…005, FOI-012…015, FOI-020…021, FOI-026, FOI-028, FOI-035…037, FOI-041…042, FOI-046, FOI-055, FOI-058…060, FOI-065…066, FOI-072, FOI-076, FOI-078, FOI-083…084, FOI-091, FOI-122…123, FOI-131.
- Scorul aplicației din OS se socotește la fel ca al suitei: (da + 0,5 × parțial) / total, separat pe treaptă. Suita azi: treapta 1 100,0 % (33 da din 33), treapta 2 99,4 % (76 da, 1 parțial din 77), treapta 3 84,6 % (84 da, 13 parțial din 107).
- **Ordinea de lucru:** (1) cititorul `.ssheet` după `sheets.md` §10 și motorul de formule pe treptele din `sheets-formule.md` §8 — fără ele nu trece nicio probă; (2) grila cu mutarea, scrisul și recunoașterea numerelor / datelor românești; (3) salvarea înapoi identică (`bogat.ssheet` → `bogat.salvat-de-suita.ssheet`); (4) formatarea de bază și lățimile; (5) .csv și .xlsx la intrare și ieșire; (6) tipărirea / PDF.
- **Copierea formulelor** (Ctrl+C / Ctrl+V, mânerul de umplere, inserarea și ștergerea de rânduri) mută adresele: aceeași regulă în toate cele patru locuri, cu `$` respectat și `#REF!` când celula dispare. Merită scrisă o singură dată și probată pe toate.
- **Numerele în fișier sunt text** („950,5”), iar ce se vede depinde de format (`sheets.md` §4–§5): cititorul, afișarea și recunoașterea la tastare trebuie să folosească aceeași regulă, altfel 1.234,5 devine text sau 1,2345.
- **Capcane găsite în suită** (`sheets.md` §11): formatele contabil și text se pierd la redeschidere (de aceea FOI-069 și FOI-070 sunt „parțial”); un nume definit cu valoare zecimală scrisă cu virgulă dă #REF!. Aplicația din OS le poate face bine de la început.
- **Păstrează ce nu știi**: graficele, pivoturile, interogările, macrocomenzile și pozele cu „rețetă” se pot arăta simplu la început, dar trebuie scrise înapoi neatinse la salvare, ca un registru să nu piardă nimic trecând prin OS.
