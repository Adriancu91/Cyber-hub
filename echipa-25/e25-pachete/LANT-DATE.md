# LANT-DATE — de la sursa publică brută la șirul de simboluri (runda a treia, pasul 9)

Inventar scris de `e25-pachete`, 23 dec 2026, din depozitul Kronos `Adriancu91/cyberspace` (doar citire, commit
`b57b202f`). Rândurile (`fișier:rând`) sunt cele citite. Coloana „verificat”: **sigur** = drum urmărit de două ori (citit
și refăcut în crate cu probă de aur); **citit** = citit o dată, fără probă (deci „probabil”). Totul e citire de cod și
SIMULARE pe procesor; datele lui Kronos (`date/`, `lucru/`) nu sunt în Git și nu le-am văzut.

## 0. Lanțul pe scurt

```
W2 (textul liniei, 1.341.190.791 simboluri):
  internet ─descarca_date_ws.py─▶ date/ws/brut/<sursa>/  ─curata_date_ws.py─▶ date/ws/curat/<sursa>/antrenare.txt
  internet ─module/date_tinystories.py (prin pregateste_tinystories_tot.py)─▶ date/tinystories_tot/antrenare.txt
  numere_ws.text_numere (sămânța 0) ─antreneaza_tokenizer_ws.scrie_numere─▶ date/ws/curat/numere/antrenare.txt
       └──────────── pregateste_amestec_ws.scrie_amestecul ───────────▶ date/ws/amestec/antrenare.txt + info.json
  antreneaza_tokenizer_ws.py (pe felii din aceleași surse) ─▶ date/ws/bpe_16384.json (tokenizerul, SHA-256 2fcb9937…)
  amestec + tokenizer ─pregateste_amestec_ws.py (read_text, codificare)─▶ lucru/cache/simboluri_be12c6d88276d79d.pt
       ─date_bucati.py scrie --marime 50000000─▶ lucru/bucati/w2_amestec_be12/ (27 bucăți + index.json)
       ─harta_surse_w2.py─▶ lucru/laborator/harta_surse_w2.json (intervalele surselor, `parte_reala`)

Conversația (8.913.851 simboluri):
  date/ws/curat/wikipedia_ro + șabloane scrise de noi ─romana_raspunsuri.py / conversatie_tipuri.py / conversatie_chat.py
       ─▶ lucru/conversatie_chat6/antrenare.jsonl (S131)  ─lucru/cascada/S217_proba/pas.py (NU e în Git)─▶
       lucru/cache/simboluri_conv_ec1_s217.pt ─date_bucati.py scrie─▶ lucru/bucati/conv_ec1_be12/
Apoi: pachet_os_amestec.py sir (W2 + conversație) → pachetul S219 (făcut deja fără Python: FORMAT.md §13).
```

## 1. Veriga cu veriga — W2

