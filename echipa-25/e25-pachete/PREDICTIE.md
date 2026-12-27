# PREDICTIE — e25-pachete (scrisă înainte de probe, 23 dec 2026 17:2x)

## Proba de aur (pasul 3)
Ce rulez: `unelte/pachet_os.py` din `Adriancu91/cyberspace` (neschimbat), pe procesor, PyTorch 2.14.1+cpu (versiunea din
`requirements.txt` al lui Kronos, fără CUDA), cu `--fara-start --fara-sume-date`, pe o rulare și o hartă mici făcute de mine
(dosare de probă: `rezultat.json` + `harta`). Apoi crate-ul `pachet_kronos` cu aceiași parametri.

Ce cred că iese:
- `ferestre.bin`: **identic la octet**, atât la tragerea uniformă (fără `--amestec`, `torch.randint`) cât și cu amestec
  (`torch.multinomial` cu înlocuire + `torch.rand` float64). Cel mai mare risc: `multinomial` (felul exact în care PyTorch
  face suma cumulată și căutarea); al doilea: `randint` la intervale ≥ 2^32 (două trageri de 32 de biți).
- `FORMAT.md`: identic (e un text fix în unealtă).
- `SHA256SUMS`: rândurile pentru `ferestre.bin` și `FORMAT.md` identice; `reteta.json` NU îl fac identic în această
  sesiune (depinde de felul în care Python scrie JSON și de multe setări ale rulării) — dacă iese, e un bonus.
- Lot = 1 cu amestec: cred că PyTorch folosește alt drum (`multinomial` cu o singură tragere) și crate-ul îl refuză.

Prag (nu se schimbă): proba trece doar dacă SHA-256 al `ferestre.bin` din crate = cel din unealta Python, pe toate
cazurile de probă. Orice diferență = proba a căzut (se scrie ca atare).

## Rezultatul (scris după probă, 17:1x)
- `ferestre.bin`: identic la octet în toate cele 7 cazuri (5 păstrate întregi, 2 lungi doar ca SHA-256). Ca în predicție.
- `FORMAT.md`: identic; în plus s-a văzut că pachetele reale au rânduri `\r\n` (Windows) — nu prezisesem asta.
- `SHA256SUMS`: identic (din aceleași 3 fișiere, cu `reteta.json` al unealtei). `reteta.json` nu e făcut de crate (ca în predicție).
- Pragul `randint` e 2^28, nu 2^32 cum credeam la început (măsurat înainte de proba de aur, pe valorile din generator).
- Lot 1 cu amestec: alt drum în PyTorch (108 / 200 de semințe diferă), refuzat. Ca în predicție.

## Pasul 4 (tokenizerul) — notă de cinste
Predicția pentru tokenizer **n-am scris-o înainte** de probă (greșeala mea față de REGULI §3). Proba a ieșit: 1.539 / 1.539
texte identice cu `module/tokenizer_bpe.py`, clasele Unicode identice cu Python 3.12. Pragul „identic” n-a fost schimbat.

---
# PREDICTIE — pașii 6–8 (a doua sesiune, scrisă înainte de cod și de probe, 23 dec 2026 18:2x)

Ce rulez: din `Adriancu91/cyberspace` (neschimbate) `unelte/date_bucati.py scrie`, `unelte/pachet_os.py` și
`unelte/pachet_os_amestec.py sir` + `pachet`, pe procesor, Python 3.12.3 + PyTorch 2.14.1+cpu, pe intrări mici făcute de
mine (un text mic al proiectului → tokenizer → șir). Apoi crate-ul cu aceleași intrări.

**Pragul (nu se schimbă):** un fișier trece doar dacă SHA-256 al lui din crate = cel din unealta Python, pe toate cazurile.

- **Pasul 6 (`bucata_NNNNN.bin` + `index.json`):** bucățile identice (sunt doar octeții little-endian). `index.json`
  identic **numai dacă primesc de la unealtă câmpurile care țin de mașină și de ceas** (`scris_la`, `secunde`,
  `ram_varf_mb`, `sursa.octeti` = mărimea fișierului `.pt`): acestea nu se pot reface din simboluri, oricine le-ar scrie.
  Risc: felul în care Python scrie numerele reale (`repr`) și textele (`ensure_ascii=False`).
- **Pasul 7 (amestecul S219):** generatorul lui Python (`random.Random(samanta)`: MT19937 cu `init_by_array`,
  `getrandbits`, `_randbelow`, cele două drumuri din `sample`) cred că se poate reface **exact** în Rust: `ferestre.bin`
  identic. Cel mai mare risc: alegerea drumului din `sample` (se socotește cu logaritm în virgulă mobilă); apoi
  `index.json` (copiat), `reteta.json` (rescris din cea veche: ordinea cheilor, `%g` din `f"{procent:g}"`).
- **Pasul 8 (`reteta.json`):** identic în toate cazurile, cu `--fara-start` (fără placă nu există `start_f32.kgr`) și
  cu / fără `--fara-sume-date`. Risc: ordinea cheilor din `argumente` (ordinea parserului), `comanda_windows` (`str` pe
  numere reale), `Path.as_posix`, `math.ceil(1.3 × pași)`.
- **Linia de sosire (text mic → pachet întreg):** cred că iese identic la toate fișierele, în afară de câmpurile de ceas
  și de mașină de mai sus, care se dau crate-ului ca intrare.

## Rezultatul pașilor 6–8 (scris după probă, 18:4x)
- **Pasul 6:** bucățile identice; `index.json` identic cu cele 5 câmpuri de ceas / mașină luate din Python. Ca în predicție.
- **Pasul 7:** generatorul lui Python refăcut exact (cele 160 de rânduri de probă, apoi cele 3 pachete): `ferestre.bin`,
  `index.json`, `reteta.json`, `SHA256SUMS` identice. Ca în predicție. **O greșeală de-a mea, prinsă de probă:** primul meu
  `repr` (cel mai scurt șir dat de Rust) alegea uneori altă ultimă cifră decât Python când există două șiruri la fel de
  scurte (ex. `…484.3` față de `…484.2`; Python îl ia pe cel mai apropiat). Reparat înainte de proba pachetelor; pragul
  n-a fost schimbat.
- **Pasul 8:** `reteta.json` identic în toate cele 3 cazuri `pachet_os` (și în cele 3 S219, care o rescriu). Ca în predicție.
- **Linia de sosire:** text → pachet întreg doar cu crate-ul: 63 / 63 de fișiere identice la octet.

## Runda a treia, pasul 10: curățarea textului brut (scrisă ÎNAINTE de probă, 23 dec 2026 19:2x)
Ce rulez: `unelte/curata_date_ws.py --doar <sursa>` din `Adriancu91/cyberspace` (neschimbat), Python 3.12.3 + pyarrow
25.0.1 (versiunea din `requirements.txt`), într-un dosar de lucru gol, pe un `date/ws/brut/<sursa>/` făcut de mine din:
(a) primele articole din fișierul Wikipedia în română pe care l-a folosit Kronos (același SHA-256 `3caae45c…` ca în
`docs/DATE_surse.md`), (b) texte mici scrise de mine pentru cazurile rare (sedile, `\r\n`, caractere de control,
`<|endoftext|>` în text, litere în formă descompusă, „�”, codificare greșită, duplicate cu alte spații / litere mari,
texte prea scurte, greacă cu sigma finală, coreeană). Apoi crate-ul (`curatare`) pe aceleași texte.

**Pragul (nu se schimbă):** proba trece doar dacă `antrenare.txt` și `validare.txt` din crate au același SHA-256 ca
cele din unealtă și toate numărătorile din `info.json` sunt egale (în afară de `curatat`, ora rulării), pe toate cazurile.

Ce cred că iese:
- Identic la octet pe Wikipedia și pe textele mele. Cele mai mari riscuri, în ordine: (1) forma compusă NFC (scrisă de
  mine, cu tabele scoase din Python 3.12 = Unicode 15.0) — mai ales reordonarea semnelor diacritice și coreeana;
  (2) `str.lower()` din amprentă (sigma finală, „İ” → două caractere); (3) BLAKE2b cu ieșire de 8 octeți (scris de mine);
  (4) `strip()` / `split()` cu spațiile Unicode ale lui Python.
- Cred că pe primele articole Wikipedia nu apare niciun duplicat și cel mult 1–2 texte merg în validare; de aceea pun și
  texte făcute anume să cadă în validare.
- Ce NU portez în pasul ăsta (rămâne la inventar): citirea fișierelor parquet / zip, regulile pentru The Stack
  (`cod_fisiere`) și perechile OPUS; ora din `info.json`.

## Rezultatul pasului 10 (scris după probă, 19:3x)
- `antrenare.txt`, `validare.txt` și `info.json` (fără `curatat`, luat din fișierul unealtei) **identice la octet**, din
  prima rulare, pe `wikipedia_ro` (155 de texte) și `cod_instruct` (8 rânduri). Ca în predicție; niciunul din cele 4
  riscuri nu s-a văzut.
- Diferit de predicție: din primele 15 articole Wikipedia (lungi) nu intra niciunul scurt; am schimbat **intrarea**
  (articolele de cel mult 6.000 de octeți, ca să fie mai multe texte), nu pragul. Validare: 2 texte (unul ales de mine și un articol
  Wikipedia; al doilea text ales de mine n-a căzut în validare, probabil pentru că amprenta mea de alegere nu înlocuia sedilele).
- Ca să mă asigur că testul chiar prinde greșeli, am stricat de două ori codul, pe rând (blocarea la compunere `<` → `<=`;
  sigma finală scoasă): testele au căzut de fiecare dată, apoi am pus codul la loc.

---
# PREDICTIE — runda a patra (nota centrului 19:50), veriga 4 și veriga 5 (scrisă ÎNAINTE de cod și de probe, 23 dec 2026 20:1x)

## Veriga 4: textul cu numere (`unelte/numere_ws.py` `text_numere`)
Ce rulez: `text_numere(octeti, samanta)` din `Adriancu91/cyberspace` (neschimbat, commit `7bad548`), Python 3.12.3, pe
procesor; apoi crate-ul (modulul nou `numere`) cu aceiași parametri. Cazurile: octeti = 1, 1.000, 100.000, 10.000.000
cu sămânța 0, câteva alte semințe (1, 7, 2^40 + 3) și **cazul real: 260.000.000 de octeți, sămânța 0** (cât scrie
`scrie_numere`, fișierul `date/ws/curat/numere/antrenare.txt`, prin `write_text(..., newline="\n")`).

**Pragul (nu se schimbă):** proba trece doar dacă SHA-256 al textului din crate (UTF-8) = cel din Python, pe toate cazurile.

Ce cred că iese: **identic la octet** pe toate cazurile, inclusiv cel de 260 MB. Riscurile, în ordine:
(1) `choices(functii, greutati)`: Python face sumele cumulate în virgulă mobilă (0,30 + 0,14 + …) și caută cu `bisect`
    pe `random() * total`; dacă greșesc o margine (`bisect_right`) sau `random()` (53 de biți din două cuvinte),
    textul se desparte devreme; (2) ordinea în care Python cere numerele la întâmplare în f-șiruri și în expresiile
    `x if r.random() < 0.5 else y` (condiția întâi); (3) `sample(NUME, 4)` (drumul „listă”) și `sample(range(1000), k)`
    (drumul „mulțime”); (4) calendarul (`date(1900,1,1) + timedelta`, ziua săptămânii) și `f"{n:,}"`;
    (5) `str.capitalize()` (litera „ș” din „șase”). Cred că pe cazul de 260 MB nu apare nimic care să nu apară deja la 10 MB.

## Veriga 5: amestecul (`unelte/pregateste_amestec_ws.py` `scrie_amestecul`)
Ce rulez: `scrie_amestecul` neschimbat, într-un dosar de lucru gol (căile lui sunt relative), cu surse mici scrise de
mine în locul celor reale (aceleași nume de fișiere; textele cu `<|endoftext|>\n` între ele, unele fără `\n` la capăt,
una lipsă, una mai mică decât partea ei) și cu fișierul de numere adevărat de 260 MB (din veriga 4). Apoi crate-ul.

**Pragul (nu se schimbă):** `antrenare.txt` și `info.json` din crate au același SHA-256 ca cele din unealtă, pe toate cazurile.

Ce cred că iese: identic la octet. Riscurile: `round(x, 4)` al lui Python și `repr` în `info.json` (`indent=1`,
`ensure_ascii=False`); `inceputul` (căutarea cu `rfind(..., 0, octeti)`: despărțitorul trebuie să *înceapă* înainte de
`octeti`, nu să se termine); `total` e număr real (`mărime / 0,45`), iar `int(total × parte × parte_sursă)` cu ordinea
înmulțirilor de la stânga la dreapta. Pe Windows `info.json` ar avea `\r\n` (`write_text` fără `newline=`); aici, pe
Linux, are `\n` — notez, nu e o diferență a crate-ului.

## Rezultatul verigilor 4 și 5 (scris după probă, 20:1x)
- **Veriga 4 (numerele):** textul din crate **identic la octet** cu `text_numere` pe toate cele 10 cazuri, din prima
  rulare, **inclusiv cazul real de 260.001.094 octeți** (sămânța 0, SHA-256 `263097d3…`). Ca în predicție; niciunul din
  cele 5 riscuri nu s-a văzut. Am stricat codul de două ori, pe rând (ziua săptămânii cu o zi decalată; par / impar
  inversat): testul a căzut de fiecare dată, apoi codul a fost pus la loc.
- **Veriga 5 (amestecul):** `antrenare.txt` și `info.json` **identice la octet** pe cele 3 cazuri, din prima rulare;
  `inceputul` identic pe toate cele 1.861 de tăieturi ale celor 3 texte mici; `round(x, 4)` identic pe 3.012 valori.
  Fișierul de numere scris de unealtă (`scrie_numere`) are aceeași sumă ca în veriga 4. Stricări de probă: marginea
  lui `rfind` (potrivirea doar să înceapă înainte de limită) și `int` → rotunjire: testul a căzut de fiecare dată.
- **O greșeală în predicția mea (nu în cod):** am scris că despărțitorul trebuie doar să *înceapă* înainte de `octeti`.
  E invers: `rfind(ac, 0, octeti)` caută în felia `[0, octeti)`, deci potrivirea trebuie să se *termine* până la
  `octeti`. Codul îl scrisesem după unealtă (corect); proba a arătat-o, iar varianta din predicție e chiar stricarea
  care pică testul. Pragul n-a fost schimbat.

## Veriga 3 (TinyStories) — notă de cinste
Predicția pentru veriga 3 **n-am scris-o înainte** de probă (greșeala mea față de REGULI §3: predicția de la 20:1x
acoperea doar verigile 4 și 5). Pragul a fost cel de la celelalte verigi și nu s-a schimbat: `antrenare.txt`,
`validare.txt` și `info.json` din crate identice la octet cu ale unealtei, pe toate cazurile. Rezultatul: identice pe
cele 3 cazuri (cu `validare_din` ca în configurarea reală; cu bucată de validare; cu decalaje și `fara_povestile_din`),
plus `_povesti_intregi` pe 5.001 de lungimi și eroarea „nu are destule povești” în aceeași situație. Două încercări
ale probei au căzut **în Python** (eroarea unealtei, intrarea mea alesă prost: totul era deja în setul „bucata”); am
schimbat intrarea, nu pragul, și am păstrat situația ca test de eroare. Stricări de probă (ultima bucată păstrată;
`read_text` fără traducerea rândurilor): testul a căzut de fiecare dată.

## Veriga 2, restul: perechile OPUS și codul din The Stack (scrisă ÎNAINTE de cod și de probă, 23 dec 2026 20:2x)
Ce rulez: `unelte/curata_date_ws.py --doar tatoeba_en_ro europarl_en_ro cod_stack` (neschimbat, commit `7bad548`),
Python 3.12.3 + pyarrow 25.0.1, într-un dosar de lucru gol, pe: arhive `.zip` OPUS făcute de mine (rânduri `.en` / `.ro`
de umplutură, cu octeți greșiți, `\r\n`, rânduri goale, rapoarte de lungime la margine, număr diferit de rânduri) și
fișiere de cod The Stack făcute de mine (JSON pe rând în `cod_stack_smol`, parquet în `cod_stack_dedup`: licențe
permise / nepermise / lipsă, prea mici / prea mari, rânduri lungi, „generated by” / „AUTO-GENERATED” / „ı” turcesc,
puține litere, duplicate, `\r\n`, `<|endoftext|>`, conținut care nu e text). Apoi crate-ul, pe aceleași rânduri.

**Pragul (nu se schimbă):** `antrenare.txt`, `validare.txt`, `cod_stack_atribuiri.jsonl` și `info.json` (fără
`curatat`) din crate identice la octet cu ale unealtei, pe toate cele 3 surse.

Ce cred că iese: identic. Riscurile, în ordine: (1) `isalnum()` al lui Python (cifrele „numerice” din alte scripturi,
ex. ideogramele chinezești pentru numere) — crate-ul are deja tabelul din runda 1; (2) `decode("utf-8", "replace")`:
câte „�” pune Python pentru o secvență greșită (cred că la fel ca Rust: câte unul pentru fiecare „subparte maximală”);
(3) `GENERAT` cu `re.IGNORECASE` — am măsurat în Python 3.12 că doar „i” mai prinde două litere („İ”, „ı”); (4) ordinea
cheilor în `aruncate_cod` (ordinea primei apariții, după ce `citite` e scos) și `json.dumps` fără `indent` (`", "`,
`": "`) în atribuiri; (5) parquet / JSON pe rând nu le citește crate-ul: îi dau rândurile gata scoase.

## Rezultatul restului verigii 2 (scris după probă, 20:3x)
- `antrenare.txt`, `validare.txt`, `info.json` (fără `curatat`) și `cod_stack_atribuiri.jsonl` **identice la octet**, din
  prima rulare, pe `tatoeba_en_ro` (272 de perechi citite), `europarl_en_ro` (două arhive, 488) și `cod_stack` (429 de
  fișiere: JSON pe rând + parquet, toate cele 5 motive de aruncare); `decode("utf-8", "replace")` identic pe 3.000 de
  șiruri greșite. Ca în predicție; niciunul din cele 5 riscuri nu s-a văzut.
- **O slăbiciune a probei mele, prinsă de o stricare:** `isalnum` scris doar pe ASCII **trecea** testul (intrările mele
  n-aveau niciun fișier în care literele din afara ASCII să decidă pragul de 25 %). Am adăugat două intrări (diacritice
  românești printre semne; semnele vocalice devanagari, pe care Python nu le numără, dar `is_alphanumeric` din Rust da),
  am rulat din nou unealta Python și testul: acum ambele stricări (doar ASCII; `is_alphanumeric` din Rust) pică testul.
  Pragul n-a fost schimbat. Celelalte stricări (fără „İ”/„ı” în căutarea `GENERAT`; margini nestricte la raport) au
  picat de la început.

## Veriga 6 (antrenarea tokenizerului): contează ordinea din `set`? (scrisă ÎNAINTE de măsurare, 20:2x)
Ce rulez: `antreneaza_din_frecvente` din `module/tokenizer_bpe.py` (neschimbată, importată) și o **copie** a ei, în
dosarul de lucru, în care singura schimbare e `for i in sorted(unde.pop(pereche, set()))` (ordinea crescătoare în locul
ordinii lui `set`), pe 200 de tabele mici de frecvențe la întâmplare (bucăți din litere puține, ca să apară multe
perechi), (a) cu numere reale ca în `numara_amestecul` (`n × greutate`, greutăți ca `parte / octeti × 1e9`), (b) cu
numere întregi. Compar listele de lipiri.

Ce cred că iese: (b) întregi: **0 / 200** diferențe (sumele de întregi nu depind de ordine). (a) reale: **câteva**
tabele din 200 (cred 1–20) cu lipiri diferite, pentru că rotunjirea sumelor depinde de ordine și o egalitate exactă
sau o comparație strânsă se poate răsturna. Dacă (a) iese 0 / 200, nu dovedește că ordinea nu contează, doar că n-am
prins-o; atunci portez cu ordinea lui `set` refăcută oricum.

## Rezultatul măsurării pentru veriga 6 (scris după, 20:3x)
- Reale: **14 / 200** tabele au alte lipiri doar pentru că `unde.pop(pereche)` e parcurs în altă ordine; întregi: **0 / 200**.
  Ca în predicție (intervalul meu era 1–20).
- Concluzie: antrenarea tokenizerului (`antreneaza_din_frecvente` cu frecvențele reale din `numara_amestecul`) **depinde de
  ordinea internă a `set`-urilor din CPython** (nu e promisă de limbaj și se poate schimba între versiuni). Nu o portez
  orbește: ar însemna să copiez un comportament intern, nu o regulă. Ce ar trebui schimbat la Kronos ca un tokenizer nou
  să se poată reface fără Python: parcurgerea în ordine fixă (`sorted(...)`) **sau** frecvențe întregi (ex. rotunjite)
  — LANT-DATE.md, Î14. Tokenizerul W2 de azi e oricum un fișier fix (SHA-256 `2fcb9937…`): lanțul nu are nevoie să-l refacă.

## Veriga 7 (amestecul → simboluri, numele fișierului din cache) (scrisă ÎNAINTE de cod și de probă, 20:3x)
Ce rulez: din `unelte/pregateste_amestec_ws.py` (neschimbat) `bucati_intre_texte`, `_porneste` + `_codifica` (simbolurile
int16 ale fiecărei bucăți, ce face `simboluri_in_paralel` fără PyTorch), cu tokenizerul W2 din `mic_f32.kgr`; din
`module/model_continuu.py` funcțiile `amprenta` și `cale_simboluri`, executate din textul fișierului (modulul cere PyTorch
la import). Intrarea: amestecul „complet” din veriga 5 (scris de unealtă), același cu `\r\n` în loc de `\n` (cum e pe
Windows) și un text cu litere de mai mulți octeți lângă tăieturi; tăieturile la 8.000.000 de caractere (cea reală) și
la mărimi mici (ca să fie multe bucăți). Apoi crate-ul (`read_text`, `bucati_intre_texte` pe caractere, tokenizerul,
SHA-1 scris de noi).

