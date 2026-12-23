# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-23 21:25 (ora României) · a cincea sesiune (nota centrului 19:50: verigile următoare; azi pregătirea pentru C2). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, în crate-ul `pachet_kronos/`)
- Veriga 2, restul: perechile OPUS și codul The Stack (`curatare::perechi`, `curatare::curata_cod`, cu atribuirile) — FORMAT.md §19, `tests/curatare_r4.rs`.
- Veriga 3: pregătirea TinyStories (`tinystories`) — §18, `tests/tinystories.rs` (pe text de umplutură, nu pe TinyStories).
- Veriga 4: textul cu numere (`numere`) — §16, `tests/numere.rs`; cazul real de 260 MB identic (`cargo test --release --test numere -- --include-ignored`).
- Veriga 5: amestecul W2 + `info.json` (`amestec`) — §17, `tests/amestec.rs`.
- Veriga 6: doar măsurată — antrenarea tokenizerului depinde de ordinea internă a `set`-urilor CPython (14 / 200 de tabele mici), `proba/ordine_set_bpe.py`; neportată (Î14).
- Veriga 7: amestec → simboluri, numele din cache, SHA-1 al nostru (`simboluri`, `sha1`) — §20, `tests/simboluri.rs`.
- Veriga 9: harta surselor W2 (`harta`, cu `sum()` compensat ca Python 3.12) — §21, `tests/harta.rs`.
- Runda a cincea: motorul de expresii regulate `rex` (ca `re` din Python 3.12, pe subsetul lanțului de conversație) — FORMAT.md §22, `tests/rex.rs`; inventarul celor 176 de tipare din C1–C3 în `inventar_re.json`. **216 / 216 sume identice** (176 de tipare Kronos + 40 de stres, 835 de texte); 8 stricări de probă, toate pică.
- Toate probele: uneltele Kronos neschimbate (commit `7bad548`; runda a cincea `8414767`) → ieșiri **identice la octet** cu ale crate-ului. `cargo test`: 58 verzi + 1 doar la cerere (260 MB), ~35 s. `PREDICTIE.md` scrisă înainte de fiecare probă, cu o excepție notată (veriga 3) și cu stricările de probă care au arătat două slăbiciuni ale intrărilor mele (reparate prin intrări noi, nu prin praguri).

PREDARE → cyber-universe: lanțul W2 de la textele brute deja scoase din fișiere (parquet / zip / JSON pe rând) până la harta surselor se face acum doar cu crate-ul: `curatare` → `tinystories` → `numere` → `amestec` → `simboluri` → `bucati` → `harta` (+ pachetul din rundele 1–3). Verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test`. Lipsesc în OS: descărcarea și cititoarele de parquet / zip.
PREDARE → cyber-universe: `pachet_kronos::rex` — expresiile regulate ale uneltelor Kronos fără Python (verificare: `cargo test --test rex`).
PREDARE → kronos: de confirmat FORMAT.md §16–§22 și LANT-DATE.md (rândurile 3–9 sunt acum „sigur”); întrebările noi Î13, Î14.

## Ce urmează
- C2 pe motorul `rex`, pe bucăți: întâi `pereche_din` (`conversatie_wikipedia.py`, filtrul articolelor), cu proba pe cele 127 de articole din hub; apoi `intrebari_din_text`, `extrage` + `GENERATOR`, `perechi_fapte` / `sociale` / `dialog` cu `Random(1126)`; proba finală pe candidați scriși în forma `candidati.jsonl` (fișierul real nu e în Git, LANT-DATE §6). Apoi C3. C1 așteaptă Î11; C4 așteaptă Î10.

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (pachetul), Î9–Î12 (lanțul; Î11 la Adrian) — detaliile în LANT-DATE.md §5.
- Aștept centrul: Î13 — TinyStories (45 % din W2) e scris de alt AI (fișierul `TinyStoriesV2-GPT4-train.txt`); e compatibil cu legea lui Kronos? Ca Î11, dar pentru partea cea mai mare.
- Aștept centrul: Î14 — pentru un tokenizer nou reproductibil fără Python, Kronos ar trebui să parcurgă `sorted(...)` sau să folosească frecvențe întregi; tokenizerul W2 de azi nu e atins.
