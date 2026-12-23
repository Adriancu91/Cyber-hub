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

Textele sunt doar ale proiectului; nicio sursă de text public, niciun alt AI.