| # | Unealta (rânduri) | Intră | Iese | Ce face | Determinist? | Verificat |
|---|---|---|---|---|---|---|
| 1 | `unelte/descarca_date_ws.py` (tabelul `SURSE` 43–108) | rețeaua: Hugging Face (Wikipedia `20231101.ro`, Wikisource `20231201.ro`, FineWeb-2 `ron_Latn`, fabule, cod instruct, The Stack smol/dedup) și OPUS (Tatoeba v2023-04-12, Europarl v8) | `date/ws/brut/<sursa>/`, `date/ws/brut/surse.json` (licența, revizia, mărimea, SHA-256 per fișier) | citește licența de pe fișă (`HfApi().dataset_info`, 128–129), refuză seturile închise sau cu altă licență (139–142), descarcă la revizia de atunci (`revision=fisa["revizie"]`, 170) | **nu** (rețea; revizia nu e fixată în cod, doar notată; ora în `surse.json`) | citit |
| 2 | `unelte/curata_date_ws.py` (333 rânduri) | `date/ws/brut/<sursa>/*.parquet` (pyarrow, în ordinea `sorted(rglob)`, pe grupe de rânduri, 97–106), `*.zip` OPUS (109–119), The Stack `*.json` / parquet (139–176) | `date/ws/curat/<sursa>/antrenare.txt`, `validare.txt`, `info.json`; `date/ws/brut/cod_stack_atribuiri.jsonl`; `docs/DATE_surse.md` (`--raport`) | regulile din §3 | **da** (în afară de `curatat`, ora din `info.json`); depinde de versiunea Unicode a lui Python (NFC, `lower`, `isalpha`): 3.12 = Unicode 15.0 | **sigur** (proză + cod simplu: portat în crate, proba de aur §4) |
| 3 | `module/date_tinystories.py` prin `unelte/pregateste_tinystories_tot.py` (config `laptop_antrenare_lunga_2.toml:33`: 2.230 MB, validarea din `date/tinystories_r2`) | rețeaua: `TinyStoriesV2-GPT4-train.txt` (`resolve/main`, fără revizie, 37; citire pe intervale de octeți, 43–59) | `date/tinystories_tot/antrenare.txt`, `validare.txt` (copiată octet cu octet din `tinystories_r2`), `info.json` | taie la `<|endoftext|>`, `strip()` pe fiecare poveste, aruncă prima și ultima bucată (pot fi tăiate) (64–67); scoate poveștile identice cu cele din validare (100–104); scrie `"\n<|endoftext|>\n".join(...) + "\n"` cu `write_text` **fără `newline=`** (70–75) | da, dacă fișierul de pe internet nu s-a schimbat (fără revizie fixată) | **sigur** (runda a patra: pregătirea portată, pe text de umplutură, FORMAT.md §18) |
| 4 | `unelte/numere_ws.py` `text_numere(octeti, samanta=0)` (309–320) | nimic | textul cu numere (bucăți de 6–30 de rânduri, despărțite de `<|endoftext|>`) | 6 feluri de rânduri cu ponderi (303–306); `random.Random(0)`; `scrie_numere` îl scrie o dată, 260.000.000 de octeți (`antreneaza_tokenizer_ws.py:46, 52–58`) | **da** (sămânță fixă, fără ceas) | **sigur** (runda a patra: portat, 260 MB identici, FORMAT.md §16) |
| 5 | `unelte/pregateste_amestec_ws.py` `scrie_amestecul` (52–82) | `AMESTEC` (`antreneaza_tokenizer_ws.py:38–44`): 45 % TinyStories (întreg), 35 % română (Wikipedia .30, FineWeb-2 .30, fabule .20, Wikisource .10, Europarl .08, Tatoeba .02), 15 % cod (The Stack .90, cod instruct .10), 5 % numere | `date/ws/amestec/antrenare.txt` + `info.json` (octeții și `parte_reala` pe surse) | mărimea totală = mărimea TinyStories / 0,45; din fiecare altă sursă ia **începutul**, `int(total × parte × parte_sursă)` octeți, tăiat după ultimul `<|endoftext|>\n` întreg (`inceputul`, 38–49); pune `\n` și `<|endoftext|>\n` la capăt dacă lipsesc (68–71); octeții se lipesc neschimbați (`read_bytes`) | **da** | **sigur** (runda a patra: portat, FORMAT.md §17) |
| 6 | `unelte/antreneaza_tokenizer_ws.py` | felii de 8 MB din aceleași surse (≤ 400 MB / sursă, 45–47, 65–70) | `date/ws/bpe_16384.json` | numărare în paralel (ordinea păstrată), BPE cu egalitățile rupte după (-n, pereche) | **nu exact**: lipirile depind de ordinea internă a `set`-urilor CPython (măsurat în runda a patra: 14 / 200 de tabele mici cu frecvențe reale își schimbă lipirile, 0 / 200 cu întregi; `proba/ordine_set_bpe.py`); fișierul are și ora (227–231) | **sigur** (măsurat); neportat, vezi Î14 |
| 7 | `pregateste_amestec_ws.py` `main` (164–186) + `module/model_continuu.py` `cale_simboluri` (53–62) | amestecul (citit cu `read_text`: `\r\n` → `\n`), tokenizerul | `lucru/cache/simboluri_<SHA-1[:16] din text + octeții tokenizerului>.pt` (int16) | codificare în bucăți tăiate după un `<|endoftext|>` (`bucati_intre_texte`, 107–118), în paralel, în ordine | **da** (simbolurile) | **sigur** (tokenizerul în runda 1; tăierea, `read_text` și numele din cache în runda a patra, FORMAT.md §20) |
| 8 | `unelte/date_bucati.py scrie` | `.pt` | `bucata_NNNNN.bin` + `index.json` | FORMAT.md §11 | bucățile da; `index.json` are ora / mașina | **sigur** (runda 2) |
| 9 | `unelte/harta_surse_w2.py` | bucățile W2, amestecul, `info.json` al amestecului, tokenizerul | `harta_surse_w2.json` | granițele surselor = octeții din `info.json` minus `\r\n`-urile fiecărei surse (9–10, 186–194), căutate exact în suma octeților simbolurilor; cinci verificări (202–245) | da (în afară de `secunde`) | **sigur** (runda a patra: portat, FORMAT.md §21) |

