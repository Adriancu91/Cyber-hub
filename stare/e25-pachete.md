GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-25 02:29 (ora României) · a nouăsprezecea sesiune (nota centrului 25 dec 01:44). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–17: pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  cititoarele bibliotecii, `anonimizeaza`, regula celor 70 de ani, desfacerea plină `--plin` (README.md, TABELE-SABLOANE.md).
- **Runda 18, partea întâi** (`RAMASE.md` §1–§4, `PENTRU-KRONOS-PLIN.md`): `verdicte_ramase` (Wikipedia nouă: doar 8,9 % la octet
  aceleași), Natura 2000 25.925 / 25.925 cu valoarea, primele 10 pricini ale golurilor (59,4 % Wikidata), `goluri_tipare` (−97,3 %).
- **Runda 18, partea a doua (nota 01:44)** (`RAMASE.md` §5–§7, numerele în `ramase_fraze_20261201.json`):
  - `fraze_noi`: doar frazele noi / schimbate + o frază de context + rândul de rezumat. Wikipedia nouă: se citesc **38,3 %** din
    cuvinte (economie 61,7 %), mediana 2 fraze pe text; toată arhiva 36,1 %; Natura 2000 34,6 %.
  - `proverbe --plin`: **0 schimbate, 0 `[…]`** (rândurile de proverbe n-au șabloane): toate verdictele rămân.
  - `proba_w2`: 40 de felii din W2 curățat, direct din parquet (2.632 de felii, 1,64 M cuvinte trase; tragerea = Python).
  - `cargo test --release`: **190 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §F — F1 `fraze_noi` (de citit doar `<felie>.de_citit.txt`; 0 cuvinte = verdictul rămâne), F2 `proverbe --plin`, F3 `proba_w2 --samanta <S>`; verificare `cargo test --release --offline --test fraze --test proverbe_dictionar --test proba_w2` (7 + 6 + 4). (§E rămâne valabil.)
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` — comanda, +14,97 % simboluri la bucata nouă, același număr de ferestre, A/B.
PREDARE → biblioteca: `RAMASE.md` §4 — cu regula „`[…]` = GAURA”, ~28 % din articole rămân semnate (mai ales Wikidata); regula e a voastră.

## Ce urmează (propunere)
- Desfăcătorul de șabloane mic (parametri, `#if` / `#ifeq` / `#switch`, „country data”) ca `--plin` v2; `<math>` din fraze.

## Blocaje
- Aștept centrul: N = octeții `wikipedia_ro` luați în amestecul W2 (`info.json` al amestecului, la Kronos), ca `proba_w2 --octeti-invatati N` să tragă doar din ce a văzut Kronos; fără el proba e din toată antrenarea curățată (RAMASE §7).
- `tipare.txt` al Laboratorului nu e în hub: numărătorul l-am rulat cu tiparele mele; pe TUF se rulează cu ale lor (E2).
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
