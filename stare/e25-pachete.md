# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 16:10 (ora României) · a treizeci și treia sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 12:50 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v10, `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`, testul `w2_plin` pe Windows.
- **Nota 08:40, pasul 2 — `plin v11`, cele 47 de texte neatinse de v7 (M-70)** (`SEMNE.md` §12, tabelul pe texte în §12.2):
  tabelele de traseu fără cap (pictograma mică cu text → „Ieșire 18 - …”, „Intersecție”, cu paze; celulele goale din față și
  rândurile repetate scoase), coloana goală scoasă și din capul scris cu `|`, `p.<ref/>.` → `p.`, `{{nbsp}}` → spațiu.
  **15 din 47 texte schimbate, 11 `SURSA`** (6 găsite azi, citite în sursă), 32 neschimbate.
- MĂSURAT pe arhivă: 4.166 articole schimbate; rânduri cu „ | ” în față 25.531 → 16.768; 0 dublări noi; `desface --plin` →
  `cb0dba6a…`; desfacerea veche la octet (`2815edc2…`); discuții: 1 fir din 9.230 schimbat (`94fc1ed0…`).
- `cargo test --release --offline`: **285 verzi**, 0 picate, 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §T — v11 (`cb0dba6a…`) și măsura pe cele 573 de texte; verificare `cargo test --release --offline --test plin --test discutii` (73 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândul v11 (de măsurat; după socoteală 27 / 573 = 4,7 % doar dacă se primesc `SURSA`-urile de azi).
PREDARE → kronos (prin centru), S247 (rămâne): în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `67528ad3e`; rândul 545 din `SHA256SUMS` = `3609c3f9…` (`TEST-WINDOWS.md`).
PREDARE → biblioteca (prin centru): Î50 (i) făcut cu v10 (`RULARE-TUF.md` §S3); cu v11, `fire.jsonl` diferă într-un singur fir (§T3).

## Ce urmează
- Măsura Laboratorului pe v11; apoi cele 14 texte necercetate din §12.2 (Boală virală, Faraoani, Kurahove, Handbal 2023 …).
- Pasul (3) din nota 08:40: §8.4 și Î50 (i) sunt făcute (v9, v10); rămân cele 13 rânduri „altele” (o parte în §12.2).

## Blocaje
- Aștept centrul: primește Laboratorul `SURSA` pentru cele 6 texte din `SEMNE.md` §12.2 (REN21, Bolintin-Vale, Necula, Péclet, Trei Ierarhi, Milošević)? De asta depinde dacă v11 poate trece sub 5 %.
- Aștept centrul: în discuții sunt **80 de adrese spre utilizatori scrise ca text simplu** (68 de fire), și în desfacerea veche; propun paza `adresa_de_utilizator` → `[NUME]` și pe ele — doar în desfacerea plină, sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
