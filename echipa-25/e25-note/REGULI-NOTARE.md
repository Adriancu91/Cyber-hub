# EC-1: cum se calculează exact N1–N5 și fișierele de rezultat (citit din cod)

Scris de `e25-note`, 23 dec 2026, din depozitul Kronos (`Adriancu91/cyberspace`, commit `8e5cefbc`), doar citit:
`unelte/examen_ec1.py`, `unelte/examen_chat.py`, `unelte/examen_formulari.py`, `unelte/examen_calcule.py`,
`unelte/romana_raspunsuri.py` (`norm`, `contine`), `module/model_conversatie.py` (`intrebarea`), `teste/test_examen_ec1.py`,
`docs/conversatie/ec1/MANIFEST.json`, `docs/preinregistrari/2026-12-22_os_conversatie_kc1.md`. Din OS (`Adriancu91/cyber-universe`,
`eea08362`): `user/src/bin/kronos.rs` (`--note-kronos`, `exam_positions`). Versiunea de Python a lui Kronos: **3.12.10**
(`docs/MUTARE_workstation.md`), deci Unicode 15.0 și `sum()` cu compensare (vezi §5). „Sigur” = drum urmărit de două ori.

## 0. Ce primește notarea (fișierele, fixate prin manifest)
- Înainte de a încărca modelul, unealta verifică SHA-256 la 6 fișiere din `MANIFEST.json` (setul N1, cele 3 examene, setul R1,
  tokenizerul); oricare diferit sau lipsă → refuz. Aceeași verificare se repetă la sfârșit. (sigur)
- Fișierul de ieșire nu are voie să existe deja (altfel refuz). (sigur)

## 1. Textul dat modelului
- `intrebarea(t, c="")` = `"Text: " + c.strip() + "\n"` (doar dacă `c.strip()` nu e gol) + `"Întrebare: " + t.strip() + "\nRăspuns:"`.
  `strip()` = `str.strip()` din Python: scoate de la margini caracterele cu `isspace()` (Unicode, inclusiv `\x1c`–`\x1f`, `\x85`,
  `\xa0`), nu doar spațiul. (sigur)
- **N2 / N4:** promptul e `intrebarea(p["intrebare"])` (fără text alături). (sigur)
- **N1:** promptul e câmpul `prompt` din `conv_tinut_deoparte.jsonl`, luat întocmai (la dialog are replicile de dinainte). (sigur)

## 2. Cât scrie modelul (N2, N4)
- Fără întâmplare: la fiecare pas, simbolul cu cel mai mare logit (argmax). Începutul: `codifica(prompt or " ")`. (sigur)
- Fereastra: ultimele `context` simboluri din prompt + cele scrise; cel mult **80** de simboluri noi. (sigur)
- Oprirea devreme (`completeaza_rand`): după fiecare simbol nou se decodează toate simbolurile noi; se oprește dacă textul
  conține `<|endoftext|>` sau dacă `text.lstrip()` conține `"\n"`. (sigur) Testul Kronos arată că răspunsul tăiat e același ca fără
  oprire; argumentul meu e la fel (după primul rând complet, ce urmează nu mai schimbă primul rând). (probabil — nu am rulat modelul)
- Un model care nu e `bpe` folosește `model.completeaza` fără oprire devreme. (sigur; nu privește OS-ul, care are doar `bpe`)

## 3. Tăierea răspunsului (`taie`, la fel în `examen_chat` și `examen_formulari`)
`text.split("<|endoftext|>")[0].strip().split("\n")[0].strip()`: tot ce e înainte de primul `<|endoftext|>`, fără spații la
margini, primul rând (doar `\n` desparte rândurile; `\r` sau `\u2028` nu), din nou fără spații la margini. (sigur)

