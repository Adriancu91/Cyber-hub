# Împerecherea telefonului și controlul „când nu sunt acolo” — propunere

**Scris de:** sesiunea `telecomanda`, 24 dec 2026, la notele centrului de la 10:27 și 10:33. **E o propunere:** hotărârea e a lui Adrian și o duce centrul. De la 24 dec, 12:00 (nota centrului de la 11:16) e și construită, dar **oprită**: `imperechere/` și ecranul din pagină, probate în simulator; se aprind doar după „da”.
**Hotărârea lui Adrian, 24 dec, 19:45 (`DECIZII.md`):** §1–§3 **nu acum** — rămâne legarea de azi, cu cheia de azi; `imperechere/` stă oprită, nu se șterge. §4 e **înlocuit** de `CONTROL-CU-AVERTIZARE.md`: controlul merge și cât lucrează placa, cu o avertizare.
**Ce e deja probat pe workstation (centrul, 24 dec):** ecranul viu, pe telefonul lui Adrian. Ce l-a împiedicat: cheia nu avea cum să ajungă în telefon, iar controlul era refuzat cu lista automată pe stick.

## Pe scurt
1. **Telefonul se leagă cu un cod arătat pe ecranul fizic al OS-ului.** La tastatura calculatorului scrii `telecomanda adauga`; pe ecran apar un pătrat de scanat și 12 semne. Telefonul scanează sau scrie semnele, omul de la calculator apasă Enter, gata. **Cheia adevărată se naște în telefon și în OS; nu trece pe nicăieri și nu o vede nimeni.**
2. **Fiecare aparat are cheia lui.** Un telefon pierdut se scoate singur, fără să le stricăm pe celelalte.
3. **Controlul cu lista pe stick:** îngăduit doar când lista s-a terminat și placa e liberă, și doar aparatelor cărora Adrian le-a dat voie dinainte, de la tastatură. **Cât rulează o antrenare, controlul rămâne refuzat mereu.**

## 1. Cum arată pentru Adrian
**La calculator:** `telecomanda adauga`. Apare, doar pe monitor:
```
  [pătratul de scanat]      Codul:  7K3M - Q9TX - 2HBW      mai ține 4 min 52 s
                            Adresa paginii: (scrisă aici, pentru cine n-are cameră)
                            Spațiu = alt cod        Esc = renunț
```
**Pe iPhone, prima dată:**
1. Camera pe pătrat → se deschide pagina.
2. Pagina spune: „Pune întâi pictograma pe ecranul principal, apoi deschide-o și scrie cele 12 semne”.
3. Pe telefon apare un număr de 4 cifre; pe monitor, același număr: „telefon Adrian, 4821. Îl leg? **Enter** = doar vedere, **C** = și control, **Esc** = nu”.
4. Enter. De atunci telefonul se leagă singur, de pe pictogramă.

**Pe Android și pe un laptop** pasul 2 nu mai e: codul scanat ajunge direct în pagină. La un laptop se scriu adresa și semnele.

**De ce întâi pictograma, pe iPhone:** Safari șterge ce ține minte o pagină nefolosită 7 zile, iar pictograma e scutită de regula asta [1]. Pictograma și Safari au memorii despărțite, anume făcute așa [2]: o cheie pusă în Safari nu ajunge în pictogramă. Cititorul de coduri din pagină nu e pornit în Safari pe iPhone [3], de aceea semnele se scriu de mână.

## 2. De ce așa, și nu altfel
| Calea | De ce nu / de ce da |
|---|---|
| cheia de azi, arătată pe ecran | lungă, se scrie greșit, și ajunge într-o poză; una singură pentru toți |
| cheia de azi, într-un pătrat de scanat | rămâne în istoricul telefonului și în orice poză a monitorului, pentru totdeauna |
| un cod scurt, de 6 cifre | cere o criptare în plus, nouă, de scris și de verificat; câștigul: 6 semne mai puțin, o singură dată pe aparat |
| **un cod de 12 semne, o singură dată, din care se naște cheia** | **alegerea mea:** merge cu salutul și criptarea de azi, neschimbate; o poză a monitorului nu mai folosește la nimic după 5 minute |

