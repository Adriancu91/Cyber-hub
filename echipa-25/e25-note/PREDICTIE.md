# PREDICTIE — proba vectorilor (scrisă 23 dec 2026, ~17:20, înainte de prima rulare; ora corectată la 17:24, prima mea notă greșise ora)

**Proba:** `vectori/fa_vectori.py` (Python 3.12.10, funcțiile uneltei Kronos importate neschimbate) scrie răspunsuri de probă și
verdictele Python; `cargo test` le compară cu crate-ul `note_ec1`.
**Pragul (din SARCINA, nu se schimbă):** același verdict la **toate** (100 %), cel puțin 200 de răspunsuri.

**Ce cred că iese la prima rulare:** 97–99,5 % potrivire; 1–6 nepotriviri, cel mai probabil la (1) numerele cu punct de mii
și virgulă (backtracking-ul expresiei regulate), (2) cifrele / spațiile Unicode la pasul 3 din `norm`, (3) adunarea N1
(compensarea din `sum()`). După reparare (doar în crate, nu în prag), 100 %. Șansa să iasă 100 % din prima: ~30 %.

## Ce a ieșit (23 dec 2026, 17:24; textul de mai sus neschimbat)
**100 % din prima rulare**, fără nicio reparare: 420 de răspunsuri de probă; norm + contine 2.940/2.940; numere_din + corect
2.100/2.100; taie + gata_randul + strip + intrebarea 2.100/2.100; N2 294/294 (6 examene de probă); N4 294/294; adunarea N1
54/54 (identic la bit); fereastra N1 90/90. Predicția mea (97–99,5 %) a fost prea pesimistă.
**Testele chiar prind greșeli** (probă de mutație, apoi codul pus la loc): fără compensarea din `sum()` → 52/54; fără „capăt de
cuvânt” la pasul 3 din `norm` → 2.863/2.940; fără revenirea la grupa `.ddd` anterioară → 2.075/2.100; fără `\x1c`–`\x1f` ca
spații → 2.066/2.100.
Toate sunt SIMULARE pe procesor, în cloud; nimic pe placă.

---

# PREDICTIE — pașii 5–6 (scrisă 23 dec 2026, 18:13, înainte de orice rulare a probelor noi)

**Proba 5 (N3 + N5):** un program nou (`vectori/fa_raport.py`, Python 3.12.10, funcțiile uneltei Kronos neschimbate) face
examene de probă (calcule, R1) și răspunsuri de probă; crate-ul trebuie să dea aceleași note (toate câmpurile).
**Proba 6 (fișierele):** același program rulează `examen_ec1.noteaza` adevărat (doar modelul, rețeaua și ceasul înlocuite
cu unele de probă) pe dosare de probă; crate-ul scrie raportul JSON și fișierul celor 20 de răspunsuri, care trebuie să fie
**identice la octet**. Pragul (din SARCINA, nu se schimbă): 100 % la fel, identic la octet.

**Ce cred că iese la prima rulare:** N3 100 % (potrivirea numerelor e deja verificată); N5 1–5 nepotriviri (clasa de
cuvinte a notei de limbă, `isupper`, lista de cuvinte fără diacritice, rotunjirea la 2 zecimale); raportul: 1–3 diferențe de
octet (scrierea numerelor cu virgulă ca Python — „1e-05”, „50.0” —, rotunjirea secundelor, ordinea cheilor); cele 20 de
răspunsuri: alegerea la întâmplare (generatorul lui Python) iese bine din prima cu ~60 %. După reparare (doar în crate), 100 %.
Șansa ca totul să iasă identic din prima: ~15 %.

## Ce a ieșit (23 dec 2026, ~18:20; textul de mai sus neschimbat)
**Identic la octet din prima rulare**, fără nicio reparare în crate: 5 probe (200 de perechi N3, 600 de răspunsuri R1,
400 N2 + N4, 136 N1); raportul JSON și fișierul celor 20, SHA-256 și lungime, la fel la toate 5. Alegerea celor 20 dă și
pe fișierul real `20_raspunsuri_S218_kc1.md` aceiași 20 de identificatori. Predicția mea (~15 % șansă) a fost prea pesimistă.
**Proba de mutație** (o greșeală pusă în crate, apoi codul pus la loc): prag 0,9 → 0,8, majuscula socotită și la primul
cuvânt, `splitlines` fără `\x85`/`\u2028`, `|` nescăpat în tabel, pragul notației cu exponent, secundele nerotunjite, N3
`pe_formulare` greșit, altă ramură în `sample`, apostroful nescos → toate prinse. **Una NU a fost prinsă la început:** regula
„fără diacritice e greșeală” (vectorii nu aveau cuvinte ca „si”, „buna”). Am adăugat astfel de răspunsuri în
`fa_raport.py` (doar vectorii, nu crate-ul), am refăcut vectorii; acum mutația e prinsă, iar crate-ul (neschimbat) dă tot
identic. Toate sunt SIMULARE pe procesor, în cloud; nimic pe placă.

## Runda a treia — notarea examenelor noi (pașii 8–10), scris 23 dec 2026, 19:20, ÎNAINTE de orice rulare
Ce probez: crate-ul `note_examene` dă **același `nota.json`, identic la octet**, ca `noteaza.noteaza` din
`examene/<examen>/program/noteaza.py` (rațional → planificare → context → cod), pe răspunsuri de probă făcute de un program
(biți și octeți inventați, inclusiv egalități, NaN, negative, id lipsă / în plus / dublu, grupuri fără variantă corectă),
plus o probă locală pe structura reală a itemilor (id-uri, grupuri, condiții; fără text în hub).
Pragul (nu se schimbă): **100 %** din vectori identici la octet (nota) sau cu același refuz (același mesaj), la toate 4.
Ce cred că iese din prima: raționament și planificare ~70 % șanse fără nicio greșeală; cel mai probabil loc de greșeală:
rădăcina pătrată fără `std` (intervalul Wilson, a 4-a zecimală la jumătate), ordinea cheilor la context (fără `sort_keys`:
„k1000”, „k10000”, „k4000” în ordinea textului) și creditul la egalitate (`m + 1e-12`). Șansa ca toate 4 să iasă
identic din prima: ~35 %. După reparare (doar în crate): 100 %.

