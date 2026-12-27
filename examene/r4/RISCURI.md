# Riscurile — R4 (pasul 7)

Scris 23 dec 2026. Fiecare risc: ce e, cât de rău, ce am făcut, ce rămâne de făcut (și de cine).

## 1. Subiectele nu se pot citi din cloud (cel mai mare)
- `subiecte.edu.ro` e refuzat de ocolul cloud-ului (https: conexiune închisă; http: 503 de la ocol) și de unealta de
  citit pagini („robots.txt nu se poate citi”). Deci: **n-am văzut niciun subiect și nicio pagină de listă.**
- Pe TUF (L7, 23 dec 22:38): site-ul **nu are `robots.txt`** (404); programul s-a oprit corect, 0 fișiere. Adrian
  (23 dec 23:09): lipsa = fără restricții. Din `aduce.py` 1.3, **doar 404 / 410** trec (scris în jurnal și în manifest);
  orice altă eroare sau un fișier care interzice rămâne oprire. Risc rămas: dacă site-ul pune mai târziu un
  `robots.txt` care interzice, programul se oprește singur — cum trebuie.
- Pe TUF (23 dec 23:43–23:52), cu 1.3: **0 fișiere de examen** — `/2024/`, `/2025/` 404 (și pe http), `/2026/` doar pe
  http, 34 de pagini citite, cele 21 de legături .zip ale lui 2026 (EN VIII, Bac, simulări) dau 404; manifestul nu
  spunea ce era scris în `href`, deci drumul nu se vede. **Nu ghicesc adresele.** Din 1.4: modul `--harta` (doar
  adresele și textele legăturilor, niciun fișier) + manifestul scrie paginile și legăturile negăsite, cu `href`
  întocmai + `<base href>` respectat. Risc rămas: dacă subiectele anilor stau pe altă gazdă, trebuie o hotărâre a
  centrului (o gazdă în plus, aceleași paze); dacă legăturile se fac din JavaScript, harta le arată lipsă.
- Harta (24 dec 00:51) a arătat cauza: dosarele `Subiecte_si_bareme` / `modeledesubiecte` / `simulare_en_VIII` sunt
  legate **fără bară la capăt**, iar căutarea desfăcea legăturile față de adresa cerută, nu față de cea finală. Toate
  legăturile spre fișiere sunt pe `subiecte.edu.ro` (nicio altă gazdă). Din 1.5: baza = adresa finală, a doua citire
  „ca în dosar” la 404 (o dată), doar ramurile EN / Bac / simulare. **Risc nou: un singur an.** Site-ul ține doar
  anul curent (`/2024/`, `/2025/` = 404); 2026 doar pe http. Cu un singur an, R4-EN poate ieși sub 40 de grupuri →
  după `PREINREGISTRARE.md` §5 R4 doar se scrie. Nu caut anii vechi pe alte site-uri sau arhive (centrul, 24 dec
  01:20); o altă sursă pentru anii vechi o hotărăște Adrian, prin centru.
- Urmarea: programul de aducere merge pe legăturile paginilor fără să știe dinainte numele fișierelor (le clasifică
  după nume: `ENVIII_…`, `E_a_romana_…`, `E_c_matematica_…`, `_bar_` / `_var_` / `Test`, `_LRO`); tăierea itemilor e
  probată doar pe PDF-uri de probă făcute aici (LibreOffice, ca Word: litere puse în gol cu alt font, tabele, criptare
  RC4, fluxuri de obiecte), nu pe subiectele adevărate.
- Ce am făcut: programul **refuză în loc să ghicească** — un item cu tăiere nesigură nu intră, iar motivul se
  numără în `raport_construire.json`; paza cu al doilea cititor (`pdftotext`) sau verificarea de om pe 20 de grupuri
  (`PREINREGISTRARE.md` §3); `previzualizare.txt` arată primii itemi.
- **De făcut:** întâi centrul verifică programul; apoi Laboratorul îl rulează pe TUF (Adrian, 23 dec 19:44):
  `aduce.py`, `construieste.py`; pe workstation, executantul Kronos îl aduce din nou cu `--compara` și face scurgerile;
  dacă paginile nu au structura așteptată (0 fișiere, sau perechi lipsă), se scrie înapoi (manifestul + raportul,
  fără texte) și repar eu programul la sesiunea următoare.

## 2. Scurgeri examen ↔ date
- Subiectele sunt copiate peste tot (site-uri de știri, edupedu.ro, culegeri, forumuri) → orice subiect publicat
  înainte de cea mai nouă copie web din antrenare poate fi în W2 (FineWeb-2 merge până în aprilie 2024). Regula datei
  le scoate pe toate dinainte (`PREINREGISTRARE.md` §2), iar regula textului le prinde pe celelalte.