**Pragul (nu se schimbă):** octeții int16 ai simbolurilor (toate bucățile, cap la cap) și numele `simboluri_<16 cifre>.pt`
identice cu ale unealtei, pe toate cazurile; plus aceleași lungimi ale bucăților.

Ce cred că iese: identic. Riscurile: (1) indicii lui `str.find` sunt în caractere, nu în octeți — dacă greșesc
conversia, tăieturile se mută; (2) SHA-1 scris de mine (îl verific întâi pe vectorii clasici, cu `hashlib`);
(3) `read_text` și `\r` singur. Cred că simbolurile pe bucăți ies egale cu cele ale textului întreg (despărțitorul e
simbol special) — o verific separat, în Python.

## Rezultatul verigii 7 (scris după probă, 20:4x)
- Simbolurile (int16, toate bucățile cap la cap), lungimile bucăților și numele din cache **identice** cu ale unealtei, pe
  cele 4 cazuri × 4 mărimi de tăiere (8.000.000, 997, 50, 1) + textul întreg; SHA-1 identic cu `hashlib` pe cei 5
  vectori. Ca în predicție. Și: simbolurile pe bucăți = simbolurile textului întreg în toate cele 16 situații (măsurat în
  Python), iar cu `\r\n` (Windows) simbolurile și numele din cache sunt aceleași ca cu `\n` (`read_text` le face la fel).
- Două greșeli ale mele, niciuna în crate: (1) primul test Rust al SHA-1 citea greșit rândul șirului gol (două spații la
  rând); am reparat **citirea testului**, nu pragul; (2) scriptul de probă importa `proba/valori_tokenizer.py`, care la
  import își rulează tot programul și și-a rescris fișierul de aur — identic (verificat cu `git status`); am copiat în
  script doar funcția mică de citire și am rulat din nou proba: același rezultat.
- Stricări de probă (indicele în octeți în loc de caractere; o constantă SHA-1): testul a căzut de fiecare dată.

## Veriga 9 (harta surselor W2) (scrisă ÎNAINTE de cod și de probă, 20:3x)
Ce rulez: `construieste` din `unelte/harta_surse_w2.py` (neschimbat, importat), Python 3.12.3 + numpy 2.5.2, cu
`radacina` = un dosar de lucru în care pun: amestecul „complet” din veriga 5 (și varianta lui cu `\r\n`, cum e pe
Windows), `info.json` al lui, bucățile int16 + `index.json` scrise de crate (veriga 8, dovedită în runda 2) din
simbolurile amestecului (veriga 7), tokenizerul din `mic_f32.kgr` ca fișier JSON și fișierele surselor. Plus un caz în
care harta trebuie să pice (un `\r` singur). Apoi crate-ul.

**Pragul (nu se schimbă):** JSON-ul întreg al hărții (`json.dumps(indent=1, ensure_ascii=False)`, fără `secunde`, pe care
`construieste` nu-l pune) identic la octet, pe toate cazurile, inclusiv cel care pică.

Ce cred că iese: identic. Riscurile: (1) `sum()` pe numere reale în Python 3.12 e adunare compensată (Neumaier, măsurat:
`sum([0.1]*10) == 1.0`), deci `suma_partilor` cere același algoritm; (2) `repr` al rapoartelor (`parte_reala`,
`parte_octeti`); (3) `inceput_fisier` citește `2·200 + 2` caractere fără traducere și abia apoi traduce;
`text_din_amestec` decodează `200·8 + 8` octeți cu „replace” (o literă tăiată la capăt dă „�”, dar se taie la 200);
(4) cheile care apar doar uneori (`inceput_sursa`, `inceput_amestec` doar la început greșit; `simboluri`, `parte_*` doar cu
granițe exacte) și `toate_sursele_in_grupe` care lipsește când granițele nu sunt exacte.

## Rezultatul verigii 9 (scris după probă, 20:5x)
- JSON-ul hărții **identic la octet** cu al unealtei pe 5 cazuri (Linux și Windows trec; `\r` singur, graniță în mijlocul
  unui simbol și sursă rescrisă după amestec pică, ca la unealtă), tot W2-ul în miniatură refăcut doar cu crate-ul
  (amestec, simboluri, bucăți); `sum()` compensat identic pe 2.000 de liste. Ca în predicție.
- Diferit de așteptarea mea, **la intrare** (nu la crate): prima rulare a probei a dat `toate_ok = false` chiar pe Linux,
  pentru că sursele mele erau prea mici (unele aveau sub 200 de caractere în amestec, deci verificarea începutului vedea
  deja sursa următoare). Am mărit sursele, nu am schimbat pragul. E și o constatare: harta pică dacă o sursă intră cu
  mai puțin de 200 de caractere în amestec (FORMAT.md §21).
- **O slăbiciune a probei, prinsă de o stricare:** scoaterea cheii `inceput_amestec` trecea testul (niciun caz n-avea un
  început greșit pe o graniță găsită); am adăugat cazul „sursă rescrisă după amestec”, apoi stricarea a picat. Cealaltă
  stricare (adunarea simplă în loc de cea compensată) a picat de la început.

## Runda a cincea — motorul de expresii regulate (`rex`), înainte de C2 (scrisă ÎNAINTE de cod și de probă, 21:0x)
De ce: C2–C3 (`conversatie_chat.py` și cele 6 unelte pe care le importă) au ~240 de tipare `re`; fără un motor care dă
exact ce dă `re` din Python 3.12, nicio verigă de conversație nu poate fi identică la octet. Inventarul (`proba/inventar_re.py`,
citit cu `ast` și cu analizorul lui Python) arată subsetul: litere, `.`, clase (cu intervale, negare, `\d \s \w \S`),
`^ $ \b`, alternări, grupuri cu și fără captură (și cu nume), repetări lacome și leneșe, privirile înainte / înapoi
(pozitive și negative), steagurile `I`, `S`, `M`. Fără trimiteri înapoi, fără grupuri atomice.
Ce rulez: `proba/valori_rex.py` (doar biblioteca standard a lui Python 3.12.3) pe fiecare tipar din inventar (cele scrise
întregi + cele compilate la nivel de modul, inclusiv cele dinamice), peste un set de texte: articolele Wikipedia din
`tests/aur/curatare/wikipedia_ro` (CC BY-SA 3.0 + GFDL, deja în hub), primul paragraf și propozițiile lor, plus cazuri rare
scrise de noi. Pentru fiecare pereche (tipar, text): toate potrivirile `finditer` cu intervalele tuturor grupurilor,
`match`, `fullmatch`, `sub` cu `[\g<0>]` (și `<\1>` când are grupuri), `split`. Suma SHA-256 pe tipar.

**Pragul (nu se schimbă):** sumele identice pe toate tiparele care se pot analiza; un tipar pe care motorul îl refuză
contează ca „diferit”. Cel puțin jumătate din tipare trebuie să aibă măcar o potrivire în texte (altfel proba e prea slabă).
Ce cred că iese: identic pe aproape toate; riscurile, în ordine: (1) `IGNORECASE` cu literele care au mai multe forme
(tabelul de excepții al lui Python, `ı`, `ſ`, `K`), (2) potrivirile goale în `finditer` / `sub` / `split` (regula
„must_advance” din 3.7), (3) repetările unui grup care poate fi gol, (4) `\b` și `\B` pe textul gol, `$` înaintea
ultimului `\n`. Dacă ies diferențe, le scriu aici întâi și abia apoi repar motorul (nu pragul).

### Prima rulare (21:1x) și stricările de probă
- Prima rulare: **176 / 176 identice** (ca în predicție). Apoi stricările (motorul stricat intenționat, pe rând):
  lacom → leneș la `{m,n}` a picat (1 tipar), `\w` = `isalpha` în loc de `isalnum` a picat (14 tipare); dar **patru
  stricări au trecut**: `$` fără regula „înaintea ultimului `\n`”, fără regula „must_advance”, fără tabelul de excepții
  `IGNORECASE`, `\b` adevărat pe textul gol. Deci proba era prea slabă exact la riscurile (1), (2), (4) din predicție.
- Repararea (la intrări, nu la prag): fiecare paragraf intră și cu `\n` la capăt și cu litere mari; texte rare noi cu
  `ı ſ K`; plus un set de tipare de stres scrise de noi (`proba/valori_rex.py`, `STRES`) pentru potrivirile goale,
  repetările grupurilor goale, `$`, `\b`/`\B`, `IGNORECASE`, privirile. Pragul rămâne: toate sumele identice, iar
  fiecare stricare de mai sus trebuie să pice.

### Rezultatul (scris după probă, 21:2x)
- Cu proba întărită (835 de texte, 176 + 40 de tipare): prima rulare a dat **2 diferite**, amândouă din tiparele de stres,
  exact riscul (3): `(a*)*b` și `(\s*)+$`. Motorul meu respingea trecerea goală prin corpul repetării; `_sre` o primește
  și abia apoi oprește repetarea (grupul ia intervalul gol). Am reparat motorul (instrucțiunea `Progres` sare la ieșire),
  nu pragul → **216 / 216 identice**. Niciun tipar real al lui Kronos n-a fost diferit, nici înainte, nici după.
- Stricările, după întărire: `$` fără `\n` final (6 diferite), fără „must_advance” (bucla nu se mai termină: `finditer`
  pe o potrivire goală rămâne pe loc; testul nu trece), fără excepțiile `IGNORECASE` (3), `\b` adevărat pe textul gol (1),
  trecerea goală respinsă ca înainte (2), privirea negativă tratată ca pozitivă (6); din prima rundă: lacom → leneș (1),
  `\w` = `isalpha` (14). Toate 8 pică.
- Timpul: proba durează ~17 s optimizată, ~110 s fără; am pus `[profile.test] opt-level = 2` în `Cargo.toml`, ca
  `cargo test` întreg să rămână sub un minut (35 s aici).

## Runda a șasea — C2, prima bucată: `pereche_din` (filtrul articolelor), scrisă ÎNAINTE de cod și de probă (22:1x)
Ce portez: din `unelte/conversatie_wikipedia.py` (Kronos `09d1022`, fișierul neschimbat față de `8414767`):
`articole`, `curata_inceputul`, `pereche_din`, `propozitie_rupta`, `are_lista`, `numeral_fara_de`, `greseala_de_tipar`,
`oamenii_dupa_prenume`, în `pachet_kronos::wiki`, pe motorul `rex`.
Ce rulez: `proba/valori_wiki.py` (Python 3.12, doar biblioteca standard) importă unealta Kronos **neschimbată** și scrie,
rând cu rând, ce dă fiecare funcție pe: (a) articolele din `tests/aur/curatare/wikipedia_ro/antrenare.txt` (prin
`articole`); (b) aceleași articole, cu fiecare paragraf pus pe rând primul (text scris de oameni, multe începuturi noi);
(c) fiecare propoziție a lor ca articol de un paragraf; (d) ~50 de articole scrise de noi pentru ramurile rare (oameni cu
„(n. …)”, ani, meserii, naționalități, „fiul / fiica”, locuri cu „din / în”, liste, numerale, acordul, propoziții rupte,
cuvinte lipite, prescurtări, „ǎ”, paranteze lungi / una în alta, semne interzise, cifre din alte alfabete, „İ”).
Plus `greseala_de_tipar` cu numărătorile cuvintelor din aceleași texte (trei perechi raport / maxim) și
`oamenii_dupa_prenume` pe toți candidații (minim 1, 2, 3).

**Pragul (nu se schimbă):** fiecare rând identic (și suma SHA-256 a întregului fișier). Ca proba să nu fie prea slabă:
cel puțin 30 de intrări dau o pereche, fiecare fel („om”, „loc”, „ce”) apare de cel puțin 3 ori, cel puțin o pereche e
schimbată de `oamenii_dupa_prenume`; iar 5 stricări de probă ale crate-ului trebuie să pice toate: (1) `corp` tăiat din
textul fără `strip()` (adică fără decalajul lui Python), (2) `isupper` = doar categoria Lu, (3) prioritatea `or` / `and`
din `numeral_fara_de` schimbată, (4) fără `rstrip(".!?")` la prescurtare, (5) `x[0].lower()` cu litera mică simplă în
loc de `lower()`. Dacă acoperirea nu ajunge, întăresc intrările, nu pragul.
Ce cred că iese: identic pe toate după cel mult o reparație; riscurile, în ordine: (1) decalajul `articol[len(paragraf):]`
(paragraful vine din `articol.strip()`, dar se taie din `articol`, care începe cu `\n`); (2) `isupper` pe litere în afara
ASCII (tabel nou scos din Python); (3) `int()` pe cifre din alte alfabete și numere foarte mari; (4) `split()` al lui
Python (spațiile `\x1c–\x1f`); (5) stricarea (2) și (5) ar putea trece (textele românești au puține litere ciudate) —
atunci adaug intrări cu ele.

### Rezultatul (scris după probă, 22:1x)
- Prima rulare: **6.521 / 6.521 de rânduri identice** (fără nicio reparație; riscurile (1)–(4) n-au dat diferențe).
  Acoperirea a trecut pragul: 131 de perechi (95 „ce”, 26 „om”, 10 „loc”), 1 schimbare din `oamenii_dupa_prenume`.
- Stricările: (2) `isupper` = doar Lu **pică** (2 rânduri), (3) prioritatea `or` / `and` **pică** (13 rânduri);
  **trei au trecut**: (1) decalajul `corp`, (4) fără `rstrip`, (5) litera mică simplă.
  - (1): proba era prea slabă (niciun articol nu avea mai multe rânduri goale la început). Întărită la intrări: 2 articole
    scrise de noi care încep cu 7 rânduri goale și se termină în „… fagul” / „… Fagul ” → acum (1) **pică** (5 rânduri).
    După întărire: **6.525 / 6.525 identice**, SHA-256 `79cfa213…`; 133 de perechi (97 / 26 / 10).
  - (4) și (5) **nu pot pica**, cu nicio intrare: sunt reguli fără efect în unealtă (FORMAT.md §23; drumul urmărit de
    două ori). Predicția mea că toate 5 pică a fost greșită aici; pragul rămâne cum a fost scris, iar rezultatul e
    notat așa: 3 / 5 stricări pică, 2 / 5 sunt echivalente cu codul corect.

## Runda a șasea, a doua bucată — `normalizat`, `bucati`, `text_din` (scrisă ÎNAINTE de cod și de probă, 22:2x)
Ce portez: `normalizat` și `bucati` (`unelte/genereaza_conversatie.py`: `lower()`, NFKD, fără semnele combinante, doar
`[a-z0-9 ]`), `cheie_subiect` (= `normalizat`), `text_din` și testul `_STRAINE` (`unelte/conversatie_text.py`), adică
filtrul pe articol din `conversatie_chat.candidati` fără mulțimile de bucăți interzise / folosite și fără ortografie
(cer fișiere care nu sunt în Git). Ideea: după `[^a-z0-9 ]` → spațiu, NFKD contează doar prin ce litere ASCII lasă,
deci un tabel caracter → bucata rămasă (scos din Python) ajunge; ordinea canonică a semnelor nu mai contează, pentru că
semnele combinante ies toate.
Ce rulez: `proba/valori_wiki2.py`: (a) `normalizat(chr(c))` pentru **fiecare** punct de cod (în afară de jumătățile de
pereche), (b) `normalizat`, `bucati` (n = 8 și 3), `text_din`, `_STRAINE.search` și filtrul pe articol pe aceleași 4.081
de articole ca la prima bucată, plus șiruri cu litere combinate pe mai multe caractere („a” + U+0301 + U+0326, „İ”,
ligaturi, cifre încercuite, Hangul).
**Pragul:** toate rândurile identice. Stricări care trebuie să pice: (1) NFC în loc de NFKD (ligaturile, `²`),
(2) semnele combinante înlocuite cu spațiu în loc să iasă, (3) `lower()` după NFKD în loc de înainte (`İ`, `Ⅷ`).
Ce cred că iese: identic din prima; riscul principal: un caracter a cărui formă mică are mai multe caractere care se
descompun diferit decât caracterul luat singur (tabelul e pe caracterul de după `lower()`, deci ar trebui să fie bine).

### Rezultatul celei de-a doua bucăți (scris după probă, 22:2x)
- Prima rulare: **identic** pe toate (suma pe fiecare punct de cod, 24 de șiruri rare, 4.081 de articole). 24 de articole
  trec filtrul pe articol (cel puțin 20, cum scrisesem în test înainte de rulare).
- Stricările: (1) fără descompunerile de compatibilitate (tabelul ASCII gol) **pică**, (2) semnele combinante → spațiu
  **pică**; (3) `lower()` după NFKD nu se poate face în crate fără alt tabel, așa că am măsurat-o direct în Python pe
  unealta Kronos: 492 de puncte de cod dau alt rezultat (de ex. U+1D2C `ᴬ`), deci rândul „u” al probei o prinde.
  Predicția („identic din prima”) a ieșit; toate 3 stricările pică.

## Runda a șasea, a treia bucată — filtrul de ortografie (`unelte/ortografie_ro.py`), scrisă ÎNAINTE de cod și de probă (22:2x)
Ce portez: `construieste` (lista cuvintelor din textele curățate, citite pe bucăți de `bucata` caractere, ca unealta —
deci și cu cuvintele tăiate la marginea unei bucăți), scrierea listei (`sorted`, `cuvânt\tn`), `citeste_lista`
(`splitlines`, `partition`, `int(n or 1)`), `Cunoscute` (formele fără diacritice de 20 de ori mai rare ies),
`citeste_exceptii`, `necunoscute`. Lista reală (`date/conversatie/cuvinte_ro.txt`) nu e în Git, dar se face
determinist din Wikipedia + Wikisource curățate, pe care crate-ul le face deja (veriga 2).
Ce rulez: `proba/valori_ortografie.py`: listele din articolele hub-ului + un text scris de noi (`sursa_ortografie.txt`:
„și”/„si”, „mănâncă”/„mananca”, cratime, nume proprii), cu (bucata, minim) = (64 Mi, 3), (997, 1), (50, 2); suma
fișierului listei și a mulțimii „fără diacritice greșit”; `necunoscute` pe cele 2.441 de propoziții și pe începutul
celor 4.081 de articole, cu excepții scrise de noi.
**Pragul:** toate rândurile identice; stricări care trebuie să pice: (1) fără tăierea pe bucăți (citire întreagă) la
bucata 50, (2) raportul 20 comparat cu `>` în loc de `>=`, (3) numele proprii nesărite.
Ce cred că iese: identic din prima; riscuri: `splitlines` (separatorii Unicode), ordinea `sorted`, cuvintele tăiate.

### Rezultatul celei de-a treia bucăți (scris după probă, 22:2x)
- Prima rulare: **6.531 / 6.531 de rânduri identice** (predicția a ieșit). Stricările: fără bucăți 2 rânduri diferite,
  `>` în loc de `>=` 1 rând (lista rară: „si” 1 față de „și” 20), numele proprii nesărite 3.144 — toate 3 pică.

## Runda a șaptea — faptele C2 și perechile cu `Random(1126)`, scrisă ÎNAINTE de cod și de probă (23:2x)
Ce portez (din `unelte/conversatie_chat.py`, `conversatie_text.py`, `conversatie_tipuri.py`, `romana_raspunsuri.py`,
Kronos `09d1022`): `norm`, `contine`, `substantiv`, `scurtata`, `valoare_cheie`, `intrebari_din_text`, `extrage` (12 tipuri;
„personaj” nu, `fapte_din` îl sare), `fapte_din`, apoi `alege_deoparte` (`Random(126)`), `perechi_fapte`, `perechi_sociale`,
`perechi_dialog`, `scoate_scurgeri` / `verifica_scurgeri`, `shuffle` și scrierea `perechi.jsonl` (pasul `perechi`, fără
`secunde`). **Nu** portez `construieste_examen` (ar face întrebări de examen: legea lui Kronos) și nici bucățile
interzise (Î15, nota centrului 22:34).
Ce rulez: `proba/valori_fapte.py`: candidați în forma lui `candidati.jsonl` făcuți din cele 127 de articole din hub
(perechea fiecărui articol × fiecare paragraf × cele trei feluri „om / loc / ce”) + candidați scriși de noi, câte unul
sau doi pe fiecare tipar; `fapte_din` pe fiecare (o sumă pe rând) și pasul `perechi` întreg pe toată lista, cu
„deoparte” ales de `alege_deoparte` și cu un examen de formă (doar `text_sursa` = texte Wikipedia din candidați și o
întrebare socială a generatorului, „parte b”), ca să lucreze și ramurile `scoate_scurgeri`; plus examenul gol.
**Pragul:** fiecare rând identic (fapte_din) și `perechi.jsonl` identic la octet (ambele examene); stricări care trebuie să
pice: (1) `norm` fără lipirea miilor, (2) `shuffle` cu alt sens al buclei, (3) `perechi_dialog` cu `fel = k % 2`,
(4) `NFKD` fără descompunerile de compatibilitate (doar cele canonice).
Ce cred că iese: identic după cel mult două reparații (risc: `islower`/`upper` Unicode, `_unic` cu mulțimea de grupuri,
`_in_propozitie_despre_x` cu `split` care dă și grupuri, ordinea cheilor JSON).

