# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 11:37 (ora României) · a treizeci și una sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 08:40 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v9 (v8 = regresia habitatelor reparată, v9 = dbio / este / categoriile ascunse),
  `fraze_noi` v2, formulele, `PENTRU-KRONOS-PLIN.md`.
- **Nota 07:07 (4) — `plin v10`, Î50 (i) de la bibliotecă, pas separat** (`SEMNE.md` §11): `[adresă]` fără etichetă → adresa
  (24.751 în 10.180 de articole); adresa spre pagina / contribuțiile unui utilizator → `[NUME]` (85 în articole, 66 în 40 de
  fire — pază adăugată după prima rulare, care ar fi scris nume de oameni); `mw` / `wmf` / `voy` nu mai sunt limbi; `{{f|X}}` /
  `{{tl|X}}` → `{{X}}`, `{{ill2|A|…}}` → `A` (după paginile „Format:” din arhivă). MĂSURAT: 10.323 de articole schimbate,
  `desface --plin` → `b268fe62…`; discuții 1.576 / 9.230 fire cu alt text (aceleași id-uri și replici), `[…]` 4.078 → 1.966,
  `fire.jsonl` `ee57c102…`; desfacerea veche **la octet** (`2815edc2…`; `discutii` fără opțiune: `cmp`).
- `cargo test --release --offline`: **279 verzi** + 4 doar la cerere.

PREDARE → biblioteca (prin centru): Î50 (i) făcut — `discutii --desfacere plin --formule latex --cod pastrat` cu v10 (`RULARE-TUF.md` §S3; `DISCUTII.md` §9); `gauri_fire` se poate rula din nou pe el.
PREDARE → laborator-tuf: `RULARE-TUF.md` §S — v10 (`b268fe62…`) și firele (`ee57c102…`); verificare `cargo test --release --offline --test plin --test discutii` (68 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândul v10 (de măsurat; STRICAT neatins, nu trece încă).

## Ce urmează
- **Pasul (2) din nota 08:40: cele 47 de texte** — lista a sosit (M-70, `laborator-tuf/biblioteca/stricat-esantion-v4.md`):
  întâi cele 9 tabele de traseu „Autostrada … (Franța)” fără cap, apoi „valoare dublată” (10) și „rest de marcaj” (7).
- Cele 13 rânduri „altele” (o parte sunt în lista celor 47).

## Blocaje
- Aștept centrul: în discuții sunt deja **80 de adrese spre utilizatori scrise ca text simplu** (68 de fire), și în desfacerea veche; `anonimizeaza` nu le vede. Propun aceeași pază (`wikitext::adresa_de_utilizator` → `[NUME]`) și pe adresele simple — dar ar schimba desfacerea veche, pe care se hotărăște ce fir intră. Fac așa, doar în desfacerea plină, sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
