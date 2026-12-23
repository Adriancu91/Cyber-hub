# PROVENIENTA — e25-pachete

Codul din `pachet_kronos/` e scris de noi în această sesiune. Nu e copiat și nici tradus din altă implementare.

| ce | după ce | cum |
|---|---|---|
| `src/sha256.rs` | FIPS 180-4 (NIST, 2015), „Secure Hash Standard”: §4.1.2, §4.2.2, §5.1.1, §5.3.3, §6.2.2 | scris din standard; vectorii din FIPS 180-2 anexa B și exemplele NIST (`tests/sha256.rs`) |
| `src/generator.rs`, MT19937 | Matsumoto & Nishimura, ACM TOMACS 8(1), 1998; definiția `std::mt19937` din standardul C++ (ISO/IEC 14882, [rand.eng.mers], [rand.predef] pentru a 10.000-a valoare 4123659995) | scris din definiție |
| `src/generator.rs`, `randint` / `rand` / regulile de 64 de biți | **comportamentul măsurat** al PyTorch 2.14.1+cpu (licență BSD-3), prin `proba/valori_generator.py` → `tests/aur/generator.txt` | nicio linie din PyTorch; regulile sunt ipoteze verificate pe valorile scoase |
| `src/tragere.rs`, multinomial | comportamentul măsurat al PyTorch (ca mai sus); ideea „sumă cumulată + căutare binară” e cea cunoscută din documentația metodei | verificat pe 105 rânduri de aur |
| `src/tragere.rs`, tragerea pe grupe, `citeste_amestec` | citirea codului Kronos `unelte/laborator_date.py` (`TragereGrupe`, `citeste_amestec`) și `unelte/pachet_os.py` (depozitul `Adriancu91/cyberspace`, al proiectului) | aceeași regulă, scrisă din descriere în Rust (`FORMAT.md` §3) |
| `suma_python` | documentația Python 3.12, `sum()`: adunare compensată (Neumaier, 1974) | scris din descriere |
| `src/kfe1.rs` | `FORMAT.md` §2 (formatul KFE1 al lui Kronos) | — |
| `src/FORMAT_KFE1.md` | **textul** scris de unealta Kronos în fiecare pachet (`pachet_os.FORMAT_MD`), scos rulând unealta | dată, nu cod: trebuie să fie identic la octet |
| `src/tokenizer.rs` | descrierea din hub `integrare/kronos/format_greutati.md` → „Tokenizerul” (a proiectului) | scris din descriere; verificat față de `module/tokenizer_bpe.py` |
| `src/unicode_clase.rs` | **date** scoase din Python 3.12.3 (Unicode 15.0): `str.isalnum/isdecimal/isspace` pe tot Unicode-ul (`proba/tabel_unicode.py`) | tabel generat, nu cod |
| `src/json.rs` | RFC 8259 (JSON) | scris din standard |
| `src/pyjson.rs` | documentația Python 3.12: modulul `json` (`dumps`, `indent`, `ensure_ascii`), `float.__repr__`, „Format Specification Mini-Language” (`g`), `pathlib.PurePosixPath` | scris din descriere; verificat pe valori scoase din Python 3.12 (`proba/valori_python.py` → `tests/aur/python.txt`) |
| `src/generator.rs`, `din_cheie` | algoritmul „init_by_array” al autorilor MT19937 (Matsumoto & Nishimura, definiția de referință din 2002) | scris din descrierea algoritmului; verificat prin valorile `random.Random` din Python 3.12 |
| `src/pyrandom.rs` | documentația Python 3.12, modulul `random` (`getrandbits`, `randint`, `sample`) și **comportamentul măsurat** al lui (`tests/aur/python.txt`) | nicio linie din Python; regulile sunt verificate pe 160 de rânduri de aur |
| `src/bucati.rs`, `src/reteta.rs`, `src/s219.rs` | citirea codului Kronos `unelte/date_bucati.py`, `unelte/pachet_os.py`, `unelte/pachet_os_amestec.py`, `unelte/laborator_date.py` (`parser`), `unelte/laborator_trepte.py` (`setari_model`) (depozitul `Adriancu91/cyberspace`, al proiectului) | aceleași reguli, scrise în Rust din descriere (`FORMAT.md` §11–§13) |
| `src/FORMAT_S219.md` | **textul** `pachet_os_amestec.FORMAT_MD` scris de unealta S219 în fiecare pachet | dată, nu cod: trebuie să fie identic la octet |
| `tests/aur/pachet_intreg/*` | ieșirile uneltelor Kronos neschimbate (`proba/proba_aur_2.py`) pe texte ale proiectului (din hub: `integrare/kronos/PACHET_OS.md`, `format_greutati.md`, `echipa-25/REGULI.md`) și pe hărți / rulări inventate | date de probă; nu se antrenează nimic pe ele |
| `tests/aur/tokenizer.jsonl` | simbolurile date de `module/tokenizer_bpe.py`; textele: ale proiectului (hub, depozitul Kronos) și șiruri la întâmplare | date de probă |
| `tests/aur/pachete/*` | ieșirile unealtei `pachet_os.py` (rulată neschimbată de `proba/proba_aur.py`) pe hărți mici inventate | date de probă |
| `src/curatare.rs` | citirea codului Kronos `unelte/curata_date_ws.py` (`Adriancu91/cyberspace`, commit `b57b202f`) | aceleași reguli, scrise în Rust din descriere (`LANT-DATE.md` §3) |
| `src/text_py.rs` | standardul Unicode: UAX #15 (forma NFC: descompunere, ordinea canonică, compunere, silabele Hangul) și regula sigmei finale (Unicode §3.13); documentația Python 3.12 (`str.lower`, `isalpha`, `isspace`, `strip`, `split`, `unicodedata.normalize`) | scris din standard; verificat pe Python (fiecare caracter + 1.500 de șiruri, `tests/aur/text_py.txt`) |
| `src/unicode_nfc.rs` | **date** scoase din Python 3.12.3 (Unicode 15.0) de `proba/tabel_curatare.py` | tabel generat, nu cod |
| `src/blake2b.rs` | RFC 7693 (BLAKE2b), ca standard public | scris din standard; verificat pe vectorii publici ai autorilor (`github.com/BLAKE2/BLAKE2`, `testvectors/blake2-kat.json`, CC0, SHA-256 `5031ac14…`; cele 256 fără cheie, în `tests/aur/blake2b_kat.txt`) și pe `hashlib` |
| `tests/aur/curatare/wikipedia_ro/intrare.jsonl` | 28 de texte scrise de noi + 127 de articole din Wikipedia în română (`wikimedia/wikipedia`, revizia `b04c8d1ceb`, `20231101.ro/train-00000-of-00002.parquet`, SHA-256 `3caae45c692dfa9b…`); textul articolelor e al contribuitorilor Wikipedia în română (ro.wikipedia.org), **CC BY-SA 3.0 + GFDL**; aici e redistribuit sub aceeași licență, doar ca date de probă | date de probă; nu se antrenează nimic pe ele |
| `tests/aur/curatare/*/antrenare.txt`, `validare.txt`, `info.json` | ieșirile unealtei `curata_date_ws.py` (neschimbată, `proba/proba_aur_3.py`) pe intrarea de mai sus; cele din Wikipedia păstrează licența CC BY-SA | date de probă |

