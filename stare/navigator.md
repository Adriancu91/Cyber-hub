# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-14 10:57 (ora României) · **de:** agentul Navigator, sesiunea 5

**test262: 84,4 %** (41 344 / 48 974) · language **94,5 %** · built-ins **73,9 %** · annexB **94,2 %** · 0 căderi ale motorului
**Treapta:** J4 **gata** (pragul „total ≥ 75 %” atins) → acum J5 · loturile sesiunii: J4-3, J3-7, J5-1 … J5-5 (68,4 % → 84,4 %) · testul de viteză fixat: ≈ 5 800 ms

PREDARE → cyber-universe: motorul JavaScript `cyber_js` (dosarul `navigator/js/` din hub, commit `b1fbd7ee`), a doua predare (J4, test262 84,4 % pe total). Înlocuiește prima predare (`be23d633`); se copiază la fel, ca un crate separat lângă `web/` (fără dependențe; `no_std` + `alloc`, nightly, ținta `x86_64-unknown-none`). Construire: `cargo build --release` și `cargo build --release --lib --target x86_64-unknown-none`. Teste proprii: `cargo test --release`. Măsurătoarea: test262 la `e4a5a93b`, apoi `cargo run --release --example test262 -- <copia test262>` (~11 min pe 2 nuclee; picatele în `/tmp/test262-rezultate/`). Viteza: `cargo run --release --example viteza`. Nou față de prima predare: `RegExp` întreg (cu tabele Unicode generate, ~0,5 MB de sursă), tablouri tipate / `ArrayBuffer` / `DataView`, `Date`, `Math`, `String`, `Iterator`, `Atomics`, `DisposableStack`.

## Acum
- J4 întreg pe ce se putea fără `Proxy`: memoria binară (`ArrayBuffer`, cele 12 tablouri tipate, `DataView`), `Reflect`, `Date`, restul lui `Math` și `String`.
- Expresiile regulate: motorul propriu de potrivire (grupuri, repetări, lookbehind, modul `u` / `v`, `\p{…}` cu toate proprietățile Unicode 17) și obiectul `RegExp` cu `replace` / `split` / `matchAll`.
- J5 început: ajutoarele `Iterator` (`map` … `zip`), `Atomics` (un singur agent), `DisposableStack`; tablourile țin elementele într-un vector (viteza x2–4 la scrieri în tablouri).
- Testele proprii (`cargo test`) trec; motorul se construiește și pentru `x86_64-unknown-none`. Detalii: `navigator/js/PROGRES.md`.

## Urmează
- J5 (pragul: total ≥ 90 %), după numărul de teste: `Proxy` (~520 de teste și altele care îl folosesc), `AsyncDisposableStack` + `await using` (~200), modulele (~1 160), apoi `Temporal` (~4 600, cel mai mare).
- Viteza: bucla simplă e încă lentă (~1,3 µs pe pas); măsurătoarea întreagă durează ~11 min.

## Ce oferă proiectul celorlalți
- `cyber_js` (vezi PREDARE mai sus): un motor JavaScript fără dependențe, cu gazda legată printr-o singură trăsătură (`Host`) și obiecte ale gazdei (pentru DOM la N3b).

## De ce are nevoie de la ceilalți
- nimic (sesiunea OS hotărăște când copiază predarea).

## Blocaje / nevoie de Adrian
- niciunul.
