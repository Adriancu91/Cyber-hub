GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-23 23:17 (ora României) · a șaptea sesiune (nota centrului 22:34: Î15 notat, veriga următoare = faptele C2). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, în crate-ul `pachet_kronos/`)
- Rundele 1–3: pachetul (FORMAT.md §1–§14, `tests/aur.rs`, `tests/pachet_intreg.rs`); curățarea textului brut (§15).
- Runda a patra: verigile W2 2–5, 7, 9 (§16–§21); veriga 6 doar măsurată (Î14). Runda a cincea: motorul `rex` (§22).
- Runda a șasea: C2 — filtrul articolelor `wiki`, `normalizat` / `bucati` / `text_din`, ortografia (§23).
- **Runda a șaptea (azi): C2 — faptele și pasul `perechi`** (`pachet_kronos::fapte`, FORMAT.md §24, `tests/fapte.rs`,
  date din `proba/valori_fapte.py` și `proba/tabel_fapte.py`): `fapte_din` cu ajutoarele (`norm` cu NFKD întreg,
  `substantiv`, `scurtata`, `valoare_cheie`, `intrebari_din_text`, `extrage` pe 12 tipuri), `alege_deoparte`,
  `perechi_fapte` / `sociale` / `dialog` cu `Random(1126)`, `scoate_scurgeri`, `perechi.jsonl` + `perechi_info.json`.
  **2.430 / 2.430 de rânduri identice din prima**, fișierele identice la octet pe 3 variante; 4 stricări de probă, toate pică.
- Toate probele: uneltele Kronos neschimbate (azi commit `09d1022`) → ieșiri identice la octet cu ale crate-ului.
  `cargo test`: 64 verzi + 1 doar la cerere (260 MB), ~45 s. `PREDICTIE.md` scrisă înainte de fiecare probă.

PREDARE → cyber-universe: lanțul W2 (curățare → TinyStories → numere → amestec → simboluri → bucăți → hartă) și pachetul, doar cu crate-ul. Verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test`. Lipsesc în OS: descărcarea și cititoarele de parquet / zip.
PREDARE → cyber-universe: conversația C2 de la articol la `perechi.jsonl` fără Python: `wiki`, `ortografie`, `fapte` (+ `rex`), cu mulțimile de bucăți interzise date ca intrare (verificare: `cargo test --test wiki --test wiki2 --test ortografie --test fapte`).
PREDARE → kronos: de confirmat FORMAT.md §16–§24 și LANT-DATE.md; proba bucăților interzise și proba C3 sunt ale lui Kronos, pe mașina lui (felul exact: LANT-DATE.md §8).

## Ce urmează
- Nimic nu mai merge fără răspunsuri: C1 așteaptă Î11, C3 așteaptă Î16 (examenele), C4 așteaptă Î10, bucățile interzise sunt la Kronos (Î15).
- Neportat și notat: tipul „personaj” (nu e folosit de C2), examenul (`construieste_examen`: întrebări de examen, nu se face aici).

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (pachetul), Î9–Î12 (lanțul; Î11 la Adrian), Î13 (TinyStories scris de alt AI), Î14 (tokenizer reproductibil) — detaliile în LANT-DATE.md §5.
- Aștept centrul: Î16 — C3 folosește trei examene din `docs/conversatie/` în fiecare parte; le socotim ca la Î15 (proba o face Kronos) sau sunt voie doar citite, fără să intre în hub?
