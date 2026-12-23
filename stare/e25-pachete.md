GATA
# Stare: e25-pachete (pachetul de antrenare Kronos și lanțul din fața lui, fără Python și fără Windows)
**Actualizat:** 2026-12-24 00:17 (ora României) · a opta sesiune (nota centrului 23:39: Î16 notat, veriga următoare = C3 fără examene). Totul e SIMULARE pe procesor / citire de cod.

## Ce e predat și unde (`echipa-25/e25-pachete/`, în crate-ul `pachet_kronos/`)
- Rundele 1–3: pachetul (FORMAT.md §1–§14, `tests/aur.rs`, `tests/pachet_intreg.rs`); curățarea textului brut (§15).
- Runda a patra: verigile W2 2–5, 7, 9 (§16–§21); veriga 6 doar măsurată (Î14). Runda a cincea: motorul `rex` (§22).
- Rundele 6–7: C2 — filtrul articolelor, ortografia, faptele și pasul `perechi` cu `Random(1126)` (§23–§24).
- **Runda a opta (azi): C3 cu examenele date ca mulțimi** (`pachet_kronos::formulari`, FORMAT.md §25, `tests/formulari.rs`,
  date din `proba/valori_formulari.py` și `proba/tabel_formulari.py`): șabloanele S124 / S127 / sociale, `Random(1131)`
  pentru calcule, sociale și amestec, cele trei reguli de scurgeri (`FiltruExamene`), pașii `formulari4` și `formulari3`.
  **Identic din prima**: 15 liste de șabloane și cele 3 fișiere identice la octet pe 3 variante (20.620 / 20.538 / 20.484
  de rânduri); 4 stricări de probă, toate pică. Examenele nu au fost atinse: filtrul de probă e făcut din ieșirile generatorului.
- Toate probele: uneltele Kronos neschimbate (azi commit `c9c3aa4`). `cargo test`: 68 verzi + 1 doar la cerere, ~45 s.
  `PREDICTIE.md` scrisă înainte de fiecare probă.

PREDARE → cyber-universe: lanțul W2 (curățare → TinyStories → numere → amestec → simboluri → bucăți → hartă) și pachetul, doar cu crate-ul. Verificare: `cd echipa-25/e25-pachete/pachet_kronos && cargo test`. Lipsesc în OS: descărcarea și cititoarele de parquet / zip.
PREDARE → cyber-universe: conversația C2 + C3 fără Python, de la articol la `conversatie_chat6/antrenare.jsonl`: `wiki`, `ortografie`, `fapte`, `formulari` (+ `rex`), cu mulțimile din examene date ca intrare (verificare: `cargo test --test wiki --test wiki2 --test ortografie --test fapte --test formulari`).
PREDARE → kronos: de confirmat FORMAT.md §16–§25 și LANT-DATE.md; proba bucăților interzise (LANT-DATE §8) și proba C3 cu examenele adevărate (LANT-DATE §9: trei sume SHA-256) sunt ale lui Kronos, pe mașina lui.

## Ce urmează
- Lanțul de la sursa publică la `antrenare.jsonl` e portat cât se poate fără examene. Rămân: C1 (citește examenele vechi și face un set „ascuns”; plus Î11), C4 (Î10), `antrenare_info.json` al lui C3 (se poate adăuga: tokenizerul e în crate).
- Neportat și notat: tipul „personaj”, `construieste_examen` (întrebări de examen, nu se face aici).

## Blocaje
- Aștept centrul: Î3, Î4, Î6, Î8 (pachetul), Î9–Î12 (lanțul; Î11 la Adrian), Î13 (TinyStories scris de alt AI), Î14 (tokenizer reproductibil) — detaliile în LANT-DATE.md §5.
