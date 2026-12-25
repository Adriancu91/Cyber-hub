GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 08:22 (ora României) · a douăzeci și una sesiune (nota centrului 25 dec 07:12, N). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–17 + runda 18 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`,
  Parquet/zstd, cititoarele bibliotecii, `anonimizeaza`, `--plin`; `verdicte_ramase`, Natura 2000, pricinile golurilor, `fraze_noi`,
  `proverbe --plin`, `proba_w2` (`RAMASE.md` §1–§7, `PENTRU-KRONOS-PLIN.md`); formulele `--formule gol|latex` (`FORMULE.md`).
- **Nota 07:12 — `proba_w2 --octeti-invatati 522949142`** (`RAMASE.md` §8, `invatat_w2_20231101.json`): N cade **exact** pe un
  text (fără `--crlf`), `inceputul(…, 522.949.285)` = N; bucata văzută: **200.326 de texte**, 74,8 M cuvinte, SHA-256
  `d37b44ee…`; 1.815 felii. N greșit → refuz (cod 1). `--scrie-invatat` scrie bucata. Martor T1–T7 pentru S238: 56,91 % din texte.
- `cargo test --release --offline`: **204 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §F — F1 `fraze_noi` (de citit doar `<felie>.de_citit.txt`; 0 cuvinte = verdictul rămâne), F2 `proverbe --plin`, F3 `proba_w2 --samanta <S>`; verificare `cargo test --release --offline --test fraze --test proverbe_dictionar --test proba_w2` (7 + 6 + 8). (§E rămâne valabil.)
PREDARE → laborator-tuf: `RULARE-TUF.md` §H — `proba_w2 --octeti-invatati 522949142 --octeti-doriti 522949285 --scrie-invatat …` (feliile doar din ce a învățat Kronos; `sha256sum` al bucății trebuie `d37b44ee…`); verificare `cargo test --release --offline --test proba_w2` (8).
PREDARE → kronos (prin centru): la S238, SHA-256 al octeților 2.241.211.236 … 2.764.160.378 din `antrenare.txt` — dacă e `d37b44eee83d7c5ec7bd17cfa845967a7a6f87b30e12e486aa67641b6b09ce35`, copia publică = textul văzut, la octet; cifrele T1–T7 de comparat în `RAMASE.md` §8.
PREDARE → laborator-tuf: `RULARE-TUF.md` §G — `desface --plin` (formulele ca `[…]`, implicit) / `--formule latex`; verificare `cargo test --release --offline --test formule --test plin` (10 + 13).
PREDARE → kronos (prin centru): `FORMULE.md` — alegerea (a) / (b) pentru pachete (cu Adrian); `PENTRU-KRONOS-PLIN.md` — comanda, +14,97 % simboluri la bucata nouă, același număr de ferestre, A/B.
PREDARE → biblioteca: `RAMASE.md` §4 — cu regula „`[…]` = GAURA”, ~28 % din articole rămân semnate (mai ales Wikidata); regula e a voastră.

## Ce urmează (propunere)
- Desfăcătorul de șabloane mic (parametri, `#if` / `#ifeq` / `#switch`, „country data”) ca `--plin` v3.

## Blocaje
- `tipare.txt` al Laboratorului nu e în hub: numărătorul l-am rulat cu tiparele mele; pe TUF se rulează cu ale lor (E2).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