| `src/numere.rs` | citirea codului Kronos `unelte/numere_ws.py` (`Adriancu91/cyberspace`, commit `7bad548`); calendarul gregorian (regula anilor bisecți) | aceleași reguli, scrise în Rust din descriere (`FORMAT.md` §16); `random()` / `choices` după documentația Python 3.12, verificate prin proba de aur |
| `src/amestec.rs` | citirea codului Kronos `unelte/pregateste_amestec_ws.py` (`scrie_amestecul`, `inceputul`) și `unelte/antreneaza_tokenizer_ws.py` (`AMESTEC`, `scrie_numere`), commit `7bad548` | aceleași reguli, scrise în Rust din descriere (`FORMAT.md` §17) |
| `tests/aur/numere.txt` | mărimile și SHA-256 ale textelor date de `text_numere` (unealta neschimbată, `tests/aur/valori_numere.py`); textele nu se păstrează | date de probă |
| `tests/aur/amestec/*` | texte de umplutură generate de `tests/aur/proba_aur_4.py` (rânduri numerotate din cuvinte dintr-o listă fixă, fără conținut) și ieșirile unealtei `scrie_amestecul` pe ele | date de probă; nu se antrenează nimic pe ele |
| `src/tinystories.rs` | citirea codului Kronos `module/date_tinystories.py` (`pregateste`, `_povesti_intregi`, `_scrie`, `DateTinyStories.__init__`), commit `7bad548`; documentația Python 3.12 (`bytes.decode(errors="ignore")`, `read_text` cu rânduri universale) | aceleași reguli, scrise în Rust din descriere (`FORMAT.md` §18) |
| `tests/aur/tinystories/*` | texte de umplutură generate de `tests/aur/proba_aur_5.py` (povești numerotate din cuvinte dintr-o listă fixă, **nu** TinyStories) și ieșirile unealtei pe ele | date de probă; nu se antrenează nimic pe ele |
| `src/curatare.rs` (runda a patra: `perechi`, `de_ce_nu_cod`, `curata_cod`, `e_generat`) | citirea codului Kronos `unelte/curata_date_ws.py` (`texte_perechi`, `de_ce_nu_cod`, `fisiere_cod`, `curata`), commit `7bad548`; comportamentul măsurat al `re.IGNORECASE` din Python 3.12 pe literele tiparului | aceleași reguli, scrise în Rust din descriere (`FORMAT.md` §19) |
| `tests/aur/curatare_r4/*` | arhive OPUS și fișiere de cod scrise de `tests/aur/proba_aur_6.py` (rânduri de umplutură din liste fixe de cuvinte și funcții Python generate, nu traduceri și nu cod din The Stack) și ieșirile unealtei pe ele | date de probă; nu se antrenează nimic pe ele |
| `proba/ordine_set_bpe.py` | importă `module/tokenizer_bpe.py` (neschimbat) și face în memorie o copie a `antreneaza_din_frecvente` cu `sorted(...)`; tabele de frecvențe la întâmplare | măsurare, nu cod portat |
Textele sunt ale proiectului, în afară de bucata de probă din Wikipedia (text scris de oameni, licența de mai sus). Niciun alt AI.