### Rezultatul rundei a șaptea (scris după probă, 23:1x)
- Prima rulare: **2.430 / 2.430 de rânduri identice**, cu `perechi.jsonl` și `perechi_info.json` identice la octet pe
  toate trei variantele (1.530, 1.500, 2.497 de perechi). Predicția spunea „după cel mult două reparații”: a ieșit mai
  bine, din prima. Am adăugat, înainte de prima rulare a crate-ului, a treia variantă („fără titluri deoparte”), pentru
  că la prima rulare a lui Python `alege_deoparte` scotea aproape toate subiectele (pool-ul are dubluri) și rămâneau doar
  119 fapte; pragul nu s-a schimbat.
- Stricările: (1) `norm` fără mii 22 de rânduri diferite, (2) `shuffle` invers 3, (3) dialogul cu `k % 2` 3, (4) NFKD doar
  canonic (2.963 de intrări rămase din 6.775) 4 — **toate 4 pică**.
- Ce nu acoperă proba (notat): tipurile rare au puține fapte în date (`actori`, `canal`, `castigator`, `pictor` câte 1);
  tipul „personaj” nu e portat; examenul nu e portat.

## Runda a opta — C3 fără examene (generatoarele și amestecul `formulari4`), scrisă ÎNAINTE de cod și de probă (00:1x)
Nota centrului 23:39 (Î16): examenele din `docs/conversatie/` nu le ating. Ce portez din `unelte/conversatie_chat.py`
(Kronos `c9c3aa4`), cu tot ce vine din examene dat **ca intrare** (mulțimi gata făcute): `formulare_fara_numere`,
`_unice`, `formulari_calcule_s124` / `_s127`, `sociale_s124`, filtrul `scoate_sabloane_examen` (cu formele de scos date),
`interzise_s127`, `numere_calcul`, `perechi_calcule_s124` și `perechi_sociale_s124` cu `Random(1131)`, filtrele de scurgeri
(`scurgeri_formulari`, `indici_scurgeri_calcule`, `indici_bucati_s127`) pe mulțimi date, `are_nu_scrie`, verificarea 2/3,
`randuri_amestec_s129` (r2 × 3 + chat × 5 + calcule × 4), `shuffle` și scrierea celor trei fișiere
(`perechi_calcule.jsonl`, `perechi_sociale.jsonl`, `antrenare.jsonl`). **Nu** portez: `antrenare_info.json` (cere sumele
examenelor și numărarea simbolurilor), `interzise` / `interzise_examen` / `FORMULARI_NOI` / `EXAMEN_SOCIAL` (sunt ale examenelor).
Ce rulez: `proba/valori_formulari.py` cheamă funcțiile Kronos neschimbate; în locul examenelor pune un **filtru de probă
făcut din ieșirile generatorului însuși** (câteva șabloane, întrebări sociale, perechi de numere și perechi generate), nu
din examene; `unelte.examen_calcule` și `EXAMEN_SOCIAL` sunt înlocuite în memorie cu liste goale / de probă, ca să nu fie
citite. Intrările s116 și r2: din pasul `perechi` al rundei a șaptea (Kronos, pe candidații scriși de noi) + rânduri r2 de formă.
**Pragul:** listele de șabloane identice (sumă pe fiecare operație / intenție) și cele trei fișiere identice la octet pe
3 variante (fără filtru; cu filtrul de probă; altă sămânță). Stricări care trebuie să pice: (1) `_unice` după textul
brut, nu după formă; (2) `interzise_s127` fără perechile întoarse; (3) amestecul cu r2 × 2; (4) `numere_calcul` cu
plafonul ales după `k % 2`.
Ce cred că iese: identic după cel mult două reparații (riscuri: `str.splitlines` al lui Python pe r2, ordinea cheilor
`numere` / `id`, `q[0].upper()` pe litere românești, ordinea intențiilor sociale).

### Rezultatul rundei a opta (scris după probă, 00:2x)
- Prima rulare: **identic din prima** — cele 15 liste de șabloane, formele celor 12 texte și cele trei fișiere
  (`perechi_calcule.jsonl`, `perechi_sociale.jsonl`, `antrenare.jsonl`) identice la octet pe toate trei variantele
  (gol 20.620 de rânduri; filtrul de probă 20.538, scoase 8 / 3 / 10; `formulari3` 20.484, scoase 8 / 4 / 10; 17
  șabloane scoase). Predicția spunea „după cel mult două reparații”: a ieșit mai bine. Pragul nu s-a schimbat.
- Stricările: (1) `_unice` după textul brut (la S124) — pică testul listelor (pasul rămâne la fel, fiindcă S127 refiltrează
  după formă: notat); (2) fără perechile întoarse — pică 2 teste; (3) r2 × 2 — pică pasul; (4) plafonul după `k % 2` —
  pică pasul. **Toate 4 pică.**
- Ce nu acoperă proba (notat): examenele adevărate (proba aceea e a lui Kronos), `antrenare_info.json`, verificarea finală.

## Runda a noua (nota centrului 24 dec 07:30), partea 1 — `antrenare_info.json` al lui C3, scrisă ÎNAINTE de cod și de probă (08:2x)
Ce portez din `_pas_amestec_s129` (Kronos `9850665`): tot dicționarul `info` — `nota`, numărătorile, `pe_operatie`
(`Counter`, în ordinea primei apariții), fracțiile cu `round(x, 4)`, simbolurile (`numar_simboluri`: `intrebarea(q, text)`
+ `raspunsul(r)` codificate cu tokenizerul W2), `scoase_pentru_scurgeri`, **verificarea finală pe fișierul scris** (bucăți
de 6 / 8 din toate examenele, cele 4 numărători `scurgeri_calcule`, cele 4 `scurgeri_formulari`, „nu scrie în text”),
`exemple_random_<s>` (`Random(1311 / 1291).sample(calc, 20)`), sumele SHA-256 (antrenare + intrările: s116, r2 și cele
trei examene, ca octeți dați) și `secunde` (ceasul: dat din afară). Scrierea: `json.dumps(..., ensure_ascii=False, indent=1)`.
Proba: `proba/valori_formulari_info.py` rulează aceiași pași neschimbați, pe aceleași 3 variante ca în runda a opta
(gol, filtrul de probă, `formulari3`), și păstrează cele 3 fișiere `antrenare_info.json`.
**Pragul:** cele 3 fișiere identice la octet (cu `secunde` luat din fișierul Python, singurul câmp de ceas).
Stricări care trebuie să pice: (1) `round` făcut ca `(x × 10⁴).round() / 10⁴`; (2) `pe_operatie` în ordinea alfabetică;
(3) simbolurile din r2 fără `text` în față; (4) `sample` cu altă sămânță.
Ce cred că iese: identic după cel mult o reparație (riscuri: `round` pe egalități, ordinea cheilor, verificarea finală
cu b8 pe toate textele examenelor).

### Rezultatul părții 1 (scris după probă, 08:3x)
- **Identic din prima:** cele 3 `antrenare_info.json` (8.836 / 9.223 / 9.404 octeți) identice la octet; verificarea
  finală pe un fișier cu scurgeri (varianta „gol” față de filtrul de probă) dă aceleași 11 numărători ca unealta.
  Predicția spunea „după cel mult o reparație”: a ieșit mai bine. Pragul nu s-a schimbat.
- Stricările: (2) ordinea alfabetică — pică; (3) r2 fără `text` — pică; (4) altă sămânță — pică. **(1) `round` naiv NU
  pică**: pe cele 9 fracții ale probei rotunjirea naivă dă același număr (nicio fracție nu e lângă o egalitate). Rezultat
  negativ notat; `round_python` are proba lui în `tests/amestec.rs` (valori scoase din Python).
- C1 și C4: C1 citește examenele vechi și face un set „ascuns” (LANT-DATE §9, Î11), C4 nu e în Git (Î10): nu se pot porta
  fără examene / fără cod. Rămân la Kronos.

## Runda a noua, partea 2 — bucata nouă de Wikipedia (`pachet_kronos::wiki_nou`), scrisă ÎNAINTE de cod și de probă (09:0x)
Nu există o unealtă Kronos pentru asta, deci proba de aur e: aceeași regulă scrisă de două ori — o dată în crate, o dată
în Python (`proba/valori_wiki_nou.py`) **cu funcțiile Kronos neschimbate** pentru curățare (`normalizeaza`, `e_stricat`,
`amprenta` din `curata_date_ws.py`), pentru ferestrele de ferit (`amprente`, `coduri` din `scurgeri_examen.py`) și
pentru simboluri (`TokenizerBPE`). Regula (WIKI-NOU.md §3): pe rând, în ordinea arhivei: id în W2 → sar; titlu în W2 →
sar; titlu ținut deoparte → sar; curățare ca `wikipedia_ro` (prea scurt < 300, stricat, amprentă la fel ca un text W2,
dublură în bucată); o fereastră de 50 de litere comună cu textele de ferit → scos; validare = amprenta % 100 == 0.
Bucata: 3 fluxuri din arhiva de azi (1 dec 2026; 153 de articole: vechi, la granița W2, cele mai noi) + 7 cazuri scrise de
noi, cu un extractor simplu de wikitext (doar pentru probă). **Pragul:** `antrenare.txt`, `validare.txt` și
`manifest.json` identice la octet; numărul de simboluri al bucății = simbolurile fișierului întreg codificat o dată.
Stricări care trebuie să pice: (1) fără verificarea titlului în W2; (2) fereastra de 49; (3) amprenta W2 nefolosită;
(4) ferestrele fără `+1` la cod.
Ce cred că iese: identic după cel mult o reparație (riscuri: `texte_validare` cu `strip("\n")`, ordinea cheilor din
manifest, ferestrele pe texte sub 50 de litere).

### Rezultatul părții 2 (scris după probă, 08:2x)
- **Identic din prima:** `manifest.json` al programului `wiki_nou` identic la octet cu cel al regulii scrise în Python peste
  funcțiile Kronos (161 de articole, fiecare ramură atinsă cel puțin o dată, 59 + 1 texte scrise); simbolurile pe texte =
  fișierul întreg. Predicția spunea „după cel mult o reparație”: a ieșit mai bine. Pragul nu s-a schimbat.
- Stricările: (1) fără titlul W2 — pică; (2) fereastra de 49 — pică; (3) fără amprentele W2 — pică; (4) fără `+1` — **pică
  doar testul ferestrelor** (cel cu valorile uneltei Kronos), nu și programul: potrivirea textelor rămâne aceeași când
  ambele părți se schimbă la fel. Rezultat negativ notat; de aceea testul ferestrelor compară valorile Kronos.
- Partea 3 (fără prag, doar măsură): sămânța nouă → 0 ferestre la același indice; acoperirea comună a două nopți 0,439
  (teoria 0,437).

## Runda a zecea — bz2, XML, wikitext, capătul (scrisă ÎNAINTE de cod și de probe, 24 dec 09:10)
Totul e scris de noi, după descrieri publice ale formatelor; nicio unealtă Kronos nu face pașii aceștia, deci aurul vine
din uneltele obișnuite ale sistemului (`bzip2` 1.0.8, `xml.etree` din Python 3.12) sau din cazuri scrise de mână.
- **(2a) bz2** (`pachet_kronos::bz2`). **Prag:** ieșirea identică la octet cu `bzcat` pe toți vectorii: fișier gol, un
  octet, 255 / 256 / 1.000 de octeți la fel (capcanele RLE), text, octeți aleși la întâmplare, nivelurile 1 și 9, mai multe
  fluxuri lipite (ca arhiva multistream), cele 3 fluxuri Wikipedia ale probei; un octet stricat în date / în CRC trebuie
  refuzat. Ce cred că iese: identic după 1–2 reparații (riscuri: RUNA/RUNB, `origPtr`, sfârșitul de flux nealiniat).
- **(2b) XML** (`pachet_kronos::xml_wiki`). **Prag:** pe cele 3 fluxuri, aceleași pagini (titlu, ns, id, redirecționare,
  text) ca `xml.etree.ElementTree`, în aceeași ordine, + entitățile `&lt; &gt; &amp; &quot; &apos; &#NN; &#xNN;`. Ce cred:
  identic din prima sau după o reparație (riscul: `\r` și entitățile numerice).
- **(1) wikitext** (`pachet_kronos::wikitext`, reguli în `WIKITEXT.md`). **Prag:** cazurile scrise de mână (cel puțin 30)
  dau exact textul scris în test; pe cele 153 de articole: niciun rest de `{{`, `}}`, `[[`, `]]`, `<ref`, `{|`, `'''`,
  `__TOC__` în text; programul nu cade și nu buclează pe niciun articol din cele 3 fluxuri (cu cele vechi cu tot).
  **Măsura stilului** (fără prag, doar cifra): pe articolele din flux care sunt și în W2 (după id), câte rânduri nevide
  ale textului W2 se regăsesc întocmai în textul nostru; câte „aproape” (aceleași după scoaterea spațiilor și a
  semnelor); raportul lungimilor. Ce cred: întocmai ~75 % din rânduri (extractorul simplu de probă dădea 74 % pe
  paragrafe ≥ 80 de litere), aproape ~85 %; lungimea noastră 0,95–1,10 din a lor. Articolele editate după nov. 2023 trag
  cifra în jos oricum (nu e doar stilul).
- **(3) capătul** (`cargo run --release --bin wiki_nou -- --arhiva x.xml.bz2 …`). **Prag:** pe arhiva de probă (cele 3
  fluxuri lipite), `manifest.json` identic la octet cu cel scris de programul de azi pe `articole.jsonl` făcut din
  aceleași pagini desfăcute cu aceeași funcție (adică arhiva → bucată = pașii separați); stricare: alt `--sha256-sursa`
  trebuie să schimbe manifestul. Ce cred: identic din prima.

### Rezultatul rundei a zecea (scris după probe, 24 dec ~09:20)
- **(2a) bz2: identic din prima** — 14 vectori făcuți cu `bzip2` 1.0.8 (gol, un octet, 4 / 5 / 255 / 256 / 259 / 1.000 de
  octeți la fel, toți octeții, șiruri lungi, aleator la nivelul 1, text la nivelurile 1 și 9, trei fluxuri lipite) + cele
  2 fluxuri Wikipedia din hub (+ al treilea, la cerere): ieșirea identică la octet cu `bzcat`; CRC stricat → `CrcBloc(0)`,
  4 octeți stricați în date → eroare toți 4, tăiată → `Scurt`, coadă după flux → `Coada`. Predicția spunea „după 1–2
  reparații”: a ieșit mai bine.
- **(2b) XML: identic din prima** — 271 de pagini (100 + 100 + 71) cu aceleași id, ns, redirecționare, text (suma) și
  titlu ca `xml.etree.ElementTree`, citite pe bucăți de 997 de octeți, 64 KiB și dintr-o dată; cazul cu toate entitățile
  și `\r\n` dă aceleași valori ca Python.
- **(1) wikitext:** cele 36 de cazuri trec (2 așteptări ale mele reparate la recitire, înainte de rulare; 1 la prima
  rulare — tot o așteptare a mea, regula 12; o regulă reparată înainte de rulare: `{{{…}}}`); pe toate cele 153 de articole
  niciun rest de semne, nicio cădere. **Stilul față de W2: 83,8 % din rânduri întocmai** (predicția: ~75 %), 89,0 % aproape
  (predicția ~85 %), lungimea 1,055 (în intervalul prezis). Prima variantă a regulilor dădea 80,5 %; regulile 5, 8 și 12
  le-am schimbat după ce am văzut forma W2 (categoriile, spațiile titlurilor): scris în WIKITEXT.md §3, cu ambele cifre.
- **(3) capătul: identic din prima** — `wiki_nou --arhiva` dă manifestul, `antrenare.txt`, `validare.txt` identice la octet
  cu pașii separați. Stricarea: o sumă greșită **oprește programul** (predicția spunea „schimbă manifestul”; am ales să
  oprească, fiindcă o arhivă greșită nu trebuie să ajungă în bucată) — pică, cum trebuie.
- `cargo test`: 84 verzi + 2 la cerere (erau 74 + 1).

## Runda a unsprezecea (nota centrului 24 dec 09:34) — scris ÎNAINTE de probe, 24 dec (după ceas: începutul sesiunii, 10:04–10:10)
- **(1) `reordoneaza` + `verifica`** (unealta Kronos `unelte/pachet_os_a2.py`, `df6b791`), proba pe pachetele S219 mici
  din `tests/aur/pachet_intreg/pachete/` (făcute de unealta Kronos), cu mai multe praguri / semințe, fără start, cu start
  KGR1 bun (scris cu `exporta_greutati.scrie`) și cu starturi greșite (altă formă, un NaN, un tensor Q8_0, prag 0 / N).
  **Prag:** toate fișierele dosarului nou (`ferestre.bin`, `index.json`, `FORMAT.md`, `reteta.json`, `SHA256SUMS`,
  `start_f32.kgr`) identice la octet cu ale uneltei; refuzurile în aceleași cazuri; `verifica` dă același `ok` și aceleași
  probleme pe pachetul bun și pe 5 stricări (fereastră schimbată, două ferestre schimbate între ele în coadă, sămânță
  greșită, `index.json` schimbat, cheie în plus în rețetă). Ce cred: ferestrele, indexul, FORMAT.md identice din prima
  (sunt copii și permutarea cu `shuffle`, deja dovedit); `reteta.json` poate cere o reparație (ordinea cheilor, calea
  relativă `_rel`); raportul întreg al lui `verifica` (cu `round(x, 4)` din Python) identic după cel mult 2 reparații.

### Rezultatul (1), scris după probă, 24 dec
- **Identic din prima, tot:** 8 / 8 dosare (toate fișierele, inclusiv `reteta.json` cu `start` / `ordine` / `sha256` și
  calea relativă), 7 / 7 refuzuri cu același mesaj, 13 / 13 rapoarte `verifica` la octet, 2.871 / 2.871 `round`. Predicția
  aștepta 1–2 reparații la rețetă și la `round`: n-a fost nevoie. Proba de control: cu sămânța mutată cu 1 sau un spațiu în
  textul `ordine`, 4 din cele 6 teste pică.
- Neașteptat (al uneltei, nu al nostru): pe pachetele mici `verifica` spune `ok: false` chiar pe pachetul bun, fiindcă
  pragul ±0,5 puncte pe grupă e prea strâns pentru câteva sute de ferestre. Pe pachetul adevărat (4 milioane) nu contează.

- **(2) `discutii`** — scris ÎNAINTE de rulare, 24 dec. Intrarea: 5 fluxuri din arhiva `rowiki-20261201`
  (paginile Oracol (cea curentă), Oracol/Arhivă/2015, 2022, 2024 și Cafenea/Arhivă/2023/ianuarie). **Prag (fixat acum):**
  (a) în ieșire nu rămâne nicio dată de semnătură, nicio legătură spre utilizator și niciun nume din semnăturile paginii
  scris lipit de semnătură (căutat automat: toate numele culese din semnături, căutate ca text în ieșire; se raportează
  câte replici conțin un nume — mențiunile scrise simplu în text, de om, nu pot fi scoase sigur); (b) 30 de fire citite
  cu ochii față de wikitext: împărțirea în întrebare / răspunsuri corectă la cel puțin 27; (c) nicio replică goală, niciun
  șablon `{{`/`}}` rămas. Ce cred: (a) 0 date, 0 legături; numele simple rămase în ~3–8 % din replici (oamenii se adresează
  pe nume: „@X” fără legătură, „Domnule X”); (b) 26–29 din 30 corecte (greșelile: replici nesemnate lipite de următoarea
  cu aceeași adâncime, `{{od}}`); numărătoarea: ~150–300 de fire, ~3 replici pe fir.

### Rezultatul (2), scris după probă, 24 dec
- **(a)** 0 date de semnătură, 0 legături spre utilizatori, 0 replici goale — cum prevăzusem; **numele simple rămase: 0,2 %**
  din texte (1 din 556), sub predicția de 3–8 %, dar **doar după reparații**: prima variantă lăsa nume în 25 de texte
  (4,4 %, în predicție). Am înlocuit numele scrise simplu cu `[utilizator]` (regula 9), ceea ce predicția nu avea.
- **(b)** la prima citire **27 / 30** (în intervalul 26–29), după reparații 30 / 30; pe 7 fire noi, citite după reparații,
  5 / 7 la prima citire, apoi 7 / 7 (DISCUTII.md §4). Greșelile au fost de felul prevăzut (completări nesemnate) plus
  două neprevăzute (blocurile de cod, zona scrisă de un șablon).
- Numărătoarea: 86 de fire (sub intervalul 150–300 pe care îl ghicisem: pagina curentă Oracol e doar antet și o pagină are
  puține fire), ~5,5 răspunsuri pe fir (prevăzusem ~3).

- **(3) Î14 în Rust** — scris ÎNAINTE de rularea testului Rust, 24 dec. 280 de tabele mici (200 gpt2, 40 ws, 40
  cod; `proba/valori_bpe.py`, `random.Random(1411)`), fiecare cu frecvențe reale și întregi. **Prag:** lipirile crate-ului
  identice (suma SHA-256 a listei) cu ale lui Kronos pe toate cele 560: varianta (a) față de funcția Kronos cu
  `sorted(…)`, varianta (b) față de funcția Kronos neschimbată. Ce cred: 560 / 560, cel mult o reparație (ordinea în coadă
  la egalitate sau compararea exactă a numerelor reale). Python a arătat deja: pe 13 din 280 de tabele reale, funcția
  neschimbată dă alte lipiri decât cea cu `sorted` (ordinea `set`-ului), pe 0 din 280 de tabele întregi.

### Rezultatul (3), scris după probă, 24 dec
- **560 / 560 identice din prima** (280 de tabele × reale / întregi): varianta (a) = funcția Kronos cu `sorted`, varianta (b)
  = funcția Kronos neschimbată. Testul meu scris de mână (lipirile fixe și un tabel de două bucăți) a picat întâi din
  două așteptări greșite ale mele (22 de lipiri fixe ale spațiilor, nu 21; a treia lipire), verificate apoi în Python.

