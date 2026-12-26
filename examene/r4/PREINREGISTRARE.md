# R4 — pre-înregistrarea regulii (scrisă 23 dec 2026, ~20:00, ÎNAINTE de orice cifră)

Scrisă de agentul `examene`, cum cere `examene/COADA.md` pasul 7. Până azi **nu s-a citit niciun subiect, niciun
barem și nu s-a notat niciun model** (subiectele nici nu se pot citi din cloud). Regula de mai jos nu se schimbă după
cifre (`DECIZII.md`, principiul 27). Pragurile de „crește” sunt doar propuse (`PRAGURI_PROPUSE.md`); le fixează
supraveghetorul Kronos în pre-înregistrarea lui, tot înainte de cifre. Programele: `program/`, sumele lor în
`EXAMEN/SHA256SUMS_PROGRAME`.

**Adaos 25 dec 2026 (~20:20), tot ÎNAINTEA martorului** (nota centrului la C-209, 25 dec 14:36 (c)): §3 primește regulile de
tăiere 1.7–1.9 și opțiunea 1.10 pentru workstation; §6 spune ce sume trebuie să iasă la fel. Până azi **niciun model nu a
fost notat pe R4** și nu s-a văzut niciun text de examen; singurele cifre văzute sunt numărătorii tăierii (rulările de
pe TUF, 24 dec: 87 de grupuri tăiate, 65 la fel, R4-EN = 57). Fiecare regulă de mai jos a fost scrisă în cod, cu test și
cu predicția ei, **înaintea** rulării care a folosit-o (`EXAMEN/README.md`, „Raportul 1.6 … 1.9”). Versiunea de dinainte
a acestui fișier: SHA-256 `8c0037b5…8ba7d`.

**Adaos 26 dec 2026 (~15:00), tot ÎNAINTEA martorului** (nota centrului 26 dec 12:50): pe R4 încă **niciun model nu a fost
notat**. La §6, compararea fișierelor (`aduce.py --compara`, 1.13) nu mai socotește „lipsă” cele **6** intrări din
manifestul TUF pe care regula de la §1 (doar română și matematică; în cod `comun.alta_proba_e_c`, din 1.6) le scoate:
`E_c_istorie_2026_…` (Bac, proba profilului uman), puse greșit la „matematica” de 1.5. Ele se scriu pe nume, separat;
pe workstation trebuie să iasă **„63 la fel, 0 diferite sau lipsă” și „scoase … 6”**. Orice alt număr = stop.
`itemi_r4.jsonl` rămâne `9fb6a110…66f5` (pe TUF istoria era deja sărită la tăiere). Versiunea de dinainte a acestui
fișier: SHA-256 `d3e77219…7ee`.

## 1. Ce documente intră
- Doar de pe `subiecte.edu.ro` (pagina ministerului), aduse de `program/aduce.py` pornind de la paginile din
  `EXAMEN/PORNIRE.json`; anii **2024, 2025, 2026**. Un an nou (2027) intră doar printr-o pre-înregistrare nouă.
- Doar EN clasa a VIII-a și Bacalaureat; doar română (EN: limba și literatura română; Bac: E.a) și matematică
  (EN; Bac: E.c, toate profilurile); doar fișierele în limba română (`_LRO` sau fără semn de limbă); subiect +
  barem, legate prin nume (`comun.cheie_pereche`). Sesiunile: examen (inclusiv rezerva și toamna), simulare, model.
- Fiecare fișier: adresa, octeții, SHA-256 în `MANIFEST_R4_SURSE.json` (făcut la prima rulare, pe TUF, de Laborator —
  Adrian, 23 dec 19:44; pe workstation fișierele se aduc din nou cu `--compara` și trebuie să aibă aceleași sume).

## 2. Scurgerile — ce iese din examen (`program/scurgeri.py`, aceeași regulă scrisă și în cod)
1. **Data:** un document intră doar dacă e publicat **după** cea mai nouă sursă din antrenarea lui Kronos.
   Azi: **30 aprilie 2024** (FineWeb-2: „96 de copii Common Crawl, din vara lui 2013 până în aprilie 2024”, citit pe
   23 dec 2026 în fișa setului, `huggingface.co/datasets/HuggingFaceFW/fineweb-2`; celelalte surse W2 sunt mai vechi:
   Wikipedia RO 1 nov 2023, Wikisource RO 1 dec 2023). Data publicării, socotită prudent: examenul din anul A →
   1 iunie A; simularea → 1 martie A; modelele pentru anul A → 1 octombrie A−1. Deci azi: **modelele și simularea din
   2024 ies**; examenele 2024 și tot ce e din 2025–2026 rămân. Când Kronos primește o sursă mai nouă, data se mută.