**De știut (probabil, din cod, fără date):** amestecul are `\r\n` doar pentru că unele fișiere de intrare au fost scrise pe
Windows cu `write_text` fără `newline=` (de ex. TinyStories, rândul 3); de aceea harta scade `\r\n`-urile. Pe Linux
aceleași unelte ar scrie `\n`: **simbolurile ies la fel** (codificarea vede textul după `read_text`), dar octeții din
`info.json` și SHA-256 ale fișierelor de text diferă. Întrebarea Î9 (§5).

`unelte/hrana_fineweb_rest.py` **nu** e parte din W2: face „hrana” separată (restul FineWeb-2 după tăietura din veriga 5,
fără textele care seamănă cu examenele), alt cache (`simboluri_091ad4c5d9a38ff3.pt`).

## 2. Veriga cu veriga — conversația

| # | Unealta (rânduri) | Intră | Iese | Ce face | Determinist? | Verificat |
|---|---|---|---|---|---|---|
| C1 | `unelte/romana_raspunsuri.py construieste` (S76a) + `unelte/conversatie_tipuri.py antrenare` (705–727) | `date/ws/curat/wikipedia_ro/antrenare.txt`, `docs/conversatie/conversatie_simpla.json` | `lucru/romana_raspunsuri_r2/antrenare.jsonl` | perechi după reguli din primele paragrafe Wikipedia (răspunsul = propoziții ale articolului) + șabloane; amestec cu `Random(109)` (712–717) | da (semințe fixe) | citit |
| C2 | `unelte/conversatie_chat.py` (pașii `perechi`, S116: `Random(1126)`, 1556–1569) | Wikipedia curată (`conversatie_wikipedia.SURSA`, 284–293), șabloane din cod (61–80, 452–508) | `lucru/conversatie_chat/perechi.jsonl` | fapte și dialoguri scoase cu expresii regulate din Wikipedia, puse în șabloane | da | **sigur** în afară de bucățile interzise și examen (rundele 6–7: filtrul pe articol, ortografia, faptele, pasul `perechi` portate și dovedite, FORMAT.md §23–§24); bucățile interzise: de făcut de Kronos (§8) |
| C3 | `unelte/conversatie_chat.py formulari4` (`DOSAR6`, `SAMANTA_FORMULARI4 = 1131`, `ORI_R2_6 = 3`: 1342–1345; `_pas_amestec_s129` 1362–1466) | C1 × 3, C2 (chat) × 5, calcule generate × 4 | `lucru/conversatie_chat6/antrenare.jsonl` (166.475 înregistrări) | scoate bucățile comune cu examenele (6 / 8 cuvinte, 1395–1414), amestecă cu `Random(1131)` | da | **sigur** cu examenele date ca mulțimi (runda a opta: generatoarele, filtrele și amestecul portate și dovedite pe un filtru de probă, FORMAT.md §25); proba cu examenele adevărate: de făcut de Kronos (§9) |
| C4 | `unelte/s217_conversatie_pas.py curata` (copia S226 a lui `lucru/cascada/S217_proba/pas.py`, în Git din Kronos `7f95261`, Î10) | `conversatie_chat6`, cele 1.500 ținute deoparte (EC-1), cele 3 examene, R1, sursele excluse | `simboluri_conv_ec1_s217.pt` → `conv_ec1_be12` | scoate înregistrările care ating ce e ținut deoparte (7 motive, cu memoria pe cheie), caută pe text, forma `prompt + " " + raspuns.strip() + "\n<|endoftext|>\n"` | da | **sigur** cu intrările date ca fișiere (runda a treisprezecea: `pachet_kronos::c4`, programul `c4`, §10 mai jos, FORMAT.md §35); proba cu fișierele adevărate: de făcut de Kronos |