## Runda a douăsprezecea (nota centrului 24 dec 11:16) — scrisă ÎNAINTE de probe, 24 dec ~12:08

- **(1a) `numara_pachet` față de unealta Kronos** (`unelte/a2_memoria_numarata.py`, funcția `numara`, S229). Intrarea: pachetele
  mici făcute cu unealta lui în rundele trecute (`tests/aur/pachet_intreg/pachete/s219_10`, … pe șirurile lor din `bucati/`),
  toate ferestrele „văzute”, aceeași lungime a ferestrei (context + K) și aceeași margine (pozițiile p < 13 ale șirului nu se
  numără la S229). Cerem lui `numara` **toate** contextele care apar, ca să numere tot. **Prag (fixat acum):** fiecare număr —
  unigramele (vederi pe simbol), totalul fiecărui context, fiecare pereche, la k = 1 … 4 — identic cu al lui Kronos, pe
  toate pachetele; nicio pereche în plus sau lipsă. Ce cred: identic, cel mult o reparație (marginea ferestrei: `s ≤ p − k`
  față de `s < p − k`).
- **(1b) Feliile unite = numărarea în memorie.** Aceleași pachete, numărate (i) dintr-o bucată, de un cod scris separat și
  simplu (fereastră cu fereastră, într-un `BTreeMap`) și (ii) pe felii de 1, 7, 64, 500 de poziții și o felie întreagă,
  unite cu `numarari::uneste` (crate-ul lui e25-memoria). **Prag:** fișierul `MEMNUMv2` identic la octet în toate cazurile,
  deschis apoi de `Tabel2::deschide_verificat`. Ce cred: identic din prima (unirea e a lor și e deja probată pe șir simplu).
- **(1c) Timpul și discul pe o bucată adevărată.** Text Wikipedia RO adevărat (fluxuri din arhiva publică), simbolizat cu
  tokenizerul W2, ~5–10 milioane de simboluri, ferestre de 516 (context 512 + K 4) trase uniform cât să dea ~1,07 vederi pe
  simbol (raportul pachetului S225: 1,45 / 1,35 miliarde). Ce cred: ~1 µs pe poziție (numărare + sortare + scriere, pe un
  fir); feliile pe disc ≈ 25–30 de octeți pe poziție (la k = 1 aproape nimic, la k = 4 aproape fiecare poziție e o pereche
  nouă în felie); memoria ≈ 20 de octeți pe poziția feliei. Socoteala pentru 1,35 miliarde: **25–50 GB de felii**, 25–60 de
  minute pe un fir. Asta e doar partea mea (feliile); unirea și tabelul tăiat sunt ale lui e25-memoria.
- **(2)** `RULARE-TUF.md` nu are probă cu cifre; îl verific rulând fiecare comandă din el pe bucata mică de aici.

### Rezultatul (1), scris după probe, 24 dec
- **(1a)** identic din prima pe toate cele 6 pachete (unigramele, fiecare pereche, la k = 1 … 4; pe 4 împărțiri în felii). Fără reparații.
- **(1b)** identic la octet din prima (5 împărțiri în felii × 2 margini × 6 pachete, plus cu tăieri). Testul meu scris de mână
  (`ferestrele_repetate_…`) a picat întâi dintr-o socoteală greșită a mea (7 în loc de 4 la perechea (3, 0) → 1).
- **(1c)** `MASURA-NUMARA.md`: 0,48–0,57 µs pe poziție (prezisesem ~1), 19–26 octeți pe poziție pe disc (prezisesem 25–30),
  42 de octeți pe poziție RAM după o reparație (prezisesem ~20; prima variantă 59). Socoteala: 11–13 minute, 26–35 GB.

- **(2′) Lista id⇥titlu a W2 fără Python** — scrisă ÎNAINTE de probă, 24 dec 12:18. Pentru `RULARE-TUF.md` lipsește pe TUF
  `w2_id_titlu.tsv` (nota centrului către Laborator, 10:42: se face din setul public). Până acum îl scoteam cu pyarrow. Scriu
  un cititor parquet al nostru (`pachet_kronos::parquet`: metadatele Thrift „compact”, paginile de dicționar și de date v1,
  nivelurile de definiție RLE / bit-packed, dezarhivarea Snappy), doar cât trebuie pentru coloanele text `id` și `title`, și
  programul `w2_id_titlu`. **Prag:** pe cele două fișiere publice `wikimedia/wikipedia` `20231101.ro` (SHA-256 `3caae45c…`,
  `c8ee8de1…`), fișierul ieșit identic la octet cu cel scos de pyarrow: 442.389 de rânduri, 11.801.874 de octeți, SHA-256
  `e8d226b4e32cd75b5eb7c3995b5593cfb08c6f3baaa158f7260ee5f43325e31c`; plus Snappy față de vectori publici scriși de mine.
  Ce cred: identic după 1–3 reparații (tipurile câmpurilor Thrift, lungimea prefixată a nivelurilor, copiile Snappy care se
  suprapun).

### Rezultatul (2′), scris după probă, 24 dec
- **Identic la octet din prima** pe cele două fișiere W2 (442.389 de rânduri, 11.801.874 de octeți, `e8d226b4…`, 2,5 s), fără
  nicio reparație a cititorului (prezisesem 1–3). Pe fișierele mici: toate identice. Singura greșeală: un vector Snappy scris de
  mână de mine (eticheta literalului: 0x08 înseamnă 3 octeți, nu 2) — reparat în test.

- **(3) „Câtă conversație adevărată e”** (`--bin masura_fire`) — scrisă ÎNAINTE de rulare, 24 dec 12:25. Pe proba de 5 fluxuri a
  lui `discutii` (86 de fire, 470 de răspunsuri; DISCUTII.md §4). Fără prag (sunt cifre pentru Kronos); ce cred: ~65–75 % din
  fire au cel puțin un răspuns de peste 20 de cuvinte al altcuiva (~55–65 de fire), ~45–50 dintre ele până în 2022; mediana unui
  răspuns ~25–35 de cuvinte, p90 ~100; întrebarea: mediana ~40 de cuvinte. Proba programului: un `fire.jsonl` de 4 fire scris
  de mine, cu numerele socotite de mână.

### Rezultatul (3), scris după rulare, 24 dec
- 60 din 86 de fire (70 %) cu un răspuns de peste 20 de cuvinte (prezisesem 55–65), 47 până în 2022 (45–50); mediana unui
  răspuns 30 de cuvinte (25–35), p90 124 (~100, ceva mai mult); mediana unei întrebări 30 (prezisesem ~40: întrebările sunt
  mai scurte decât credeam). Proba de mână (4 fire): toate numerele cum le socotisem.

## Runda a treisprezecea (nota centrului 24 dec 12:57) — scrisă ÎNAINTE de cod și de cifre, 24 dec 13:15
- **(1) `numara_pachet --taiat <regula>`: tabelul tăiat `MEMNUMv2` direct din pachet, fără felii.** Cum: o trecere de
  pregătire (unigramele și câte intrări are fiecare „ultim simbol al contextului”), apoi șirul împărțit pe **intervale ale
  ultimului simbol din context** (cel mai nou), cât să încapă într-un buget de RAM dat; pentru fiecare interval, o trecere
  peste șir care adună doar perechile lui, le sortează, le adună și le taie. Contextul, părintele lui și toți copiii lui au
  același ultim simbol, deci tăierea „văzut o dată” (care cere totalul din tot pachetul) și tabloul `fii` se fac complet într-un
  interval. Tablourile ies în ordine, pe disc, și se lipesc la sfârșit, cu SHA-256 socotit din mers.
  **Prag (test):** pe pachetele mici ale probelor (cele 6 ale uneltei Kronos + șiruri scrise de mine), fișierul identic la
  octet cu `numarari::uneste(felii, taieri)` pentru tăierile `-`, `s3`, `t`, `s3,t`, `s2,t`, `p8`, `s3,p8,t`, cu și fără
  margine, cu 1 interval și cu multe. Ce cred: identic după 0–2 reparații (cel mai probabil la `fii` sau la nivelurile goale).
- **(1′) Măsura pe cei 14.150.711 simboluri** (aceeași bucată ca MASURA-NUMARA.md, 15.204.972 de vederi), tăierea `s3,t`
  (a34 + b) și `s2,t` (a234 + b). Ce cred: **6,5–8,5 octeți pe vedere** la `s3,t` și **5–6,5** la `s2,t` (V = 16.384 are mai
  multe contexte decât SIM-T cu 4.096); timpul **0,5–1 µs pe vedere** (sortarea domină; plus o trecere peste șir pe interval);
  RAM de vârf ≈ bugetul + ~50 MB (nu tabelul: tabelul iese pe disc); discul ≈ de 2 ori tabelul în timpul lipirii, apoi
  tabelul. Același fișier la octet cu 1 interval și cu 8+ intervale, și cu unirea feliilor din runda 12.
- **Socoteala pentru 1,45 miliarde de vederi (SOCOTIT, nu măsurat):** tabelul `s3,t` ~3–8 octeți pe vedere → 4–12 GB pe disc;
  15–35 de minute pe un fir cu un buget de 2 GB (~40 de treceri peste șir); fără cele 26–35 GB de felii.

### Rezultatul (1) / (1′), scris după probe, 24 dec 13:20
- **Identic la octet din prima** (fără nicio reparație; prezisesem 0–2): 6 pachete ale uneltei Kronos × 2 margini × 9 tăieri ×
  4 bugete, plus 3 șiruri sintetice × K 1–4 × 2 margini × 9 tăieri × 3 bugete, plus programul pe disc. O stricare făcută
  înadins (ordinea la egalitate din `primele`) pică în ambele probe: testul vede.
- **Octeții:** `s3,t` 7,36 pe vedere (în 6,5–8,5 ✓); `s2,t` 7,04 (prezisesem 5–6,5 ✗: la V = 16.384, `s2` scoate doar 285 de mii
  de contexte de lungime 2, pentru că cele mai lungi văzute o dată le scotea deja `s3`).
- **Timpul:** 0,19–0,32 µs pe vedere (prezisesem 0,5–1: mai repede). **RAM:** bugetul + ~60 MB ✓. **Discul:** 1,11 × tabelul
  (prezisesem ~2 × la lipire: mai puțin, pentru că fiecare tablou temporar se șterge imediat ce e copiat).

- **(2) `verifica_noapte`** — **fără predicție scrisă înainte** (greșeala mea: am scris codul și am rulat întâi vectorii, apoi
  am văzut că lipsea rândul de aici). Nu are prag numeric; ce s-a întâmplat: pe pachetele vechi ale probelor două reguli de-ale
  mele au fost greșite și le-am reparat după ce le-am văzut: (a) `pe_grupe` nu numără ferestrele uniforme (grupa 255), deci
  suma e a ferestrelor cu grupă, nu a tuturor; (b) numărul de parametri la 12 × 768 l-am socotit întâi greșit de mână
  (98.021.328 în loc de 98.032.128); testul l-a prins. Celelalte reguli au trecut neschimbate pe toate pachetele uneltei.

- **(3) Veriga C4 (`unelte/s217_conversatie_pas.py curata`, Kronos `7f95261`, acum în Git: Î10)** — scrisă ÎNAINTE de port și
  de probă, 24 dec 13:45. Port în crate (`pachet_kronos::c4`): scoaterea înregistrărilor (copie identică / aceeași întrebare și
  răspuns / subșir din cele 1.500 ținute deoparte; bucăți de 6 cuvinte comune cu cele trei examene și cu întrebările R1; texte
  din sursele excluse; „qwen”), cu memoria pe cheie a uneltei, căutarea pe text, apoi simbolurile (fiecare text unic o dată,
  `int16`). Examenele, R1, cele 1.500 și sursele excluse sunt **intrări date din afară** (fișierele lui Kronos, ca la C3).
  **Proba:** unealta neschimbată, rulată aici pe o intrare mică făcută de mine din ieșirea C3 a probei (șabloanele uneltei, nu
  text scris de mine): 1.500 de rânduri „ținute deoparte” luate din sursă (unele schimbate ca să atingă fiecare motiv),
  „examene” și „R1” făcute din bucăți ale altor înregistrări, o sursă exclusă. **Prag:** aceleași numărători pe motiv, aceleași
  păstrate (și unice, și pe fel, în aceeași ordine), aceeași căutare pe text, **același șir de simboluri** (SHA-256 `int16` LE)
  și același număr de `<|endoftext|>`. Ce cred: identic după 1–2 reparații (ordinea lui `most_common` la egalitate; `strip`
  și `lower` pe rândul JSON brut la „qwen”).

### Rezultatul (3) C4, scris după probă, 24 dec 13:40
- **Identic din prima**, fără nicio reparație (prezisesem 1–2): toate cele 9 motive cu aceleași numere și în aceeași ordine,
  păstratele și `most_common`, căutarea, același șir de 371.168 de simboluri (`4447dbcb…`); varianta „oprit” la fel (cod 1).

- **(3′) Tipul „personaj” al lui `extrage`** (`unelte/conversatie_tipuri.py`, rândurile 306–313, Kronos `7f95261`) — scrisă
  ÎNAINTE de port și de probă, 24 dec 13:52. Singurul tip din `GENERATOR` lăsat neportat (C2 îl sare; îl folosește
  `construieste_antrenare`, partea C1). Port: tiparele `_ROL_FILM`, `_ROL_CUNOSCUT` și tăierea cuvintelor mici de la capătul
  titlului, ca date din unealtă (`proba/tabel_fapte.py`), logica scrisă de noi; răspunsul cu `y` (titlul) și `c`.
  **Proba:** `extrage("personaj", text, x, "om", verb)` al uneltei neschimbate pe primele 2.000 de litere ale celor 9.271 de
  articole Wikipedia ale măsurii (și pe aceleași cu `tip_subiect` ≠ „om”); în hub doar articolele cu rezultat + 150 fără.
  **Prag:** același rezultat (None sau aceleași cheie / răspuns / fel / y / c) pe toate. Ce cred: ~20–60 de articole cu
  rezultat; identic după 0–1 reparații (grupul 2 sau 3 al titlului, `strip` / „not in x”).

### Rezultatul (3′) „personaj”, scris după probă, 24 dec 13:45
- Pe cele 9.271 de articole prevăzute au ieșit **doar 2** cazuri cu rezultat (prezisesem 20–60 ✗). Ca proba să aibă ce prinde am
  mărit intrarea (nu pragul): încă 100 MB din aceeași arhivă publică → 65.875 de articole, 30 cu rezultat (24 „film”, 6 „cunoscut”).
- **Identic din prima** pe toate cele 180 de cazuri (prezisesem 0–1 reparații).

## Runda a paisprezecea (nota centrului 24 dec 14:40)
- **(1) `aduna_pachet`** — scrisă ÎNAINTE de cod și de probe, 24 dec 15:12. Unealta: `aduna_pachet <vechi> <nou> <iesire>
  [--minute M] [--forma LxE]`. Regula: `SHA256SUMS` din dosarul nou hotărăște ce intră; un fișier listat se ia din dosarul nou
  dacă e acolo, altfel din cel vechi; `SHA256SUMS`, `reteta.json` și `start_f32.kgr` trebuie să vină din cel nou (altfel s-ar
  lua pe tăcute startul vechi de 12 × 768); toate verificările lui `verifica_noapte` se fac **înainte** de a scrie ceva, pe
  dosarul „închipuit”; ieșirea e un dosar nou sau gol, fișierele scrise cu `create_new`, recitite și comparate, iar la capăt
  dosarul scris trece încă o dată prin `verifica_noapte`. **Prag:** pe perechile bune, cele 6 fișiere ale ieșirii identice la
  octet cu sursele lor (`cmp`) și cod 0; pe fiecare pereche stricată cod 1, refuzul așteptat și **nimic scris** (ieșirea nu
  există după refuz, iar dosarele vechi / nou au aceleași sume ca înainte). Ce cred: 10–14 perechi stricate, toate prinse
  după 1–2 reparații (cel mai probabil la mesaje sau la ieșirea care există deja și e goală).

### Rezultatul (1) `aduna_pachet`, scris după probă, 24 dec 15:28
- **16 perechi stricate** (prezisesem 10–14), toate refuzate cu rândul așteptat, cod 1, **nimic scris** (ieșirea nu există după refuz,
  dosarele vechi / nou cu aceleași sume) — **din prima, fără nicio reparație** (prezisesem 1–2). 3 perechi bune (ieșire nouă,
  ieșire goală, sume cu „ *” + `FORMAT.md` dat și de Kronos): cele 6 fișiere identice la octet cu pachetul întreg, cod 0.
- Găsit la o încercare de mână, nu de probe: același dosar dat și ca vechi, și ca nou ajungea la refuz doar prin lipsa startului;
  acum e un refuz al lui („sunt același dosar”), cu probă.

- **(2) Cititorul Parquet, ce lipsea** — scrisă ÎNAINTE de cod (DELTA, gzip, zstd) și de probe, 24 dec 15:50. Bucățile:
  DELTA_BINARY_PACKED + DELTA_LENGTH_BYTE_ARRAY + DELTA_BYTE_ARRAY scrise după „Encodings”; gzip (RFC 1952) peste Flate-ul
  lui e25-note (copiat, cu proveniența); zstd doar desfacerea, după RFC 8878. **Probe:** 15 fișiere parquet noi scrise de
  pyarrow 27.0.0 (`proba/valori_parquet_r14.py`: gzip ×3, DELTA ×3, zstd ×5, brotli, lz4) și 14 cadre zstd ale bibliotecii
  de referință (`proba/valori_zstd.py`, zstd 1.6.0: niveluri −5…22, fără mărime, cu sumă, RLE, aleator, flux pe blocuri, două
  cadre + unul de sărit), plus cadre stricate. **Prag:** fiecare coloană citită = ce scrie pyarrow (`asteptat_r14.tsv`), la
  octet; fiecare cadru zstd = originalul (mărime + SHA-256); BROTLI / LZ4 refuzate cu numele lor; cele stricate refuzate, fără
  panică. Ce cred: DELTA și gzip trec după 0–1 reparații; zstd după 3–6 reparații (cele mai probabile: ordinea fluxurilor
  Huffman, citirea FSE de la coadă, repetarea offseturilor când lungimea literală e 0, `Treeless`).

### Rezultatul (2) Parquet, scris după probe, 24 dec 15:24
- **Toate din prima, fără nicio reparație** (prezisesem 0–1 la DELTA / gzip și **3–6 la zstd** ✗ — prea pesimist): cele 11 fișiere
  pyarrow noi (gzip ×3, DELTA ×3, zstd ×5) × 3 coloane = rând cu rând ca `asteptat_r14.tsv`; BROTLI / LZ4 refuzate cu numele;
  cele 14 cadre zstd ale bibliotecii de referință = originalul (mărime + SHA-256); tăieturile → eroare, octeții schimbați → fără
  panică, iar la cadrele cu sumă niciun alt text primit; gzip la nivelurile 1 / 6 / 9, cu nume, 3 membri lipiți, CRC.
- **Ce nu prinde proba cu vectori mici** (măsurat cu `/tmp/…/acoperire.py`, nu în hub): literalele RLE într-un bloc comprimat nu
  apar în niciun vector; Huffman cu 1 flux, 4 fluxuri și „Treeless” apar. De aceea proba pe un fișier adevărat (mai jos).
- **Proba pe fișierul adevărat** (nu era în predicție, adăugată ca să acopere ce lipsește): FineWeb-2 `ron_Latn/000_00000.parquet`
  (ZSTD, 4,8 GB; doar coada + 4 grupuri de rânduri aduse): coloanele `text` (4.000 de valori, 16.710.956 octeți) și `url` —
  **aceeași sumă ca pyarrow** pe amândouă.

- **(3) `verifica_noapte` adus la zi după `e25-revizie-motor/VERIFICA-NOAPTE.md`** — **predicția n-am scris-o înainte** (am trecut
  direct de la cod la probe, ca la `verifica_noapte` în runda a treisprezecea; o scriu aici, după, ca să se vadă). Ce s-a
  întâmplat la prima rulare: pachetul bun al probelor (din `a2/jumatate`, făcut de unealta Kronos pe intrarea noastră din runda
  a doua) a fost **refuzat** de regula nouă „comanda citită ca OS-ul”: `--amestec en=0.4, wiki=…` are un spațiu, iar comanda
  lipită cu spații dă un cuvânt `wiki=…` pe care OS-ul nu-l știe. E un refuz adevărat (OS-ul l-ar fi refuzat la copiere), nu
  o greșeală a uneltei; în pachetul bun al probelor am scos spațiul, iar cazul cu spațiu a devenit o stricare a probei.
  Rulările adevărate ale lui Kronos (`plan/coada.md`, `docs/preinregistrari/`) au amestecul fără spații.

## Runda a cincisprezecea (nota centrului 24 dec 16:22), scrisă înainte de rulări, 24 dec ~17:12
(Orele din titlurile rundei acesteia sunt îndreptate după orele fișierelor și ale commit-urilor: la prima scriere le-am pus
estimate, greșit. Ordinea „predicție → rulare → rezultat” e cea adevărată.)
### (1) `categorii` + `raft`
- Proba mică (arhiva scrisă de mine, `tests/categorii.rs`): așteptările scrise în test înaintea rulării; cred că pică 1–3
  cazuri la prima rulare (adâncimea acoladelor în formate, `<onlyinclude>`), toate greșeli de cod, nu de așteptare.
- Arhiva întreagă rowiki 1 dec 2026 (859 MB, adusă aici, în afara hub-ului): **~550.000 de articole** (PLAN: 551.002);
  fără nicio categorie scrisă: **2–5 %**; după categoriile puse de formate: **1–3 %** rămân fără nimic. Categoriile din
  formate: le primesc **30–50 %** dintre articole (cioturile și casetele). Timpul: **3–6 minute**, memoria sub 2 GB.