## 4. Potrivirea cheii (`norm` + `contine`)
`norm(s)`, în ordinea asta (sigur):
1. `s.lower()` (Unicode complet: „İ” → „i” + punct combinant).
2. NFKD, apoi se scot toate caracterele cu clasă combinantă ≠ 0 („ă” → „a”, „ș” → „s”, „ﬁ” → „fi”, „²” → „2”, „１” → „1”).
3. Între o cifră și exact trei cifre urmate de capăt de cuvânt, un `.` sau un spațiu (orice `\s` Unicode) se scoate:
   „1.204” → „1204”, „1 000 000” → „1000000”; „1.2345” rămâne. „Cifră” = orice cifră zecimală Unicode (`\d`), „capăt de cuvânt”
   = următorul caracter nu e literă / cifră / `_` (Unicode) sau e sfârșitul. Toate potrivirile se caută pe textul de dinainte
   de pas.
4. Pe rezultat: o virgulă între două cifre devine `_` („2,5” → „2_5”, un singur cuvânt).
5. Orice șir de caractere care nu sunt `a–z`, `0–9`, `_` sau spațiu devine un spațiu; apoi cuvintele se lipesc cu câte un spațiu.
   (Cifrele care nu sunt ASCII și nu devin ASCII la pasul 2, de exemplu „٣”, contează la pasul 3, dar apoi se pierd.)

`contine(r, k)`: `b = norm(k)`; adevărat dacă `b` nu e gol și `" " + b + " "` apare în `" " + norm(r) + " "`, adică cheia apare
ca **cuvinte întregi**. Cheia goală (sau doar semne) → fals. (sigur)

## 5. N1 `conv_bpb` (biți pe octet doar pe răspunsuri)
- Pe fiecare înregistrare: `a = codifica(" " + raspuns.strip())`, `ids = codifica(prompt) + a` (codificate **separat**). Dacă
  `len(a) > context` → eroare, N1 nu se dă. Fereastra = ultimele `context + 1` simboluri din `ids`. (sigur)
- Modelul vede fereastra fără ultimul simbol; se adună `−ln p(simbolul următor)` (entropie încrucișată, în nați) pe **ultimele
  `len(a)` poziții**, adică exact pe simbolurile răspunsului. Biții = nați / `ln 2` (împărțire, `math.log(2)`). (sigur) În
  Python logiții sunt `float32` și suma o face torch în `float32`; OS-ul face log-sum-exp în `f64` — deci cifrele OS vs Windows
  diferă la a 6-a–a 7-a zecimală, nu la verdict. (probabil)
- Octeții = lungimea UTF-8 a șirului `" " + raspuns.strip()` (nu octeții simbolurilor). (sigur)
- Adunarea: pe fiecare fel (`chat_fapt`, `chat_social`, `chat_dialog`, `chat_calcul`, `text`, în ordinea primei apariții),
  biții și octeții se adună simplu, în ordinea înregistrărilor. Totalul biților = `sum()` din Python peste feluri; în Python
  3.12+ `sum()` pe numere cu virgulă folosește **compensarea Neumaier** (nu adunare simplă). `conv_bpb = biți / octeți`, la fel pe
  fiecare fel. (sigur: în Python 3.12.10 `sum([0.1]*10)` dă `1.0`, adunarea simplă dă `0.9999999999999999`)

## 6. N2 (examenul de chat, din 200)
- `perechi` cu `parte` `a` (150 de fapte), `b` (50 sociale) și `c` (4 doar informative, fără notă). (sigur, numărat în fișier)
- `a`: corect = `contine(raspuns, cheie)`. `b`: corect = măcar o expresie din `cuvinte_cheie[categorie]` apare (`contine`). (sigur)
- Răspunsul lipsă = `""`. `total = a + b`, `total_din = nr. a + nr. b` (= 200). `pe_categorie` = `"<corecte>/<toate>"` pe cheia
  `"<parte>_<categorie>"`, sortat. În plus (fără notă): `nu_scrie_pe_nedrept` = câte răspunsuri `a`/`b` conțin „nu scrie” după
  `lower()`. (sigur)

## 7. N4 (examenul de formulări, din 200)
- `parte` `calcul` (120) sau `social` (80). Social: ca la N2 `b`. Calcul: `examen_calcule.corect`, mai jos. (sigur)
- `total = calcule + sociale`, `total_din = 200`, `procent = round(100 · total / 200, 2)`, `pe_categorie` ca la N2,
  `nu_scrie_in_text` peste toate perechile. (sigur)