În lanțul C1–C3 nu intră niciun alt AI (nici profesorul Qwen, nici traducerea automată): `genereaza_conversatie.py`
(Qwen), `traduce_conversatie.py` (traducere automată) și `nu_stiu_ro.py` scriu în `date/conversatie/`, pe care C3 nu-l
citește (C3 folosește din `genereaza_conversatie` doar funcții mici: `bucati`, `normalizat`). Excepție de notat:
`conversatie_simpla.json` (intră în C1, 525 de înregistrări rămase după S217) e marcat „scris de Claude Code” —
nu e text scris de oameni; întrebarea Î11.

## 3. Regulile curățării (veriga 2), cum le-a portat crate-ul (`pachet_kronos/src/curatare.rs`)

Pentru fiecare text (în ordinea fișierelor, `curata` 187–236):
1. **Textul unui rând parquet:** valorile coloanelor, fiecare cu `strip()`, unite cu `\n\n`; rândul se sare dacă o valoare
   nu e text (`texte_parquet`, 97–106). Coloanele: `text` (Wikipedia, Wikisource, FineWeb-2), `fable` (fabule),
   `instruction` + `response` (cod instruct) (`SURSE`, 63–74). → `curatare::din_coloane`.
2. **`normalizeaza`** (76–81), în ordinea asta: `\r\n` → `\n`, `\r` → `\n`; forma compusă NFC; se numără `ş ţ Ş Ţ` (cu
   sedilă); se înlocuiesc cu `ș ț Ș Ț`; se scot caracterele de control `\x00–\x08 \x0b \x0c \x0e–\x1f \x7f`, U+200B, U+FEFF
   (`CONTROL`, 48); se scoate `<|endoftext|>` (o trecere, de la stânga); spațiile / tab-urile dinaintea unui `\n` se scot
   (`SPATII_LA_CAPAT`, 50); 3 sau mai multe `\n` → `\n\n` (`RANDURI_GOALE`, 49); `strip()`. → `curatare::normalizeaza`,
   cu NFC și `strip` din `text_py`.
3. **Prea scurt:** sub `minim` caractere (300 Wikipedia / FineWeb-2, 200 Wikisource / fabule, 80 cod instruct).
4. **Stricat** (`e_stricat`, 84–90): are „�”; sau potrivirile `STRICATE` (52: `Ã` + un caracter U+0080–U+00BF, `Ä` + `ƒ‚`,
   `È` + `™›˜š`, `Å` + `£Ÿžş`, `â€` + `œžš™˜¦”`) × 500 > lungime; la proză și: printre primele 5.000 de caractere, cele cu
   `isalpha()` sau `isspace()` sunt sub 75 %. → `curatare::e_stricat`.
5. **Duplicat:** amprenta = BLAKE2b de 8 octeți peste `" ".join(text.lower().split())` (93–94), deja văzută. →
   `curatare::amprenta` (cu `lower()` al lui Python: sigma finală, „İ” → două caractere).
6. **Validare:** primii 4 octeți ai amprentei (big-endian) % 100 == 0 (223), altfel antrenare. Se scrie
   `text + "\n<|endoftext|>\n"` (fișiere deschise cu `newline="\n"`, 201–202); octeții numărați = UTF-8 + 15 (228).
7. **Limita:** după ce antrenare + validare ajung la `limita_gb × 1e9` (FineWeb-2: 3,0; The Stack: 0,68) se oprește (197, 229–230).
8. **`info.json`** (235–238): numărătorile, `minim_caractere`, `limita_gb`, SHA-256 ale celor două fișiere, ora `curatat`;
   `write_text` fără `newline=` (pe Windows: `\r\n`).