### Rezultatul (1), scris după rulare, 24 dec ~17:17
- Proba mică: **1 caz picat din 5** la prima rulare (un format cu numele `X` luat drept cuvânt magic: regula „doar litere mari”
  era greșită; am pus lista publică a cuvintelor magice). În interval (1–3).
- Arhiva întreagă (MĂSURAT): **551.002** articole ✓; fără categorie scrisă **15.679 = 2,85 %** ✓ (2–5 %); fără nicio
  categorie nici după formate **9.076 = 1,65 %** ✓ (1–3 %); primesc categorii din formate **362.865 = 65,9 %** ✗ (prezisesem
  30–50 %: n-am știut că `{{Control de autoritate}}` e pe 220.079 de articole). Timp **158 s** ✗ (prezisesem 3–6 min: a mers mai repede); RAM **268 MB** ✓ (sub 2 GB).

### (2) `texte_vechi` (Wikisursă), scrisă înainte de rulare, 24 dec ~17:18
- Arhiva rowikisource 1 dec 2026: ~14.900 de pagini principale (măsurat cu `grep` la explorare: 14.863 fără redirecționări).
  Cred că se iau **60–75 %**; cele mai multe scoase: textele cu pagini scanate necorectate (5.499 din 10.065 pagini scanate
  au calitatea 1) și cuprinsurile. Textul luat: **80–150 MB**. Proba de 30 citită cu ochii: **≥ 27 curate**.

### Rezultatul (2), scris după rulare, 24 dec ~17:23
- Luate **12.689 din 14.863 = 85 %** ✗ (prezisesem 60–75 %: textele cu pagini scanate necorectate sunt doar 430; cele mai
  multe pagini necorectate nu sunt cerute de niciun text). Text luat: **138,9 MB** ✓ la margine (80–150). Scoase, mai ales:
  **848 de texte ale autorilor încă sub drepturi** (pagina `Autor:` are `{{Copyvio|an}}`; regulă adăugată după ce am văzut
  paginile, înainte de cifra finală), 520 de cuprinsuri, 430 cu pagini necorectate, 317 prea scurte.
- Proba de 30 citită cu ochii (sămânța 1524, înainte de regula drepturilor; toate 30 au rămas luate și după): **26 curate**
  ✗ (prezisesem ≥ 27): 1 în franceză, 3 cu rânduri rupte în mijlocul frazei (textul copiat rând cu rând din carte). Două
  aveau semne de scanare (`¬`, cratima moale): regula 6 le scoate acum; după ea, cele două sunt curate (recitite).

### (3) proverbe și dicționar, scrisă înainte de rulare, 24 dec ~17:24
- Proverbe (rowikiquote 1 dec 2026, 24 de pagini în categoria „Proverbe”): „Proverbe românești” **1.100–1.400** de
  proverbe; toate paginile **1.800–2.500**; cu explicație în paranteză: **30–50 %** dintre cele românești.
- Dicționar (rowiktionary 1 dec 2026): 98.215 pagini cu secțiune română (măsurat la explorare). Cu cel puțin o definiție
  scrisă (nu de formă): **50.000–65.000**; definiții scrise **85.000–100.000**; exemple **4.000–6.000**; definiții de formă
  scoase **30.000–40.000**. Intrări cu „DEX” la referințe: **cel puțin jumătate** (le-am văzut des la explorare).

### Rezultatul (3), scris după rulare, 24 dec ~17:30
- Teste: toate din prima (4 / 4).
- Proverbe: „Proverbe românești” **1.145** ✓ (1.100–1.400); toate paginile **1.894** ✓ (1.800–2.500); cu explicație
  **501 / 1.145 = 43,8 %** ✓ (30–50 %). Proba de 30 citită: 30 curate.
- Dicționar: luate **72.879** ✗ (prezisesem 50.000–65.000: mai multe intrări au măcar o definiție scrisă); definiții scrise
  **110.773** ✗ (85.000–100.000); exemple **5.918** ✓; de formă scoase **34.079** ✓; cu „DEX” la referințe **63.550 din
  98.215** ✓ (cel puțin jumătate) — 81 % din cele luate. Proba de 30 citită: 30 cu definiții scrise, 1 cu un rest `[copac]`.

## Runda a șaisprezecea (nota centrului 24 dec 18:01) — scrisă înainte de orice rulare, 24 dec 18:2x

### (1) `anonimizeaza`, înainte de probă
- Testele pe fire inventate (adresări, vocative, pomeniri în frază, „lui X”, grupuri „X și Y”, cazuri cu semnul `NUME`):
  la prima rulare **1–3 cazuri picate** (din regulile mele, nu din date).
- Pe cele 5 fluxuri (86 de fire): pomenirile de nume prinse (legături, șabloane de mențiune, nume scrise simplu) **100–250**;
  din ele, **≥ 85 %** puse în frază fără urmă (adresare scoasă, vocativ scos, „interlocutorul”), restul cu semnul `NUME`;
  fire cu semnul `NUME`: **≤ 10 %**. Căutarea automată a numelor (toate numele din legăturile paginilor): **0 sau 1 text**
  cu nume rămas (cel știut din runda a unsprezecea: oameni fără legătură în pagină — programul nu-i poate vedea).
  Niciun `[utilizator]` rămas în ieșire.

### (2) `discutii --spatiu 1`
- Nicio măsurare posibilă acum (arhiva cu discuțiile articolelor se ia doar în 1–6 ianuarie; `RETETA.md` §1). Doar teste pe
  pagini inventate, câte unul pe fiecare regulă din `RETETA.md` §3: la prima rulare **0–2 picate**. Predicția pe arhivă
  rămâne cea din `RETETA.md` §5 (a bibliotecii), nu o schimb.

### (3) `texte_vechi` cu regula celor 70 de ani (anul 2026: intră dacă moartea + 70 < 2026)
- Anul morții autorului se poate afla (din categoriile „Decese în …” ale paginii `Autor:`, puse de sit din datele lui) pentru
  **75–90 %** din cele 12.689 de texte luate. Tabelul: **intră 60–75 %**, **nu intră 3–10 %** (pe lângă cele 848 scoase deja
  pentru `Copyvio`), **neclar 20–35 %** (fără autor cu pagină, fără an, traduceri cu traducător fără an).
- Traducerile fără traducător scris (pagina e în „Traduceri …” sau autorul e străin, iar `traducător` lipsește): **300–900**.
- Biblia (1.575 de pagini cu titlul „Biblia…”): toate „nu intră”.

### (4) `raft` cu `AFARA-automat`
- Test pe potrivirea mică: un articol cu „… create automat” și alte categorii cu raft → pe niciun raft. Pe arhiva întreagă
  (dacă o pot reface aici): **40.000–50.000** de articole cu `AFARA-automat` (CATEGORII.md §4 spunea ~45.000).

### Rezultatele rundei a șaisprezecea, scrise după rulări, 24 dec ~19:50
- (1) `anonimizeaza`: teste — la prima rulare 1 din 4 teste trecut, o frază picată din 27 ✓ (1–3). Pe 5 fluxuri: 128 de nume ✓,
  99 % scoase ✓, 1 fir cu `NUME` din 86 ✓, 1 text cu nume ✓, 0 `[utilizator]` ✓. Pe arhiva întreagă (fără predicție):
  18.672 scoase, 243 `[NUME]`, 168 / 9.269 fire cu `NUME`, 226 de texte din 53.327 mai au un nume (verificare separată);
  din citiri, cam 1 din 4–5 propoziții atinse nu e încă bună (ANONIM.md §4).
- (2) `discutii --spatiu 1`: 3 / 3 teste din prima ✓ (0–2 picate).
- (3) regula celor 70 de ani: anul morții 79 % ✓; intră 71,8 % ✓; nu intră 10,8 % ✗ (prag 10 %; Biblia 1982 = 1.203);
  neclar 17,4 % ✗ (sub 20 %); traduceri fără traducător 148 + 782 de autori străini = 930 ✗ (300–900); Biblia ✓.
- (4) `AFARA-automat`: 45.954 ✓ (40.000–50.000).

## Runda a șaptesprezecea (nota centrului 24 dec 20:40) — scrisă 24 dec 21:12, înaintea oricărei măsurări
Tabelele și valorile din șabloane pierdute la desfacere. Arhiva: `rowiki-20261201-pages-articles-multistream.xml.bz2`
(551.002 articole, după `categorii`). Definițiile le scriu în `TABELE-SABLOANE.md` §1 înainte de rulare.
### (1) Măsura pe arhiva întreagă, cu desfacerea de azi
- Articole cu cel puțin un tabel `{| … |}` scris în articol: **12–25 %**.
- Articole care rămân „schelet” (tabelul avea mai mult text decât tot restul, iar fără el rămân sub 300 de litere de text,
  fără categorii): **1–3 %** (cel puțin cele 137 de la Laborator).
- „Goluri”: un șablon pus în mijlocul unui rând de text (litere înainte și după, pe același rând). Articole cu cel puțin
  un gol: **25–45 %**. Primele 30 de șabloane după număr: cele mai multe dintre ele vor fi de limbă (`lang`), de unități
  (`convert`), de date, de numere (`formatnum`), de secol și de traduceri lipsă; cam **o treime** vor fi șabloane care
  oricum nu au text de afișat (note, „necesită citare”, steaguri).
### (2)–(3) După reparație
- Golurile (fără șabloanele fără text) scad cu **60–80 %**; ce rămâne e marcat.
- Testele scrise de mine pe articole inventate: la prima rulare **0–3 picate**.
- Proba pe 30 de articole adevărate (alese după o regulă scrisă înainte), citite de mine înainte / după: „după” e mai bun
  sau la fel la **cel puțin 27 / 30**, fără niciun articol mai rău decât înainte.
- Desfacerea de până acum (`desface`, forma W2) **nu se schimbă la niciun octet**: testele vechi rămân verzi.

### Rezultatele rundei a șaptesprezecea, scrise după rulări, 24 dec ~21:50
- (1) Articole cu tabel: **7,97 %** ✗ (12–25 %). Schelet înainte: **1,05 %** (5.775) ✓ (1–3 %). Articole cu gol: **62,2 %** ✗
  (25–45 %, mult mai multe). Primele 30: limbă / unități / date / numere / traduceri lipsă ✓, dar și multe valori din
  Wikidata, pe care nu le prevăzusem; fără text: 8 din 30 ≈ o treime ✓ (puțin sub).
- (2) Golurile cu text pierdut: **−67,7 %** ✓ (60–80 %). Teste: **3 din 10 picate** la prima rulare ✓ (0–3; plus încă una
  ieșită după reparare, tot o așteptare a mea). Proba de 30: **27 mai bune, 3 la fel, 0 mai rele** ✓. `desface` neschimbat: ✓
  (toate testele vechi verzi).

## Runda 18 (nota centrului 25 dec 00:56) — scrisă 25 dec 01:10, înaintea oricărei rulări
Aceeași arhivă (`rowiki-20261201-pages-articles-multistream.xml.bz2`, adusă din nou în sesiune). `tipare.txt` al
Laboratorului nu e în hub (stă pe TUF): numărătorul primește tiparele dintr-un fișier; aici îl rulez cu o listă scrisă de
mine din ce a descris Laboratorul în poștă (fără text de articol).
### (1) `verdicte_ramase`
- Pe toată arhiva, cu „vechi” = `desface` (forma W2) și „nou” = `desface --plin`: **exact 236.225 la octet aceleași**
  (551.002 − 314.777 schimbate din runda 17) și 314.777 schimbate; 0 lipsă.
### (2) Natura 2000 („suprafață de ,”)
- Cioturile SCI / SPA cu gaura, găsite de mine după aceeași regulă ca la Laborator: **22.000–26.000** (Laboratorul: 24.368
  pe `wiki-nou-rest`, care e doar o parte a arhivei; eu caut în toată).
- Gaura vine dintr-un șablon de unități / numere scris în articol (de aceea lipsește și valoarea, și unitatea): după
  `--plin`, **cel puțin 80 %** ies cu valoarea („suprafață de 1.234 ha”); restul cu `[…]`. Sunt **95–100 %** „schimbate”.
### (3) Restul golurilor din fraze (362.705 după `--plin`)
- Primele 10 pricini fac **≥ 70 %** din ele; cele mai multe sunt valori luate la afișare din Wikidata (Date înlănțuite,
  Date biografice, Este, Listă de la Wikidata, Introducere așezare). Se pot recupera sigur, fără să ghicim, **cel mult 3
  din cele 10**.
### (4) numărătorul „câte texte mai au goluri”, pe tiparele mele
- Textele cu cel puțin un tipar scad cu **≥ 60 %** de la `desface` la `desface --plin`.
### Rezultatele rundei 18, scrise după rulări, 25 dec ~01:40
- (1) Pe toată arhiva: **236.225 la octet aceleași** ✓ (exact), 314.608 schimbate + 169 la fel doar după curățare (nu le
  prevăzusem: 314.777 = 314.608 + 169); 0 lipsă ✓.
- (2) Cioturi cu gaura: **25.925** ✓ (22.000–26.000). Pricina: `{{dim|…|ha}}` scris în articol ✓; după `--plin` **100 %** cu
  valoarea ✓ (≥ 80 %); 100 % schimbate ✓. Nu prevăzusem cele 88 cu „()” (legătura `[[Cod:SCI:…]]`).
- (3) Primele 10 fac **64,1 %** ✗ (≥ 70 %); cele mai multe din Wikidata ✓; recuperabile sigur dintre cele 10: **1** (`#if:`) ✓
  (≤ 3).
- (4) Texte cu tipar: **118.135 → 3.178 (−97,3 %)** ✓ (≥ 60 %).

## Runda 18, partea a doua (nota centrului 25 dec 01:44) — scrisă 25 dec 02:15, înaintea oricărei rulări
Aceeași arhivă (`rowiki-20261201-…`), adusă din nou în sesiune; W2 = cele două parquet publice `20231101.ro`.
Proba: „vechi” = `desface` (forma de azi), „nou” = `desface --plin`, pe articolele care nu sunt în W2 (cam `wiki-nou-rest`).
### (1) `fraze_noi` — doar frazele noi / schimbate, cu o frază de context înainte și după
- Pe cele ~100.042 de texte schimbate: cuvintele de citit așa = **30–55 %** din cuvintele textelor întregi (economia:
  45–70 %). Cioturile Natura 2000 se citesc aproape întregi (fraza cu suprafața + coordonatele + contextul).
- Mediana frazelor noi sau schimbate pe text: **2–4**. Cele mai multe cuvinte de citit vin din rândurile de tabel noi.
- Testele scrise de mine: **0–2 picate** la prima rulare.
### (2) `proverbe --plin`
- Același număr de proverbe ca fără `--plin` (1.894, ±0); textul se schimbă la **sub 5 %** din proverbe; `[…]` rămași: **sub 50**.
- Fără `--plin` ieșirea rămâne la octet aceeași (testul vechi verde).
### (3) `proba_w2` — 40 de felii din textul W2 învățat (după curățarea `wikipedia_ro`)
- Felii de ~40.000 de cuvinte, texte întregi: **2.500–4.000 de felii** în tot W2; cele 40 trase cu `random.Random(sămânță).sample`
  au împreună **1,6–1,7 M de cuvinte**. Tragerea e aceeași cu cea din Python (test pe numere).
### Rezultatele, scrise după rulări, 25 dec ~02:40
- (1) De citit **38,3 %** din cuvintele celor 100.042 de texte schimbate ✓ (30–55 %; economia 61,7 %). Mediana **2** fraze ✓ (2–4).
  Cele mai multe cuvinte din rândurile de tabel noi: **43,3 %** ✓ (dar frazele schimbate sunt aproape la fel: 35,2 %). Natura
  2000 „aproape întregi” ✗: doar 34,6 %. Teste: **1 picat** la prima rulare ✓ (0–2; așteptarea mea număra greșit „|” ca
  necuvânt), plus unul la `proba_w2` (dosarul testului se suprapunea cu al altui test — greșeala testului).
- (2) 1.894 ✓; schimbate **0** ✓ (sub 5 %); `[…]` **0** ✓ (sub 50). Fără `--plin` neschimbat ✓.
- (3) **2.632** de felii ✓ (2.500–4.000); cele 40: **1.636.430** de cuvinte ✓ (1,6–1,7 M); tragerea = Python ✓.

## Runda 18, formulele (nota centrului 25 dec 03:41) — scrisă 25 dec 04:12, înaintea oricărei rulări
Aceeași arhivă (`rowiki-20261201-…`), adusă din nou în sesiune. Formulă = `<math>…</math>` (și, numărate separat,
`<chem>` / `<ce>`, care azi dispar la fel). (a) `--formule gol` (implicit): în loc rămâne `[…]`; (b) `--formule latex`:
sursa rămâne între `\(` … `\)` (în rând) sau `\[` … `\]` (formulă pe rândul ei / `display="block"`).
- Formule `<math>` în spațiul principal: **60.000–150.000**, în **8.000–20.000** de articole; `<chem>`/`<ce>`: **sub 3.000**.
- Dintre ele, pe rândul lor (bloc): **30–50 %**.
- Cu (a), golurile `[…]` din toată arhiva cresc cu **40–100 %** (azi ~1,0–1,5 M? — nu știu cifra exactă; o scriu după rulare).
- Cu (b), literele textului desfăcut cresc cu **sub 1 %** pe toată arhiva.
- Fără formule în articol, ieșirea `--plin` rămâne la octet aceeași (test); `desface` fără `--plin` neschimbat la octet.
- Testele scrise de mine: **0–2 picate** la prima rulare.
### Rezultatele, scrise după rulări, 25 dec 04:29
- Formule `<math>`: **66.465** în wikitext (64.605 rămase în text) ✓ (60.000–150.000), dar în doar **3.770** de articole ✗
  (8.000–20.000: sunt mai puține articole, cu mai multe formule fiecare). `<chem>`/`<ce>`: **431** ✓ (sub 3.000).
- Pe rândul lor: **27,2 %** ✗ (30–50 %).
- Golurile cresc cu **+7,5 %** (865.754 → 930.786) ✗ (40–100 %: cifra de azi era mult mai mare decât credeam).
- (b) față de (a): litere **+0,13 %** ✓ (sub 1 %).
- Fără formule: `--plin` la octet același pe 547.330 de articole ✓; `desface` fără `--plin` identic (`cmp`) ✓.
- Teste: **0 picate** la prima rulare ✓ (0–2).

## Nota centrului 25 dec 07:12 — `proba_w2 --octeti-invatati N` (N = 522.949.142), scrisă 25 dec 08:10, înainte de rulare
Ce știu dinainte (din depozitul public al lui Kronos, `plan/coada.md` S237): `octeti_doriti` = 522.949.285, `crlf` 0 la
`wikipedia_ro`, fișierul curățat scris cu `newline="\n"`. Ce cred că iese pe cele două parquet publice, cu curățarea noastră:
- Suma octeților textelor de antrenare (cu `\n<|endoftext|>\n`) atinge **exact** N la granița unui text, **fără** `--crlf`;
  cu `--crlf`, N nu cade pe nicio graniță.
- `amestec::inceputul(antrenarea, 522.949.285)` (funcția dovedită în runda a patra) dă **exact** N octeți: următoarea graniță
  e după 522.949.285 (textul de după are peste 143 de octeți).
- Textele învățate: **180.000–200.000** din 277.357 (~69 % din octeți); feliile: **1.700–1.950** (din 2.632).
- Numărătorile curățării rămân cele de azi-noapte (442.389 / 158.105 / 4.138 / 41 / 2.748 / 277.357).
- Testele noi: **0–2 picate** la prima rulare.
### Rezultatele, scrise după rulări, 25 dec 08:21
- N cade exact pe granița unui text fără `--crlf` ✓; cu `--crlf` refuzat ✓.
- `inceputul(antrenarea, 522.949.285)` = exact N ✓ (textul următor se termină la 522.949.668).
- Textele învățate: **200.326** ✗ (180.000–200.000: cu 326 peste); feliile **1.815** ✓ (1.700–1.950).
- Numărătorile curățării la fel ca azi-noapte ✓.
- Testele noi: **0 picate** la prima rulare ✓ (0–2); toată suita: 204 verzi + 4 la cerere.

## Nota centrului 25 dec 09:47 — bucata W2 a unui pachet nou, reparată (`w2_plin`), scrisă 25 dec 10:09, înainte de rulare
Drumul R1: aceleași articole W2 (după id, în ordinea W2), cu textul din arhiva `rowiki-20261201` desfăcut `--plin`;
împărțirea antrenare / validare **ca în W2** (`--impartire veche`); bugetul = aceleași texte pe care le-a văzut Kronos (N).
Ce cred că iese (MĂSURAT apoi pe arhiva întreagă + cele două parquet publice):
- Cu articolele **neschimbate** (textul W2 dat înapoi ca „reparat”), `w2_plin` scrie la octet bucata văzută, SHA-256
  `d37b44ee…` (test pe proba mică + rularea mare).
- Din cele 200.326 de id-uri văzute, lipsesc ca articol în arhiva din 2026 (șterse / făcute redirecționări): **0,5–2 %**.
- Dintre cele prezente, textul reparat diferă de cel W2: **90–99 %** (revizii noi din 2023 + altă desfacere).
- Octeții bucății reparate față de N = 522.949.142: **+15–30 %** (articole mai lungi în 2026 + `--plin` ~+10 %).
- Cu bugetul în octeți (`--buget octeti`, D = 522.949.285, ca amestecul de azi): **150.000–180.000** de texte (din 200.326).
- Texte cu cel puțin un `[…]` în bucata reparată: **50–65 %**.
- Texte care la reparare cad la curățare (prea scurte / stricate / dubluri): **0,5–3 %**.
- Cele 158.105 texte W2 aruncate ca prea scurte, care ar trece acum de 300 de litere: **10.000–30.000** (nu intră cu `veche`).
- Testele noi: **0–2 picate** la prima rulare.
- (adăugat 10:13, tot înainte de rulare) Brațul de control A′ = aceleași id-uri, arhiva 2026, desfacerea **de azi** (fără
  `--plin`): textul identic cu W2 la **15–40 %** din cele văzute; la `--plin` (B) identic la **1–10 %**; octeții B față de
  A′: **+8–12 %**.
