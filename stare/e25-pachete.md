GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 11:39 (ora României) · a douăzeci și treia sesiune (nota centrului 25 dec 10:06, stricăciunile noi ale `--plin`). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și nota 09:47 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`,
  `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin`, `fraze_noi`, formulele, `proba_w2`, `w2_plin`.
- **Nota 10:06 — `plin v3`** (`SEMNE.md`): `langx` fără „în” dublat (după modulul public al șablonului), `sort` cu text gol →
  nimic, `Flag … name=`, coloanele goale (steag, stemă, semne de ieșire, mijlocul infocasetelor-tabel) scoase și sub rânduri
  de titlu `colspan` / de cap. Program nou **`semne_stricaciuni`**. MĂSURAT pe bucata W2 reparată (B): „în în” 961 → 22,
  rânduri care încep cu celulă goală 10.756 → 7.361, celule goale în mijloc 29.032 → 25.464 (mai ales goale și în sursă);
  pe toată arhiva se schimbă 0,84 % din articole. `semne_plin_v3_20261201.json`.
- `PENTRU-KRONOS-PLIN.md` §0: pachetul doar de la `pachet_kronos::plin v3`; v2 nu pleacă.
- `cargo test --release --offline`: **216 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §J — `desface --plin` v3 pe tot ce s-a desfăcut cu v2, `semne_stricaciuni` (pe 20261201: v3 `cdde49a2…`, „in_in” 1765 → 174), apoi `fraze_noi` v3 față de v2 ca cititorii să recitească doar ce s-a schimbat și să spună ce parte din cele 1.110 STRICAT a rămas; verificare `cargo test --release --offline --test plin` (20).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 (versiunea v3, ce a rămas, B = 194.514 texte / 607.715.576 o.) + `SEMNE.md` §3 (ce n-a reparat v3); restul foii ca la nota 09:47.
PREDARE → laborator-tuf / kronos: rămân valabile §E–§I din `RULARE-TUF.md` și predările de la nota 09:47 (`w2_plin`, `proba_w2 --octeti-invatati`, `d37b44ee…`).

## Ce urmează (propunere)
- `plin v4`: tabelele deschise de șabloane (`{{S-start}}` …), țara din `{{flagicon}}` (din paginile „Country data” ale arhivei);
  codurile de drum din textul imaginilor doar dacă hotărăște centrul / Kronos (aduc și etichete fără rost).
- Drumul exact R2 (istoricul + LZMA), dacă îl aleg Kronos / Adrian.

## Blocaje
- Aștept centrul: exemplele cititorilor M-57 (rândurile STRICAT, fără texte mari) ar arăta ce parte din cele 1.110 acoperă v3; acum am doar semnele mecanice.
- Aștept centrul: drumul exact R2 cere descărcarea istoricului (2,61 GiB `.7z`), peste 1 GB → „da”-ul lui Adrian.
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