## Ce a ieșit la runda a treia (23 dec 2026, ~19:25; textul de mai sus neschimbat)
**Identic din prima rulare la toate patru**, fără nicio reparare în crate: 4 × 132 de probe (RAT-1 67 de note întregi,
PLAN-1 59, context 87, COD-1 63; restul refuzuri cu același mesaj sau aceeași excepție Python), plus proba locală pe
structura reală a celor patru fișiere desfăcute (25.676 / 24.602 / 18.000 / 2.118 rânduri, 10 % din grupuri scoase):
`nota.json` identic la octet. Predicția mea (~35 % pentru toate patru din prima) a fost din nou prea pesimistă.
**Proba de mutație** (25 de greșeli puse pe rând în crate, apoi codul pus la loc): 23 prinse. Două trec, și am verificat
că sunt **echivalente** (nu pot schimba nimic): (1) la rădăcina pătrată, „jumătatea în sus” în loc de „la par” — o rădăcină
nu cade niciodată exact la jumătate între două valori `f64`; (2) variantele sortate ca text în loc de număr — creditul nu
depinde de ordinea variantelor. Pe drum, două mutații trecuseră la început („grup de cod cu o singură variantă” și „PL1 cu
două corecte”): vectorii nu aveau astfel de cazuri; am adăugat cazurile `singura`, `doua_corecte` și `c2_gol` în
`fa_vectori_examene.py` (doar vectorii, nu crate-ul), iar crate-ul neschimbat dă tot identic. Toate sunt SIMULARE pe procesor.

## Runda a patra — `construieste.py` în Rust (`desface_examene/`), scrisă 2026-12-23 20:40, înaintea probelor de mai jos
- **Notă de cinste:** proba de aur la raționament (sumele din `MANIFEST.json`) a rulat la 20:38, *înainte* de rândurile
  acestea; a ieșit identică din prima. Predicțiile de mai jos sunt pentru ce n-a rulat încă.
- Proba de aur (fișierele adevărate din `examene/<examen>/EXAMEN/`, sumele din `MANIFEST.json` → `desfacute`):
  planificare — cred că iese identic din prima sau după o reparație mică (simulatorul cu blocuri e partea cu cele mai multe
  reguli); C1 din context — cred că **nu** iese din prima: amestecarea `random.Random` (semănarea + `shuffle`) e cel mai
  ușor de greșit, aștept 1–2 reparații; cod (`itemi_cod.jsonl` + `generare_cod.jsonl`) — identic din prima.
- Vectorii (≥ 200 de examene mici făcute de un program, cu diacritice, spații și cifre Unicode, ghilimele și semne de control,
  mutanți pe caractere de mai mulți octeți, refuzuri): cred că 95–100 % identice la prima rulare; ce pică va fi la margini
  (indici negativi în Python, `\s`/`\d` Unicode, `repr` în mesajele de refuz).
- C2/C3 (fără parquet, pe texte de probă): cred că ies identice după cel mult o reparație (`\b` și căutarea înapoi la
  numele reapărute).

## Ce a ieșit la runda a patra (23 dec 2026, ~21:35; textul de mai sus neschimbat)
- **Proba de aur: identic la octet la toate patru, din prima**, fără nicio reparare: `itemi_rat.jsonl` (25.676 de rânduri),
  `itemi_plan.jsonl` (24.602), `itemi_c1.jsonl` (18.000, 113.719.278 de octeți), `itemi_cod.jsonl` (2.118) +
  `generare_cod.jsonl` (662) au sumele din `MANIFEST.json`; textul de pe ecran e același; `cmp` pe fișierele scrise pe disc
  față de cele scrise de Python: identice. Am greșit la C1 (credeam că amestecarea `random` cere 1–2 reparații: n-a cerut).
- **Vectorii: 266 din 266 identici la prima rulare** (raționament 76, planificare 70, context 60 — dintre care 43 cu C2/C3 pe
  texte de probă: 219 rânduri C2 și 105 C3 —, cod 60; aproape jumătate sunt refuzuri sau excepții, cu același text/nume).
- **Proba de mutație** (26 de greșeli puse pe rând în crate, apoi codul pus la loc): la prima rundă de vectori doar 13 prinse;
  am întărit **vectorii** (nu crate-ul: spațiile ASCII `\x1c`–`\x1f`, `repr` cu ghilimele, nume rare plantate pentru C3,
  spații de mai mulți octeți la tăiere) → **19 din 26 prinse**. Cele 7 rămase sunt echivalente (nu pot schimba ieșirea):
  (1) tabelul `\s` ne-ASCII față de `char::is_whitespace` — mulțimile sunt aceleași (verificat cu un program, Unicode 15.0);
  (2) la cod, capătul tăieturii după mutant: dacă semnul vechi s-a potrivit, cele două forme dau același indice;
  (3)–(4) planificare, separatorul „My goal” căutat primul / ultimul și „ and ” căutat primul / ultimul: o bucată care conține
  separatorul nu se potrivește niciunui fapt, deci ambele forme dau `ValueError`; (5) „corect = distanța d−1” față de „≤ d−1”:
  un vecin nu poate fi mai aproape de țintă decât d−1; (6) `\r\n` citit ca două capete de rând: rândul gol dintre ele se
  sare oricum; (7) C3, condiția „numele n-a apărut mai devreme în țintă”: ținta are cel mult ~500 de octeți până la nume,
  deci orice apariție a lui e și în fereastra „aproape” de 1.000 de octeți (probabil echivalentă; am urmărit drumul o dată).
  Totul e SIMULARE pe procesor.