**Portate în runda a patra (FORMAT.md §19):** perechile OPUS și The Stack, de mai jos. **Neportate:** doar citirea zip / JSON pe rând / parquet. Ce scria aici înainte: citirea parquet / zip (formate binare; în OS le-ar citi altă unealtă sau ar veni ca text
deja scos), perechile OPUS (`texte_perechi`: `strip`, raportul lungimilor 0,3–3,3, `EN: …\nRO: …`) și The Stack (licențele
permisive, mărimea 200–100.000 de octeți, rândurile, „generat automat”, fără înlocuirea sedilelor, atribuirile).

## 4. Proba de aur a verigii portate

`proba/proba_aur_3.py` rulează `unelte/curata_date_ws.py` (SHA-256 `2383adcb…`) neschimbat, Python 3.12.3 + pyarrow 25.0.1,
pe: 28 de texte scrise de noi pentru cazurile rare + 127 de articole din fișierul Wikipedia folosit de Kronos
(`20231101.ro/train-00000-of-00002.parquet`, SHA-256 `3caae45c…`, același ca în `docs/DATE_surse.md`; primele articole de
cel mult 6.000 de octeți) și 8 rânduri de cod instruct scrise de noi. Rezultatul: `PREDICTIE.md`, `FORMAT.md` §15.

## 5. Ce e determinist și ce nu; întrebările noi

- **Deterministe** (se pot reface exact fără Python, dacă ai intrarea): 2, 4, 5, 7, 8, 9, C1–C3 (semințe fixe, ordine fixă).
  Portate și dovedite: 2, 3, 4, 5, 7, 8, 9, C2 (fără bucățile interzise), C3 (cu examenele ca mulțimi). Rămân: C1 (Î11 și
  examenele vechi + setul „ascuns”, vezi §9), C4 (Î10).
- **Nedeterministe sau nefixate:** 1 și 3 (rețeaua; TinyStories fără revizie fixată), 6 (fișierul tokenizerului are ora),
  câmpurile de ceas din `info.json` / `index.json` / hartă, C4 (codul lipsește).
- **Î9** — capetele de rând: fișierele de text de pe Windows (TinyStories, poate și altele) au `\r\n`; dacă lanțul se
  reface pe Linux / în OS, Kronos vrea aceleași SHA-256 ale textelor (atunci crate-ul scrie `\r\n` ca Windows) sau doar
  aceleași simboluri (atunci `\n` e mai simplu, iar harta nu mai are de scăzut nimic)?
- **Î10** — `lucru/cascada/S217_proba/pas.py` (veriga C4) nu e în Git: fără el, șirul de conversație nu se poate reface
  din sursă. Se poate pune în Git?
- **Î11** — `docs/conversatie/conversatie_simpla.json` e scris de un asistent AI, nu de oameni: rămâne în conversația
  pentru OS (legea lui Kronos)?
- **Î12** — `date/ws/brut/surse.json` (reviziile întregi și sumele tuturor fișierelor brute) nu e public; în
  `docs/DATE_surse.md` sunt doar primele 10 cifre ale reviziei și suma primului fișier. Pentru refacere în OS ar trebui
  publicat manifestul (adresă, revizie, mărime, SHA-256, licență).
- **Î13** (runda a patra) — TinyStories, 45 % din amestecul W2 (verigile 3 și 5), e scris de alt AI: fișierul se
  numește `TinyStoriesV2-GPT4-train.txt` (`module/date_tinystories.py:37`). E aceeași întrebare ca Î11, dar pentru partea
  cea mai mare a textului: e compatibil cu legea lui Kronos? (Proba mea n-a folosit TinyStories: doar text de umplutură.)
- **Î14** (runda a patra) — antrenarea tokenizerului (veriga 6) nu se poate reface exact fără Python: `antreneaza_din_frecvente`
  adună frecvențe reale (`n × greutate`) în ordinea în care CPython parcurge `unde.pop(pereche)` (un `set` de întregi), iar
  coada folosește egalitatea exactă `-minus_n != perechi[...]`. Măsurat: 14 din 200 de tabele mici își schimbă lipirile
  doar din ordinea `set`-ului; cu frecvențe întregi, niciunul. Pentru un tokenizer nou reproductibil, Kronos ar putea
  (a) parcurge `sorted(unde.pop(pereche, set()))`, sau (b) rotunji frecvențele la întregi înainte de învățare. Vreți una
  dintre ele? Tokenizerul W2 existent nu e atins (e un fișier fix).
  **Runda a unsprezecea:** ambele variante sunt scrise în Rust (`pachet_kronos::bpe`, FORMAT.md §30) și dau aceleași
  lipiri ca Python pe 560 / 560 de tabele: (a) = funcția Kronos cu `sorted(unde.pop(…))`, (b) = funcția neschimbată pe
  frecvențe întregi. Oricare ar alege Kronos, un tokenizer nou se poate face și fără Python.
