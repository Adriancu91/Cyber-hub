# Proveniența — de unde vine fiecare idee din `cyber_js`

Regula: `navigator/CLAUDE.md` §3 (clean-room). Sursa de adevăr e standardul ECMA-262. Nimic copiat sau tradus din alte motoare.

| Data | Ce | De unde | Licența | Ce s-a luat |
|---|---|---|---|---|
| 2026-12-13 | tot motorul | ECMA-262, `tc39/ecma262` la `7cff4afe1dd8ee44d877de8dd7e6853f71cf1fd1` (`spec.html`) | licența Ecma (document public) | specificația: gramatica, algoritmii |
| 2026-12-13 | rulatorul test262 | `tc39/test262` la `e4a5a93b463b02653ce963c58c9fabbfaec528d3`: `INTERPRETING.md` (antetul, modurile, `negative`, `async`) | BSD-3 | regulile de rulare (idee); testele nu se copiază în hub |
| 2026-12-13 | forma rulatorului | `cyber-universe` `web/examples/wpt.rs`, commit `f2f6806` (codul nostru, al lui Adrian) | proprietar | idee: fire de lucru, contor comun, lista picatelor |
| 2026-12-13 | lanțul de unelte | `cyber-universe` `web/rust-toolchain.toml`, commit `f2f6806` | proprietar | același fișier |
| 2026-12-13 | tabelele Unicode (`src/unicode_tables.rs`) | Unicode 17.0.0: `DerivedCoreProperties.txt`, `extracted/DerivedGeneralCategory.txt` de la https://www.unicode.org/Public/17.0.0/ucd/ | Unicode License v3 | date, generate cu `tools/gen_unicode.py` (al nostru) |
| 2026-12-13 | lexerul, parserul, erorile timpurii (`src/lexer.rs`, `src/parser.rs`, `src/parser_expr.rs`, `src/ast.rs`) | ECMA-262 clauzele 12–16 și anexa B (B.1, B.3) | licența Ecma | gramatica și regulile „Static Semantics: Early Errors”, scrise din text; gramaticile-acoperire (cover grammars) ca în standard |
| 2026-12-13 | sintaxa expresiilor regulate (`src/regexp.rs`) | ECMA-262 22.2.1 (Patterns + Early Errors), anexa B.1.2; tabelele „Binary / Non-binary Unicode property” din `tc39/ecma262` (`table-*.html`) | licența Ecma | gramatica și erorile timpurii; lista proprietăților |
| 2026-12-13 | valorile proprietăților Unicode (`GC_VALUES`, `SCRIPT_VALUES`) | Unicode 17.0.0 `PropertyValueAliases.txt` | Unicode License v3 | date, generate cu `tools/gen_unicode.py` |
| 2026-12-13 | `import defer`, `import source`, `import.defer()`, `import.source()` | propunerile TC39 „Deferring Module Evaluation” și „Source Phase Imports”, așa cum le descriu antetele testelor test262 | — | doar forma sintaxei |
| 2026-12-13 | legarea modulelor (`src/module.rs`), validarea JSON (`src/json_check.rs`) | ECMA-262 16.2.1 (ParseModule, ResolveExport, LoadRequestedModules, AllImportAttributesSupported), 25.5 și ECMA-404 (gramatica JSON) | licența Ecma | algoritmii, scriși din text |
| 2026-12-13 | `src/math.rs` (sqrt, exp, ln, sin, cos, atan, pow …) | `cyber-universe` `user/src/mate.rs`, commit `f2f6806`, rândurile 13–264 (codul nostru, P6-TUF-17) | proprietar | **copiat** (metode de manual: serii, reducerea argumentului) |
| 2026-12-13 | valorile, obiectele, mediile, compilatorul, mașina, colectorul, obiectele de bază (`src/value.rs`, `object.rs`, `compiler.rs`, `vm.rs`, `builtins.rs`, `bigint.rs`) | ECMA-262 clauzele 6–10 și 19–23 (tipurile, operațiile abstracte, metodele interne ale obiectelor, mediile, semantica la rulare, obiectele de bază) | licența Ecma | algoritmii, scriși din text; forma mașinii (cod intermediar + stivă proprie) e alegerea noastră din `ARHITECTURA.md` |
| 2026-12-14 | referințele, apelurile în poziție de coadă, instanțierea declarațiilor, anexa B.3.3 / B.3.5 / B.3.6 (`src/compiler.rs`, `src/vm.rs`, `src/parser.rs`) | ECMA-262: 6.2.5 (Reference Record), 9.1 (medii), 15.10 (IsInTailPosition, PrepareForTailCall), 10.2.11, 16.1.7, 19.2.1.3 (Function / Global / EvalDeclarationInstantiation), 13.3.7 (super), 14.15 (try), 6.1.6.1.3 (exponentiate), anexa B.3 | licența Ecma | algoritmii, scriși din text |
