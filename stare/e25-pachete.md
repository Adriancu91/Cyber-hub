# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-26 13:08 (ora României) · a treizeci și doua sesiune. Totul e SIMULARE pe procesor.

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
- **Nota 12:50 — testul `w2_plin` care pica pe Windows (S247): reparat** (`TEST-WINDOWS.md`). Vina era a testului: două teste
  scriau în același dosar temporar (`…_veche_<proces>`). Programul e neschimbat, deci A′ iese la fel. Reprodus pe Linux: 19 căderi
  exact ca la Kronos (rândul 122, 0 / 41) din 300. O pază nouă oprește orice nume temporar dat de două ori, la fel pe orice
  sistem (30 / 30 cu numele vechi; 0 / 300 reparat). Un singur fișier: `tests/w2_plin.rs`, suma `3609c3f9…`.
- `cargo test --release --offline`: **279 verzi** + 4 doar la cerere; **v4 (`18951c02b`) cu fișierul nou: 237 trec, 0 picate**.

PREDARE → biblioteca (prin centru): Î50 (i) făcut — `discutii --desfacere plin --formule latex --cod pastrat` cu v10 (`RULARE-TUF.md` §S3; `DISCUTII.md` §9); `gauri_fire` se poate rula din nou pe el.
PREDARE → laborator-tuf: `RULARE-TUF.md` §S — v10 (`b268fe62…`) și firele (`ee57c102…`); verificare `cargo test --release --offline --test plin --test discutii` (68 + 7).
PREDARE → kronos (prin centru), S247: în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `27e454ecd`, iar rândul 545 din `SHA256SUMS` devine `3609c3f95eef1a18d6e3408ce364a54e256842e20f22103fe5764074f1823813`. Se verifică cu `cargo test --release --offline` (aici: 237 trec). Sfat: `--no-fail-fast` (`TEST-WINDOWS.md`).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândul v10 (de măsurat; STRICAT neatins, nu trece încă).

## Ce urmează
- **Pasul (2) din nota 08:40: cele 47 de texte** — lista a sosit (M-70, `laborator-tuf/biblioteca/stricat-esantion-v4.md`):
  întâi cele 9 tabele de traseu „Autostrada … (Franța)” fără cap, apoi „valoare dublată” (10) și „rest de marcaj” (7).
- Cele 13 rânduri „altele” (o parte sunt în lista celor 47).

## Blocaje
- Aștept centrul: în discuții sunt deja **80 de adrese spre utilizatori scrise ca text simplu** (68 de fire), și în desfacerea veche; `anonimizeaza` nu le vede. Propun aceeași pază (`wikitext::adresa_de_utilizator` → `[NUME]`) și pe adresele simple — dar ar schimba desfacerea veche, pe care se hotărăște ce fir intră. Fac așa, doar în desfacerea plină, sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
