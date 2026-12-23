# R4 — pre-înregistrarea regulii (scrisă 23 dec 2026, ~20:00, ÎNAINTE de orice cifră)

Scrisă de agentul `examene`, cum cere `examene/COADA.md` pasul 7. Până azi **nu s-a citit niciun subiect, niciun
barem și nu s-a notat niciun model** (subiectele nici nu se pot citi din cloud). Regula de mai jos nu se schimbă după
cifre (`DECIZII.md`, principiul 27). Pragurile de „crește” sunt doar propuse (`PRAGURI_PROPUSE.md`); le fixează
supraveghetorul Kronos în pre-înregistrarea lui, tot înainte de cifre. Programele: `program/`, sumele lor în
`EXAMEN/SHA256SUMS_PROGRAME`.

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
După prima rulare (TUF) și aducerea pe workstation (sume identice), supraveghetorul scrie în pre-înregistrarea Kronos SHA-256 pentru:
`MANIFEST_R4_SURSE.json`, `itemi_r4.jsonl`, `MANIFEST.json`, `scurgeri_r4.json`, și versiunea de Python. De atunci
orice schimbare a lor face proba „nevalidă”.
