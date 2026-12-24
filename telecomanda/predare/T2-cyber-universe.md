# PREDARE → cyber-universe: rândurile de mouse și taste, pentru T2 (C-211)

**Ce:** `telecomanda/intrari/` — biblioteca `cyber_telecomanda_intrari` (Rust, `no_std + alloc`, fără dependențe, fără `unsafe`). Citește rândurile `m`, `r`, `k`, `t`, `sus` și ține minte ce e apăsat. E separată de codor: predarea T1 (`codec/`) rămâne cum era.
**Suma dosarului:** în `stare/telecomanda.md`; `sh telecomanda/predare/suma.sh intrari`.
**Forma octeților și regulile:** `telecomanda/PROTOCOL.md` §4, cu lămuririle **[T2]**. Nu intră înaintea C-205 / C-210 și nici înaintea T1.

## Ce se leagă, pe scurt
1. **Doar în `MOD control`.** Întrebarea „are voie?” rămâne a sesiunii de azi, cu parola de azi; biblioteca nu dă control nimănui.
2. **La salut:** `SAL 1 cec3 mouse,rotita,taste,text`. Ce nu e gata nu se scrie în listă; pagina folosește pentru aceea rândurile de azi.
3. **Fiecare rând:** `Input::row(rând, &mut fapte)` → `Move`, `Button`, `Wheel`, `Key`, `Text`, în ordinea în care le-ar da un mouse și o tastatură adevărate. `Err(…)` → `TXT REFUZAT: rand gresit`; starea rămâne neschimbată.
4. **`Input::last()`** intră în capul fiecărui `CEC3` (octetul 8), luat **înainte** de imagine: din el își socotește pagina întârzierea.
5. **`Input::release()`** la orice ieșire din control și la capătul sesiunii, oricum s-ar termina ea.
6. **Tastele:** codul se citește ca pe o tastatură americană (`us_character`); restul semnelor vin ca text. `again` = repetarea făcută de pagină: OS-ul nu repetă singur tastele telecomenzii.

Un exemplu întreg, din partea OS-ului: `telecomanda/simulator/src/main.rs` (sesiunea) și `src/scena.rs`, funcția `hand` (fereastră trasă, dublu clic, rotiță, scris). E pentru probă.

## Cum se verifică
- `cargo test --release` în `intrari/`: 8 / 8 (una e cu 1 milion de rânduri stricate). Fără sistem: `cargo build --release --target x86_64-unknown-none`.
- În QEMU, cu pagina nouă: lista din `T2-laborator-tuf.md`.

## Întrebări (un rând la rezultatul C-211 ajunge)
Rămân 1, 2 și 5 din `TEREN.md` §4 (mouse apăsat / ridicat și rotiță, tastele cunoscute, cursorul separat) și 7 din nota T0-d. Una nouă:
**8.** Desktopul OS-ului primește deja text gata compus cu ă â î ș ț (pentru rândul `t`), sau doar taste?
