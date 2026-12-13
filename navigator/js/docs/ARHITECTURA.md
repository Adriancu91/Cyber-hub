# Arhitectura motorului `cyber_js`

Scris de agentul Navigator, 13 dec 2026 (sesiunea 1, treapta J0). Alegerile de aici nu se schimbă fără un motiv scris mai jos, la „Schimbări”.

## Drumul unui program
```
text sursă (UTF-8 de la gazdă)
  → lexer      (src/lexer.rs)    jetoane, cu poziție; ține cont de context (/ = împărțire sau RegExp)
  → parser     (src/parser.rs)   arbore (src/ast.rs) + erorile timpurii ale standardului
  → compilator (src/compiler.rs) cod intermediar (bytecode) pe funcție
  → mașina     (src/vm.rs)       cadre explicite pe o stivă proprie, nu recursie pe stiva gazdei
```

## Alegerile (fixate)
1. **Mașină cu cadre explicite.** Fiecare apel JavaScript = un cadru pus pe o stivă a motorului (un `Vec`), nu un apel Rust. Generatoarele și `async` = cadre puse deoparte și reluate. Bugetul de pași se scade la fiecare instrucțiune; adâncimea apelurilor = lungimea stivei de cadre.
2. **Parserul e recursiv, dar cu limită de adâncime** (`Limits::max_nesting`, implicit 1000). Peste limită: eroare curată, nu cădere. Firul gazdei trebuie să aibă stivă suficientă pentru această limită (rulatorul test262 folosește 256 MiB).
3. **Valorile:** `Undefined`, `Null`, `Boolean`, `Number(f64)`, `String`, `Symbol`, `BigInt`, `Object`. Șirurile sunt UTF-16 (cum cere standardul), imuabile, partajate cu `Rc`.
4. **Obiectele stau într-o arenă cu indici** (`ObjId(u32)`), ca arborele DOM din `cyber_web`. Colectorul de gunoi: marcare și măturare pe arenă, pornit când arena crește peste un prag. Locurile libere se refolosesc. Fără `unsafe`.
5. **Gazda** se leagă printr-o singură trăsătură, `Host` (ceasul, fusul orar, numere la întâmplare, încărcarea modulelor, `print`). Coada de sarcini (promisiuni) e a motorului; gazda o golește cu `Engine::run_jobs`.
6. **Obiectele gazdei** (pentru DOM, la N3b): gazda va putea înregistra funcții native și obiecte cu citire / scriere de proprietăți proprii, prin API-ul public al lui `Engine`.
7. **Nu cade niciodată:** orice problemă iese ca `JsError` (`Syntax`, `Thrown`, `Unsupported`, `StepBudget`, `CallDepth`, `OutOfMemory`). Rulatorul test262 rulează testele în procese separate, ca o cădere să fie prinsă și numărată, nu ascunsă.
8. **Ce nu e încă scris** întoarce `JsError::Unsupported`, niciodată un `SyntaxError` fals (altfel testele negative ar trece pe nedrept).

## Rulatorul test262 (`examples/test262.rs`)
- Citește antetul fiecărui test (`flags`, `includes`, `negative`), rulează modurile cerute, cu fișierele din `harness/`.
- Testele negative de parsare se verifică doar cu `Engine::check_syntax` (nu se rulează nimic).
- Procese-lucrător cu limită de 20 s pe test; un lucrător căzut se repornește, testul lui = picat.
- Lista picatelor: `/tmp/test262-rezultate/picate-<dosar>.txt`; motivele cele mai dese: `/tmp/test262-rezultate/motive.txt`.

## Ce s-a refolosit din `cyber-universe` (doar citit, nimic copiat încă)
- `web/examples/wpt.rs`: modelul rulatorului (fire de lucru, contor comun, lista picatelor). Rulatorul nostru e scris din nou, cu procese separate.
- `web/rust-toolchain.toml`: același lanț de unelte.
- De folosit mai târziu (se copiază cu fișierul și commit-ul notate în `PROVENIENTA.md`): `user/src/mate.rs` (matematica fără `std`, pentru `Math`), `json/` (numere ↔ text), `web/tools/` (modelul generării tabelelor Unicode).

## Schimbări
- (niciuna încă)