- Textele de citit de la română sunt adesea fragmente din cărți (unele clasice, deci posibil în Wikisource RO din
  W2): pasajul găsit ≥ 50 % scoate itemul; o bucată găsită din enunț + variante îl scoate oricum.
- Enunțurile foarte scurte de matematică („Rezultatul calculului … este”) pot avea bucăți de 50 de caractere comune
  cu orice culegere; regula e strictă și le scoate — mai bine un item scos decât unul scurs.
- Pe viitor: orice sursă nouă (inclusiv conversația, valul doi, pasul 8) se verifică față de R4 înainte de antrenare.
  Eu verific la pasul 8 sursele mele față de ce se poate vedea (nu am textele R4 → regula pe adrese: nimic de pe
  `subiecte.edu.ro`, edupedu.ro sau pagini cu „subiecte” / „barem” în adresă).

## 3. Temeiul (licența)
- Paginile ministerului nu le-am putut citi, deci **nu știu ce scrie despre drepturi**. Adrian a hotărât folosirea
  doar ca examen, fără ca textele să fie puse în hub (care e public) și fără antrenare. Programul scrie în manifest
  rândurile găsite pe pagini despre drepturi.
- Fragmentele literare din subiectele de română au autori (unii în viață). Folosirea rămâne pe TUF și pe workstation, ca
  examen, fără publicare: riscul e mic, dar nu zero; intră în verificarea avocatului dinaintea investitorilor
  (`DECIZII.md`, principiul 19).

## 4. Tăierea textului din PDF
- Formulele (fracții, radicali, puteri) pot ieși din PDF ca semne fără sens sau pe rânduri separate → itemul pică la
  „variantă goală” sau intră cu o variantă stricată (de ex. „√2” citit „2”). Paza cu al doilea cititor prinde o parte;
  verificarea de om, restul. Itemii de geometrie cu desen intră doar dacă enunțul are tot în text.
- PDF-urile criptate cu AES nu se pot citi cu cititorul propriu (doar RC4) → se scrie „criptat AES” în raport; dacă
  sunt multe, se folosește `pdftotext` (dacă există pe mașina unde se taie) — o schimbare care se pre-înregistrează înainte.
- Textele de la română pot trece de 512 simboluri; promptul se taie din stânga (vezi `DEFINITIE.md`).

## 5. Părtiniri
- Matematica de clasa a VIII-a are un fel anume de a scrie numerele și unitățile; româna are texte alese pentru
  elevi. R4 măsoară „ce știe un elev român”, nu „cunoașterea generală”.
- Puțini itemi → intervale late; un singur an cu probleme ușoare poate muta media. Notarea scrie și pe părți.

## Cititorul PDF (adăugat 24 dec 2026, versiunea 1.6)
- La prima construire (TUF, 24 dec 02:00) cititorul propriu nu urma obiectele /Form (formulele din Word) și urca
  exponenții pe alt rând: variantele cu formule ieșeau goale și 22 din 36 de grupuri nu se potriveau cu `pdftotext`.
  Paza (doi cititori la fel) a prins asta: **niciun item greșit n-a intrat**, doar au ieșit prea puțini. Reparat în
  1.6, cu teste pe PDF-uri făcute aici; pragul și regula de comparare neschimbate.
- Tot atunci: `E_c_istorie_…` (Bac, proba profilului uman) intrase la R4-BAC-MAT. Scos în 1.6 (`alta_proba_e_c`).
- Rămâne: formule desenate (imagini, nu text) nu se pot citi de niciun cititor — acei itemi nu intră (se numără).

## Cititorul PDF, versiunea 1.7 (24 dec 2026, după raportul de la 03:05)
- Fontul Symbol fără /ToUnicode citit ca WinAnsi (10 grupuri scoase de paza celor doi cititori; niciunul n-a intrat
  greșit). Reparat cu tabelul Adobe al fontului. Rămâne: semnele Symbol duse prin /ToUnicode la zona privată (U+F0xx)
  nu se traduc — itemii aceia ies cu „semne necitite” (se numără), nu se ghicesc.
- Titlul „SUBIECTUL I” repetat într-un rând de instrucțiuni făcea Subiectul I din barem gol (bănuială, de confirmat cu
  numărătorii noi). Riscul schimbării: dacă un subsol ar avea itemi numerotați înaintea titlului adevărat, s-ar lua el;
  paza celor doi cititori și litera „una singură” din barem rămân.
