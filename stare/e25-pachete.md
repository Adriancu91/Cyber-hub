GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 03:50 (ora României) · a douăzeci și noua sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 22:01 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`,
  `verifica_noapte`, `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v4–v6, `fraze_noi` v2,
  formulele, `proba_w2`, `w2_plin`, `--cod pastrat`, `discutii --desfacere plin`, `PENTRU-KRONOS-PLIN.md`.
- **Nota 01:04 — `plin v7`** (`SEMNE.md` §8): din lista „altele” (M-68, 38 de rânduri) — categoriile de urmărire în engleză
  scoase (`Articles with hCards` …, 620 de legături), capul `{{AchievementTable}}` (528 de tabele), entitățile HTML cu nume
  (`&nu;` → ν), `{{AFI|cod|…|lang}}` → transcrierea (`[lang]` 228 → 1), `{{TBA}}`, și golul `[…]` care închidea legăturile
  (`]` rămas singur: 1.061 → 72 de rânduri). **14 rânduri reparate, 7 SURSA**, 17 rămase. Arhiva: 3.653 de articole schimbate,
  `desface --plin` → `9e32259c…`. SOCOTIT pe eșantion: ~9,4 % STRICAT (ținta 5 % nu).
- §8.4, MĂSURAT: cele mai mari goluri din biografii vin din Wikidata — `{{dbio}}` 71.369, `{{este}}` 31.582 de locuri.
- `cargo test --release --offline`: **269 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §P — `desface --plin` v7 (`9e32259c…`, goluri 846.679 → 846.625) și măsura celor 12 felii pe v7 (SURSA nu se numără); verificare `cargo test --release --offline --test plin --test discutii` (58 + 7).
PREDARE → biblioteca (prin centru): `RULARE-TUF.md` §P3 — firele `discutii --desfacere plin` pe v7: 9.230, aceleași id-uri, `5a9ee555…`.
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândul v7 (de măsurat; nu trece încă după socoteală).

## Ce urmează (propunere)
- Cifra Laboratorului pe v6 / v7 (cele 12 felii). Cele 13 rânduri „altele” nelămurite au nevoie de cuvintele cititorului.
- Dacă centrul spune da (Blocaje): `{{este}}` și `{{dbio}}` din categoriile articolului; toate categoriile ascunse.

## Blocaje
- Aștept centrul: (1) `{{este}}` → „a fost” / „este” și `{{dbio}}` → datele, luate din categoriile articolului („Nașteri …”, „Decese …”), fiindcă pagina le ia din Wikidata — e voie? (`SEMNE.md` §8.4); (2) scot toate categoriile ascunse (49.260 de legături, 45.954 „create automat”) sau doar pe cele englezești, ca acum?
- Aștept centrul: pentru cele 13 rânduri „altele” rămase (coloane, loc-greșit, lipire, altul), descrierea scurtă a cititorului (ca la celelalte feluri, fără text).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
