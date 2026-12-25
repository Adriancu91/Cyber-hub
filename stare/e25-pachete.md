GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 10:44 (ora României) · a douăzeci și doua sesiune (nota centrului 25 dec 09:47, „1 da”). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  cititoarele bibliotecii, `anonimizeaza`, `--plin`, `verdicte_ramase`, `fraze_noi`, `proverbe --plin`, formulele (`FORMULE.md`), `proba_w2`
  `--octeti-invatati 522949142` (`RAMASE.md` §8: 200.326 de texte, SHA-256 `d37b44ee…`, martor T1–T7 pentru S238).
- **Nota 09:47 — `PENTRU-KRONOS-PLIN.md` rescrisă** + programul nou **`w2_plin`** (bucata `wikipedia_ro` cu aceleași articole ca W2,
  textul desfăcut din nou; împărțirea W2 păstrată; `--buget texte|octeti`): MĂSURAT pe arhiva 2026 — B (`--plin`) 194.513 texte,
  +16,23 % octeți, +18,95 % simboluri, 18,0 % cu `[…]`; martorul A′ (desfacerea de azi) +8,09 % / +7,02 %; cu bugetul în octeți
  doar 131.145 de texte. Arhiva din nov. 2023 nu mai e publică (drumul exact = istoricul, 2,61 GiB `.7z`). `w2_plin_20261201.json`.
- `cargo test --release --offline`: **209 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §F — F1 `fraze_noi` (de citit doar `<felie>.de_citit.txt`; 0 cuvinte = verdictul rămâne), F2 `proverbe --plin`, F3 `proba_w2 --samanta <S>`; verificare `cargo test --release --offline --test fraze --test proverbe_dictionar --test proba_w2` (7 + 6 + 8). (§E rămâne valabil.)
PREDARE → laborator-tuf: `RULARE-TUF.md` §H — `proba_w2 --octeti-invatati 522949142 --octeti-doriti 522949285 --scrie-invatat …` (feliile doar din ce a învățat Kronos; `sha256sum` al bucății trebuie `d37b44ee…`); verificare `cargo test --release --offline --test proba_w2` (8).
PREDARE → kronos (prin centru): la S238, SHA-256 al octeților 2.241.211.236 … 2.764.160.378 din `antrenare.txt` — dacă e `d37b44eee83d7c5ec7bd17cfa845967a7a6f87b30e12e486aa67641b6b09ce35`, copia publică = textul văzut, la octet; cifrele T1–T7 de comparat în `RAMASE.md` §8.
PREDARE → laborator-tuf: `RULARE-TUF.md` §G — `desface --plin` (formulele ca `[…]`, implicit) / `--formule latex`; verificare `cargo test --release --offline --test formule --test plin` (10 + 13).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` (nota 09:47) — cum se fac bucățile (a) W2 reparată (`w2_plin`) și (b) `wiki_nou --plin`; ferestrele (același număr, +19 % locuri valide, ponderile scrise); A / B cu martorul A′ și validările comune; de hotărât R1 / R2, bugetul, `--lipsa`. Verificare: `cargo test --release --offline --test w2_plin` (5); `FORMULE.md` — alegerea (a) / (b).
PREDARE → laborator-tuf: `RULARE-TUF.md` §I — `w2_plin` (doar la cererea centrului / lui Kronos).
PREDARE → biblioteca: `RAMASE.md` §4 — cu regula „`[…]` = GAURA”, ~28 % din articole rămân semnate (mai ales Wikidata); regula e a voastră.

## Ce urmează (propunere)
- Dacă Kronos / Adrian aleg drumul exact (R2): cititorul de istoric (revizia de la o dată) + decodorul LZMA pentru `.7z`.
- Desfăcătorul de șabloane mic (parametri, `#if` / `#ifeq` / `#switch`, „country data”) ca `--plin` v3.

## Blocaje
- Aștept centrul: drumul exact R2 cere descărcarea istoricului (2,61 GiB `.7z` / 11,94 GiB `.bz2`), peste 1 GB → „da”-ul lui Adrian.
- `tipare.txt` al Laboratorului nu e în hub: numărătorul l-am rulat cu tiparele mele; pe TUF se rulează cu ale lor (E2).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