### Rezultatele, scrise după rulări, 25 dec 10:50 (`w2_plin_20261201.json`)
- Neschimbat → la octet bucata văzută: în teste ✓ (ambele împărțiri, ambele bugete); pe datele mari programul a găsit singur
  suma `d37b44ee…` a părții văzute ✓.
- Lipsă din arhiva 2026: **983 = 0,49 %** ✗ (0,5–2 %, puțin sub).
- Text reparat diferit de W2: **78,9 %** ✗ (90–99 %: 21,1 % din articole ies la octet ca în W2 și cu `--plin` — cele fără
  tabele și șabloane de valori, neschimbate din 2023).
- Octeți B față de N: **+16,23 %** ✓ (15–30 %).
- Bugetul în octeți: **131.145** de texte ✗ (150.000–180.000: primele articole din W2 au crescut cel mai mult).
- Texte cu `[…]`: **18,0 %** ✗ (50–65 %: cifra mea venea de la articolele noi, cioturi cu valori din Wikidata; W2 are mai multe
  articole scrise de mână).
- Cad la curățare: **2,93 %** ✓ (0,5–3 %). Aruncate în W2 care ar trece acum: **17.547** ✓ (10.000–30.000).
- A′: identic cu W2 **29,5 %** ✓ (15–40 %); B identic **21,1 %** ✗ (1–10 %); octeți B / A′ **+7,53 %** ✗ (8–12 %, puțin sub).
- Teste: **2 picate** la prima rulare (numărătoarea „la fel” lua și validarea) ✓ (0–2), apoi 5 / 5; toată suita: 209 verzi + 4 la cerere.

## Nota centrului 25 dec 10:06 — stricăciunile noi ale desfacerii pline (plin v3), scrisă 25 dec ~11:21 (ora din `date` la 11:25), ÎNAINTE de rulări
Pe arhiva `rowiki-20261201-pages-articles.xml.bz2` (551.002 articole), v2 față de v3; semnele mecanice (scriptul de căutare,
nu cititorii): „X X” noi față de desfacerea de azi; rânduri de tabel care încep cu o celulă goală („ | …”); rânduri cu
o celulă goală în mijloc („… |  | …”).
- Dublările noi „în în” (v2: 1.735 „în în” în tot textul, cu greșelile din sursă): scad cu **≥ 90 %** în v3.
- Dublările noi de toate felurile (față de azi): scad cu **40–70 %**.
- Rânduri care încep cu o celulă goală (v2: 187.107): scad cu **40–70 %**.
- Rânduri cu celulă goală în mijloc (v2: 182.314): scad cu **15–35 %** (multe sunt goale și în sursă: le lăsăm).
- Articole al căror text se schimbă de la v2 la v3: **3–8 %**.
- Testele: din cele 13 ale lui `plin`, **1** pică (așteptarea veche „în germană” la `langx`), restul trec.
### Rezultatele, scrise după rulări, 25 dec 11:37 (`semne_plin_v3_20261201.json`)
- „în în” în toată arhiva: 1.765 → **174 (−90,1 %)** ✓ (≥ 90 %, la limită); în bucata W2 reparată: 961 → 22 (−97,7 %).
- Dublările noi față de azi: 7.819 → **5.173 (−33,8 %)** ✗ (40–70 %): cele rămase sunt mai ales nume adevărate din tabelele
  care acum apar („Bang Bang”, „Go Go”, „La La”), nu stricăciuni — semnul mecanic numără și textul bun.
- Rânduri care încep cu o celulă goală: 35.224 → **25.408 (−27,9 %)** ✗ (40–70 %; scriptul meu de căutare număra 187.107 pentru
  că lua și rândurile „| …”, alt semn; cifra Rust e cea bună).
- Celule goale în mijloc: 189.477 → **179.716 (−5,2 %)** ✗ (15–35 %): aproape toate sunt goale și în sursă.
- Articole schimbate v2 → v3: **4.649 = 0,84 %** ✗ (3–8 %).
- Teste: **1** picat la prima rulare (așteptarea veche `langx`) ✓; apoi 20 / 20 la `plin`, toată suita 216 verzi + 4 la cerere.

## Nota centrului 25 dec 11:55 — lista cititorilor M-61 (`laborator-tuf/biblioteca/stricat-m57.md`), plin v4, scrisă 25 dec 13:00 (ora din `date`), ÎNAINTE de rulări
Citite cu ochii, pe arhiva `rowiki-20261201-pages-articles-multistream.xml.bz2` (SHA-256 `5294ee26…`), cele 152 de articole
din listă (sursa + ieșirea v3). Patru pricini găsite, de reparat în v4: (1) celula doar cu `&nbsp;` socotită plină (casetele
de turneu, consiliile comunelor din Moldova); (2) un rând de tabel doar cu celule `rowspan`, scris o dată singur și apoi
încă o dată ca primă celulă a rândului de sub el („celula dublată pe rând separat”); (3) capul pe două rânduri
(`rowspan` / `colspan` în cap) scris de două ori; (4) tabelul de așezare (stema: imagine + text) rămas cu o singură coloană,
turtit pe un rând („numele lipit de descriere”). Măsura de bază pe v3 (scriptul de căutare, nu cititorii): 18.663 de rânduri
de tabel cu o celulă doar din spații / `&nbsp;` în 2.805 articole; 3.746 de rânduri „rowspan singur” în 339 de articole.
- Rânduri cu celulă doar de spații: 18.663 → **≤ 1.000** (−95 % sau mai mult).
- Rânduri „rowspan singur”: 3.746 → **≤ 300**.
- Rânduri care încep cu o celulă goală (`semne`, v3: 25.408): scad cu **5–20 %**; celule goale în mijloc (v3: 179.716): **0–10 %**.
- Articole schimbate v3 → v4: **1–3 %**.
- Din cele 152 de articole ale listei: **35–60** au alt text în v4; dintre cele 232 + 207 rânduri STRICAT (dublare + steag),
  după felul descris de cititori, cele 4 pricini acoperă **30–50 %**; o parte din „dublări” e greșeala sursei (de ex. „lui William
  Camden lui William Camden”, „este situat la coordonatele este situat la coordonatele” scrise așa în wikitext).
- Teste: cele 20 ale lui `plin` trec și după schimbare (niciunul nu are `&nbsp;`, `rowspan` singur sau cap dublu).
### Rezultatele, scrise după rulări, 25 dec 13:45 (`semne_plin_v4_20261201.json`)
- Rânduri cu celulă doar de spații: 18.663 → **444 (−97,6 %)** ✓ (≤ 1.000; prima rulare, fără regula „șablon înaintea barei”: 1.582 ✗).
- Rânduri „rowspan singur”: 3.746 → **240** ✓ (≤ 300).
- Rânduri care încep cu o celulă goală: 25.408 → **25.318 (−0,4 %)** ✗ (5–20 %: v4 strânge spațiile din față, iar semnul le
  numără acum; vezi `SEMNE.md` §5.3). Celule goale în mijloc: **+0,02 %** ✗ (0–10 % în jos; practic neschimbat).
- Articole schimbate v3 → v4: **20.048 = 3,64 %** ✗ (1–3 %: virgula dintre elementele celulelor atinge multe tabele).
- Din cele 152 ale listei: **112** schimbate ✗ (35–60). Din primele 20 + 20 (dublare + steag): 5 (+1) + 19 reparate = ~62 % ✗
  (30–50 %); 10 din 20 „dublări” sunt scrise așa în sursă ✓ (am prezis „o parte”).
- Teste: **1 picat** la prima rulare ✗ (am prezis 0): `v3_coloana_de_steag…` avea scris în așteptare chiar capul dublat; așteptarea
  schimbată. La măsură au ieșit două stricăciuni noi ale lui v4 (imaginea urmată de `'''`, `colspan=2 | Total` peste steag +
  stemă), reparate cu test înaintea cifrelor de mai sus. Toată suita: 227 verzi + 4 la cerere.

## Nota centrului 11:55 (2) — brațul B din nou cu v4 (`w2_plin`, `--buget octeti` și `--buget texte`), scrisă 25 dec 13:47, ÎNAINTE de rulări
Pe cele două parquet W2 (`3caae45c…`, `c8ee8de1…`) și `articole_plin_v4` (`1d9eeb39…`); cifrele lui v2 la §2 din `PENTRU-KRONOS-PLIN.md`.
- `--buget octeti` (D = 522.949.285): texte de antrenare **130.000–132.500** (v2: 131.145); simboluri **159,0–160,5 M** (v2: 159,79 M);
  texte cu `[…]` **27.000–29.800** (v2: 29.847; v4 scoate golurile șabloanelor de culoare din celule).
- `--buget texte`: octeți **606–610 M** (v2: 607,82 M; v3: 607,72 M); texte 194.400–194.600; partea văzută tot `d37b44ee…`.
### Rezultatele, scrise după rulări, 25 dec 14:00 (`w2_plin_v4_20261201.json`)
- `--buget octeti`: **131.307** texte ✓ (130.000–132.500), **159.767.688** simboluri ✓ (159,0–160,5 M), **29.791** cu `[…]` ✓ (la limită).
- `--buget texte`: **607.767.986** o. ✓ (606–610 M), **194.568** texte ✓; partea văzută `d37b44ee…` ✓ (în ambele manifeste).

## Nota centrului 13:03 (cererea bibliotecii) — `desface --plin --cod pastrat`, scrisă 25 dec înainte de 15:00, ÎNAINTE de rulări
Pe `rowikibooks-20261201-pages-articles-multistream.xml.bz2` (SHA-1 `f9fa53b6…`, aceeași ca la `biblioteca`; 841 de articole).
Numărat în wikitext înainte (citire, nu predicție): 644 `<source>` (317 `enclose="none"`, 327 bloc), 85 `<pre>`, 841 `<code>`,
691 de șabloane cu `code=` (`LaTeX/LaTeX` 400, `LaTeX/Exemplu` 97, `LaTeX/Utilizare` 93, `LaTeX/Usage` 92, alte 9); `--plin` azi: 3.984 `[…]`.
- Fără opțiune: `--plin` iese **la octet la fel** ca azi (`f7f6e74a…` pe `articole.jsonl`); toate cele 227 de teste trec neschimbate.
- Cu `--cod pastrat`: bucăți de cod în text **1.400–1.500** (cele 644 + 85 + ~690 de șabloane; câteva șabloane sunt în
  bucăți care dispar oricum); `[…]` **3.984 → 3.400–3.650** (cele ~400 de `LaTeX/LaTeX` din fraze lăsau gol); articole schimbate **55–80**.
- Paginile de LaTeX: cel puțin **35 din 39** au acum codul (restul: cod doar în bucăți pe care desfacerea le scoate oricum).
### Rezultatele, scrise după rulări, 25 dec 15:04 (`COD.md`)
- Fără opțiune: `f7f6e74a…` înainte și după ✓; cele 227 de teste vechi verzi ✓ (+ 9 noi în `tests/cod.rs`, verzi din prima).
- Bucăți de cod: **2.251** ✗ (1.400–1.500): am uitat în socoteală cele ~840 de `<code>`; fără ele ~1.410 ✓.
- `[…]` 3.984 → **3.574** ✓ (3.400–3.650). Articole schimbate **47** ✗ (55–80: doar 47 de articole au cod în sursă).
- Cartea de LaTeX: **32 / 32** de pagini cu cod în sursă îl au acum ✓ (prezis ≥ 35 din 39: 8 din cele 40 de pagini nu au cod deloc).

## Nota centrului 17:17 — `plin v5` pe arhiva întreagă, scrisă 25 dec 19:20, ÎNAINTE de rularea pe arhivă
Pe `rowiki-20261201-pages-articles-multistream.xml.bz2` (`5294ee26…`); v4 refăcut azi: `1d9eeb39…` (`articole_plin_v4.jsonl`; o primă sumă, `4a224f4d…`, era luată pe fișierul încă nescris până la capăt).
Numărat înainte în wikitext (citire, nu predicție): piesele de tabel la început de rând — `S-start` 1.351 articole, tabelul
comunelor franceze 1.480, `Casetă succesiune` 1.571, `Cutie succesiune` 739, RAN 792, medaliile ~1.000; `{{flagicon}}` singur
în celulă / pe rând: 50.421 de locuri.
- Articole cu alt text v4 → v5: **8.000–15.000** (1,5–2,7 %).
- Rânduri de text noi venite din tabele: **+30.000–60.000**; articole cu piese lăsate ca la v4 (tabel neînchis): **sub 5 %** din cele cu piese.
- Rânduri care sunt doar `|-` / `|}` în ieșire: **0** (scoase prin construcție); `[…]`: schimbare **sub ±2 %**.
- Toate testele vechi trec neschimbate (în afară de cele două care scriu versiunea „v4” în text).
### Rezultatele, scrise după rulări, 25 dec 19:45 (`SEMNE.md` §6.3, `semne_plin_v5_20261201.json`)
- Articole cu alt text: **7.710** ✗ (8.000–15.000; puțin sub: 803 articole cu piese au fost refuzate și au rămas ca la v4).
- Rânduri cu despărțitor de celule: +9.624 ✗ (+30.000–60.000) — dar măsura numără și rândurile brute ale lui v4 („| a || b”),
  care erau deja în text; piese puse 15.279 în 4.058 articole. Refuzate **803 din 4.861** articole cu piese (16,5 %) ✗ (sub 5 %):
  șabloanele-rând nepuse (`ElementRAN`, echipele de fotbal / handbal) erau mai dese decât credeam.
- Rânduri doar `|-` / `|}`: 151.097 → **90** ✗ (0 prezis; cele 90 vin din tabele deschise de șabloane nepuse); `[…]`: **+0,006 %** ✓.
- Testele vechi: toate verzi ✓ (231 + cele 2 cu „v4” în text, schimbate în „v5”); la prima rulare pe arhivă am găsit trei
  stricăciuni ale lui v5 însuși, reparate cu test înaintea cifrelor de mai sus: `{{{rows}}}` fără valoare lăsat în atribute,
  tabelele RAN / handbal cu capul singur (+25.748 de `[…]`), caseta cu un rând scrisă ca listă (și galeriile scrise ca rând).

## Nota centrului 19:41 — `fraze_noi` v2 („valoare pusă” despărțită de ce se citește), scrisă 25 dec 20:57, ÎNAINTE de rulări
Regula fixată acum, înaintea cifrelor (nu se schimbă după): o bucată de fraze schimbate (între două fraze comune, cu cel puțin
o frază veche și una nouă) trece în lista „valoare pusă” dacă **toate** semnele vechi (cuvinte și semne de punctuație, fără
spații) se regăsesc în ordine în cele noi, afară doar de `[…]`; fiecare frază nouă păstrează cel puțin un cuvânt vechi; și
fiecare șir adăugat are **cel mult 10 cuvinte**. Lista: valoarea + **5 cuvinte** de o parte și de alta. Restul: la citit, ca la v1.
*Îndreptat 21:01, tot înaintea oricărei rulări pe date (doar testul inventat „de , ha” → „de 5291 ha” m-a făcut să văd):*
un semn vechi fără litere (virgula rămasă de la golul tăcut) poate lipsi dacă stă chiar în locul unui șir adăugat; intrarea
primește semnul `inlocuit`.
Intrările (mele, nu ale Laboratorului — fișierele lor stau pe TUF): (A) „ca w2-vazut”: cele 190 de felii trase cu sămânța
20261225 din partea învățată a W2 (`proba_w2 --octeti-invatati 522.949.142`), față de v4 (`18951c02b`); (B) „ca lista
Laboratorului”: articolele din afara W2, `desface` față de `desface --plin` v4.
- v1 pe (A): **95–110 %** de citit (Laboratorul: 104,2 %); pe (B): **36–40 %** (RAMASE.md §5: 38,3 %).
- v2 pe (A): **50–85 %** — cred că cele mai multe fraze schimbate din W2 diferă prin revizie (2023 → 2026) și prin felul de
  desfacere al copiei publice, nu doar printr-o valoare pusă; ținta de 25 % **nu** o atinge aici.
- v2 pe (B): **18–26 %** (frazele „~” trec aproape toate în listă; rămân rândurile de tabel noi, ~43 % din v1, și contextul lor).
- Lista: **1–3 cuvinte** valoarea, mediana; semnate „dublat” sub 3 %, „rest de marcaj” sub 1 %.
- Cifra Laboratorului de 106,6 % pe lista celor 19.507 nu o pot reface fără feliile lor; o socotesc doar după ce văd pe (A) / (B) de unde vine.
### Rezultatele, scrise după rulări, 25 dec 21:23 (`RAMASE.md` §9)
- v1 pe (A): **43,18 %** ✗ (prezis 95–110 %: am crezut că intrarea mea seamănă cu a Laboratorului; nu seamănă); pe (B): **38,63 %** ✓.
- v2 pe (A): **35,05 %** ✗ (prezis 50–85 %: au trecut în listă mai multe decât credeam); pe (B): **18,60 %** ✓ (18–26 %).
- Lista: mediana **2** cuvinte ✓; `dublat` 369 din 341.408 = 0,1 % ✓; `marcaj` 228 = 0,07 % ✓.
- Cifra Laboratorului: nu vine din desfacere (`c76ae37` = azi, la octet); pe (C, plin v1 → v4) 40,2 % → 31,2 %. Rămâne de aflat din feliile lor.

## 25 dec ~23:05 — nota centrului 22:01: „dublarea” în eșantionul v4, `plin v6`, `discutii --desfacere plin`
Scrisă după ce am citit sursa celor 47 de articole din `laborator-tuf/biblioteca/stricat-esantion-v4.md` (wikitext lângă
ieșirea v5) și după ce am scris codul v6, **înaintea** rulării pe arhivă și a testelor. Cinstit: `discutii --desfacere plin`
l-am rulat (pe v5) înainte de rândul acesta, ca să verific că id-urile rămân; cifrele lui nu sunt prezise.
- v5 atinge dublarea din eșantion? **Nu** (Laboratorul: v5 schimbă 3 din 573 de texte, `lista_semne.dublat` 0); din cele 20 de
  „dublări” din listă, **18 sunt scrise așa în sursă** (16 liste de habitate ale siturilor din Italia, ISBN-ul, Roger Sweet),
  1 e categoria `Category:` scrisă de două ori în sursă, 1 e făcută de desfacere (capul „Clasament” pus în fața a 6 coloane).
- v6 pe cele 47 de articole: **18 din cele 20 de dublări** din listă dispar (nu Roger Sweet, unde fraza engleză și nota
  română spun același lucru în cuvinte diferite; ISBN-ul da).
- Testele noi `v6_*`: **toate verzi din prima, cu cel mult o reparație**; cele 251 vechi rămân verzi, afară de cele care
  verifică textul `plin v5` scris în versiune (le aduc la v6).
- Arhiva întreagă, v5 → v6: **8.000–20.000** de articole cu alt text; rânduri repetate scoase 2.000–6.000, bucăți lipite
  1.000–5.000, elemente repetate din enumerări 3.000–8.000 (siturile Natura 2000 din Italia sunt ~2.300); `[…]` **−4 … −9 %**
  (`Fb` 28 mii și `FlagIOC` 43 mii de locuri devin nume de țări; o parte au chei necunoscute).
- Pe eșantionul celor 573 de texte (dacă îl reface Laboratorul cu v6): STRICAT **17,1 % → 11–13 %**; ținta de 5 % **nu** o
  atinge v6 singur: „altele” (44) și tabelele fără cap (9, autostrăzile: codurile sunt imagini) rămân.
### Rezultatele, scrise după rulări, 25 dec 23:59 (`SEMNE.md` §7, `semne_plin_v6_20261201.json`)
- v5 nu atinge dublarea: ✓ (18 din 20 în sursă, cum am scris; 1 categorie, 1 a desfacerii).
- v6, dublări din listă: **19 din 20** ✗ (prezis 18: am uitat că și Brunette, categoria, iese cu regula ei).
- Testele: prima rulare a celor noi — **1 picat**, din așteptarea mea greșită (un spațiu la început de rând), nu din cod ✓
  (cel mult o reparație); vechile: au picat doar cele două care verifică textul „plin v5” ✓. Apoi, după ce am strâns
  regulile, încă **2 picate** tot din așteptări de-ale mele. La sfârșit 263 verzi + 4 la cerere.
- Arhiva v5 → v6: articole cu alt text **6.487** ✗ (prezis 8.000–20.000); bucăți lipite **1.055** ✓ (1.000–5.000); elemente
  din enumerări **102** ✗ (prezis 3.000–8.000: am socotit toate siturile din Italia, dar doar ~100 au un nume de două ori;
  și pragul „toate elementele de ≥ 3 cuvinte” l-am pus după ce am văzut perechile „premiu, om”); rânduri repetate: regula
  am **scos-o** după ce am văzut exemplele (poezii, piese, episoade), deci prezicerea 2.000–6.000 nu se mai poate judeca;
  categorii de două ori 670 (neprezis); `[…]` **−7,39 %** ✓ (−4 … −9 %).
- Eșantionul (11–13 % STRICAT): de măsurat de Laborator; socoteala mea §7.4: ~12,7 %.

