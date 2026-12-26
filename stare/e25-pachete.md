# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 19:56 (ora României) · a treizeci și cincea sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 12:50 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v11, `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`, testul `w2_plin` pe Windows.
- `plin v12` (`SEMNE.md` §13): cele 14 texte necercetate din M-70; `3e86b1ca…`, refăcut azi la octet.
- **`plin v13` — șabloanele-țară cu cod** (`SEMNE.md` §14, §13.1 d): `{{FRA}}`, `{{ROU}}` … fără parametri → numele afișat de
  pagină („Franța”); tabelul de 392 de coduri scos din cele 596 de pagini „Format:” cu 3 majuscule (`proba/sabloane_tara.py` →
  `pachet_kronos/src/plin_tari_cod.rs`); paza „alături” (`{{RUS}} [[Rusia]]` → o dată). §13.1 (d) din sesiunea trecută era
  citit greșit: „Format:FRA” afișează și numele.
- MĂSURAT pe arhivă: 2.785 articole schimbate; `[…]` 740.941 → 666.486 (−10 %); dublări 71.468 → 71.474 (toate 6 așa și pe
  pagină); `desface --plin` → `dd4591cf…`; desfacerea veche la octet (`2815edc2…`); discuții: 3 fire din 9.230 (`8eab93c3…`).
- `cargo test --release --offline`: **290 verzi**, 0 picate, 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §V — v13 (`dd4591cf…`, peste v12) și măsura pe cele 573 de texte; verificare `cargo test --release --offline --test plin --test discutii` (78 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândurile v12 și v13 (de măsurat; după socoteală 15 / 573 = 2,6 % doar cu toate cele 20 de `SURSA` primite).
PREDARE → kronos (prin centru), S247 (rămâne): în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `67528ad3e`; rândul 545 din `SHA256SUMS` = `3609c3f9…` (`TEST-WINDOWS.md`).
PREDARE → biblioteca (prin centru): `discutii --desfacere plin` pe v13: `fire.jsonl` diferă în 3 fire față de v12 (`8eab93c3…`), `RULARE-TUF.md` §V3.

## Ce urmează
- Măsura Laboratorului pe v12 / v13; apoi cheia de sortare ascunsă `display:none` scrisă ca text (`SEMNE.md` §14.4).
- Din „altele” rămân Roderick Strong, Râul Kir, Sclavia copiilor (de la nota 08:40, pasul 3).

## Blocaje
- Aștept centrul: primește Laboratorul `SURSA` pentru cele 6 texte din `SEMNE.md` §12.2 și cele 9 din §13.2? De asta depinde dacă v11 / v12 trec sub 5 %.
- Aștept centrul: Sclavia copiilor — n-am găsit în sursă niciun tabel („tabelul rezumat pus ca rânduri”); îmi trebuie rândul cititorului (fără text, doar unde e).
- Aștept centrul: Refugiat urban — celulele goale de la coada rândului se scot (de la v1), deci nu se vede ce ani lipsesc; le păstrez (ar ieși „ |  |  | ” la coadă, pe care cititorii le pot număra „celulă goală”) sau rămâne așa?
- Aștept centrul: în discuții sunt **80 de adrese spre utilizatori scrise ca text simplu** (68 de fire), și în desfacerea veche; propun paza `adresa_de_utilizator` → `[NUME]` și pe ele — doar în desfacerea plină, sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
