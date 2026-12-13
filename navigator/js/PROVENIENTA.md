# Proveniența — de unde vine fiecare idee din `cyber_js`

Regula: `navigator/CLAUDE.md` §3 (clean-room). Sursa de adevăr e standardul ECMA-262. Nimic copiat sau tradus din alte motoare.

| Data | Ce | De unde | Licența | Ce s-a luat |
|---|---|---|---|---|
| 2026-12-13 | tot motorul | ECMA-262, `tc39/ecma262` la `7cff4afe1dd8ee44d877de8dd7e6853f71cf1fd1` (`spec.html`) | licența Ecma (document public) | specificația: gramatica, algoritmii |
| 2026-12-13 | rulatorul test262 | `tc39/test262` la `e4a5a93b463b02653ce963c58c9fabbfaec528d3`: `INTERPRETING.md` (antetul, modurile, `negative`, `async`) | BSD-3 | regulile de rulare (idee); testele nu se copiază în hub |
| 2026-12-13 | forma rulatorului | `cyber-universe` `web/examples/wpt.rs`, commit `f2f6806` (codul nostru, al lui Adrian) | proprietar | idee: fire de lucru, contor comun, lista picatelor |
| 2026-12-13 | lanțul de unelte | `cyber-universe` `web/rust-toolchain.toml`, commit `f2f6806` | proprietar | același fișier |