2. **Textul:** bucăți de 50 de caractere (litere mici, ș/ț cu virgulă, spațiile adunate), amprente de 64 de biți,
   căutate în **W2 întreg + conversație + hrana + orice sursă nouă**:
   - un item cu variante iese dacă o singură bucată din enunț + variante e găsită;
   - un item iese dacă textul lui de citit (EN română) e găsit în proporție de ≥ 50 %;
   - un document de biți (Bac) iese dacă o singură bucată din ce se notează e găsită;
   - **un an întreg** al unui examen (EN sau Bac) iese dacă **≥ 2** itemi ai lui sunt găsiți („anii care apar în datele
     de antrenare se scot din examen”).
   După scoatere, potrivirile rămase în ce se notează = **0**; `noteaza.py` refuză altfel.
3. Pentru viitor: tot `subiecte.edu.ro` și copiile lui (edupedu.ro, site-urile de știri, culegeri) sunt în
   `nu_intra_in_antrenare`; la fiecare amestec nou, scurgerile se refac înainte de notare.

## 3. Tăierea itemilor (`program/construieste.py`)
- Cititorul PDF: **`propriu`** (doar Python standard, același text pe orice mașină). Un item intră doar dacă trece
  toate verificările din `taie_variante` și `litera_din_barem` (patru variante a)–d) în ordine, nevide, diferite,
  fără semne necitite, enunț ≥ 10 caractere, exact o literă la acel item în barem).
- **Paza tăierii:** dacă pe mașina unde se taie există `pdftotext`, se rulează `--al-doilea pdftotext` și rămân doar grupurile
  la care ambii cititori dau același text (fără spații) și aceeași literă corectă. Dacă nu există, **un om**
  (executantul sau Adrian) compară cu PDF-ul primele 20 de grupuri în ordinea `sha256(grup + "r4")`: la **≥ 3**
  greșeli tăierea e „nevalidă” și se repară programul înainte de orice notare (nu se scot itemi pe gustul cuiva).
  `pypdf` nu e folosit ca al doilea cititor (la probă a mutat ș / ț la capăt de rând).