## Runda R4 (24 dec 2026, 08:30, scrisă ÎNAINTE de orice rulare) — `note_r4/` (noteaza.py + scurgeri.py fără parquet)
- **Pragul (din nota centrului, nu se schimbă):** ieșire identică la octet cu `noteaza.py` / `scurgeri.py` adevărate pe toți
  vectorii (fișierul notei, ecranul, codul de ieșire, refuzul / numele excepției), plus `cargo test` verde.
- **Ce cred că iese:** noteaza: identic din prima la ≥ 95 % din vectori; greșelile probabile: `int()` / `float()` ale lui
  Python pe texte (`" 1_2 "`, `"inf"`, cifre Unicode), ordinea în care Python ridică excepțiile, `round(…, 6)` la bpb.
  scurgeri: identic după cel mult 2 reparații; greșelile probabile: `str.lower()` (sigma finală, `İ`), tăierea fișierului .txt
  în bucăți cu `\r\n` la margine și înlocuirea octeților UTF-8 stricați (`errors="replace"`), ordinea cheilor în `pe_grup`.
- Ceasul din rândurile de ecran ale lui scurgeri („… s”) nu e determinist: îl compar înlocuit cu `#` (singura excepție).
- **Rezultatul (scris după rulare):** **460 din 460 identici din prima** (nota 260, scurgeri 200), deci am greșit spre
  prudență: niciuna dintre greșelile probabile (int/float pe texte, ordinea excepțiilor, `round(…, 6)`, `lower()` cu sigma
  finală, `\r\n` la marginea bucății, octeții stricați) nu a apărut. Pragul nu s-a schimbat.
- **Proba de mutație** (34 de greșeli puse pe rând în crate, apoi codul pus la loc): la prima rundă de vectori 21 prinse;
  am întărit **vectorii** (aproape-egalități de 1e-15…1e-11, ≥ 5 id-uri lipsă, aceeași parte cu alegere și biți, pasaj
  găsit exact 50 %, un .jsonl tăiat exact la `caractere`, doi ani scoși deodată, date la granițe, săptămâna 53) → **31 din 34**.
  Cele 3 rămase sunt echivalente: (1) `≤ m + 1e-12` față de `< m + 1e-12` — diferă doar la egalitate exactă cu m + 1e-12
  (probabil); (2) sortarea variantelor după `-vN` — creditul nu depinde de ordine (valorile și indicele corect se mută
  împreună; sigur, urmărit de două ori); (3) ultima bucată de 49 de caractere a unui .txt — nu are nicio fereastră de 50,
  schimbă doar `citite`, care se vede pe ecran abia la milioane de caractere (crate-ul o face oricum ca Python).
- **comun.py** (făcut în plus, tot înainte de rulare am crezut „NFC: 1–2 reparații”): identic din prima pe 3.009 texte NFC +
  3.000 de nume + 60 de liste JSON; mutații **24 din 28** prinse după întărire; 4 echivalente: o condiție care nu poate fi
  adevărată în compunerea NFC (clasa 0 resetează mereu starter-ul), `upper()` față de `to_uppercase` la `_LIMBA` (doar
  literele ASCII contează; aceleași în ambele), ordinea cuvintelor la `cheie_pereche` (cel mult unul se potrivește într-un
  loc, din cauza separatorului cerut după el) și `"materna" not in n` (cod mort: `_STRAIN` prinde „materna” înainte; sigur).

## Runda R5 (1) (24 dec 2026, 13:35, scrisă ÎNAINTE de orice rulare) — `scurgeri` cu `.parquet` în `note_r4/`
- **Pragul (din nota centrului, nu se schimbă):** ieșire identică la octet cu `scurgeri.py` adevărat (pyarrow 27.0.0) pe toți
  vectorii cu fișiere `.parquet` de probă (fișierul scris, ecranul, codul de ieșire, numele excepției), plus `cargo test` verde;
  vechii 460 de vectori rămân identici. Excepție declarată dinainte: fișierele arhivate / codate cum cititorul nu știe
  (gzip, zstd, brotli, lz4, DELTA_*) — acolo crate-ul se oprește cu „nesuportat” și se numără separat, nu ca identice.
- **Ce cred că iese:** ≥ 90 % identici din prima; greșelile probabile: ordinea excepțiilor în același grup (octeți stricați
  față de valoare lipsă), numărarea caracterelor (nu a octeților) la `marime`, bucata goală la `--caractere` ≤ 0 după un grup
  gol, coloana lipsă într-un fișier fără rânduri, coada fișierului (pyarrow nu verifică `PAR1` de la început).
- **Rezultatul (scris după rulare):** la prima rulare **221 din 224** cazuri .parquet identice (98,7 %, peste predicția de
  90 %); vechii 460 tot identici (cei 5 vechi cu „PAR1” de 4 octeți au acum `ArrowInvalid`, fiindcă pyarrow e instalat; doar
  ei s-au schimbat la refacere). Cele 3 diferențe: toate cozi stricate, unde pyarrow dă `OSError` și crate-ul spunea
  „nesuportat”: metadate fără câmpurile cerute (`version`, `schema`, `num_rows`, `row_groups`) și stricăciuni dinăuntru
  (poziții de coloană greșite, antet de pagină care nu se citește). Reparat: câmpurile cerute verificate; înăuntru,
  stricat → `OSError`, iar doar arhivarea / codarea necunoscută rămâne „nesuportat”. Niciuna dintre greșelile pe care le
  credeam probabile nu a apărut. Pragul nu s-a schimbat.
- **Proba de mutație** (15 greșeli puse pe rând în partea nouă): la început **7 din 15**; am întărit **vectorii** (un enunț
  tăiat în două rânduri din grupuri vecine, cu `--caractere` pus la graniță în caractere / octeți ± 1; un singur rând rămas
  la sfârșit) → **11 din 15**. Cele 4 rămase sunt echivalente (sigur, drumul urmărit de două ori): (1) bucata goală dată
  când `caractere` ≤ 0 după un grup gol — o bucată goală nu are amprente și nu schimbă `citite`; (2) fără verificarea
  câmpului `row_groups` în `deschide` — lipsa lui dă tot `OSError`, la `grupuri()`; (3) valorile lipsă puse la sfârșitul
  grupului, nu la locul lor — orice `None` din grup dă `TypeError`, iar octeții stricați se verifică înainte pe toate;
  (4) numărătoarea copiilor rădăcinii — săritul subarborilor ajunge oricum la capătul schemei exact atunci.