## 26 dec 03:06 (ora commitului `predictia plin v7`; în rând scrisesem greșit „~03:25”) — nota centrului 01:04 (SURSA nu se numără; mergi pe dublare): `plin v7` din lista „altele” (M-68)
Scrisă după ce am citit sursa celor 36 de articole din lista „altele” (`laborator-tuf/biblioteca/stricat-esantion-v4.md`,
wikitext lângă ieșirea v6) și **înaintea** codului, a testelor și a rulării pe arhivă. Cele patru reparații alese:
(1) categoriile englezești de urmărire fără pagină în ro (`Articles with hCards` …) scoase; (2) capul `{{AchievementTable}}`
pus (`{| {{AchievementTable|…}}`); (3) entitățile HTML cu nume (`&nu;`, `&rho;` …) desfăcute în desfacerea plină;
(4) `{{AFI|cod|transcriere|lang}}` → transcrierea (azi `[lang]` / `[pron]`).
- Arhiva v6 → v7: articole cu alt text **1.100–1.600** (≈ 450 cu categorii englezești, ≈ 650 cu `AchievementTable`, ≈ 400 cu
  AFI, ≈ 300 cu entități; se suprapun puțin). Legături de categorie scoase **600–640** (le-am numărat pe wikitext: 635).
- `[lang]` + `[pron]` în ieșire: 228 + 249 → **sub 20** fiecare. Entitățile `&nume;` rămase: 895 → **500–560** (`&amp;` 366 și
  o parte din `&nbsp;` sunt scrise de două ori în sursă: `&amp;amp;` se afișează `&amp;`, deci rămân, ca pe pagină).
- Din cele 38 de rânduri „altele”: **șablon-englezesc 6 / 6** (toate sunt `Articles with hCards`), **fără-cap 4 / 5** (4 sunt
  `AchievementTable`; Jacob Elordi are capul englezesc scris în sursă), **entitate-HTML 2 / 5** (Redefinirea, Număr Lewis;
  Sidney M. Wolfe, Giorgio Moroder și README sunt în sursă: `&amp;amp;`, `<nowiki><span …>`), **locțiitor 2 / 4** (cele
  două `[lang]` din Giorgio Moroder; Singularitate goală și Legiunea Flamandă: formule / altceva, de citit). Categorie 0 / 2
  (amândouă **SURSA**: `[[Categorie]]` ca legătură, nume tăiat). Deci **~14 din 38** de rânduri acoperite, ~6 SURSA.
- Testele noi `v7_*`: verzi din prima cu cel mult o reparație; cele 263 vechi verzi, afară de cele care scriu „plin v6”.
- Eșantionul (SOCOTIT, de măsurat de Laborator): 16,9 % (98 − 1 SURSA) → v6 ~12,7 % → v7 **~10–11 %**; ținta 5 % tot nu.
### Rezultatele, scrise după rulări, 26 dec 03:25 (`SEMNE.md` §8, `semne_plin_v7_20261201.json`)
- Arhiva v6 → v7: articole cu alt text **1.816** ✗ (prezis 1.100–1.600); legături de categorie scoase **620** ✓ (600–640; 635 era
  numărătoarea mea cu o listă puțin mai largă).
- `[lang]` 228 → **1** ✓, `[pron]` 249 → **16** ✓ (sub 20). Entități rămase 895 → **563** ✗ (prezis 500–560, la 3 de margine).
- Din cele 38 de rânduri: șablon-englezesc **5 / 5** ✓ (am scris „6 / 6”: sunt 5 rânduri, am numărat greșit lista); fără-cap
  **3 / 5** ✗ (prezis 4: Suzy Favor Hamilton e refuzat de regula v5 a rândurilor nepuse); entitate-HTML **2 / 5** ✓; locțiitor
  **3 / 4** ✗ (prezis 2: și Legiunea Flamandă era `[pron]`); categorie 0 / 2, SURSA ✓. Total **13** reparate ✗ (prezis ~14), **6** SURSA ✓.
- Testele: cele 5 noi `v7_*` **verzi din prima** ✓; din cele vechi au picat doar cele două cu „plin v6” scris și unul `v6_*`
  al cărui exemplu era chiar `Articles with hCards` (l-am mutat pe o categorie românească). La sfârșit **268 verzi** + 4 la cerere.
- Eșantionul (~10–11 %): de măsurat de Laborator; socoteala §8.5.
### Adaos, 26 dec ~03:40, ÎNAINTEA rulării a doua pe arhivă: `]` rămas singur (găsit la „Locuințe începute”, loc-greșit)
Pe v7 de mai sus: 1.061 de rânduri care sunt doar `]` (sau încep cu `] `) în 684 de articole (Limba română, Euro, Franța …): un
șablon necunoscut chiar înainte de `]]` lasă `[…]`, a cărui paranteză închide legătura. Reparația: golul stă sub un semn
privat cât se scot legăturile; `{{legendă}}` (numele românesc) desfăcut ca `{{legend}}`. Prezic: rândurile cu `]` 1.061 →
**sub 100**; articole schimbate față de v6 1.816 → **2.400–2.900**; `[…]` scade cu **1.000–3.000** (legendele puse). Testul nou
verde din prima ✓ (58 / 58, rulat înaintea rândului acesta — cinstit: l-am rulat înainte să scriu adaosul).
#### Rezultatele adaosului, 26 dec ~03:50 (`semne_plin_v7_20261201.json`)
- Rânduri cu `]`: 1.061 → **72** ✓ (sub 100). Articole schimbate față de v6: **3.653** ✗ (prezis 2.400–2.900: am uitat legăturile
  externe — „[… fullerene]” → „[…] fullerene”, 1.226 de articole fără `]` singur). `[…]` **+136** (846.489 → 846.625) ✗ (prezis
  −1.000 … −3.000: golurile din titlurile legăturilor nu se mai pierd, iar legendele puse au fost puține).

- Testele întregi după adaos: **3 picate** (`tests/cod.rs`): semnul privat ales întâi (U+F010C) era deja al codului păstrat
  (`--cod pastrat`); mutat pe U+F0120 → **269 verzi** + 4 la cerere. Fără `--cod`, ieșirea pe arhivă a rămas aceeași (`9e32259c…`, refăcut).

## `plin v8` — regresia habitatelor din v6 (nota centrului 26 dec 08:40), scrisă 26 dec ~09:00, ÎNAINTEA codului
Ce am găsit întâi (citit, pe arhiva `5294ee26…`): pe 19.086 articole cu „habitate naturale:”, **340** de liste sunt mai scurte
în v7 decât în v5, **344** de elemente pierdute (Laboratorul: 351 / 363, numărat altfel). 342 din 344 sunt copii **literă cu
literă identice** în wikitext (329 sunt „Pajiști uscate … (Festuco-Brometalia) (* situri importante pentru orhidee)”, scris de
două ori: în sursă sunt două habitate diferite cu același nume românesc); **269 alăturate, scoase de regula 2** („S S”, S
trece peste „, ”), 75 despărțite, scoase de regula 3. Celelalte 2: regula 2 a luat drept „S S” o bucată care trece peste
granița dintre elemente („din zone de pădure fino-scandinave, Pajiști din zone de pădure …”) și a scos un habitat **diferit**.
Reparația: regula 2 nu trece peste „, ” și nu se termină în „,”; regula 3 nu mai scoate nimic (copia identică dintr-o
enumerare rămâne: sursa nu spune care e de prisos).
Prezic: liste mai scurte decât în v5 340 → **0**; articole cu alt text v7 → v8 **350–600**; bucăți lipite scoase 1.055 →
**700–850**; elemente din enumerări scoase 102 → **0**; testele vechi verzi afară de `v6_elementul_repetat_din_enumerare_iese`
(își schimbă rostul) și de cele care scriu „plin v7”; pe eșantion (SOCOTIT): cele 25 PĂSTREZ → GAURA se întorc la PĂSTREZ.
### Rezultatele, scrise după rulări, 26 dec ~09:22 (`SEMNE.md` §9, `semne_plin_v8_20261201.json`)
- Liste mai scurte decât în v5: 340 → **0** ✓ (și toate 19.086 identice cu v5). Elemente din enumerări scoase: **0** ✓.
- Articole cu alt text v7 → v8: **531** ✓ (350–600). Bucăți lipite scoase: **562** ✗ (prezis 700–850: regula 2 trecea peste
  „, ” mai des decât credeam — în 19 articole scotea o bucată diferită, din liste de păsări și altele).
- Testele: cele 2 noi `v8_*` și cel schimbat **verzi din prima** ✓; cele vechi verzi (doar „plin v7” scris → v8) ✓. **271 verzi** + 4 la cerere.
- `desface --plin` v7 refăcut: `9e32259c…` ✓; v8 `eb942e37…`. Eșantionul: de măsurat de Laborator (§9.4).

## `plin v9` — §8.4 (`{{este}}` / `{{dbio}}` din categoriile paginii) și toate categoriile ascunse (nota centrului 26 dec 07:07, punctele 1–2), scrisă 26 dec 09:29, ÎNAINTEA codului
Ce știu înainte: `{{dbio}}` 71.369 de locuri, `{{este}}` 31.582 (§8.4); 42.362 de articole cu dbio au ambele categorii de
naștere. Din paginile „Categorie:” ale arhivei (unealta `proba/categorii_ascunse.py`, prima formă de lucru): ~3.300 de
categorii ascunse, ~49.900 de legături spre ele din articole (45.954 „… create automat”). Ce va face v9: (a) dbio → „n. Z L AAAA”
(+ „ – d. Z L AAAA” dacă pagina are „Decese …”), locurile doar dacă le scrie pagina (parametrii 2 / 4); fără toate datele,
paranteza iese; (b) `{{este}}` → „a fost” cu o categorie „Decese …”, altfel „este”; (c) categoriile ascunse ies din text.
Prezic, pe arhivă: dbio umplute **36.000–42.500**, paranteze scoase **28.000–35.000**; `{{este}}` puse **31.000–31.582**
(„a fost” **7.000–8.000**); legături ascunse scoase **48.000–50.500** în **47.500–49.500** de articole; `[…]` 846.625 → **740.000–760.000**;
articole cu alt text v8 → v9 **150.000–170.000**. Testele vechi verzi, afară de cele care așteaptă `[…]` la dbio / este sau o categorie ascunsă.
### Rezultatele, scrise după rulări, 26 dec ~10:10 (`SEMNE.md` §10, `semne_plin_v9_20261201.json`)
- dbio scrise **41.426** ✓ (36.000–42.500); paranteze scoase **24.843** ✗ (prezis 28.000–35.000: 4.927 de dbio scoase stăteau lângă
  alt text în paranteză sau în afara ei). `{{este}}` **31.582** ✓, „a fost” **7.740** ✓.
- Legături ascunse scoase **49.446** ✓ în **48.824** de articole ✓. `[…]` **743.855** ✓ (740.000–760.000).
- Articole cu alt text **88.132** ✗ (prezis 150.000–170.000: am adunat cele trei feluri ca și cum ar fi în articole diferite;
  stau mai ales în aceleași biografii).
- Testele: cele 4 noi `v9_*` au cerut 2 reparații (despărțitorul rămas „Roitman, )”, găsit la citirea a 10 articole; apoi
  trimiterile și îngroșarea lipite); cele vechi: 2 schimbate cum am prezis (un `{{Date biografice}}` gol, o categorie ascunsă
  care rămânea în v7) și 2 cu „plin v8” scris. **275 verzi** + 4 la cerere. Prima listă de ascunse (3.294) pierdea 6: `#REDIRECTEAZA`.

## `plin v10` — Î50 (i) de la bibliotecă (nota centrului 26 dec 07:07, punctul 4), scrisă 26 dec ~11:00, ÎNAINTEA codului și a numărătorilor
Ce știu înainte (doar din `biblioteca/rafturi/discutii.md` §9b–§9c, copia bibliotecii): pe 270 de fire de probă, 16 au
legături `[adresă]` fără etichetă și 1 o legătură `[[mw:…]]` scoasă; cu cele două schimbări, `gauri_fire` 17 + 5 / 86 și
44 + 10 / 184. Ce va face v10, **doar în desfacerea plină** (desfacerea veche rămâne la octet): (a) `[adresă]` fără etichetă
→ adresa; (b) `mw`, `wmf`, `voy` nu mai sunt limbi (legătura rămâne cu textul ei); (c) `{{f|X}}` / `{{tl|X}}` → `{{X}}`,
`{{ill2|A|…}}` → `A` (forma exactă după paginile „Format:” din arhivă, citite înainte de cod).
Prezic, pe arhiva 20261201: articole (551.002): legături `[adresă]` fără etichetă puse ca adresă **10.000–60.000**, în
**5.000–30.000** de articole; legături `mw:` / `wmf:` / `voy:` păstrate **sub 300**; `{{f}}` / `{{tl}}` în articole **sub 500**;
`{{ill2}}` **sub 3.000**; `[…]` 743.855 → **scade cu sub 1 %**; articole cu alt text v9 → v10 **5.000–31.000**.
Discuții (`discutii --desfacere plin`, 9.230 de fire): fire cu alt text v9 → v10 **300–900** (3–10 %), aceleași id-uri, același
număr de replici. Desfacerea veche: `desface` și `discutii` fără opțiune **la octet** ca înainte. Testele vechi verzi, afară de
cele care scriu „plin v9” sau așteaptă să dispară o legătură fără etichetă în desfacerea plină.
### Adăugat 26 dec ~11:30, DUPĂ prima rulare pe discuții, ÎNAINTEA rulării a doua (o pază nouă, nu un prag schimbat)
Prima rulare v10 pe discuții a arătat că adresele puse acum în text duc uneori la **pagina sau la contribuțiile unui
utilizator** (numele lui în adresă, scris și cu `%XX`, deci nevăzut de `anonimizeaza`): ~101 adrese în ~70 de fire. Paza
nouă: o asemenea adresă → semnul `[NUME]` (al lui `anonimizeaza`), nu adresa. Prezic: discuții **80–120** de adrese → `[NUME]`;
articole **sub 300**; restul cifrelor ca la prima rulare (fire cu alt text, adrese puse) cu cel mult ±2 %.
### Rezultatele, scrise după rulări, 26 dec ~11:45 (`SEMNE.md` §11, `semne_plin_v10_20261201.json`)
- Articole: adrese **24.751** ✓ (10.000–60.000) în **10.180** ✓ (5.000–30.000); `mw` / `wmf` / `voy` **4** ✓; `{{f}}` **5** ✓;
  `{{ill2}}` **485** ✓; `[…]` −0,06 % ✓; articole cu alt text **10.323** ✓ (5.000–31.000); adrese → `[NUME]` **85** ✓ (sub 300).
- Discuții: fire cu alt text **1.576** ✗ (prezis 300–900: n-am socotit `{{f}}` / `{{tl}}`, foarte dese în discuții — ~2.130;
  golurile scad 4.078 → 1.966); id-urile și replicile la fel ✓; `[NUME]` **66** ✗ (prezis 80–120: socoteala de 101 număra și
  adrese de servere cu IP și jurnale cu `user=` gol, pe care paza nu le ia). Rularea a doua față de prima: 40 de fire schimbate,
  1.576 tot 1.576 ✓ (±2 %).
- Desfacerea veche la octet ✓ (`desface` `2815edc2…`; `discutii` fără opțiune, `cmp`). Testele: cele 4 noi verzi din prima;
  1 veche schimbată (`{{f|X}}` în `tests/discutii.rs`) ✗ — n-o prezisesem. **279 verzi** + 4 la cerere.

## Testul `w2_plin` care pică pe Windows (nota centrului 26 dec 12:50), scrisă 26 dec ~12:56, ÎNAINTEA probelor
Citind codul (de două ori, drumul întreg): programul `w2_plin` citește și scrie numai octeți (`fs::read` + `String::from_utf8`,
`fs::write`), deci nici CRLF, nici cp1252, nici `\` din cale nu pot schimba fraza. Bănuiala mea: **nu e programul, e testul**.
`neschimbat_da_bucata_vazuta_la_octet` (bucla `imp` = „veche”, „noua”) și `reparat_lipsa_si_impartirea_veche` (numele „veche”)
folosesc **același dosar temporar** `w2_plin_ies_veche_<proces>` (testele rulează în paralel, în același proces). Pe Windows,
mai lent, primul test scrie `antrenare.txt` (100 de texte, textul W2 neschimbat, fără frază) peste al doilea, după ce al doilea
și-a scris deja manifestul (41 schimbate). Așa se potrivesc exact cifrele lui Kronos: 100 de texte, 41 în manifest, 0 fraze.
Prezic: (1) testul vechi, rulat de 200 de ori pe Linux cu un singur procesor (`taskset -c 0`), pică **de cel puțin 1 ori**, cu
același „left: 0, right: 41”; (2) cu o pază în test (orice dosar temporar dat a doua oară în același proces → oprire), testul
vechi pică pe Linux **de fiecare dată** (determinist), iar cu numele făcute unice (contor) trece de fiecare dată; (3) programul
`src/bin/w2_plin.rs` nu se schimbă deloc, deci bucata A′ făcută cu v4 e aceeași; în copia v4 se schimbă **un singur fișier**:
`tests/w2_plin.rs`. Celelalte fișiere de teste cu dosare temporare: nu găsesc alt nume dublat (le-am scanat).
### Rezultatele, scrise după probe, 26 dec 13:04 (`TEST-WINDOWS.md`)
- (1) ✗ cu toate testele fișierului, pe un procesor: **0 / 200** picate (prezis „cel puțin 1”). Doar cu cele două teste
  (`neschimbat reparat`): **107 / 300** picate, dintre care **19** exact ca la Kronos (rândul 122, `left: 0, right: 41`) — cauza e
  cea bănuită, dar cursa e mai rară decât credeam când rulează toate testele.
- (2) ✓ paza cu numele vechi: **30 / 30** picate, de fiecare dată; cu numele unice: 0 / 300, 0 / 100, 0 / 50.
- (3) ✓ programul neschimbat; un singur fișier schimbat; v4 cu fișierul nou: **237 trec, 0 picate, 4 sărite**; hub-ul: 279 / 0 / 4.

## `plin v11` — cele 47 de texte (M-70), întâi tabelele de traseu „Autostrada … (Franța)”; scrisă 26 dec ~15:05, ÎNAINTEA codului
Citit în sursă (arhiva 20261201, cele 47 de pagini): tabelele de traseu **nu au cap nici în sursă**; prima coloană are doar o
pictogramă cu text alternativ (`[[File:AB-AS.svg|30px|Ieșire]] 18 - …`, `…|Intersecție]]`) sau nimic, deci v10 scrie rânduri
care încep cu „ | ” și pierde „Ieșire” / „Intersecție”. Rândurile dublate din A63 („25 - Cestas”, „De la ieșirea 17 …”) sunt
**în sursă** (SURSA); „A50 / A50” din A50 sunt două pictograme diferite (început / sfârșit), cu același număr scris.
Ce fac: (a) pictograma mică (≤ 50 px) dintr-o celulă, cu text alternativ, → textul ei; (b) în tabelele fără nicio celulă de cap
și fără titlu, celulele goale nu se mai scriu (nici „ | ” la început); (c) în aceleași tabele, un rând scris la fel ca cel de
dinaintea lui iese.
Prezic: (1) toate cele 10 tabele de traseu din listă fără „ | ” la început și cu „Ieșire” / „Intersecție”; (2) pe arhiva
întreagă (551.002) se schimbă **între 15.000 și 60.000** de articole, aproape toate din (b); (c) scoate **sub 5.000** de rânduri;
(3) desfacerea veche rămâne la octet aceeași; (4) testele vechi trec toate, poate 1–3 așteptări de schimbat la (b).
### Rezultatele, scrise după probe, 26 dec ~16:05 (`SEMNE.md` §12)
- (1) ✓ toate cele 10 tabele de traseu: niciun rând cu „ | ” în față, „Ieșire” / „Intersecție” scrise (și „A50 / A50” o dată).
- (2) ✗ **4.166** de articole schimbate (prezis 15.000–60.000): tabelele fără nicio celulă de cap sunt mai rare decât credeam, iar
  după prima rulare am scos doar celulele goale din **fața** rândului (cele din mijloc țin locul valorilor lipsă: Eurovision,
  medaliile). (c) a scos **668** de rânduri ✓ (sub 5.000). Rândurile cu „ | ” în față: 25.531 → 16.768.
- (3) ✓ desfacerea veche la octet (`2815edc2…`). (4) ✓ testele vechi trec cu aceleași așteptări; doar numele versiunii în
  `formule.rs` și `proverbe_dictionar.rs` (`v3_tabel_de_iesiri…` a picat la prima formă, cu „Exit / Bridge” scrise, și trece
  iar neschimbat după paza englezească).
- N-am prezis: prima rulare aducea dublări noi (+16) din textele pictogramelor; cu pazele, 0 (71.467 = 71.467).

## `plin v12` — cele 14 texte necercetate din `SEMNE.md` §12.2 (+ 2 rânduri); scrisă 26 dec ~17:25, ÎNAINTEA codului
Citit în sursă (arhiva 20261201) toate cele 16 pagini. **SURSA (9):** Boală virală (o bară `|` lipsă în sursă: lista „Boli”
intră în celula „Transmitere”), Bătălia de la Kurahove („acumulareului” e scris așa), Cele șapte peceți (citatul e înaintea
titlului în sursă), Dellamorte Dellamore (numele scris de două ori în sursă), Franz Boehm (fraza e de două ori în sursă),
Fenomenul orfanilor („24,97” în sursă), Neyron („[a 10]” scris de mână în sursă), Cărți de identitate (cele 2 rânduri: legături
„[adresă Față]” și o adresă goală în sursă; Irlanda de două ori în sursă), Handbal 2023 (Herbert Müller e în două rânduri în sursă).
**Ale desfacerii (5):** (a) Faraoani — `<br>` din textul obișnuit dispare fără spațiu („Bál<br>int” → „Bálint”); (b) Nemzeti
Bajnokság II și Roderick Strong — semnul de notă `<sup>1</sup>` se lipește de cuvânt („CA Oradea1”, „(1)1”); (c) Royal Rumble —
un rând doar cu o imagine, în mijlocul unui paragraf, îl rupe în două („Mai” / rând gol / „multe femei …”); (d) Handbal 2023 —
șabloanele-țară cu cod (`{{FRA}}`, `{{SWE}}`) dau `[…]`. **Nelămurite:** Râul Kir (citările din listă dau `[…]`, „Static image”
e eticheta din sursă), Sclavia copiilor (nu găsesc tabelul), Refugiat urban (celulele goale de la coada rândului se scot; o
alegere, nu o greșeală sigură).
Ce fac: (a) `<br>` în afara tabelelor → un spațiu, doar între două semne care nu sunt albe; (b) `<sup>N</sup>` cu 1–2 cifre,
lipit după un cuvânt de cel puțin 2 litere care nu e unitate de măsură (m, km, cm …) sau după `)` / ghilimele → scos; exponenții
(după cifre, după o literă singură, după unități) rămân; (c) rândul care are doar legături spre fișiere, între două rânduri de
text, primul fără semn de sfârșit (`.!?:;`) → scos, ca paragraful să rămână întreg; (d) doar dacă paginile „Format:FRA” …
din arhivă arată că afișează numele țării: codul → numele țării, cu tabelul „Country data” pe care îl avem deja.
Prezic: (1) cele 5 texte reparate; (2) pe arhivă, articole schimbate: (a) 3.000–25.000, (b) 2.000–10.000, (c) 3.000–30.000,
(d) sub 3.000; (3) desfacerea veche la octet aceeași (`2815edc2…`); (4) 0 dublări „X X” noi; (5) testele vechi trec neschimbate.
### Rezultatele, scrise după probe, 26 dec ~18:10 (`SEMNE.md` §13)
- (1) ✗ parțial: **3 din 5** reparate (Faraoani, Nemzeti, Royal Rumble). Roderick Strong nu: regula „după `)`” scotea și
  exponenți adevărați (`(3.n)<sup>2</sup>`), am scos-o. (d) Handbal: neaplicat — „Format:FRA” afișează doar steagul, „Format:SWE”
  steagul și numele: nu se poate o regulă unică fără să scot din arhivă ce afișează fiecare din cele ~600 de pagini.
- (2) articole schimbate (MĂSURAT, v11 → v12, forma finală): 1.763 în total; (a) `<br>` 1.133 articole (prezis 3.000–25.000 ✗,
  mai rare), (b) 426 articole (prezis 2.000–10.000 ✗), (c) 486 articole (prezis 3.000–30.000 ✗: după ce am cerut ca
  primul rând să nu se termine cu o frază — fără notele de la coadă — au rămas puține).
- (3) ✓ desfacerea veche la octet (`2815edc2…`). (4) ✓ practic: dublări „X X” 71.467 → 71.468 — singura nouă e refrenul unei poezii populare, scris de două ori în sursă pe două rânduri (`<br>`). (5) ✓ testele vechi trec neschimbate (doar numele versiunii în
  `formule.rs` și `proverbe_dictionar.rs`); 288 trec, 0 picate, 4 la cerere.
- N-am prezis: patru rulări pe arhivă până la forma finală, fiecare oprită de o greșeală văzută la citirea a 14 articole la
  întâmplare: paragrafe lipite după note, exponentul după `)`, `E = mc<sup>2</sup>`, `DOOM<sup>2</sup>`, `1 milă<sup>2</sup>`.

## `plin v13` — șabloanele-țară cu cod (`{{FRA}}`, `{{SWE}}`, `{{ROU}}` …), `SEMNE.md` §13.1 (d); scrisă 26 dec ~19:25, ÎNAINTEA codului
Ce știu deja (citit în arhivă, înaintea predicției): 596 de pagini „Format:” cu nume din 3 majuscule (123 redirecționări);
după corp, 362 afișează steagul + o legătură (numele), 7 trec prin `{{drapelțară|X}}`, 19 prin `{{Drapel|X}}`, 208 altceva
(casete de navigare, legături externe, `#invoke` …). **Corectez §13.1 (d):** „Format:FRA” afișează și numele (`[[Franța]]`
după imagine), nu doar steagul — l-am citit greșit în sesiunea trecută. În articole: 169.269 de apeluri fără parametri cu nume
din 3 majuscule (FRA 36.681, UKR 11.265, BUL 6.131 …), încă nedespărțite pe felul paginii.
Regula: un apel **fără parametri** al unei pagini din felurile „steag + nume” / `drapelțară` / `Drapel` → numele afișat
(eticheta legăturii; la `drapelțară` numele din „Country data”); restul rămân ca azi (`[…]`).
Prezic: (1) testul nou (Handbal: coloana „Țară”) trece; (2) pe arhivă: 8.000–20.000 de articole schimbate; `[…]` scade cu
100.000–150.000 (din 740.941); (3) dublări „X X” noi: sub 100 (locurile unde numele e scris și lângă șablon); (4) desfacerea
veche la octet aceeași (`2815edc2…`); (5) testele vechi trec neschimbate (doar numele versiunii).
### Rezultatele, scrise după probe, 26 dec ~19:55 (`SEMNE.md` §14)
- (1) ✓ testul nou trece (Handbal: „Germania | Markus Gaugisch, …”; pe articolul adevărat, 0 `[…]` rămase).
- (2) ✗ articole schimbate: **2.785** (prezis 8.000–20.000; cele mai multe apeluri stau în puține articole — liste și tabele
  mari); `[…]`: −74.455 (prezis −100.000 … −150.000 ✗).
