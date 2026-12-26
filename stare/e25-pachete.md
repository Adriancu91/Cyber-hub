# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 18:12 (ora României) · a treizeci și patra sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 12:50 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v11, `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`, testul `w2_plin` pe Windows.
- **Nota 08:40, pasul 2, partea a doua — `plin v12`, cele 14 texte necercetate din M-70** (`SEMNE.md` §13, tabelul în §13.2):
  `<br>` din text → spațiu (Faraoani), semnul de notă `<sup>1</sup>` lipit de nume scos, exponenții păstrați (Nemzeti), rândul
  doar cu imagini scos din mijlocul paragrafului (Royal Rumble). **3 reparate, 9 `SURSA`**, Roderick Strong nereparat, 3 nelămurite.
  Din cele 47 ale listei: 18 schimbate (v11 + v12), 20 `SURSA`, 9 rămase.
- MĂSURAT pe arhivă: 1.763 articole schimbate; `desface --plin` → `3e86b1ca…`; dublări 71.467 → 71.468 (un refren din sursă);
  desfacerea veche la octet (`2815edc2…`); discuții: 59 fire din 9.230 schimbate (`640c8289…`). Patru rulări până la forma finală.
- `cargo test --release --offline`: **288 verzi**, 0 picate, 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §U — v12 (`3e86b1ca…`) și măsura pe cele 573 de texte; verificare `cargo test --release --offline --test plin --test discutii` (76 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândul v12 (de măsurat; după socoteală 15 / 573 = 2,6 % doar cu toate cele 20 de `SURSA` primite).
PREDARE → kronos (prin centru), S247 (rămâne): în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `67528ad3e`; rândul 545 din `SHA256SUMS` = `3609c3f9…` (`TEST-WINDOWS.md`).
PREDARE → biblioteca (prin centru): `discutii --desfacere plin` pe v12: `fire.jsonl` diferă în 59 de fire față de v11 (55 doar albul), `RULARE-TUF.md` §U3.

## Ce urmează
- Măsura Laboratorului pe v11 / v12; apoi (d) din `SEMNE.md` §13.1: ce afișează fiecare șablon-țară `{{FRA}}` …, scos din arhivă.
- Pasul (3) din nota 08:40: §8.4 și Î50 (i) sunt făcute (v9, v10); din „altele” rămân Roderick Strong, Râul Kir, Sclavia copiilor.

## Blocaje
- Aștept centrul: primește Laboratorul `SURSA` pentru cele 6 texte din `SEMNE.md` §12.2 și cele 9 din §13.2? De asta depinde dacă v11 / v12 trec sub 5 %.
- Aștept centrul: Sclavia copiilor — n-am găsit în sursă niciun tabel („tabelul rezumat pus ca rânduri”); îmi trebuie rândul cititorului (fără text, doar unde e).
- Aștept centrul: Refugiat urban — celulele goale de la coada rândului se scot (de la v1), deci nu se vede ce ani lipsesc; le păstrez (ar ieși „ |  |  | ” la coadă, pe care cititorii le pot număra „celulă goală”) sau rămâne așa?
- Aștept centrul: în discuții sunt **80 de adrese spre utilizatori scrise ca text simplu** (68 de fire), și în desfacerea veche; propun paza `adresa_de_utilizator` → `[NUME]` și pe ele — doar în desfacerea plină, sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