- Română „a. b. c. d.”: o literă urmată de punct poate fi și o prescurtare. Aceleași verificări ca la „a)” (patru, în
  ordine, niciuna în enunț, litera din barem una singură) + paza celor doi cititori; doar la română.

## Cititorul PDF, versiunea 1.9 (24 dec 2026, după raportul de la 04:48)
- **Semnele din zona privată U+F020–U+F0FF** se citesc după tabelul fontului Symbol (U+F000 + cod), la **ambii**
  cititori. Riscul: un alt font „de simboluri” (Wingdings) folosește aceeași zonă cu alte desene; atunci semnul ar fi
  citit greșit **la fel** de ambii cititori, iar paza nu l-ar prinde. La matematica EN, numele semnelor din raport sunt
  doar cele obișnuite din Symbol (°, ′, ⋅, [ și bucăți de paranteze); raportul 1.9 numără pe fiecare pereche câte semne
  s-au tradus. Bucățile de paranteze mari (rezultat tot în zona privată) nu se traduc: acei itemi rămân afară.
- **Română, litera după „răspuns … corect:”:** se ia doar dacă e singura literă a–d singură din tot itemul din barem
  și nu e urmată de un cuvânt („a treia”, „a doua” nu sunt litera „a”). Un barem care ar scrie „răspuns corect: c”
  dar și altă literă singură (de ex. prepoziția „a”) iese afară — prudent, nu se ghicește.

## După raportul 1.9 (24 dec 2026, 05:58): 57 de grupuri R4-EN, un singur an
- **Un singur an (2026).** Site-ul ține doar anul curent (2024 și 2025 dau 404). Regula din `PREINREGISTRARE.md` §2
  („un an întreg iese dacă ≥ 2 itemi ai lui sunt găsiți”) poate scoate deci **tot R4-EN** la o singură scurgere dublă —
  de exemplu dacă o sursă nouă din amestec (o copie Wikipedia din 2026, `conversatie-2`) citează subiectele. Data
  (după aprilie 2024) nu ajunge: scurgerile pe text se fac pe workstation, pe tot amestecul, înainte de martor.
- **57 de grupuri e puțin.** La p ≈ 0,3 o eroare standard e ~0,06 (nu ~0,046, cum am socotit la ~100 de grupuri);
  R4-EN-RO are 12 grupuri, deci nu poate da singur „parțial” (cere ≥ 30). Pragurile rămân cum sunt; notat la
  `PRAGURI_PROPUSE.md` §5 pentru supraveghetor.
- **Română: 3 itemi pe document** (5 documente). Dacă itemii unui document stau pe același text de citit (n-am văzut
  textele), cei 12 nu sunt independenți și intervalul real e mai larg decât arată numărul de itemi.


## Versiunea 1.10 (25 dec 2026): paza luată de pe TUF pe workstation
- `--grupuri-scoase` nu mai rulează al doilea cititor pe workstation: se bizuie pe paza de pe TUF. Riscul: pe Windows
  cititorul propriu ar da alt text decât pe TUF. Paza lui: suma `itemi_r4.jsonl` trebuie să fie **la octet** cea de pe
  TUF (`9fb6a110…66f5`) și „rămân 65 (acolo 65)”; altă sumă = stop, fără notare (`PREINREGISTRARE.md` §3, adaosul).
- Raportul TUF din hub poartă doar nume de grupuri și numere (nimic din texte); suma lui e scrisă în `MANIFEST.json`
  (`grupuri_scoase_din.sha256_raport`), ca să se vadă după ce listă s-a tăiat.

## Versiunea 1.11 (26 dec 2026): ieșirea în UTF-8 pe Windows
- S245 s-a oprit pe workstation la pasul 0: 11 teste au picat cu `UnicodeEncodeError` (cp1252, litera „ț”), fiindcă pe
  Windows țeava scrie în cp1252, iar `-I` ignoră `PYTHONUTF8`. Îndreptarea stă în program (`comun.iesire_utf8`, chemată
  la începutul fiecărui `main`), nu în consolă. Riscul rămas: o consolă care afișează UTF-8 ca semne ciudate — doar
  afișarea, nu fișierele; fișierele erau deja scrise cu `encoding="utf-8"`.
- Nimic din tăiere, aducere sau paze nu s-a schimbat: `itemi_r4.jsonl` trebuie să iasă tot `9fb6a110…66f5`; testul
  `TestWindowsCp1252111` are o contra-probă, ca să nu treacă degeaba pe Linux.

## Versiunea 1.12 (26 dec 2026): certificatul site-ului pe Windows
- S245 s-a oprit pe workstation la pasul 4: `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate` la
  `https://subiecte.edu.ro/robots.txt`, nimic adus. Pe TUF (Linux) aceeași adresă s-a verificat (a răspuns 404), deci
  serverul trimite un lanț bun; pe Windows, Python ia din magazinul sistemului doar autoritățile aflate deja acolo.
  **Bănuiala** (nedovedită din cloud: site-ul nu se citește de aici): autoritatea rădăcină a site-ului lipsește din
  magazinul workstation-ului. `--lant` pe workstation o arată (câte autorități are magazinul, eroarea exactă).
- Îndreptarea **nu oprește verificarea**: `--ca-fisier` doar adaugă certificate publice, numai cu suma lor și numai dacă
  fișierul are doar blocuri `CERTIFICATE`. Riscul rămas: Python pe workstation crede, pentru `aduce.py`, toate cele 120
  de autorități Mozilla — exact cât crede Linux-ul de pe TUF, nu mai mult. Varianta mai strânsă (doar lanțul site-ului,
  din `--lant` pe TUF) e gata în cod, dacă centrul o preferă.
- Lista Mozilla (`EXAMEN/certificate/`) e MPL-2.0, neschimbată, cu sursa și suma scrise; nu e text de examen sau de
  învățare. Dacă autoritatea site-ului se schimbă (certificatul se reînnoiește la altă firmă), lista din 2026.10.19
  poate rămâne în urmă: atunci `--lant` arată eroarea și se ia o listă mai nouă, cu sumă nouă.
- Tăierea, aducerea și pazele vechi sunt neschimbate: `comun.py`, `construieste.py`, `noteaza.py`, `pdftext.py`,
  `scurgeri.py` au aceleași sume; `itemi_r4.jsonl` trebuie să iasă tot `9fb6a110…66f5`.

## Versiunea 1.13 (26 dec 2026): cele 6 PDF-uri de istorie din manifestul TUF
- S245 pe workstation, pasul 4: `63 la fel, 6 diferite sau lipsă`; cele 6 = `E_c_istorie_2026_…` (Bac E.c, proba
  profilului **uman**; 1.024.408 octeți). **Adevărul:** clasarea de pe TUF era greșită. Manifestul TUF a fost făcut cu
  1.5 (24 dec 01:57), care lua orice `E_c_` drept matematică; legătura „Proba E.c) Matematica, Istorie” le aduce în
  aceeași arhivă. `PREINREGISTRARE.md` §1 cere doar română și matematică, deci istoria nu e R4. Regula 1.6
  (`alta_proba_e_c`, 24 dec 02:38, cu test) a scos-o din clasare și din tăiere; workstation-ul (1.12) are dreptate.