- (3) ✓ dublări noi: 6 (prima rulare 14; paza „alături” le-a adus la 6, toate văzute așa și pe pagină).
- (4) ✓ desfacerea veche la octet (`2815edc2…`). (5) ✓ testele vechi trec (doar numele versiunii în `formule.rs` și
  `proverbe_dictionar.rs`); 290 trec, 0 picate, 4 la cerere.
- N-am prezis: §13.1 (d) din sesiunea trecută era citit greșit („Format:FRA” afișează și numele).


## `plin v14` — conținutul ascuns (`display:none`, `visibility:hidden`), `SEMNE.md` §14.4; scrisă 26 dec ~21:05, ÎNAINTEA codului
Ce știu deja (numărat în arhiva 20261201, `5294ee26…`, wikitextul brut, înaintea predicției): etichete cu `style` care ascunde
conținutul — `<span … display:none>` **4.857** (175 de articole; cele mai multe chei de sortare din tabele: „338-08-02”, „.”,
„Chaeronea” înaintea textului văzut), `<div … display:none>` **103** (41 de articole; resturi ale uneltei de traducere,
`cx-template-editor-source`, cu sursa șabloanelor înăuntru), `<sup … display:none>` 3 (2), `<span … visibility:hidden>` **117**
(12; „&nbsp;†” pus doar ca să alinieze coloana), `<div … visibility:hidden>` 1. Pe pagină nimic din ele nu se vede.
Regula: eticheta cu `display:none` / `visibility:hidden` în `style` se scoate **cu tot conținutul** (cu imbricare pe același
nume); la `span` / `sup` / `small` închiderea trebuie să fie pe același rând, altfel nu ating nimic (și număr refuzul); doar
desfacerea plină.
Prezic: (1) testele noi trec (cheia de sortare înaintea datei, cheia „.”, `div`-ul de traducere pe mai multe rânduri, `†`
ascuns, eticheta neînchisă pe rând = neatinsă); (2) pe arhivă: 120–230 de articole schimbate; (3) dublări „X X” (`semne`)
scad cu 50–1.500 (cheia de sortare e de cele mai multe ori chiar textul văzut: „335 335 î.Hr.”); (4) `[…]` aproape neschimbat
(±300); (5) desfacerea veche la octet aceeași (`2815edc2…`); (6) discuțiile: cel mult 20 de fire schimbate din 9.230;
(7) testele vechi trec neschimbate (doar numele versiunii).
### Rezultatele, scrise după probe, 26 dec ~21:20 (`SEMNE.md` §15; predicția e din commitul `382169d01`, 20:58 — ora „~21:05” de sus e greșită)
- (1) ✓ testele noi trec (2 teste `v14_*`, 6 cazuri), din prima.
- (2) ✓ articole schimbate: **203** (prezis 120–230); etichete scoase 5.073 în 226 de articole (o parte erau în note și
  tabele lăsate deoparte, deci n-au schimbat textul).
- (3) ✗ dublări „X X”: 71.474 → 71.469 (−5; prezis −50 … −1.500). Cheia stătea de cele mai multe ori **lipită** de textul văzut,
  fără spațiu („18648 ianuarie”, „j5 ani”), deci numărătorul nu o vedea ca dublare; ce s-a reparat se vede în diferențe, nu în el.
- (4) ✓ `[…]`: 666.486 → 666.460 (−26).
- (5) ✓ desfacerea veche la octet aceeași (`2815edc2…`, refăcută aici).
- (6) ✓ discuțiile: 1 fir schimbat din 9.230 (aceleași id-uri).
- (7) ✓ testele vechi trec (doar numele versiunii în `formule.rs` și `proverbe_dictionar.rs`); 292 trec, 0 picate, 4 la cerere.
- N-am prezis: **13 celule goale noi** (5 articole) — celule cu doar cheia ascunsă, goale și pe pagină.

## `plin v15` — listele planetelor minore (tabelul deschis de `…/header1`, închis de `…/Ajutor`), `SEMNE.md` §14.4 (al doilea punct); scrisă 26 dec ~21:32, ÎNAINTEA codului
Ce știu deja (numărat pe ieșirea v14 și în wikitextul brut, înaintea predicției): **121.231** de rânduri cu marcaj `||` rămas,
în 1.613 articole; **115.074** dintre ele în paginile „Lista planetelor minore/…” (1.150 de pagini cu `{{List of asteroids/header1}}`,
`{{List of minor planets/header1}}` sau `{{Lista planetelor minore/header1}}` și, la coadă, `{{…/Helper|N}}`). Paginile „Format:”
din arhivă: `header1` scrie o frază de navigare cu `{{PAGENAME}}` + o căsuță de căutare, apoi `{| …` cu cele 5 coloane; `Ajutor`
(ținta lui `Helper`) scrie `{{Lista planetelor minore/footer}}` (= `|}`), un navigator cu `#expr` și o categorie. Șablonul de cap
stă între `<noinclude>` … `</noinclude>`, deci `{|` n-ar fi la început de rând.
Regula: (a) în desfacerea plină, etichetele `<noinclude>` / `<onlyinclude>` (doar etichetele; conținutul se vede când pagina e
citită direct) se scot înaintea șabloanelor; (b) trei piese noi în `plin_date` (din paginile arhivei, cu `proba/plin_date.py`):
din `header1` doar tabelul (de la `{|`), din `Ajutor` doar `{{…/footer}}`, `footer` întreg; redirecționările lor.
Prezic: (1) testul nou trece (o listă mică inventată → rânduri „Nume | Denumire provizorie | …”); (2) pe arhivă: 1.150–1.700 de
articole schimbate; rânduri cu `||` 121.231 → sub 8.000; (3) `[…]` aproape neschimbat (±500); dublări ±50; (4) `plin_date.rs`:
intrările vechi la octet aceleași (doar adăugări); (5) desfacerea veche la octet (`2815edc2…`); (6) testele vechi trec.
### Rezultatele, scrise după probe, 26 dec ~21:55 (`SEMNE.md` §16; predicția e din commitul `a62e3ce7e`, 21:26 — ora „~21:32” de sus e greșită)
- (1) ✓ testul nou trece (lista mică → capul și rândurile, fără `||`), din prima.
- (2) ✓ articole schimbate: **1.266** (prezis 1.150–1.700); rânduri cu `||`: 121.231 → **5.375** (prezis sub 8.000), planete: 0.
- (3) ✓ `[…]`: −37 (±500); dublări: 0 (±50).
- (4) ✓ `plin_date.rs`: intrările vechi la octet aceleași (doar adăugări; 2 nume ies din `RANDURI`, fiindcă au devenit piese).
- (5) ✓ desfacerea veche la octet aceeași (`2815edc2…`, refăcută aici). (6) ✓ testele vechi trec (doar numele versiunii).
- N-am prezis: **cele 300 de pagini-index** („Lista planetelor minore: 5001–6000”, `header1|main=yes`, doar subpagini
  transcluse): prima rulare le strica într-un rând fără sens; le-am pus paza (rămân ca la v14) și am refăcut rularea.

## `plin v16` — rândurile tabelelor de episoade (`{{Episode list}}`, `{{Episode table}}`) și `<includeonly>`, `SEMNE.md` §16.4; scrisă 26 dec ~23:10, ÎNAINTEA codului
Ce știu deja (numărat în wikitextul brut al arhivei 20261201, înaintea predicției; ieșirea v15 refăcută aici la octet, `d472a956…`):
**11.733** de apeluri `{{Episode list}}` / `{{Episode list/sublist}}` / `{{Listă episoade}}` / `{{Lista episoade}}` în **376** de
articole, 11.645 la început de rând; **5.805** dintre ele stau în parametrul `episodes=` al unui `{{Episode table}}` (464 de
apeluri, 210 articole). Pagina „Format:Listă episoade” (ținta lui `Episode list`) scrie rândul în HTML (`<tr>`, `<th>`, `<td>`):
o celulă pentru fiecare parametru dat (chiar gol), în ordinea EpisodeNumber, EpisodeNumber2, titlul („Title”, RTitle, „AltTitle”),
Aux1, DirectedBy, WrittenBy, Aux2, Aux3, OriginalAirDate, AltDate, ProdCode, Viewers, Aux4, apoi un rând cu ShortSummary, dacă
nu e gol. `/sublist` trece totul mai departe și ascunde rezumatul doar pe pagina numită în MainList (124 de apeluri, 4 articole:
pagina se numește chiar așa). `{{Episode table}}` e un modul (cap din parametri, apoi `episodes=`). `<includeonly>`: 305 bucăți în
84 de articole, aproape toate `MainList=<includeonly>…</includeonly>` în aceleași tabele de episoade.
Regula: (a) `<includeonly>…</includeonly>` scos cu tot conținutul (pe pagina citită direct nu se vede; neînchis = neatins);
(b) un apel `Episode list` la început de rând, într-un tabel, se scrie ca rând de tabel wiki (`|-`, `!` / `|` cu celulele de mai
sus), rezumatul pe rând separat; (c) `{{Episode table}}` → `{|` + capul (coloanele date, cu numele din modulul arhivei, dacă îl
găsesc) + rândurile din `episodes=` + `|}`.
Prezic: (1) testele noi trec; (2) pe arhivă: **330–450** de articole schimbate; tabele de episoade cu rânduri: 11.000–11.733 de
rânduri noi; (3) `[…]` ±2.000; dublări „X X” ±200; rânduri cu `||` 5.375 → ±100; (4) ieșirea crește cu 2–6 MB; (5) desfacerea
veche la octet (`2815edc2…`); (6) testele vechi trec (doar numele versiunii); (7) cele 4 articole cu MainList = propriul titlu
vor avea rezumate pe care pagina nu le arată (le număr, nu le repar: desfacerea nu știe titlul paginii).
### Rezultatele, scrise după probe, 27 dec ~00:10 (`SEMNE.md` §17)
- (1) ✓ testele noi trec (4 teste `v16_*`; două așteptări corectate de mine: rândurile goale dintre tabel și text, coloana goală scoasă).
- (2) ✗ articole schimbate: **657** (prezis 330–450): n-am prezis că `<includeonly>\n|}</includeonly>` taie tabele în afara episoadelor
  (26) și nici regulile mici adăugate după prima rulare (crucile `{{Dagger}}` / `{{Double-dagger}}` în alte articole: 134);
  rânduri: **11.586** ✓ (prezis 11.000–11.733).
- (3) ✗ `[…]`: −7.104 (prezis ±2.000; `{{Start date}}` din celule a cântărit mai mult); ✓ dublări +64 (±200, toate din sursă);
  ✗ rânduri cu `||`: −393 (prezis ±100).
- (4) ✓ ieșirea: +2,69 MB în cele 657 de articole (prezis 2–6 MB). (5) ✓ desfacerea veche la octet (`2815edc2…`).
- (6) ✓ testele vechi trec (doar numele versiunii). (7) ✓ cele 4 articole: rămân cu rezumatele (§17.4).
- N-am prezis: `{{Episode table}}` în mijlocul rândului (`….<onlyinclude>{{Episode table`, 7 articole) și rândurile lipite
  `}}{{Episode list` (Intrusul): prima rulare le lăsa; reparate, rulate din nou.

## plin v17 — rândurile cu `||` rămase (4.982 în 419 articole, `SEMNE.md` §17.4), scrisă 27 dec ~01:20 (commitul predicției), înaintea codului
Ce știu deja (numărat pe ieșirea v16 refăcută aici la octet, `30f6ba9f…`, și pe textul pregătit al celor 419 articole, cu
`examples/bare_pricini.rs`, înaintea oricărei schimbări în desfacere): rândurile cu `||` vin din tabele pe care desfacerea nu le
vede ca tabele. Pricinile, pe rânduri: (1) `{|` fără pereche **2.511** (83 de articole) — de cele mai multe ori un șablon
neînchis în sursă înăuntru (`{{nts|11.675 ||`, `{{flagathlete| … ||`, `{{centrat|</center>`, `{{FormatZahl|{{#expr:…`), un
`{{{Abbr|c}}` (trei acolade deschise, două închise) sau un tabel neînchis până la sfârșit (52 de tabele); (2) tabele deschise de
un șablon care nu e piesă: `{{Tabel cast}}` **913** (68), `{{awards table}}` **290** (21), apoi câte 10–20 (`{{Fb cl header}}`,
`{{International goals collapsed header}}`, `{{ÎnceputTabelRamsar}}`, `{{Monarhi - table header}}`, `{{Tabel standard}}`);
(3) tabel în tabel 289 (4); (4) restul, sub 300 (rânduri `|}` fără tabel, `{{s-start}}` neînchis, cod de program).
Pe toată arhiva (wikitextul brut fără comentarii): **331** de articole au acolade `{{` fără pereche, **99** au o acoladă rămasă
dintr-un `{{{` închis cu `}}`; piesele noi apar la început de rând: Awards table 186, Fb cl header 183, Fb cl footer 170, Tabel
cast 68, Monarhi 5, restul 1–2.
Regula (după documentația publică a analizorului: perechile de acolade se caută de la cea mai de sus a stivei, o rundă de 3
deschise închisă cu 2 lasă o acoladă literă, ce rămâne deschis la sfârșitul paginii se afișează ca literă; tabelele neînchise se
închid la sfârșitul paginii; celula `| X | Y` cu X fără `[[` ia X drept atribute, iar atributele nevalide nu se văd):
(a) acoladele fără pereche (și acolada rămasă din `{{{`) devin litere, înaintea pieselor: tabelul din jur se vede ca tabel; o celulă
`{{nts|11.675` iese `11.675`, ca pe pagină; în afara tabelelor rămân ca la v16 (`{{` literal); (b) piese noi din paginile arhivei:
`Tabel cast`, `Awards table`, `Fb cl header`, `Fb cl footer`, `International goals collapsed header`, `ÎnceputTabelRamsar`,
`Monarhi - table header`, `Tabel standard`, `Filmography table begin` (doar cele fără `#expr` / HTML); (c) un `{|` care rămâne
fără pereche după (a) și piese se închide înaintea primului titlu de secțiune (`==`) de după el, sau la sfârșitul textului.
Prezic: (1) testele noi trec, cele vechi trec (doar numele versiunii); (2) rânduri cu `||`: 4.982 → **1.000–1.800**; (3) articole
schimbate **450–900** (cele mai multe dintre cele 331 + ~300 cu piese noi); (4) `[…]` −1.000 … −6.000; dublări „X X” ±150;
(5) desfacerea veche la octet (`2815edc2…`); discuțiile: 0–5 fire schimbate; (6) din cele 419 de articole, cel puțin 300 au mai
puține rânduri cu `||`; niciun articol cu text pierdut în afara marcajului (citesc diferențele a 15 articole luate la întâmplare).
### Rezultatele, scrise după probe, 27 dec ~02:15 (`SEMNE.md` §18)
- (1) ✓ testele noi trec (8 teste `v17_*`; două așteptări corectate de mine: `{{nts|10.187}}` iese „10,187”, titlul păstrează
  spațiul de dinainte de `==`); cele vechi trec (doar numele versiunii): 305 / 0 / 4.
- (2) ✓ rânduri cu `||`: 4.982 → **1.194** (prezis 1.000–1.800). (3) ✓ articole schimbate **499** (prezis 450–900).
- (4) ✗ `[…]`: **−5** (prezis −1.000 … −6.000: n-am prezis că golurile câștigate în tabele se scad cu cele din infocasetele care acum
  se împerechează și ies); ✓ dublări −3 (±150).
- (5) ✓ desfacerea veche la octet (`2815edc2…`); ✗ discuțiile: **15** fire schimbate (prezis 0–5; tabelele de așezare din jurul
  mesajelor).
- (6) ✗ din cele 419 articole, **180** au mai puține rânduri cu `||` (prezis cel puțin 300: cele mari s-au rezolvat, multe mici nu);
  ✗ la prima rulare **am pierdut text** în ~20 de articole (tabelul neînchis înghițea textul de până la titlu) — găsit cu numărarea
  cuvintelor lipsă, reparat înaintea rulării finale (`SEMNE.md` §18.3); la rularea finală, pe 15 articole citite: nimic pierdut.