- **Regulile de tăiere 1.7–1.9** (adaos 25 dec; în cod în `construieste.py` 1.9 / 1.10, aceleași la ambii cititori). Sunt
  toate „curățări” sau „feluri de scriere” ale aceluiași lucru; **niciuna nu trece un grup peste paza celor doi cititori**
  și niciuna nu schimbă pragul de la §5:
  1. *(1.7)* Titlul unui Subiect care apare de mai multe ori (de ex. și într-un rând de instrucțiuni din barem): se ia
     **prima apariție după care vin itemi numerotați**; dacă nu e niciuna, prima (`sectiuni`).
  2. *(1.7, doar română EN)* Variantele pot fi scrise și **„a. b. c. d.”** (`_VARIANTA_PUNCT`), cu aceleași verificări ca
     „a)–d)”; litera din barem poate fi „c)” sau „c.” — tot **una singură** la acel item. La matematică doar „a)”.
  3. *(1.7, cititorul propriu)* Un font Symbol fără /ToUnicode se citește după tabelul Adobe al fontului Symbol
     (`pdftext._SYMBOL`), cum face și `pdftotext`.
  4. *(1.8)* **Semnele de control** U+0000–U+0008, U+000B, U+000E–U+001F, U+007F se scot din textul **ambilor** cititori,
     înainte de tăiere și comparare (`_CONTROL`). Nu sunt text; nu e o pereche de semne „egale”.
  5. *(1.8, doar română EN)* Dacă baremul nu are literă cu semn: litera **fără semn**, dar numai când tot itemul din barem,
     fără punctaje, e doar litera (cel mult cu „varianta”, „răspuns corect” sau „litera” în față) (`litera_doar`).
  6. *(1.9, doar română EN)* Dacă nici 5 nu se potrivește: litera scrisă **imediat după** „răspuns… [cel mult 2 cuvinte]
     corect… [este]” + „:” / „–” (cel mult „varianta” / „litera” între ele), urmată de capăt sau de un semn de punctuație
     (nu de un cuvânt: „a treia” nu e litera „a”), **și numai dacă e singura literă a–d singură din tot itemul din barem**
     (`litera_dupa_raspuns_corect`). Deci tot „exact o literă la acel item”.
  7. *(1.9)* **Semnele fontului Symbol din zona privată** (U+F020–U+F0FF, cum le scrie Word): U+F000 + cod → semnul din
     tabelul Symbol de la 3 (de ex. U+F0B0 → „°”, U+F0A2 → „′”, U+F0D7 → „⋅”, U+F05B → „[”, U+F02D → „−”), **doar când
     rezultatul nu e tot în zona privată** (bucățile de paranteze mari rămân necitite, deci itemul lor nu intră)
     (`PUA_SYMBOL`). Se face în textul ambilor cititori, în `curata`, înainte de tăiere și comparare. Lista exactă a
     perechilor = `PUA_SYMBOL` din cod (sumele programelor fixează lista).
  **Nu** sunt reguli: semnele „-” / „−”, „×” / „⋅” etc. scrise **diferit** de cei doi cititori nu se socotesc egale; un
  grup cu ele iese (paza, ca înainte).
- **Paza pe o mașină fără `pdftotext` (1.10, adaos 25 dec):** paza celor doi cititori s-a făcut pe TUF (`--al-doilea
  pdftotext`, 24 dec 05:58: 22 de grupuri scoase). Pe workstation, dacă lipsește `pdftotext`, se rulează
  `construieste.py --grupuri-scoase <raport_construire.json de pe TUF>`: se scot **exact** grupurile scoase acolo, iar
  `itemi_r4.jsonl` trebuie să aibă **aceeași sumă ca pe TUF** (`EXAMEN/SHA256SUMS`, `9fb6a110…66f5`) și programul să
  spună „rămân 65 (acolo 65)”. Altă sumă = stop, fără notare (cititorul nu a dat același text) — nu se scoate și nu se
  adaugă nimic de mână. Regula „un om compară primele 20 de grupuri” rămâne doar pentru o mașină fără `pdftotext` și
  fără raportul TUF.

## 4. Notarea (`program/noteaza.py`)
- Alegere: biți pe fiecare variantă (`raspuns` = „ ” + varianta), cu promptul în față: `Text: …⏎Întrebare: …⏎Răspuns:`
  (fără `Text:` la matematică). Promptul se taie din **stânga** până încape în context; răspunsul rămâne întreg.
  Alegerea = varianta cu cei mai puțini biți pe octet (`acc_norm`, **principala**); `acc_brut` doar se scrie. La
  egalitate creditul se împarte. Ghicitul = 0,25.
- Bac: biți pe octet pe tot textul notat (`bpb`), informativ.
- **Principala R4 = `acc_norm` pe R4-EN** (matematică + română la un loc); R4-EN-MAT și R4-EN-RO se scriu separat.

## 5. Când proba e valabilă
- Toate sumele „ok”; tăierea trecută de paza de la §3; scurgerile la zero după scoatere.
- După scoatere rămân **≥ 40** de grupuri la R4-EN. Sub 40: R4 doar se scrie, nu judecă nimic.
- Se notează întâi **martorul** (modelul de azi) — cifra lui intră în pre-înregistrarea Kronos ca bază.

## 6. Sumele care se fixează înainte de martor
Pe workstation trebuie să iasă la fel ca pe TUF: **fiecare fișier** (`aduce.py --compara`: „0 diferite sau lipsă”) și
**`itemi_r4.jsonl`** (`9fb6a110…66f5`). `MANIFEST_R4_SURSE.json` și `MANIFEST.json` **nu** ies la fel (au data descărcării
și, la 1.10, rândul `grupuri_scoase_din`): se fixează cele de pe workstation (adaos 25 dec).
După prima rulare (TUF) și aducerea pe workstation (sumele de mai sus identice), supraveghetorul scrie în pre-înregistrarea Kronos SHA-256 pentru:
`MANIFEST_R4_SURSE.json`, `itemi_r4.jsonl`, `MANIFEST.json`, `scurgeri_r4.json`, și versiunea de Python. De atunci
orice schimbare a lor face proba „nevalidă”.