- **Numerele din răspuns** (`numere_din`): se caută, de la stânga, `(?<![\d.,])(\d{1,3}(?:\.\d{3})+|\d+)(,\d+)?(?!\d)` pe
  răspunsul **ne-normalizat** (cifre Unicode). Prima variantă e „cu punct de mii” (1–3 cifre, apoi grupe `.ddd`, cât mai multe,
  dar se renunță la ultima grupă dacă după ea vine o cifră); altfel un șir de cifre. Valoarea: cifrele fără puncte, întreg; cu
  `,ddd` după → număr cu virgulă (`float("<întreg>.<zecimale>")`). „1.234” → 1234; „1.2345” → 1 (restul e lipit de un punct sau de
  o cifră, deci nu mai e număr); „2,5” → 2.5; „2,0” → 2.0, care e **egal** cu 2. (sigur)
- **Corect la calcul** (toate, sigur): (1) rezultatul e printre numere și toate numerele sunt dintre {a, b, rezultat}; (2) dacă
  numerele nu sunt exact `[rezultat]`: se scot câte o dată a și b (dacă apar), iar ce rămâne trebuie să fie nevid și numai
  rezultatul; (3) după fiecare `=`, primul număr din bucata următoare (căutat doar în bucata aceea) trebuie să fie rezultatul.
- Un număr cu peste 4.300 de cifre face Python să se oprească cu eroare (limita lui `int()`); crate-ul îl socotește doar „alt
  număr”. Cu 80 de simboluri nu se poate întâmpla. (sigur)

## 8. Nepotriviri cod ↔ pre-înregistrare
Nu am găsit niciuna: N1 ≤ 1,10, N2 ≥ 26/200, N4 ≥ 44/200, 80 de simboluri, tăierea și formatul promptului din pre-înregistrare și
din manifest sunt cele din cod. Două lucruri țin de calculatorul pe care rulează (nu de cod) și le-am lămurit: versiunea
de Python (3.12.10 la Kronos: compensarea din `sum()`, Unicode 15.0 — crate-ul e făcut pe ele) și faptul că OS-ul numără altfel octeții la examenele lui de bpb
(octeții simbolurilor), pe când N1 numără octeții textului (scris în `LEGARE.md`).

## 9. Verificarea
Vectorii din `vectori/vectori.json` (Python 3.12.10, unealta neschimbată) dau același verdict cu crate-ul `note_ec1` la toți (vezi `PREDICTIE.md`, „Ce a ieșit”): `cargo test` în `note_ec1/`.

---

*Secțiunile 10–12 adăugate pe 23 dec 2026, 18:25 (pașii 5–6), din Kronos commit `bed0c4e` (față de `8e5cefbc` s-a schimbat
doar un fișier de 20 de răspunsuri în `docs/`; uneltele sunt aceleași): `unelte/examen_calcule.py`, `unelte/romana_raspunsuri.py`
(`taie`, `spune_nu_scrie`, `nota_*`, `noteaza`, `numere`, `numar_intreg`, `cuvant_principal`), `unelte/ortografie_ro.py`
(`citeste_lista`, `citeste_exceptii`, `Cunoscute`), `unelte/examen_ec1.py` (`noteaza`, `tabel_20`).*

## 10. N3 (examenul de calcule, din 200)
- Răspunsul: ca la N2 (80 de simboluri, `intrebarea(p["intrebare"])`, oprirea și tăierea de la §2–§3). (sigur)
- Corect = `examen_calcule.corect` (§7, aceeași funcție). (sigur)
- Nota: `pe_operatie` și `pe_formulare` = `"<corecte>/<toate>"` pe câmpurile `operatie` / `formulare`, **în ordinea primei
  apariții** (nesortate, spre deosebire de N2 / N4); `total` = suma corectelor, `total_din` = nr. perechilor;
  `nu_scrie_in_text` = câte răspunsuri au „nu scrie” după `lower()`; `fara_niciun_numar` = câte răspunsuri nu au niciun
  număr (`numere_din` gol). Răspunsul lipsă = `""`. (sigur)