- **A doua probă** (altă sămânță, 3535, 240 de cazuri, nesalvată): identică toată, fără nicio reparație în plus.
- Totul e SIMULARE pe procesor (pyarrow scrie fișierele, crate-ul le citește); nimic pe placă.

## Runda R5 (2) (24 dec 2026, 13:45, scrisă ÎNAINTE de orice rulare) — `pdf_text_r4/` (textul „propriu” al lui `pdftext.py`)
- **Pragul (din nota centrului, nu se schimbă):** pe PDF-urile de probă făcute de program (text simplu, două coloane,
  diacritice, fonturi cu tabel ToUnicode, pagini goale; plus Type0, Symbol, `/Differences`, `/Form`, imagini în flux,
  Flate tăiat / stricat, RC4, fluxuri de obiecte, pagini fără arbore) crate-ul dă **același text la octet** ca
  `citeste_pdf` adevărat, sau aceeași oprire (`PdfNecitit` cu același mesaj / aceeași excepție Python); `cargo test` verde.
  Limitele declarate dinainte (`Eroare::Nesuportat`): surogate Unicode singure, întregi peste 128 de biți, `bytes()` /
  `str()` pe valori ciudate din `/Encrypt` și din mesaje, `/W` care nu e listă, `/Differences` ca șir, poziții negative în
  `/ObjStm` — se numără separat.
- **Ce cred că iese din prima:** pe probele „curate” ≥ 85 % identice; pe probele stricate la întâmplare (octeți schimbați,
  jetoane aruncate în conținut) ≥ 70 %. Greșelile probabile: desfacerea Flate pe fluxuri stricate (ce prinde zlib și ce nu),
  sortarea rândurilor (`round(y, 1)`), citirea numerelor (`float()` / `int()` ale lui Python), ToUnicode cu `bfrange`,
  ordinea în care Python ține obiectele, căutarea imaginilor `BI … ID … EI`, ce excepții înghite interpretorul.
- **Rezultatul (scris după rulare):** **600 din 600** identice din prima (deci peste predicția de 85 % / 70 %); niciuna
  dintre greșelile pe care le credeam probabile nu a apărut pe PDF-uri. Unde am găsit diferențe a fost în probele mai
  grele, făcute după: (1) desfacerea Flate pe 6.000 de fluxuri stricate: **5.997 din 6.000** la prima rulare — zlib, când
  codul lungimilor nu are niciun cod, citește fiecare lungime ca 0 (câte un bit) și se oprește abia mai târziu, iar la un
  cod incomplet se oprește după un bit; reparat → 6.000 / 6.000, apoi 20.000 / 20.000 pe altă sămânță; (2) 3.000 de PDF-uri
  stricate tare: **2.997 din 3.000** — `/W` ca dicționar (o limită declarată de mine) dă în Python `KeyError`; făcut ca în
  Python → 3.000 / 3.000. Pragul nu s-a schimbat.
- **Proba de mutație** (30 de greșeli pe regulile lui Python): la început **22 din 30**; cele 8 scăpate erau ciudățenii
  pe care vectorii nu le atingeau (jetonul în plus al lui `_privire`, `true` ca întreg, `/R`, cheile repetate, ordinea
  obiectelor, capetele de rând dinaintea lui `endstream`, transportul la `bfrange`, `XBI`); am întărit **vectorii** cu
  cazuri țintite → **30 din 30**.

## Runda R6 (1) (24 dec 2026, în jur de 15:25 — ora pusă greșit „15:50” la scriere; scrisă ÎNAINTE de orice rulare) — `construieste_r4/` (`construieste.py` al lui R4)
- **Pragul (din nota centrului, nu se schimbă):** pe date de probă scrise de program (subiecte și bareme inventate, fără
  niciun text de examen), `itemi_r4.jsonl`, `MANIFEST.json` și `raport_construire.json` — și, în plus, `text/*.txt`,
  `previzualizare.txt`, `SHA256SUMS`, ecranul, refuzurile și excepțiile Python — **identice la octet** cu programul
  adevărat; `cargo test` verde. Două feluri de probe: (A) textul dat direct (cititorul înlocuit, ca să încerc multe tăieri)
  și (B) PDF-uri de probă citite cap la cap cu `pdf_text_r4`. Limitele declarate dinainte (`Nesuportat`, numărate separat):
  `pdftotext` / `pypdf`, al doilea cititor care dă alte grupuri (`difflib`), excepțiile Python din cititorul PDF,
  câmpuri ale manifestului de alt tip decât scrie `aduce.py`.
- **Ce cred că iese din prima:** ≥ 80 % din probele (A) identice; ≥ 90 % din (B) (sunt mai cuminți). Greșelile probabile:
  tiparele `re` (`\s*` care trece peste rânduri în `^\s*SUBIECTUL`, steagul `(?i:` pe bucată — adăugat de mine în motor,
  `{0,2}?` leneș, `$` fără `M`), ordinea cheilor din `motive` și sortarea lui `numarate`, `str(tuple)` la perechi,
  rotunjirea / tăierea la 400 / 300 de semne în previzualizare, cifrele Unicode din numărul itemului.
- **Rezultatul (scris după rulare):** **520 din 520** identice din prima (400 A + 120 B, cu refuzuri și excepții Python),
  deci peste predicție; niciuna din greșelile pe care le credeam probabile nu a apărut. Probe nesalvate: **6.000 din 6.000**
  (5 × 1.000 A, 1.000 B), 0 limite atinse. Pragul nu s-a schimbat.
- **Acoperirea** (citită în rapoartele lui Python, nu în ale mele): la prima generare intrau prea puțini itemi EN
  (cuvântul de probă „(a+b)” făcea din „b)” o variantă, deci aproape toți itemii ieșeau „tăiere nesigură”); am curățat
  lista de cuvinte și am schimbat sămânța, **înainte** de proba de mutație. Vectorii din hub: semințele 6969 (A) și 7070 (B).
