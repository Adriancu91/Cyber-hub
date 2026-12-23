# Riscurile — context lung (pasul 2)

Scris 23 dec 2026. Fiecare risc: ce e, cât de rău, ce am făcut, ce rămâne de făcut (și de cine).

## 1. Scurgeri examen ↔ date
- **FineWeb-2 test vs. W2.** W2 are o felie din `train/000_00000`; FineWeb-2 e deduplicat global pe limbă (MinHash),
  deci testul nu are aproape-copii în antrenare. Verificat aici: SCURGERI_TRAIN0. **De făcut de Kronos:** `scurgeri.py`
  pe **W2 întreg + conversație + hrana** (pe workstation), cifra în pre-înregistrare; grupurile atinse se scot.
- **Belebele / FLORES-200 în web.** Pasajele sunt publice din 2022 (GitHub, Hugging Face) și pot fi copiate pe site-uri
  românești din FineWeb-2 → aceeași verificare; ce e atins se scoate.
- **Pe viitor:** C-127 permite aducerea fișierelor FineWeb-2 care lipsesc — **fișierul de test e rezervat examenului**
  (`MANIFEST_SURSE.json`) și nu are voie în antrenare; la fel Belebele și FLORES-200 ron_Latn. `aduna_lungi.py` refuză
  orice fișier care nu e în lista de antrenare.

## 2. Licențe
- **Belebele: CC BY-SA 4.0** (fișa setului). Cere atribuire și aceeași licență pentru ce se face din el → `EXAMEN/README.md`
  are atribuirea; fișierele `c1_*` rămân CC BY-SA. Modelul notat cu ele nu devine CC BY-SA (doar se măsoară).
- **FineWeb-2: ODC-By 1.0**, dar textele rămân ale site-urilor. De aceea **textul nu e în hub**, doar `id`-urile și
  sumele; folosirea e aceeași ca la antrenarea de azi (acceptată de Kronos pentru grupa `web`).
- Îndoială rămasă: niciuna care să oprească. Wikisource și legislația: neadunate (serverele au refuzat), deci fără risc.

## 3. Text generat de modele
- Belebele: articolul spune „creat cap-coadă fără traducere automată, doar cu experți”; pasajele FLORES — traduse de
  oameni. Riscul: „limbă de traducere” (topicuri și construcții din engleză), nu text de AI.
- FineWeb-2: doar ce a adunat Common Crawl până în **CC-MAIN-2022-40** (înainte de 30 nov 2022) și doar din publicații
  editoriale (presă, reviste, biserici, instituții). Rămâne: traducerea automată veche (site-uri de reclame traduse) —
  scăzută prin lista de domenii și filtrul de engleză; am citit la mână începutul a 10 documente: unul era spart (reclame
  în engleză) și a fost scos prin regula nouă; restul, presă și eseuri românești obișnuite.

## 4. Părtiniri
- C2/C3: presă, politică, istorie, religie ortodoxă și catolică, cultură; puțină știință, deloc literatură modernă.
  Multe texte vechi au ş/ţ cu sedilă și „î” din „â” (normalizate doar ş/ţ, ca la W2; „sînt/sunt” rămân cum sunt).
- 9 documente din Republica Moldova (bine pentru română, dar alt vocabular).
- C1: subiecte din Wikinews / Wikivoyage în engleză, traduse; pasajele străine sunt din același fel → modelul nu poate
  ghici pasajul bun după stil, doar după conținut (așa trebuie).

## 5. Măsurare
- **Tăierea:** dacă unealta Kronos taie din dreapta (sau la mijloc) în loc de stânga, C1 `departe` și toate C2 / C3 ies
  greșit. Paza: condiția de valabilitate din `PRAGURI_PROPUSE.md` §1.
- **Octeți vs. simboluri:** 1.000 / 4.000 / 10.000 de octeți înseamnă alt număr de simboluri dacă se schimbă tokenizerul;
  pragurile sunt pe octeți, deci rămân comparabile.
- **C1 pe biți pe octet:** variantele scurte (un nume) și lungi (o frază) se compară pe octet; e regula fixată, dar
  favorizează puțin variantele lungi. Raportul arată și numărătorile, ca să se vadă.
- **C3** e o regulă simplă (literă mare, nu după punct): prinde și cuvinte obișnuite scrise cu majusculă („Consiliului”);
  asta e în regulă — tot trebuie „amintite” de departe.
- Puțini octeți la C3 (1.331 pe condiție): cifra e zgomotoasă; de aceea pragul la C3 e mare (0,30 bpb).

## 6. Date personale
Nu sunt în hub: hub-ul are doar `id`-uri FineWeb-2, adrese de articole de presă și sumele. Am scos site-urile cu
hotărâri judecătorești (nume de persoane private) și documentele cu e-mail sau telefon. Textele de presă pot conține
nume de persoane publice (politicieni, preoți, autori), ca orice ziar.