**Cum se naște cheia** (tot ce trebuie există deja în pagină și în OS):
- codul: 12 semne din 32 (cifre și litere mari, fără I, L, O, U, ca să nu se încurce), făcute la întâmplare de OS: 60 de biți;
- din cod, după 10 000 de treceri HMAC-SHA256 (RFC 2104) cu o sare fixă, iese **cheia de împerechere**. Cu ea se face salutul obișnuit, octet cu octet ca azi;
- în acea sesiune OS-ul nu trimite ecranul și nu primește nimic în afară de împerechere;
- cheia aparatului = HKDF (RFC 5869) din secretul acelei sesiuni; amândouă părțile o socotesc, nimeni nu o trimite. La fel cele 4 cifre de comparat;
- OS-ul o păstrează abia după Enter de la tastatură, pagina abia după ce OS-ul spune că a păstrat-o.

**Cifrele:** 10 000 de treceri țin 0,10 s în Chromium, cu criptarea noastră, și 0,42 s cu procesorul încetinit de 4 ori (I1, **SIMULARE în cloud**; pe un iPhone nu știm). CALCUL: ca să ghicească un cod în cele 5 minute, cineva ar avea de făcut în jur de 10^22 de pași SHA-256, adică peste 10^19 pe secundă. Pătratul de scanat, pentru o adresă de vreo 60–80 de semne: 33–37 de pătrățele pe latură (ISO/IEC 18004), cam un sfert din înălțimea monitorului.

**Regulile codului:** ține 5 minute; unul singur odată; moare la prima folosire, la 3 greșeli, la Esc și la repornire. Greșelile se numără și la regula de azi a cheilor greșite.

## 3. Aparatele: vechi, pierdute, scoase
- `telecomanda aparate` arată lista: numărul, numele, de când, ultima legare, ce are voie. Cel mult 8. Cheile nu se arată niciodată.
- `telecomanda scoate 2` scoate aparatul 2: legătura lui se închide pe loc, iar cheia lui nu mai deschide nimic.
- **Telefon pierdut, cu Adrian departe:** scoaterea trebuie să meargă și printr-o comandă semnată a centrului (ca acelea care există). Ea doar ia un drept, nu dă niciunul. **Adăugarea rămâne doar la tastatura calculatorului.**
- **Telefonul de azi al lui Adrian** merge mai departe cu cheia de azi; în listă apare „cheia veche”. După ce telefonul și laptopul sunt împerecheate, cheia veche se scoate, cu „da”-ul lui, nu de la sine.
- Numele din lista legărilor (T5) devine cel al cheii, nu ce spune pagina: lista va arăta sigur **care** aparat a fost.

## 4. Controlul cu lista automată pe stick
Azi e refuzat toată sesiunea, pentru că fișierul listei există. Propun să conteze **ce face OS-ul acum**, nu ce e pe stick:

| Starea | Privit | Control |
|---|---|---|
| rulează o antrenare sau orice rând din listă | da (cu plafonul T6) | **refuzat mereu** |
| pauză între două rânduri, sau mai sunt rânduri de făcut | da | refuzat: ar strica măsurătoarea |
| lista gata, coada goală, placa liberă de cel puțin 60 s | da | **da, dacă aparatul are dreptul „și control”** |
| fără listă pe stick | da | ca azi |

**Dreptul „și control”** îl dă Adrian de la tastatura calculatorului, la împerechere (tasta C) sau mai târziu (`telecomanda control 2 da` / `nu`), și rămâne până îl ia înapoi. **Cum se pornește** apoi controlul rămâne ca azi; a doua cale, pentru când nu e nimeni lângă calculator, e la centru și la Adrian și nu e scrisă aici.

**Cât ține controlul, placa are întâietate:**
- lista și coada nu pornesc nimic cât cineva are controlul; dacă apare ceva de făcut, pagina spune „în 60 s pornește lucrul pe placă” și controlul se încheie singur;
- 5 minute fără nicio tastă și niciun clic: controlul se încheie singur, ca o noapte de probe să nu aștepte după un telefon uitat;
- cine apasă o tastă la calculator ia controlul înapoi pe loc.