- **Proba de mutație** (30 de greșeli pe regulile lui Python, puse de mână în crate): la început **21 din 30** prinse;
  scăpau granițele exacte (300 de semne la variantă, 120 la rândul de instrucțiuni, 200 de semne la Bac cu diacritice),
  itemul „0.”, `(?i:` pe bucată, variantele care diferă doar prin litere mari, rândurile `12⏎3p⏎p` din barem (unde `^\s*\d+\s*p\s*$`
  trece peste rânduri), o intrare Bac E.c istorie care arată spre fișierul unei perechi, rândul de subsol „• Se acordă …”
  în interiorul unei secțiuni. Am întărit **vectorii** cu cazuri țintite (codul crate-ului nu s-a schimbat) → **29 din 30**.
  Cea scăpată (`{0,2}?` leneș → `{0,2}` lacom în tiparul 1.9) e **echivalentă**: aceleași `findall` pe 400.000 de șiruri
  la întâmplare din cuvintele tiparului (probat cu `re` din Python).

## Runda R6 (2) (24 dec 2026, 15:41, scrisă ÎNAINTE de orice rulare) — `biti_item/` (biții pe item, fără motor)
- **Pragul (din nota centrului, nu se schimbă):** cu un model de probă determinist (numărări de perechi pe un text mic,
  tokenizator pe octeți cu îmbinări), `biti.jsonl` scris de crate e **identic la octet** cu cel al oracolului meu Python
  (scris separat, după aceeași regulă), iar refuzurile au același mesaj; fereastra (simbolurile + câte se notează) e la
  fel ca `simboluri_notate` adevărat al lui Kronos acolo unde regulile se suprapun; `cargo test` verde.
- **Ce cred că iese din prima:** ≥ 95 % identice; greșelile probabile: `repr(float)` al biților (cifrele cele mai
  scurte), ordinea adunării, capătul ferestrei când promptul e gol (Python taie `logits[-n:]`, deci primul simbol al
  răspunsului nu se notează), rândurile goale și `\r\n` din `itemi.jsonl`.
- **Rezultatul (scris după rulare):** **338 din 338** identice din prima (peste predicție), cu refuzurile; ferestrele la
  fel ca `simboluri_notate` adevărat al lui Kronos pe 703 rânduri. Mutații: 9 din 10 la început — `repr(float)` înlocuit cu
  afișarea din Rust a scăpat (pe biții modelului de probă cele două scriu la fel); am adăugat un test cu 7 valori scoase din
  Python (`5.0`, `1e-05`, `1e+16` …) → **10 din 10**. Pragul nu s-a schimbat.

## Runda R7 (1) (24 dec 2026, 17:17, scrisă ÎNAINTE de orice rulare a probelor) — `curatare/` partea 1: diacritice și codări
- **Proba:** `curatare/unelte/fa_vectori.py` face texte de probă din cuvinte scrise de mine (română + câteva străine: turcă,
  portugheză, islandeză, franceză, germană, greacă, rusă) și le strică cu codecurile adevărate ale lui Python (UTF-8 citit
  ca cp1252 / latin1, de două ori, cp1250 citit ca latin1, sedilă, `ã`, forme despărțite NFD, BOM, U+FFFD, semne C1).
  Oracolul = martorul meu Python (`curatare/martor/curata_martor.py`), scris separat. **Pragul (nu se schimbă):** textul,
  jurnalul, ambiguele și rezumatul **identice la octet** la toți vectorii (≥ 400); întoarcerea din jurnal dă intrarea la
  toți; tabelele de codare = codecurile Python la toate cele 3 × 128 de octeți; `cargo test` verde; mutații: cel puțin 9 din 10.
- **A doua măsură (nu e prag, e cifra pentru `biblioteca`):** din textele românești curate stricate cu un singur fel de
  greșeală, câte ies înapoi exact. Cred: ~100 % la latin1, sedilă, NFD; ~85–95 % la cp1252 cu `errors="replace"`
  (ghilimelele ” și semnele cu octetul 0x9D se pierd); ~95 % la cp1250 citit ca latin1 („aș”, „ăș” la 2 litere rămân ambigue).
- **Ce cred că iese din prima (martor vs crate):** ≥ 97 % identice; greșelile probabile: ordinea cheilor din
  `ambigue_pe_motiv` (sortare după octeți vs după semne), rândul / coloana după `\n` la poziția 0, scăparea `\u00xx` la
  semnele de control, a treia trecere UTF-8 (când se păstrează ambiguele).
- **Rezultatul (scris după rulare):** **594 din 594** identice din prima (peste predicție), apoi la fiecare formă a regulilor
  (cele de acum: **616 din 616** salvați + **10.000 din 10.000** nesalvați); întoarcerea, tabelele, JSON-ul — toate la fel.
  Pragul nu s-a schimbat. Mutații: 17 din 22 la început (scăpau: C0 / C1 ca început de secvență, egalitatea „latin2 = UTF-8”,
  `\u` cu litere mari, literele U+1E00–U+1EFF, „’” la semnele sigure); am întărit **vectorii** (cazuri țintite; plus o probă a
  lui `sir_json` față de `json.dumps`) → **23 din 24** (cu cele 2 mutații noi), cea scăpată echivalentă (vezi
  `curatare/REGULI-CURATARE.md`).
- **A doua măsură, față de ce credeam:** latin1, sedilă, NFD ~100 % (cum credeam); cp1252 cu pierderi 278/300 = 93 % (în
  interval); cp1250 citit latin1 246/300 = 82 % (sub ce credeam: ~95 %), pentru că „ș” singur, textele scurte și lipiturile
  rămân ambigue. La prima formă a regulilor cifrele erau mai slabe (de două ori 0/300); le-am îndreptat **regulile**, nu
  pragul — scris pe larg în `curatare/REGULI-CURATARE.md`, „Istoria regulilor”.

