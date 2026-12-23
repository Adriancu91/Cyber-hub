# Riscurile — raționament (pasul 3)

Scris 23 dec 2026. Fiecare risc: ce e, cât de rău, ce am făcut, ce rămâne de făcut (și de cine).

## 1. Scurgeri examen ↔ date
- **GSM8K și ARC sunt peste tot pe internet și pe GitHub** — riscul cel mai mare. Fișierele de test apar în multe
  depozite de cod (unelte de evaluare) → pot fi în grupa `cod` a W2 (The Stack). Aici, în cloud, am măsurat ce se
  poate măsura fără W2:
  `scurgeri.py` pe **fișierul FineWeb-2 din care vine grupa `web` a W2** (`train/000_00000.parquet`, 10,07 miliarde de
  caractere) + **GSM8K train întreg** (1 h 33 min; `scurgeri_cloud_fineweb0_gsm8ktrain.json`): santinela Global PIQA
  negăsită; se scot **40 de itemi**: R1 **2** (r1-0021 are o frază întreagă dintr-o rețetă de mici de pe web — autorul
  a pornit de la un text publicat; r1-0067, o frază de clătite), R2 **34** (toate din GSM8K train: fraze comune ale
  rezolvărilor), R3 **4** (doar nume lungi: NASA, NOAA, „Mercury, Venus, Earth…”, o comisie din Florida — regula e
  strictă și le scoate oricum). **Rămân 98 / 1.285 / 2.373 + 1.171** (peste pragurile de valabilitate).
  Dacă se folosește GSM8K train **curățat** (`aduna_surse.py`, fără cele 66 de probleme care seamănă), cele 34 de
  probleme R2 nu mai trebuie scoase: verificat, 0 potriviri între sursele curățate și RAT-1.
  **De făcut de Kronos:** `scurgeri.py` pe **W2 întreg + conversație + hrana** (pe workstation); itemii atinși se scot,
  cifra intră în pre-înregistrare. Dacă rămân sub pragurile din `PRAGURI_PROPUSE.md` §1, proba nu e valabilă.
- **Global PIQA** a apărut în octombrie 2025, după toate sursele W2 (Wikipedia RO 1 nov 2023, Wikisource 1 dec 2023,
  FineWeb-2 lansat în dec 2024), deci nu poate fi în ele; datele de conversație făcute în dec 2026 vin din Wikipedia RO
  și din șabloane. Autorii au pus în set un **șir-santinelă**; `scurgeri.py` îl caută și scoate tot R1 dacă îl găsește.
- **Între sursele de antrenare propuse și examen:** ARC train/validation are **83** de întrebări cu bucăți comune cu
  testul ARC (aceleași texte de pornire, de exemplu despre un mamifer de munte sau despre un experiment cu porumb);
  `aduna_surse.py` le scoate din antrenare, deci examenul rămâne întreg. La GSM8K train: vezi cifra de mai sus.
- **Pe viitor:** testele GSM8K, ARC și tot Global PIQA sunt în `MANIFEST.json` → `nu_intra_in_antrenare`.

## 2. Licențe
- **Global PIQA: CC BY-SA 4.0 + condiția autorilor „doar evaluare, fără antrenare”.** O respectăm: R1 nu intră în
  nicio antrenare (scurgerile + santinela o păzesc). Fișierul R1 rămâne CC BY-SA, cu atribuirea în `EXAMEN/LICENTE.md`.
- **GSM8K: MIT** — cere doar să păstrăm nota de copyright și licența → copiate întocmai în `EXAMEN/LICENTE.md`.
- **ARC: CC BY-SA 4.0** (pusă de AI2 pe fișa setului). Întrebările vin din teste școlare americane pe care AI2 le-a
  adunat și le dă sub această licență; nu am găsit nicio restricție în plus. R3 e parte de însoțire: dacă centrul are
  îndoieli, R3 se scoate fără să schimbe R1 și R2.
- **Respinse pentru licență sau pentru că au trecut printr-un model:** lista din `SURSE.md` („Ce lipsește”).
  Îndoială rămasă pentru centru: statutul subiectelor oficiale de examen (Ministerul Educației) — nu le-am folosit.

## 3. Ce măsoară strâmb (părtiniri)
- **Limba:** R2 și R3 sunt în engleză; Kronos e făcut pentru română (engleza din W2 e TinyStories, povești simple).
  Un model mai bun la română poate să nu crească aici, iar unul antrenat pe GSM8K în engleză crește și din limbă.
  De aceea pragul cere ca **rezultatele** calculelor să câștige cel puțin cât restul textului (`PRAGURI_PROPUSE.md`).
- **R1 e mic (100 de itemi) și regional:** 67 scriși de un singur autor, cu accent pe Oltenia (mâncare, dansuri,
  tradiții), 33 traduși de oameni din engleză. ±10 puncte e încă zgomot.
- **R3 amestecă știința cu raționamentul** și vine din școala americană.
- **R2 variante:** greșitele sunt numere din aceeași problemă, deci un model care copiază numere din enunț iese sub
  ghicit — e voit, dar de citit așa (sub 25 % nu e o defecțiune a uneltei). În plus, „cei mai puțini biți în total”
  favorizează numerele scurte: cu biți dați la întâmplare (proba mea, `noteaza.py` pe biți aleatori) ies 0,219, nu 0,25.
  Contează doar diferența față de martor.

## 4. Riscuri de măsurare
- **Granița prompt / răspuns la R2 calcule:** promptul se oprește la „=”, răspunsul începe cu spațiu sau cu cifra.
  Tokenizerul poate tăia altfel decât în textul curgător. E la fel pentru martor și pentru modelul nou **dacă au
  același tokenizer**; cu tokenizer nou, martorul se notează din nou (biții sunt pe octeți, deci comparabili, dar
  granița nu).
- **Text generat de un model în surse:** Global PIQA are coloana `llm_used` — toți cei 100 de itemi români au 0; nu
  folosim traducerile engleze din fișier (făcute cu Gemini). GSM8K (2021) și ARC (2018) sunt dinaintea modelelor de chat.
- **Egalitățile** la alegeri (biți egali) primesc credit împărțit — nu favorizează nicio variantă.
