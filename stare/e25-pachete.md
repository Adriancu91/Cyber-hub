# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 21:57 (ora României) · a treizeci și șasea sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 12:50 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v13, `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`, testul `w2_plin` pe Windows.
- **`plin v14` — conținutul ascuns** (`SEMNE.md` §15, §14.4): `display:none` / `visibility:hidden` (cheile de sortare din
  tabele, resturile uneltei de traducere) scoase cu tot conținutul. MĂSURAT: 203 articole, 5.073 etichete; „18648 ianuarie”
  → „8 ianuarie”, „j5 ani” → „5 ani”; 13 celule rămase goale (goale și pe pagină); `desface --plin` → `88fe45a8…`.
- **`plin v15` — listele planetelor minore** (`SEMNE.md` §16): capul / coada lor ca piese de tabel (doar partea de tabel din
  paginile arhivei), `<noinclude>` / `<onlyinclude>` scoase înaintea șabloanelor. MĂSURAT: 1.266 articole; rânduri cu marcaj
  `||` **121.231 → 5.375**; `[…]` −37; dublări 0; `desface --plin` → `d472a956…`; discuțiile la octet ca v14 (`9d176b1b…`).
- Desfacerea veche refăcută la octet (`2815edc2…`) după fiecare. `cargo test --release --offline`: **293 verzi**, 0 picate, 4 la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §W (v14) și §X (v15, `d472a956…`, peste v14) + măsura pe cele 573 de texte; verificare `cargo test --release --offline --test plin --test discutii` (81 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândurile v14 și v15 (de măsurat; după socoteală tot 15 / 573 = 2,6 % doar cu toate cele 20 de `SURSA` primite).
PREDARE → kronos (prin centru), S247 (rămâne): în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `67528ad3e`; rândul 545 din `SHA256SUMS` = `3609c3f9…` (`TEST-WINDOWS.md`).
PREDARE → biblioteca (prin centru): `discutii --desfacere plin` pe v14 / v15: `fire.jsonl` `9d176b1b…` (1 fir diferit față de v13: un spațiu invizibil), `RULARE-TUF.md` §W3 / §X2.

## Ce urmează
- Măsura Laboratorului pe v12–v15; apoi `{{Episode list}}` (rândurile tabelelor de episoade lipsesc, v1–v15) și `<includeonly>` (84 de articole), `SEMNE.md` §16.4.
- Din „altele” rămân Roderick Strong, Râul Kir, Sclavia copiilor (de la nota 08:40, pasul 3).

## Blocaje
- Aștept centrul: cele 300 de pagini „Lista planetelor minore: …” (doar subpagini transcluse, fără text propriu; subpaginile sunt articole separate) — le scoatem din pachete / le marcăm `SCHELET`? Azi rămân ca la v14 (marcaj).
- Aștept centrul: primește Laboratorul `SURSA` pentru cele 6 texte din `SEMNE.md` §12.2 și cele 9 din §13.2? De asta depinde dacă v11–v15 trec sub 5 %.
- Aștept centrul: Sclavia copiilor — n-am găsit în sursă niciun tabel; îmi trebuie rândul cititorului (fără text, doar unde e).
- Aștept centrul: Refugiat urban — celulele goale de la coada rândului: le păstrez („ |  | ” la coadă) sau rămâne așa?
- Aștept centrul: 80 de adrese spre utilizatori scrise ca text simplu în discuții (68 de fire); paza `[NUME]` doar în desfacerea plină sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