## Runda R7 (2) (24 dec 2026, 17:36) — `curatare/` partea 2: forma textului — **PREDICȚIE LIPSĂ (greșeala mea)**
- Am rulat proba (crate față de martor, 464 de vectori noi de formă) **înainte** să scriu aici predicția. Nu pretind deci
  nicio predicție pentru prima rulare; scriu doar ce a ieșit: **identice la octet toate, din prima** (1.080 cu cei de la
  partea 1). Pragul e același ca la partea 1 (identic la octet, întoarcerea dă intrarea, `cargo test` verde, mutații ≥ 9/10)
  și nu s-a schimbat.
- **Predicție pentru proba care urmează (mutațiile pe §2, scrisă înainte de rularea lor):** cred că scapă 1–3 din ~10
  (pragul de 30 % la antete, limita de 100 de semne a unui antet, U+2029 la capătul de rând), pentru că vectorii mei
  au puține pagini la margine.
- **Rezultatul mutațiilor §2 (scris după rulare):** **12 din 16** la prima rulare (am crezut 13–15): au scăpat U+3000, pragul
  de 30 %, a doua rundă de antete și cifrele făcute `#`. Două cauze, amândouă în **vectori**: generatorul meu strica
  semnele nevăzute (le trecea de două ori prin scăpări, deci nu ajungeau în text) și avea prea puține pagini cu antete
  alternate / cu numărul deasupra antetului; iar mutația „cifrele nu devin #” scrisă de mine era echivalentă (am înlocuit-o
  cu una adevărată). După îndreptarea vectorilor: **16 din 16**; crate = martor tot 464 / 464 + 5.000 nesalvați. Pragul nu s-a
  schimbat.

## Runda R7 (3) (24 dec 2026, 17:44, scrisă ÎNAINTE de orice rulare) — `curatare/` partea 3: dubluri
- **Probele:** (A) **alegerea pragului** — perechi de texte scrise de program din cuvintele mele: copia aceluiași text cu
  1 / 2 / 5 / 10 / 20 / 30 % din cuvinte schimbate, cu un antet pus sau scos, tăiat la jumătate, și perechi de texte fără
  legătură (din același vocabular, plus texte cu un paragraf comun). Măsura: asemănarea Jaccard pe bucăți de 5 cuvinte.
  Pragul se alege din (A), se scrie, apoi **nu se mai schimbă**. (B) **crate = martor** (identic la octet: raportul
  dublurilor și rezumatul), cu mutații ≥ 9 / 10.
- **Ce cred că iese la (A):** copiile cu ≤ 5 % cuvinte schimbate au Jaccard ≥ 0,55; cele cu 20 % sub 0,25; textele fără
  legătură sub 0,05; pragul va ieși pe la **0,5**, deci „aproape identic” ≈ până la ~6–7 % cuvinte schimbate. Textele tăiate
  la jumătate vor ieși sub prag (Jaccard ≈ 0,5 din definiție) — le scriu ca limită, nu le prind.
- **La (B):** ≥ 98 % identice din prima; greșelile probabile: aritmetica pe 61 de biți la amprente, ordinea perechilor
  candidate, literele mari / mici în afara ASCII.
- **Rezultatul (scris după rulare):** (A) cum credeam: 5 % schimbat → Jaccard ≥ 0,55 la 90 % din perechi; 20 % → mediana
  0,22; fără legătură 0,000; tăiat la jumătate 0,46–0,50 (sub prag, cum am scris). **Pragul ales: 0,500**, scris în
  `curatare/REGULI-CURATARE.md` §3 înainte de crate. Tot din (A), înainte de crate: benzile 16 × 4 ar fi prins o pereche cu
  Jaccard 0,5 doar cu ~64 %, deci am trecut la 32 × 2 (99,99 %). (B) **225 din 225** colecții identice din prima (cu cele 6
  de egalitate adăugate apoi: 231 / 231), peste predicție; mutații 10 / 11 → 11 / 11 după vectorii de egalitate.

## Runda R7 (4) (24 dec 2026, 17:56, scrisă ÎNAINTE de orice probă) — `curatare/` partea 4: ghicirea limbii
- **Tabelele:** trigrame de litere din `train` al UD_Romanian-RRT și UD_English-EWT (CC BY-SA 4.0; deja făcute — doar
  numărători). **Pragul „altceva”** (media log-probabilității pe trigramă) se alege pe `dev` (ro, en față de fr, de, es,
  pt, tr), apoi **proba** pe `test`, neatins până atunci. Pragul nu se mai schimbă după ce văd `test`.
- **Ce cred că iese pe `test`:** propoziții întregi: ro ↔ en greșite < 0,5 %; ro / en luate drept „altceva” 1–3 %; fr / es /
  pt luate drept ro sau en 5–15 % (spaniola și portugheza seamănă cu româna la litere), de / tr luate drept ro / en < 5 %. Pe
  bucăți de 3 propoziții: toate greșelile sub jumătate. Sub 10 litere: „scurt”, nu se ghicește.
- **Crate = martor:** identic la toți vectorii din prima, cu ≥ 9 / 10 mutații prinse.
- **Rezultatul (scris după probă; pragul −7.875 ales pe `dev` înainte de `test`):** ro ↔ en greșite: 0 ro → en, 10 en → ro
  din 1.770 (0,6 %, cât credeam); **ro → `altceva` 2,2 % (în ce credeam), dar en → `altceva` 12,3 % (mult peste 1–3 %)**: EWT
  are mesaje, recenzii și adrese web; fr / es / pt luate drept ro sau en: 3,6 % / 2,4 % / 3,0 % (sub ce credeam, 5–15 %);
  de 3,3 %, tr 0,1 %. La 3 propoziții: greșelile scad cum credeam, în afară de en → `altceva` (8,5 %). Crate = martor: 153 / 153
  + 10.752 / 10.752 texte UD, din prima; mutații 6 / 9 → 9 / 9 după vectorii la margine. Pragul nu s-a schimbat.

