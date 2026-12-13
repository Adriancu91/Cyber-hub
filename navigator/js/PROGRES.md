# Progresul motorului `cyber_js` (test262)

Măsura: `navigator/CLAUDE.md` §5 — test262 `e4a5a93b`, `test/language` + `test/built-ins` + `test/annexB`, fără `_FIXTURE`.
Comanda: `cargo run --release --example test262 -- <copia test262>` (din `navigator/js/`).

## Ultima măsurătoare
2026-12-13 · **4 225 / 48 974 = 8,6 %** · language 4 217 / 23 979 (17,6 %) · built-ins 1 / 23 909 (0,0 %) · annexB 7 / 1 086 (0,6 %)
(trec doar testele negative de sintaxă: motorul parsează tot, dar încă nu execută nimic)

## Loturile
| Data | Treaptă | Lot | Stare |
|---|---|---|---|
| 2026-12-13 | J0 | scheletul crate-ului, `ARHITECTURA.md`, `PROVENIENTA.md`, rulatorul test262, prima măsurătoare | gata |
| 2026-12-13 | J1-1 | lexerul complet (tabele Unicode 17 generate, jetoane, numere, șiruri, șabloane, RegExp ca text, comentarii) + parserul de scripturi: instrucțiunile și expresiile, funcții, săgeți, clase, generatoare, `async`, destructurare + erorile timpurii de bază (`check_syntax`); ce nu e scris → `Unsupported`, niciodată SyntaxError fals | gata: 0 respingeri false pe testele valide, 0 căderi |

## Un rând pe sesiune
| Data | Lot | Trecute / total | Procent |
|---|---|---|---|
| 2026-12-13 | J0 (schelet + rulator; motorul încă nu parsează) | 0 / 48 974 | 0,0 % |
| 2026-12-13 | J1-1 (lexer + parser + erorile timpurii) | 4 225 / 48 974 | 8,6 % |