**Refuzate mereu, oricine ar cere:** ce cere azi „DA” de la tastatura adevărată; pornirea unui lucru pe placă; scrierile pe discuri; adăugarea unui aparat și schimbarea drepturilor.

**Refuzul să spună de ce și până când**, de exemplu `CONTROL REFUZAT: lista lucreaza, randul 3 din 7`. Pagina îl arată deja mare, peste imagine (făcut azi, Z6).

## 5. Ce cere de la sesiunea OS
1. Un loc pentru cheile aparatelor, păzit exact ca fișierul cheii de azi: nu se afișează și nu se copiază cu nicio unealtă. Un rând pe aparat: numărul, numele, data, dreptul, cheia.
2. La salut, OS-ul încearcă pe rând cheile din listă (cel mult 8, plus cea de împerechere cât codul e viu). Pe fir nu se schimbă niciun octet.
3. Fereastra cu codul: doar pe monitor. Cât e deschisă, ecranul nu pleacă nicăieri: nici telecomanda, nici capturile, nici puntea.
4. `telecomanda adauga`, Enter-ul de acolo și `telecomanda control …` ascultă **doar de tastatura adevărată**, nu de telecomandă, de puntea OS-ului, de lista automată sau de comenzile semnate.
5. Comenzile `aparate`, `scoate`, `control`; scoaterea și prin comandă semnată.
6. Starea „lista gata, coada goală, placa liberă” ca un singur răspuns da / nu, plus rândul la care e lista, pentru textul refuzului.
7. Adresa paginii într-un fișier de setări, ca s-o poată arăta. Fără ea, fereastra arată doar semnele.
8. Când drumul spre telefon nu e legat, comanda o spune pe loc, în loc să arate un cod care nu folosește la nimic.

**Ce e gata (24 dec):** biblioteca `telecomanda/imperechere/` (codul, pătratul de scanat, lista aparatelor, regula din §4), ecranul de împerechere din pagină (stins) și probele. **După „da”:** în pagină se schimbă un singur cuvânt (`IMPERECHERE = true`), iar sesiunea OS leagă fereastra, tastatura și locul cheilor după `predare/T5b-cyber-universe.md`. Dacă Adrian schimbă ceva la cele 5 răspunsuri, schimb eu întâi biblioteca.
**Ce rămâne de probat pe un iPhone adevărat:** camera, pictograma, cât ține socoteala codului.

**O alegere mai strictă, făcută la construit:** un aparat împerecheat „doar vedere” nu primește control nici în pornirile fără listă pe stick; cheia veche, cu lista pe stick, rămâne refuzată ca azi, și după ce lista e gata.

## 6. Ce are de hotărât Adrian (centrul întreabă)
| Nr. | Întrebarea | Propunerea mea |
|---|---|---|
| 1 | Cod de 12 semne pe monitor, cu Enter la calculator? | da |
| 2 | Câte o cheie pentru fiecare aparat, cel mult 8? | da |
| 3 | Scoaterea unui aparat pierdut și prin comandă semnată de centru? | da |
| 4 | Controlul cu lista pe stick, doar cu lista gata și placa liberă? | da |
| 5 | Cheia veche: se scoate după ce telefonul și laptopul sunt împerecheate? | da, atunci |

**Până atunci** nu se schimbă nimic: privitul merge cu cheia de azi, iar controlul doar în pornirile fără listă pe stick.

## Surse
1. WebKit, „Tracking Prevention”: https://webkit.org/tracking-prevention/ (citit prin copia din 23 dec 2026).
2. WebKit, bug 181849, comentariul 3: https://bugs.webkit.org/show_bug.cgi?id=181849
3. „BarcodeDetector”, tabelul navigatoarelor (pe iPhone, oprit implicit până la 27.3): https://caniuse.com/mdn-api_barcodedetector