- **Î16** (runda a șaptea) — C3 folosește trei examene din `docs/conversatie/` (calcule, chat, formulări) în fiecare
  parte a pasului (§8). Le socotim tot „fișiere de examen” (ca la Î15, deci proba o face Kronos), sau sunt voie pentru
  probă, doar citite, fără să intre în hub?

## 6. Runda a cincea: expresiile regulate (pregătirea pentru C2–C3)
Inventarul tiparelor `re` din C1–C3 e în `inventar_re.json` (făcut de `proba/inventar_re.py`, Kronos `8414767`): 176 de
tipare diferite, subsetul de limbaj și steagurile în FORMAT.md §22. Motorul `pachet_kronos::rex` le dă pe toate exact
ca `re` din Python 3.12.3 (216 / 216 sume identice, cu tiparele de stres). Ce mai cere C2, din citirea codului
(„citit”, nu „sigur”): `intrebari_din_text` (`conversatie_text.py`), `extrage` + `GENERATOR` (`conversatie_tipuri.py`),
`substantiv`, `scurtata`, `valoare_cheie`, `norm`, `contine` (`romana_raspunsuri.py`), `bucati`, `normalizat`
(`genereaza_conversatie.py`), `intrebarea` (`module/model_conversatie.py`), `Random(1126)` (`shuffle`, `choice`: deja în
`pyrandom`), JSON-ul scris cu `ensure_ascii=False` (deja în `pyjson`). Intrarea lui C2 e `lucru/conversatie_chat/candidati.jsonl`
(nu e în Git; se face din toată Wikipedia, pasul `candidati`, care mai cere `lucru/romana_raspunsuri_r2/antrenare.jsonl`,
nici el în Git) + `docs/conversatie/chat_deoparte_titluri.json` și `examen_chat.json` (în Git). Proba de aur a lui C2 se
poate face pe candidați scriși de noi în forma lui `candidati.jsonl` (sau pe candidații scoși din cele 127 de articole).

## 7. Runda a șasea: C2, prima bucată
`pereche_din` și filtrele lui (`unelte/conversatie_wikipedia.py`), apoi `normalizat`, `bucati`, `text_din` și filtrul pe articol din `candidati` sunt portate în `pachet_kronos::wiki` și dovedite
identice cu uneltele Kronos (6.525 de rânduri la prima bucată; fiecare punct de cod și 4.081 de articole la a doua; FORMAT.md §23). Rândul C2 rămâne „citit” până se portează restul:
mulțimile `bucati_interzise` / `bucati_examene` / `texte_folosite` (citesc fișiere de examene și validări), apoi
faptele și șabloanele cu `Random(1126)`. Ortografia (`ortografie_ro.py`) e portată și ea (a treia bucată); lista ei de
cuvinte nu e în Git, dar se face determinist din Wikipedia + Wikisource curățate.

## 8. Runda a șaptea: C2, faptele și pasul `perechi`; bucățile interzise (Î15)
**Portate și dovedite** (FORMAT.md §24, `pachet_kronos::fapte`, `tests/fapte.rs`): `fapte_din` cu toate ajutoarele lui și
pasul `perechi` întreg cu `Random(1126)` — 2.430 / 2.430 de rânduri identice, `perechi.jsonl` și `perechi_info.json`
identice la octet. Lanțul C2 se face acum doar cu crate-ul, de la articol la `perechi.jsonl`, **în afară de** două
lucruri: (a) **examenul** (`construieste_examen`, `examen_chat.json`) nu e portat și nu se face aici (legea lui Kronos:
întrebări de examen); crate-ul doar îl citește, la `scoate_scurgeri`; (b) **mulțimile de bucăți interzise** din
`candidati` (nota centrului 22:34).

