GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 00:00 (ora României) · a douăzeci și opta sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 19:41 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`,
  `verifica_noapte`, `aduna_pachet`, Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin` v4/v5, `fraze_noi` v2,
  formulele, `proba_w2`, `w2_plin`, `--cod pastrat`, `PENTRU-KRONOS-PLIN.md`.
- **Nota 22:01 — răspunsul: v5 NU atinge dublarea** din eșantion (18 din 20 de „dublări” sunt scrise așa în sursă).
- **`plin v6`** (`SEMNE.md` §7, `src/plin_repetari.rs`): copiile exacte din sursă scoase (element de enumerare, bucată lipită,
  categorie de două ori; praguri strânse după ce am citit exemplele), capul întins peste coloane o dată, `{{fb}}` /
  `{{FlagIOC}}` → țara, `nowrap|`, `{{s|2}}`. Arhiva: 6.487 articole schimbate, `[…]` −7,39 %; lista eșantionului: 19 / 20
  dublări, 25 / 47 de articole atinse; `desface --plin` → `7836acbd…`. SOCOTIT pe eșantion: ~12,7 % STRICAT (ținta 5 % nu).
- **`discutii --desfacere plin --formule latex --cod pastrat`** (`DISCUTII.md` §9): 9.230 / 9.230 de fire, id-urile de pe
  24 dec, 2.131 cu alt text, `[…]` 9 → 4.070; fără opțiune ieșirea e la octet cea de pe 24 dec (`0255dbad…`).
- `PENTRU-KRONOS-PLIN.md` §0: B (și A′) din versiunea care trece măsura, nu din v4; tabelul versiunilor cu commit și sumă.
- `cargo test --release --offline`: **263 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §O — `desface --plin` v6 (suma `7836acbd…`, `[…]` 914.286 → 846.679) și măsura celor 12 felii pe v6; verificare `cargo test --release --offline --test plin --test discutii` (52 + 7).
PREDARE → biblioteca (prin centru): `RULARE-TUF.md` §O3 — `discutii --desfacere plin --formule latex --cod pastrat`; verificare: 9.230 de fire, id-uri identice cu `fire.jsonl` de pe 24 dec, manifestul scrie `plin v6`.
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 (versiunea care trece măsura; v4 / v5 nu pleacă).

## Ce urmează (propunere)
- Cifra Laboratorului pe v6 (cele 12 felii). Ca să ajungem sub 5 %: lista „altele” (38–44 de rânduri) pe titluri.
- Șabloanele cu cele mai multe goluri rămase: `ClubFotbal` (~27.900), `Flagg` (~10.600), `F1 race position …`; doar dacă cere centrul.

## Blocaje
- Aștept centrul: lista felului „altele” din eșantionul v4 (titlurile, ca la celelalte feluri), și dacă greșelile sursei se notează `SURSA` la măsură.
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