- **Notele de pe TUF nu sunt atinse:** pe R4 nu s-a notat încă niciun model. Tăierea de pe TUF (1.9) le-a sărit deja
  (`raport_construire.json`: `scoase_bac_e_c_istorie: 6`; cele 10 perechi R4-BAC-MAT din raport sunt toate
  `E_c_matematica_…`), deci `itemi_r4.jsonl` `9fb6a110…66f5` nu are niciun item de istorie. Suma rămâne cea de comparat.
- Îndreptarea e doar la `--compara`: intrările vechi scoase de regula 1.6 se numără și se scriu pe nume, separat;
  orice altă lipsă, sumă diferită sau fișier în plus = tot oprire. Manifestul TUF din hub rămâne neschimbat (e dovada
  rulării de atunci). Riscul rămas: dacă regula 1.6 ar scoate vreodată un fișier bun, `--compara` l-ar arăta doar pe
  nume, nu ca oprire — de aceea numărul așteptat (6) e scris dinainte în `PASUL_WORKSTATION.md`; alt număr = stop.

## După S245 (27 dec 2026)
- **Scurgere probabil falsă, dar regula rămâne:** EN 2026 (publicat iunie 2026) a fost găsit în surse din cel mult
  aprilie 2024, deci bucățile găsite sunt aproape sigur formule de instrucțiuni comune sau pasaje literare vechi, nu
  itemii. Pentru linia de azi nu se schimbă nimic (R4 doar scris). Diagnosticul doar-numere: `diagnostic/`; propunerea:
  `DUPA_S245.md`.
- **Riscul liniei noi (Kronos de la zero):** regula datei de azi ar scoate tot anul 2026 de îndată ce intră un text scris
  în decembrie 2026 (textul lui Adrian). De hotărât în pre-înregistrarea liniei noi, înainte de orice cifră.