**De făcut de Kronos, cu fișierele lui** (nota centrului 22:34: fișierele examenelor nu intră în hub). Proba e scurtă:
1. Kronos rulează, pe mașina lui, cu Python 3.12 și uneltele neschimbate:
   `interzise = bucati_interzise() | bucati_examene(radacina)` (`unelte/genereaza_conversatie.py`,
   `unelte/conversatie_tipuri.py`) și `folosite = texte_folosite(radacina)` + textele din
   `lucru/romana_raspunsuri_r2/antrenare.jsonl` (ca în `conversatie_chat.candidati`, 295–303), apoi scrie
   `sorted(interzise)` și `sorted(folosite)`, câte una pe rând, și păstrează doar **SHA-256 ale celor două fișiere** (și
   numărul de rânduri) — sumele nu spun nimic din examene, deci pot veni în hub.
2. Pentru crate: aceleași mulțimi se fac din aceleași fișiere cu `pachet_kronos::wiki::bucati(text, 8)` (dovedit în §23)
   pe câmpurile pe care le citesc uneltele (`INTERZISE_JSON`, `INTERZISE_TEXT`, `EXAMENE_VECHI`, `texte_folosite`);
   proba trece dacă cele două sume sunt identice. Logica e doar „reuniunea bucăților de 8 cuvinte ale câmpurilor”, deci
   ce rămâne de verificat e **lista fișierelor și câmpurilor**, pe care doar Kronos o poate confirma pe datele lui.
3. Apoi `candidati` întreg (pe toată Wikipedia) cu crate-ul față de `lucru/conversatie_chat/candidati.jsonl`: aceeași
   sumă SHA-256.
Până atunci, în crate filtrul pe articol primește mulțimile ca intrare (nu le face).

**C3 (`formulari4`, `_pas_amestec_s129`, 1362–1466) nu se poate dovedi fără examene** (citit, nu portat): pe lângă
`lucru/conversatie_chat/perechi.jsonl` (C2, acum în crate) și `lucru/romana_raspunsuri_r2/antrenare.jsonl` (C1, Î11), pasul
citește trei examene (`docs/conversatie/examen_calcule.json`, `examen_chat.json`, `examen_formulari.json`) și le folosește
în **fiecare** parte: scoate șabloanele care apar în examene (`scoate_sabloane_examen`), interzice perechile de numere
ale examenului de calcule (`interzise`, `interzise_examen`, `interzise_s127`), scoate bucățile de 6 și 8 cuvinte comune
cu examenele (`bucati_examene_s127`, `indici_bucati_s127`, `scurgeri_formulari`, `indici_scurgeri_calcule`). Generatoarele
singure (`perechi_calcule_s124` cu `Random(1131)`, `perechi_sociale_s124`) se pot porta cu mulțimile interzise ca intrare,
dar ieșirea depinde de examene încă de la primul `rng`. Aceeași regulă ca la Î15: proba întreagă o face Kronos (sumele
fișierelor `perechi_calcule.jsonl`, `perechi_sociale.jsonl`, `antrenare.jsonl` din `lucru/conversatie_chat6/`, față de
crate cu examenele lui pe mașina lui). Î16 (§5).

## 9. Runda a opta: C3 cu examenele ca intrare (Î16)
**Portat și dovedit** (FORMAT.md §25, `pachet_kronos::formulari`, `tests/formulari.rs`): tot pasul `formulari4` (și
`formulari3`), în afară de citirea examenelor: șabloanele S124 / S127 / sociale, `Random(1131)` pentru calcule, sociale și
amestec, cele trei reguli de scurgeri și cele trei fișiere, identice la octet cu unealta neschimbată. Examenele intră ca
`FiltruExamene` (mulțimi). Proba s-a făcut fără examene: fișiere goale și un filtru de probă făcut din ieșirile
generatorului (nu din examene), cu modulele examenelor înlocuite în memorie ca să nu fie citite.