## Runda R8 (1) (24 dec 2026, 20:13, scrisă ÎNAINTE de orice probă) — „cuprins în” la dubluri
- **Măsura:** cuprinderea = bucăți comune / bucățile celui **mai mic** (aceleași bucăți de 5 cuvinte ca la §3). Textul mic
  e „cuprins” dacă cuprinderea ≥ prag; „mama” = cel mare. Se verifică doar după identic și aproape (Jaccard ≥ 0,5), și doar
  dacă textul mic are cel puțin **20 de cuvinte** (regulă pusă dinainte, nu aleasă pe probă: sub atât e treaba sitei).
- **Proba (A2), pentru prag** (texte scrise de program din cuvintele mele, ca la §3): bucăți tăiate de 10 / 25 / 50 % din
  text, bucăți cu 1 / 2 / 5 / 10 % cuvinte schimbate, „perechi” (început + o bucată de la mijloc lipite), bucată cu antet
  pus; și ce NU trebuie prins: un text nou cu un citat de 40 de cuvinte din altul, un text pe jumătate luat din altul,
  texte fără legătură, un paragraf comun de 40 de cuvinte în două texte.
- **Ce cred că iese:** bucățile exacte 1,000; cu 2 % schimbat ≥ 0,85; cu 5 % p10 ≈ 0,65–0,75; perechile ≥ 0,9; citatul
  sub 0,2; jumătate luată ≈ 0,5; fără legătură 0,000. Pragul va ieși pe la **0,800** (prinde până la ~3–4 % cuvinte
  schimbate în bucată), cu o margine largă față de „jumătate luată”.
- **Crate = martor:** identic la octet din prima la ≥ 98 % din colecții; greșelile probabile: ordinea rândurilor când un
  text nou „înghite” mai mulți vechi, egalitățile, plafonul listelor de căutare. Mutații ≥ 9 / 10.
- **Rezultatul (scris după):** (A2) cum credeam: bucăți exacte 1,000, 2 % schimbat p10 0,851, 5 % p10 0,686, perechi ≥ 0,895,
  citatul 0,107, jumătate luată 0,49, fără legătură 0; **pragul ales 0,800**, scris înainte de crate. Crate = martor **261 / 261**
  din prima (peste predicție). Mutații 9 / 11 la prima rulare (sub predicție: lipsea vectorul pentru listele pline), apoi
  12 / 13 cu una echivalentă. **Ce n-am prevăzut:** măsura pe colecții ca la bibliotecă a arătat că regula, cum o scrisesem,
  păstra articolul și scotea pagina care îl preia când articolul e peste jumătate din ea (ieșea „aproape” înaintea lui
  „cuprins”): 142 de mame pierdute. Am adăugat punctul 4 din §3b; după: 1.016 / 1.016, 0 scoase fără motiv.

## Runda R8 (2) (24 dec 2026, 20:30, scrisă ÎNAINTE de orice probă) — regulile sitei, `curata --sita`
- **Regulile, puse dinainte** (doar pragul `MARCAJ` se alege pe probă, pe `dev`): SCOT — `GOL` (niciun cuvânt), `SCURT`
  (sub 25 de cuvinte), `MARCAJ` (semnele de marcaj ≥ prag din semnele textului), `LIMBA` (ghicirea §4 ≠ limba raftului),
  `SENSURI` („se poate referi la” / „dezambiguizare”, sub 600 de cuvinte, ≥ 60 % rânduri scurte), `TAIAT` (ultimul rând
  are ≥ 8 cuvinte și nu se încheie cu un semn de sfârșit). SEMN — `MARCAJ_PUTIN`, `COADA_LISTA` (ultima parte e o listă),
  `LACUNE` (paranteze goale, spații înainte de virgulă, două spații între cuvinte: ≥ 3 și ≥ 5 la mia de cuvinte),
  `FARA_DIACRITICE` (text românesc de ≥ 300 de litere cu sub 2 ‰ diacritice). Ce nu poate judeca un program (`GRESIT`,
  `URAT`, `DELICAT`, `OAMENI`, `VECHI`) nu e în sită.
- **Proba de texte bune** (UD_Romanian-RRT și UD_Romanian-Nonstandard, CC BY-SA 4.0, texte de 60–800 de cuvinte lipite
  din propoziții, în afara hub-ului): câte ar fi puse deoparte. **Cred:** `GOL`/`SCURT` 0; `MARCAJ` 0; `LIMBA` ≤ 1 %;
  `SENSURI` 0; `TAIAT` ≤ 1 % (UD are propoziții întregi; textele care se termină cu un titlu sau o listă scurtă); deoparte
  per total ≤ 2 %. SEMN: `FARA_DIACRITICE` 0 la RRT, 0–5 % la Nonstandard (texte vechi); `LACUNE` ≤ 1 %; `COADA_LISTA` 0.
  **Dacă `TAIAT` scoate peste 1 % din textele bune pe `dev`, trece la SEMN** (hotărât acum).
- **Proba stricăciunilor** (aceleași texte, stricate de program): marcaj pus pe 2 / 5 / 10 / 20 / 40 % din semne → pragul
  va ieși pe la **100 ‰** (10 %): deoparte de la ~20 %, SEMN sub; engleză și franceză luate drept ro ≤ 3 %; pagini de sensuri
  scrise de mine prinse ~100 %; text tăiat la un loc la întâmplare prins 85–95 % (scapă când tăietura cade după punct);
  diacritice scoase prinse 100 %; lacune puse (cifre scoase din paranteze) prinse ≥ 90 %.
