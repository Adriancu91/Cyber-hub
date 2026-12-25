GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 04:31 (ora României) · a douăzecea sesiune (nota centrului 25 dec 03:41, formulele). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–17: pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  cititoarele bibliotecii, `anonimizeaza`, regula celor 70 de ani, desfacerea plină `--plin` (README.md, TABELE-SABLOANE.md).
- **Runda 18, partea întâi** (`RAMASE.md` §1–§4, `PENTRU-KRONOS-PLIN.md`): `verdicte_ramase` (Wikipedia nouă: doar 8,9 % la octet
  aceleași), Natura 2000 25.925 / 25.925 cu valoarea, primele 10 pricini ale golurilor (59,4 % Wikidata), `goluri_tipare` (−97,3 %).
- **Runda 18, partea a doua (nota 01:44)** (`RAMASE.md` §5–§7, `ramase_fraze_20261201.json`): `fraze_noi` (Wikipedia nouă: 38,3 %
  din cuvinte de citit), `proverbe --plin` (0 schimbate), `proba_w2` (40 de felii din W2, tragerea = Python).
- **Runda 18, formulele (nota 03:41)** (`FORMULE.md`, numerele în `formule_20261201.json`): `--formule gol|latex` la
  `desface --plin` / `wiki_nou --plin` (`plin v2`): (a) `[…]` în locul formulei, implicit; (b) sursa LaTeX între `\(` `\)` /
  `\[` `\]`. Arhiva: **66.465** de `<math>` (+431 chimie) în 3.770 de articole; 27,2 % pe rândul lor; golurile +7,5 %;
  se schimbă doar cele 3.672 de articole cu formule, restul la octet aceleași. 3 exemple din fiecare fel: `FORMULE.md` §3.
- `cargo test --release --offline`: **200 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §F — F1 `fraze_noi` (de citit doar `<felie>.de_citit.txt`; 0 cuvinte = verdictul rămâne), F2 `proverbe --plin`, F3 `proba_w2 --samanta <S>`; verificare `cargo test --release --offline --test fraze --test proverbe_dictionar --test proba_w2` (7 + 6 + 4). (§E rămâne valabil.)
PREDARE → laborator-tuf: `RULARE-TUF.md` §G — `desface --plin` (formulele ca `[…]`, implicit) / `--formule latex`; verificare `cargo test --release --offline --test formule --test plin` (10 + 13).
PREDARE → kronos (prin centru): `FORMULE.md` — alegerea (a) / (b) pentru pachete (cu Adrian); `PENTRU-KRONOS-PLIN.md` — comanda, +14,97 % simboluri la bucata nouă, același număr de ferestre, A/B.
PREDARE → biblioteca: `RAMASE.md` §4 — cu regula „`[…]` = GAURA”, ~28 % din articole rămân semnate (mai ales Wikidata); regula e a voastră.

## Ce urmează (propunere)
- Desfăcătorul de șabloane mic (parametri, `#if` / `#ifeq` / `#switch`, „country data”) ca `--plin` v3.

## Blocaje
- Aștept centrul: N = octeții `wikipedia_ro` luați în amestecul W2 (`info.json` al amestecului, la Kronos), ca `proba_w2 --octeti-invatati N` să tragă doar din ce a văzut Kronos; fără el proba e din toată antrenarea curățată (RAMASE §7).
- `tipare.txt` al Laboratorului nu e în hub: numărătorul l-am rulat cu tiparele mele; pe TUF se rulează cu ale lor (E2).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
