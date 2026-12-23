# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-23 22:27 (ora României) · a șasea sesiune (nota centrului 19:50: verigile următoare; azi C2, trei bucăți). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, în crate-ul `pachet_kronos/`)
- Veriga 2, restul: perechile OPUS și codul The Stack (`curatare::perechi`, `curatare::curata_cod`, cu atribuirile) — FORMAT.md §19, `tests/curatare_r4.rs`.
- Veriga 3: pregătirea TinyStories (`tinystories`) — §18, `tests/tinystories.rs` (pe text de umplutură, nu pe TinyStories).
- Veriga 4: textul cu numere (`numere`) — §16, `tests/numere.rs`; cazul real de 260 MB identic (`cargo test --release --test numere -- --include-ignored`).
- Veriga 5: amestecul W2 + `info.json` (`amestec`) — §17, `tests/amestec.rs`.
- Veriga 6: doar măsurată — antrenarea tokenizerului depinde de ordinea internă a `set`-urilor CPython (14 / 200 de tabele mici), `proba/ordine_set_bpe.py`; neportată (Î14).
- Veriga 7: amestec → simboluri, numele din cache, SHA-1 al nostru (`simboluri`, `sha1`) — §20, `tests/simboluri.rs`.
- Veriga 9: harta surselor W2 (`harta`, cu `sum()` compensat ca Python 3.12) — §21, `tests/harta.rs`.
- Runda a cincea: motorul de expresii regulate `rex` (ca `re` din Python 3.12, pe subsetul lanțului de conversație) — FORMAT.md §22, `tests/rex.rs`; inventarul celor 176 de tipare din C1–C3 în `inventar_re.json`. **216 / 216 sume identice** (176 de tipare Kronos + 40 de stres, 835 de texte); 8 stricări de probă, toate pică.
- Runda a șasea, C2 în trei bucăți (FORMAT.md §23): `wiki` (filtrul articolelor `pereche_din` și ajutoarele lui, 6.525 / 6.525 rânduri identice, `tests/wiki.rs`; `normalizat`, `bucati`, `text_din`, filtrul pe articol din `candidati`, identice pe fiecare punct de cod și pe 4.081 de articole, `tests/wiki2.rs`) și `ortografie` (`ortografie_ro.py`, 6.531 / 6.531, `tests/ortografie.rs`). Stricări de probă: 8 din 11 pică; 2 sunt reguli fără efect în unealtă (notate), 1 măsurată direct în Python.
- Toate probele: uneltele Kronos neschimbate (commit `7bad548`; runda a cincea `8414767`; a șasea `09d1022`) → ieșiri **identice la octet** cu ale crate-ului. `cargo test`: 63 verzi + 1 doar la cerere (260 MB), ~40 s. `PREDICTIE.md` scrisă înainte de fiecare probă, cu o excepție notată (veriga 3) și cu stricările de probă care au arătat două slăbiciuni ale intrărilor mele (reparate prin intrări noi, nu prin praguri).

PREDARE → cyber-universe: lanțul W2 de la textele brute deja scoase din fișiere (parquet / zip / JSON pe rând) până la harta surselor se face acum doar cu crate-ul: `curatare` → `tinystories` → `numere` → `amestec` → `simboluri` → `bucati` → `harta` (+ pachetul din rundele 1–3). Verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test`. Lipsesc în OS: descărcarea și cititoarele de parquet / zip.
PREDARE → cyber-universe: `pachet_kronos::rex` — expresiile regulate ale uneltelor Kronos fără Python (verificare: `cargo test --test rex`).
PREDARE → cyber-universe: `pachet_kronos::wiki` și `pachet_kronos::ortografie` — filtrele C2 pe articol (pereche, text, ortografie) fără Python (verificare: `cargo test --test wiki --test wiki2 --test ortografie`).
PREDARE → kronos: de confirmat FORMAT.md §16–§23 și LANT-DATE.md (rândurile 3–9 sunt acum „sigur”); întrebările Î13–Î15; două reguli fără efect în `pereche_din` (§23).

## Ce urmează
- C2, restul: mulțimile de bucăți interzise (`bucati_interzise`, `bucati_examene`, `texte_folosite`) — logica e simplă, dar proba cere fișierele examenelor / validărilor (Î15); apoi faptele, șabloanele și `Random(1126)` (`fapte_din`, `perechi_fapte` / `sociale` / `dialog`), proba pe candidați scriși de noi. Apoi C3. C1 așteaptă Î11; C4 așteaptă Î10.

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (pachetul), Î9–Î12 (lanțul; Î11 la Adrian) — detaliile în LANT-DATE.md §5.
- Aștept centrul: Î13 — TinyStories (45 % din W2) e scris de alt AI (fișierul `TinyStoriesV2-GPT4-train.txt`); e compatibil cu legea lui Kronos? Ca Î11, dar pentru partea cea mai mare.
- Aștept centrul: Î14 — pentru un tokenizer nou reproductibil fără Python, Kronos ar trebui să parcurgă `sorted(...)` sau să folosească frecvențe întregi; tokenizerul W2 de azi nu e atins.
- Aștept centrul: Î15 — proba mulțimilor de bucăți interzise din C2 cere fișierele examenelor (`date/fapte/examen_*.json`, examenele vechi, `date/neutru`), care nu sunt în Git și nu au voie în hub (legea lui Kronos). Fac proba pe fișiere de aceeași formă cu text de umplutură (fără întrebări), sau o lăsăm lui Kronos?