- **Crate = martor:** identic la octet din prima la ≥ 98 % din vectori; mutații ≥ 9 / 10.
- **Rezultatul (scris după):** pe `dev`, **două abateri de la predicție**: `TAIAT` scotea 2,9 % din textele RRT (liste de
  lege încheiate cu `;` / `:`) → a trecut la SEMN, cum hotărâsem dinainte; `LIMBA` scotea 2,4 % din textele vechi
  (Nonstandard: media pe trigramă până la −8.118, sub −7.875) → prag nou pentru texte întregi, ales pe `dev` (−8.125), cu
  spaniola și portugheza puse în probă (cele mai apropiate). Pragul de marcaj a ieșit 100 ‰, cum credeam. Pe **`test`**
  (neatins): **deoparte 0 din 180 de texte bune** (credeam ≤ 2 %), semn 4; engleză / franceză / spaniolă / portugheză luate drept
  română **0 din 975** (credeam ≤ 3 %); sensuri 295 / 300; tăiat 161 / 180 (89 %, în ce credeam); diacritice 103 / 103; lacune
  175 / 180 (97 %). Crate = martor **211 / 211** din prima + UD 272 / 272; mutații 20 / 23 la prima rulare (sub predicție:
  lipseau vectorii la marginea literelor și a etichetelor), apoi 23 / 24 cu una echivalentă.


## Runda R8 (3) (24 dec 2026, 20:45, scrisă ÎNAINTE de orice probă) — lipirea rândurilor de proză (`curata --lipeste`, pasul 18)
- **Regula:** după §2, în fiecare bloc de rânduri pline (între rânduri goale și `\f`), dacă blocul e proză (cel puțin 60 %
  din rândurile lui, fără ultimul, sunt „pline”: lungimea ≥ un prag × lățimea textului = decila a 9-a a lungimilor), `\n`
  dintre rândul A și rândul B devine spațiu când A e plin și B nu e retras, nu e listă / dialog (`* - • – — 1.`), iar A nu se
  termină în cratimă. Lățimea sub 40 de semne sau sub 5 rânduri → nu se lipește nimic (versuri, liste, texte mici).
- **Proba (A), pentru pragul „plin”** (70 / 75 / 80 / 85 / 90 %): texte din propozițiile mele, rupte la 45–95 de semne, cu
  paragrafele despărțite în trei feluri (rând gol; retragere; nimic — doar rândul scurt de la sfârșit, ca la PDF), plus
  versuri, liste, dialoguri și titluri. Măsura: fiecare `\n` dintr-un text — lipit când trebuia / lăsat când trebuia.
- **Ce cred că iese:** pragul ~**75 %**; la paragrafele cu rând gol sau retragere ≥ 99 % hotărâri bune; la cele „ca la PDF”
  greșelile vin din paragrafele al căror ultim rând e aproape plin (lipite de următorul): 2–5 % din granițele de paragraf;
  versurile și listele: ≤ 2 % din rânduri lipite greșit. Proba (B), altă sămânță, cu pragul neschimbat: în aceleași margini.
- **Crate = martor:** identic la octet din prima la ≥ 98 %; mutații ≥ 9 / 10; întoarcerea din jurnal dă intrarea la toți.
- **Rezultatul (scris după):** pe (A) pragul a ieșit **80 %**, nu 75 %; regula, cum o scrisesem (proza judecată pe bloc),
  pierdea textele fără rânduri goale în care versurile trăgeau blocul sub 60 % — am trecut criteriul pe textul întreg
  (≥ 40 % rânduri pline) și am adăugat semnul frazei (`. ! ? …` + literă mare, sub 85 % din lățime), alese tot pe (A), cu
  condiția versurilor sub 2 % scrisă înainte de (B). Pe **(B)**: 98,5 % hotărâri bune; versuri lipite greșit 0,4 % (în ce
  credeam); **granițe de paragraf „ca la PDF” lipite greșit 5,7 %** (credeam 2–5 %: puțin peste). Crate = martor 397 / 397 +
  5 × 421 din prima (peste predicție); mutații 10 / 15 la prima rulare (sub predicție: lipseau vectorii țintiți), apoi 15 / 15.


## Runda R8 (4) (24 dec 2026, 20:57, scrisă ÎNAINTE de orice probă) — se poate recunoaște `INTERN` prin program?
- **Ce măsor:** pe exemple **inventate de mine** (replici de discuție, nu texte din surse): câte texte despre treburile
  dinăuntrul unei enciclopedii deschise recunoaște un program din (a) cuvinte de lucru ale site-ului (articol, pagină,
  administrator, ștergere, format, categorie, redirecționare, notabilitate, surse, vandalism, blocare…) și (b) legături spre
  spații de nume (`Wikipedia:`, `WP:`, `Utilizator:`, `Format:`, `Special:`, `Categorie:`…), semnături, `[[ ]]`, `{{ }}`.
  Și câte texte despre subiect (istorie, limbă, geografie) ar lua greșit drept `INTERN`, cu **capcane** puse dinadins
  („articolul 5 din lege”, „pagina 12 a cărții”, „administratorul blocului”, „ștergerea datoriilor”).
- **Cred:** legăturile spre spații de nume prind ~50–60 % din `INTERN` aproape fără greșeli (sub 5 % din celelalte); cu
  cuvintele de lucru, ~80–85 % prinse, dar capcanele cad în ~30–50 % din cazuri; deci propunerea va fi un **SEMN** (nu
  scoatere) „`INTERN` probabil” pe legături + cel puțin două cuvinte de lucru diferite, iar măsura adevărată trebuie făcută pe
  TUF, față de verdictele cititorilor (3.263 + 1.382 `INTERN`), doar cu numere în hub.
- **Rezultatul (scris după):** pe exemplele mele: legăturile au prins doar 6 / 32 (credeam 50–60 %: am scris puține
  legături), fără greșeli; ≥ 2 cuvinte de lucru 29 / 32, 0 / 32 subiecte, **capcane 1 / 14** (credeam 30–50 %: am greșit în
  bine). **Ce n-am prevăzut:** pe 1.512 texte românești adevărate (UD), ≥ 2 cuvinte de lucru ar fi luat drept `INTERN`
  **54 % din RRT** — exemplele inventate sunt prea ușoare. Densitatea (≥ 8 la sută) scoate greșelile pe UD (0), dar e aleasă
  după ce am văzut UD. Propunerea a rămas cum credeam: SEMN, nu scoatere, și măsura adevărată pe TUF (`curatare/INTERN.md`).

