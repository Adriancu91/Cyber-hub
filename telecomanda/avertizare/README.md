# avertizare — controlul cât lucrează placa, partea OS-ului (T2-c)

**Starea:** „da” de la centru (24 dec, 22:39); o leagă sesiunea OS. Implicit rămâne oprită: `Guard::new(false)` refuză ca azi, până pune Adrian comutatorul la tastatura calculatorului (`../CONTROL-CU-AVERTIZARE.md`).
**Ce face:** spune când se dă controlul peste un rând care rulează, ține pe loc Esc, Ctrl + C și comenzile de oprire până la încă un „da”, încheie controlul după 5 minute, dă rândurile pentru raportul listei.
**De ce depinde:** de nimic. `no_std + alloc`, fără `unsafe`. Nu dă ea controlul: parola și poarta de azi rămân ale OS-ului.

**Cum se folosește în OS** (un `Guard` pe sesiune; ora = secunde de la ceasul care merge doar înainte; `Work` = ce face OS-ul acum):
1. `SAL `: cuvântul `avertizare`, doar cu comutatorul pornit.
2. `control` → `ask(acum, work, rândul e „control avertizare”)`. `Go` = ca azi, parola. `Warn(m)` = trimite `m` și așteaptă. `Refuse(t)` = `TXT CONTROL REFUZAT: t`.
3. `stiu`, `da`, `nu` → `answer(…)`. `Go` = acum parola, ca azi. `Do(Held)` = fă tasta (apăsat și ridicat) sau comanda, o dată. `End(t)` = ia controlul înapoi.
4. Parola bună → `begin(…)`, **înainte** de a da controlul; `Err(t)` = `TXT CONTROL REFUZAT: t`.
5. Fiecare rând de mouse și taste, și cele vechi (`tasta`, `text`, …) → `row(…)` înaintea lui `Input::row`. Doar `Do` merge mai departe.
6. O comandă care oprește sau repornește ceva (`opreste-antrenarea`; una scrisă în Terminal, chiar înainte să ruleze) → `command(…)`. Care sunt acelea, știe OS-ul.
7. De câteva ori pe secundă → `step(…)`. `Warn(m)`: întâi `Input::release` și `Exchange::release`, apoi trimite `m`.
8. `pune … fisier` și `ia … fisier`: doar dacă `files()`; altfel `NUA <id> placa lucreaza: fisierele asteapta`.
9. Oricum s-ar încheia controlul sau sesiunea → `end(acum, de ce)`.
10. După fiecare chemare, `lines()` → raportul listei, pe loc (drumul rândurilor `pe parcurs`).

**De scos din OS odată cu ea:** oprirea controlului când placa se ocupă (o face acum `step`: cu comutatorul oprit, la fel ca azi) și refuzul pentru că lista e pe stick, doar cu comutatorul pornit.
`Row::began` e și numele rândului: două rânduri diferite nu pot avea aceeași secundă de început.

**Cum se verifică:** `cargo test --release` (7 probe, sub o secundă; una face un milion de lucruri în orice ordine și ține separat socoteala cine ce a știut); fără sistem: `cargo build --release --target x86_64-unknown-none`; cu pagina: `../simulator/proba_t2c.py`. Exemplu de legare: `../simulator/src/main.rs`, `guard`.
**Încercată și stricată:** cinci schimbări greșite făcute dinadins în bibliotecă; probele le-au prins pe toate cinci.
