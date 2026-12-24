GATA
# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-24 21:49 (ora României) · a șaptesprezecea sesiune (nota centrului 24 dec 20:40). Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–16: pachetul, lanțul W2, `wiki_nou`, `discutii`, `numara(_taiat)`, `verifica_noapte`, `aduna_pachet`, Parquet/zstd,
  cititoarele bibliotecii, `anonimizeaza`, regula celor 70 de ani (README.md, FORMAT.md).
- **Runda a șaptesprezecea — tabelele și valorile din șabloane** (`TABELE-SABLOANE.md`, `src/plin.rs`):
  - (1) **Măsura pe arhiva întreagă** (MĂSURAT, `masura_sabloane`; numerele în `masura_sabloane_20261201.json`): 43.942
    articole (8 %) cu tabele aruncate, 5.775 „schelet”; 1,48 M goluri în 342.883 de articole (62,2 %), ~1,12 M cu text
    pierdut; primele 30 de șabloane în §2.
  - (2) **Desfacerea plină** (`desface --plin`, `wiki_nou --plin`): 99.409 tabele → 1,87 M rânduri de text; 2,27 M șabloane
    desfăcute; golurile cu text pierdut −67,7 %, restul marcate `[…]` (+ `goluri` în JSONL); `SCHELET` doar la 223.
    +9,17 % litere. `desface` de azi (forma W2) neschimbat la octet.
  - (3) 13 teste pe articole inventate (`tests/plin.rs`); proba pe 30 de articole adevărate: 27 mai bune, 3 la fel, 0 mai rele.
  - Cât e atins din ce a învățat Kronos (§6): textul Wikipedia de azi are ~8,4 % mai puțin decât ar putea; un loc ciuntit la
    ~709 litere, deci cele mai multe ferestre de Wikipedia (≥ 18,6 % din ferestrele pachetului) au o frază ciuntită (SOCOTIT).
  - `RULARE-TUF.md` §D; `cargo test --release`: **173 verzi** + 4 doar la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §D (D1 măsura, D2 `desface --plin` → `articole_plin_20261201.jsonl`, D3 `wiki_nou --plin`); în hub doar `masura_sabloane_20261201.json`; verificare `cargo test --release --offline --test plin --test wikitext --test capat`. Numărătorile din `tipare.txt` nu le-am cerut: măsura e făcută aici pe arhiva întreagă.
PREDARE → biblioteca: rândurile `--plin` au `goluri` și `semne` (`SCHELET`); regula `SCHELET` din sită se poate muta pe semn (TABELE-SABLOANE.md §3, §5).
PREDARE → kronos (prin centru): TABELE-SABLOANE.md §6 — cât din textul Wikipedia învățat e ciuntit, cu cifre MĂSURAT / SOCOTIT.

## Ce urmează
- Ce rămâne marcat sunt mai ales valorile din Wikidata (primar, partid, populație, date biografice): fără arhiva Wikidata nu se pot desface.
- Următoarele reguli, dacă se vor: codurile de țară din tabele (FlagIOC), echipele (Fb, ClubFotbal), `#if:` simple.

## Blocaje
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian.