## 11. N5 (R1 pe setul ascuns de 500)
- Răspunsul: promptul e câmpul `prompt` al perechii, **întocmai**; cel mult **64** de simboluri, aceeași oprire devreme;
  tăierea o face `noteaza` (`romana_raspunsuri.taie`, aceeași regulă ca §3). (sigur)
- **Corect** (`nota_corect`), în ordinea asta: `fel` în (`da_nu`, `instr_da_nu`) → primul cuvânt din `norm(r)` = `norm(cheie[0])`;
  `fel` în (`nu_scrie`, `instr_nu_scrie`) → `contine(r, "Nu scrie în text.")`; perechea are `numar` → `numar` e printre
  `numere(r)` și nu „spune că nu scrie”; altfel toate bucățile din `cheie` apar (`contine`) și nu „spune că nu scrie”. (sigur)
- „Spune că nu scrie” = una din „nu scrie”, „nu se spune”, „nu apare”, „nu este scris”, „nu e scris”, „nu stiu”, „nu sunt
  sigur”, ca cuvinte întregi în `norm(r)`. (sigur)
- `numere(r)`: pe textul ne-normalizat, `\d+(?:[.,]\d+)*` (cifre Unicode) de la stânga; o bucată fără `.`/`,` e un întreg;
  cu `.`/`,`: dacă prima grupă are 1–3 cifre și toate celelalte exact 3, cifrele lipite („1,091” = „1.091” = 1091),
  altfel nu e număr („2,5”). (sigur)
- **În temă** (`nota_in_tema`): refuz → „spune că nu scrie”; are `numar` și numărul apare → da; altfel una din: `subiect`,
  `cuvant_principal(subiect)` (dacă subiectul nu e gol), bucățile din `cheie` apare (`contine`). `cuvant_principal`: se scot
  `(...)` (de la `(` la primul `)`), cuvintele `[\w'-]+`, dintre cele de ≥ 3 caractere (dacă există) cel mai lung, primul la
  egalitate. (sigur)
- **Limbă curată** (`nota_limba`): nu are `<|` sau `|>`; cuvintele = `[A-Za-zĂÂÎȘȚăâîșțÀ-ÖØ-öø-ÿ'’-]+` sau
  `\d+(?:[.,]\d+)*`; între `minim` și 60 de cuvinte, unde `minim` = min(2, câte cuvinte are referința `raspuns`); cel
  puțin 90 % (`stiute < 0.9 · n` → nu) sunt „știute”: număr, sau `lower()` fără `'’-` la margini e în lista de cuvinte
  cunoscute sau în excepții sau (`lower()` întreg) printre cuvintele promptului, sau e un cuvânt cu majusculă care nu e
  primul; niciun cuvânt (cu litere mici) de 3 ori la rând. `limba_curata_min2` = aceeași cu `minim` = 2. (sigur)
- **Lista de cuvinte** (`citeste_lista`, `date/conversatie/cuvinte_ro.txt`): rândurile lui `splitlines()` (rupe și la `\r`,
  `\v`, `\f`, `\x1c`–`\x1e`, `\x85`, `\u2028`, `\u2029`), cele ne-goale; `cuvânt<TAB>număr` (număr lipsă = 1, citit cu
  `int()`). Un cuvânt fără diacritice **nu** e cunoscut dacă aceeași formă cu diacritice (ă/â→a, î→i, ș→s, ț→t) are un număr
  ≥ 20 × numărul lui. **Excepțiile** (`date/conversatie/exceptii_ortografie.txt`; lipsă = niciuna): rândurile ne-goale care nu
  încep cu `#`, fără spații la margini, cu litere mici. (sigur)
- Nota: pe toate, pe instrucțiuni (cele 8 feluri `instr_*`), pe „vechi” (restul) și pe fiecare fel (sortat):
  `n` și procentele corect / în temă / limbă curată / limbă curată min. 2 = `round(100 · corecte / n, 2)` (0,0 la `n` = 0),
  `R1` = `round((corect + în temă + limbă) / 3, 2)`; `scor_R1` = `R1` pe toate. (sigur)

