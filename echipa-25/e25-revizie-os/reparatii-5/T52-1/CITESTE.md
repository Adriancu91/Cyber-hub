# T52-1 — scrierea rapidă a unei proprietăți trece peste o funcție „dezbrăcată” din lanțul de prototipuri (mărunt, sigur: probat pe procesor)

**Unde:** OS `main` `3582227c` (P6-653, predarea Navigator 78), `js/src/vm.rs`, `named_set`, bucla prin prototipuri (r. 8768–8773).
P6-653 ține `length`, `name`, `arguments`, `caller`, `prototype` ale unei funcții noi „virtual” (`Object::bare`), nu în tabel.
`named_set` verifică `bare` doar la obiectul însuși (r. 8752), nu și la prototipurile prin care trece: acolo se uită doar în `props`, unde proprietățile virtuale nu sunt.

**Ce se poate întâmpla:** un obiect al cărui prototip e o funcție neatinsă, iar funcția nu mai are `Function.prototype` după ea
(prototipul ei schimbat cu `Object.setPrototypeOf`): `o.name = 'x'`, `o.length = 7`, `o.arguments = 1` creează o proprietate proprie pe `o`.
După standard (OrdinarySetWithOwnDescriptor, 10.1.9.2) o proprietate de date moștenită și nescriibilă oprește scrierea (în modul strict: TypeError).
În cazul obișnuit (prototipul funcției e `Function.prototype`, care are și el `name` și `length`) bucla se oprește acolo și drumul lung răspunde corect —
de aceea test262 și testele motorului nu o văd. Înainte de P6-653 era corect (`IESIRE.txt`).

**Cât de grav:** mărunt. Doar motorul JS al navigatorului, care **nu e legat** de nucleu (P6-653: „Rămân nelegate de `web/` și de nucleu”); nimic din antrenare, disc sau listă.

**Reparația (`reparatie.diff`, un rând schimbat + un comentariu):** în buclă, un prototip cu `bare != 0` și un nume dintre cele cinci (`born_key`) trimite pe drumul lung — aceeași regulă ca la r. 8752 și în `named_get` (r. 8694–8697).
Nu schimbă: nimic pentru obiecte fără prototip-funcție; nimic pentru numele obișnuite; drumul lung.
`git apply --check` trece pe `3582227c` și pe `d21e348f`.

**Proba:** `t52.rs` (pus în `js/tests/`): pică pe `3582227c` la I, J, M și trece cu reparația; `cargo test --release` în `js/` rămâne 55 / 55. QEMU nu e nevoie (nimic în `kernel/`).
Sesiunea OS / Navigatorul hotărăsc dacă o aplică (codul e al predării Navigator; poate merge înapoi la Navigator ca notă).