**De făcut de Kronos, cu fișierele lui** (nota centrului 23:39, ca la Î15). Proba e scurtă:
1. Pe mașina lui, cu Python 3.12 și uneltele neschimbate, Kronos are deja ieșirea S131 în `lucru/conversatie_chat6/`
   (`perechi_calcule.jsonl`, `perechi_sociale.jsonl`, `antrenare.jsonl`): păstrează SHA-256 ale celor trei (și
   `perechi_total`, `scoase_pentru_scurgeri` din `antrenare_info.json`) — sumele nu spun nimic din examene, pot veni în hub.
2. Crate-ul, rulat tot pe mașina lui: `FiltruExamene::din_examene(&Fapte::nou(), examen_formulari.json (întreg),
   examen_calcule.json["perechi"], examen_chat.json["perechi"], FORMULARI_NOI, EXAMEN_SOCIAL, interzise)` unde
   `FORMULARI_NOI` / `EXAMEN_SOCIAL` sunt cele din cod scrise ca JSON și `interzise` = `interzise(examen_calcule) |
   interzise_examen(examen_formulari)` scris ca listă de [a, b, operația]; apoi `formulari::pas_amestec` cu s116 =
   `lucru/conversatie_chat/perechi.jsonl`, r2 = `lucru/romana_raspunsuri_r2/antrenare.jsonl`, sămânța 1131, r2 × 3, „6”.
   Proba trece dacă cele trei sume sunt identice cu cele de la (1).
3. Dacă nu sunt: întâi se compară `sabloane_scoase_fiindca_sunt_in_examene` și numărul de scoase pe listă (spun care
   mulțime de examen e citită altfel), apoi s116 / r2 (trebuie să fie exact fișierele din S131: sumele lor sunt în
   `antrenare_info.json`, la `sha256`).

**C1 nu se poate face aici** (citit, nu portat): `romana_raspunsuri.construieste` citește examenele vechi
(`EXAMENE_VECHI`, 61–65) și face el însuși un set „ascuns” ținut deoparte (`alege_ascuns`, 437) — probabil tot un examen (citit o dată); plus
Î11. Rămâne la Kronos și la Adrian.

## 10. Runda a treisprezecea: C4 (`unelte/s217_conversatie_pas.py curata`, acum în Git)
- **Portat și dovedit:** `pachet_kronos::c4` + programul `cargo run --release --bin c4 -- --radacina <depozitul Kronos> --iesire <dosar nou>`
  (citește aceleași căi ca unealta; scrie `simboluri_conv_ec1.i16` = șirul int16 LE și `curatare.json` cu aceleași câmpuri ca al
  uneltei, fără `cache` / `secunde` / textele fixe `regula_bucati`, `forma`). Regulile: FORMAT.md §35.
- **Proba** (`proba/valori_c4.py`, unealta neschimbată; `tests/c4.rs`): sursa = ieșirea C3 „gol” a probei (20.620 de înregistrări,
  identică cu unealta, `c1573e2d…`) + un rând cu „qwen”; cele 1.500, „examenele”, „R1” și sursa exclusă = bucăți ale sursei,
  alese cu `Random(2417)`, astfel încât **toate cele 9 motive** apar (5.850 / 727 / 221 / 254 / 140 / 1.443 / 96 / 310 / 1). Ieșire
  **identică din prima**: aceleași numărători pe motiv și în aceeași ordine, 11.579 păstrate (2.634 unice, pe fel în ordinea
  `most_common`), 330 informativ R1, **același șir: 371.168 de simboluri, `4447dbcb…`**, 11.579 `<|endoftext|>`; și a doua
  variantă, în care una din cele 1.500 se potrivește doar peste granița a două texte păstrate: amândouă se opresc (cod 1) cu
  aceeași căutare (`tinut_peste`) și aceleași numărători. Programul `c4` dă același `curatare.json` (toate câmpurile comune egale).
- **De făcut de Kronos, cu fișierele lui** (nu sunt în hub și nu le am): `c4 --radacina <depozitul lui>` → `sha256_sir_int16_le`
  trebuie să fie cel al lui `conv_ec1_be12` (și numărătorile din `lucru/conversatie_ec1_os/curatare.json` al S217: 35.971 de scoase).
- **Runda a treisprezecea, „personaj”:** tipul lui `extrage` pe care C2 îl sare e portat și dovedit (FORMAT.md §36); îl
  folosește `construieste_antrenare` (partea C1), care rămâne nefăcută aici (cere examenele: §9).