## 12. Fișierele de rezultat
- **Raportul** (`--iesire`): `json.dumps(rez, ensure_ascii=False, indent=1, default=str)`, scris ca octeți UTF-8, **fără rând
  nou la sfârșit**. Cheile, în ordine: `model`, `fisier_model`, `sha256_model_inainte`, `sha256_model_dupa`, `dispozitiv`,
  `manifest_sha256`, `N1` (`conv_bpb`, `octeti`, `inregistrari`, `pe_fel`), `N2` (doar `a`, `b`, `total`, `total_din`,
  `pe_categorie`), `N3` (toată nota, §10), `N4` (toată nota, cu `procent`), `N5` (`toate`, `instructiuni`, `vechi`,
  `pe_fel`, `scor_R1`; fiecare cu `n`, `corect`, `in_tema`, `limba_curata`, `limba_curata_min2`, `R1`), `secunde` (`N1`…`N5`,
  `total`, fiecare `round(…, 1)`), `douazeci`, `raspunsuri` (`N2`/`N3`/`N4`: `examen`, `id`, `intrebare`, `raspuns`,
  `corect` — la N2 partea `c` are `null`; `N5`: `id`, `raspuns` tăiat, `corect`, `in_tema`, `limba_curata`). (sigur)
- Numerele cu virgulă se scriu ca `repr()` din Python („50.0”, „1e-05”, „1.961240664710072e-05”, „1e+16”); șirurile scapă
  doar `"`, `\` și caracterele sub 0x20 (`\n`, `\t`, …, restul `\u00XX`), restul rămân ca atare. (sigur)
- `fisier_model` = `str(Path)` și `douazeci` = `str(cale relativă)`: **în Windows cu `\`** (de exemplu
  `docs\conversatie\ec1\20_raspunsuri_S218_kc1.md`, în JSON cu `\\`). `model` = numărul experimentului sau numele
  dosarului fișierului `.pt`. (sigur pentru cod; forma cu `\` din Windows: probabil, n-am văzut un raport `--iesire` real)
- **Cele 20** (`docs/conversatie/ec1/20_raspunsuri_<model>.md`, scris doar dacă nu există): `random.Random(2216).sample(
  rezultate N2 + rezultate N4, 20)` (Mersenne Twister și `sample` din Python 3.12: la peste 21 + 4^⌈log₄ 60⌉ = 85 de rezultate,
  cu mulțimea celor aleși); tabelul are titlul, o notă, capul de tabel și 20 de rânduri
  `| nr | examen | id | întrebare | răspuns | corect/greșit |  |`, cu `|` → `\|` și rând nou → ` ⏎ ` doar în întrebare și
  răspuns; `None` la N2 `c` se scrie „greșit”; rândurile cu `\n`, unul la sfârșit. (sigur; alegerea verificată și pe
  fișierul real `20_raspunsuri_S218_kc1.md`: aceiași 20 de identificatori)
- Pe ecran unealta mai scrie un rând JSON cu N1 rotunjit la 4 zecimale; nu e fișier, nu intră în probă.

## 13. Nepotriviri găsite la pașii 5–6
- **N5 citește două fișiere care nu sunt în `MANIFEST.json`**: lista de cuvinte `date/conversatie/cuvinte_ro.txt` și
  excepțiile `date/conversatie/exceptii_ortografie.txt` (prin `romana_raspunsuri.noteaza` → `ortografie_ro`). Docstring-ul
  uneltei spune că manifestul are „SHA-256 pentru tot ce citește examenul”; pentru N5 nu e așa (o listă schimbată schimbă
  „limbă curată” fără refuz). Pre-înregistrarea K-C1 dă N5 „doar notat, fără prag”, deci nu atinge verdictul K-C1. Scris la
  Blocaje; la Kronos nu repar nimic.

## 14. Verificarea pașilor 5–6
`vectori/fa_raport.py` rulează `examen_ec1.noteaza` adevărat pe 5 dosare de probă (200 de perechi N3, 600 R1, 400 N2 + N4,
136 N1); `cargo test` (`tests/raport.rs`) refă raportul și cele 20 din aceleași intrări: **identice la octet** (SHA-256 și
lungimea) la toate 5. Vezi `PREDICTIE.md`.
