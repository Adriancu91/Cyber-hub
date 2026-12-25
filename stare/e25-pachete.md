GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 15:04 (ora României) · a douăzeci și cincea sesiune. Totul e SIMULARE pe procesor.
Notă: starea de la 13:57 era GATA, dar cererea bibliotecii din nota 13:03 (codul la `--plin`) nu fusese făcută; am luat-o acum.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18, notele 09:47, 10:06, 11:55 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`,
  `verifica_noapte`, `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v4, `fraze_noi`, formulele,
  `proba_w2`, `w2_plin` (brațul B cu v4), `PENTRU-KRONOS-PLIN.md` §0 + §4 (W2 · A′ · B).
- **Nota 13:03 — `desface --plin --cod pastrat`** (`COD.md`): `<syntaxhighlight>` / `<source>` / `<pre>` și `code=` din șabloane
  literă cu literă, între ``` (bloc, cu limba) sau ` (în rând); `<code>` între `. **Fără opțiune: la octet v4** (`f7f6e74a…` pe Wikimanuale).
  MĂSURAT pe Wikimanuale (`f9fa53b6…`): 47 de articole schimbate, 2.251 de bucăți de cod, `[…]` 3.984 → 3.574, LaTeX 32 / 32 de pagini.
- `cargo test --release --offline`: **236 verzi** + 4 doar la cerere (`tests/cod.rs`: 9 noi).

PREDARE → biblioteca: `COD.md` — Wikimanuale cu codul păstrat (Î45 c): `desface --plin --cod pastrat <arhiva>`; verificare `cargo test --release --offline --test cod` (9) și suma `e8ae79c3…` pe arhiva 20261201.
PREDARE → laborator-tuf: `RULARE-TUF.md` §L (o comandă, arhiva mică; pe Wikipedia nu, până hotărăsc Kronos / biblioteca).
PREDARE → kronos (prin centru): rămân `PENTRU-KRONOS-PLIN.md` §0 + §4; `--cod` nu schimbă pachetele (implicit oprit).

## Ce urmează (propunere)
- `plin v5`: `{{S-start}}` …, țara din `{{flagicon}}`; felurile M-61 rămase după recitirea pe v4.
- `COD.md` C1–C3: codul pe Wikipedia, `render=`, rândurile cu spațiu în față — doar dacă cer centrul / biblioteca.

## Blocaje
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
