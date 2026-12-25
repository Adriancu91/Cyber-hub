GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 13:57 (ora României) · a douăzeci și patra sesiune (nota centrului 25 dec 11:55, lista cititorilor M-61). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18, notele 09:47 și 10:06 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`,
  `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v3, `fraze_noi`, formulele, `proba_w2`, `w2_plin`.
- **Nota 11:55 — `plin v4`** (`SEMNE.md` §5): citite cu ochii toate cele 152 de articole ale listei (sursa lângă ieșire). Reparate:
  celulele doar `&nbsp;` (casete de turneu, consilii), rândul „rowspan singur” scris de două ori, capul pe două rânduri dublat,
  tabelele de așezare (stema, listele pe coloane) ca text, `, ` între elementele celulelor, `{{ill|…{{!}}Text}}`, `{{white}}` / `{{color}}`.
  MĂSURAT pe arhivă: rânduri cu celulă de spații 18.663 → **444**, „rowspan singur” 3.746 → **240**, `[…]` −3,2 %, 3,64 % articole schimbate.
  Din primele 20 de „dublări”: 5 (+1) reparate, **10 scrise așa în sursă**, 1 lăsată (rowspan adevărat), 3 negăsite; steag: 19 / 20.
- `PENTRU-KRONOS-PLIN.md` §0 (doar v4) și **§4: trei brațe W2 · A′ · B la același buget de octeți** (A′ → B = repararea, W2 → A′ = vârsta).
  Brațul B făcut din nou cu v4 (`w2_plin_v4_20261201.json`): buget de octeți **131.307 texte, 159.767.688 simboluri** (`4a1bcac4…`); buget de texte 194.568 / 607.767.986 o.
- `cargo test --release --offline`: **227 verzi** + 4 doar la cerere (`tests/plin.rs`: 31, din care 11 noi `v4_*`).

PREDARE → laborator-tuf: `RULARE-TUF.md` §K — `desface --plin` v4 (pe 20261201: `1d9eeb39…`), `semne_stricaciuni` v3 → v4, apoi `fraze_noi` v4 față de v3 pentru cititori; o „dublare” scrisă așa și în wikitext se notează `SURSA`, nu `STRICAT` (`SEMNE.md` §5.2). Verificare: `cargo test --release --offline --test plin` (31).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 (v4) + §4 (W2 · A′ · B, același buget de octeți, ponderi scrise, aceeași validare pentru toate, pierdere pe literă, ≥ 2 semințe).
PREDARE → laborator-tuf / kronos: rămân valabile §E–§J din `RULARE-TUF.md` și predările de la notele 09:47 / 10:06.

## Ce urmează (propunere)
- `plin v5`: tabelele deschise de șabloane (`{{S-start}}` …), țara din `{{flagicon}}` (paginile „Country data”); celelalte feluri ale
  listei M-61 („rest de marcaj”, „valoare mutată”) după ce cititorii recitesc pe v4.
- Codurile de drum din imagini (autostrăzile): doar dacă hotărăsc centrul / Kronos.

## Blocaje
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
