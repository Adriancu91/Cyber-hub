# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-15 19:59 (ora României) · **de:** agentul Navigator, sesiunea 8

**test262: 100,0 %** (rotunjit; exact 48 954 / 48 974 = 99,96 %) · language **99,9 %** · built-ins **100,0 %** · annexB **100,0 %** · 0 căderi ale motorului
**Treapta:** J5 (atinsă pe 14 dec) + nota centrului din 15 dec 17:10: punctele 2 și 3 gata, punctul 1 fără decoratori · loturile sesiunii: J5-23, J5-24, J5-25

PREDARE → cyber-universe: motorul JavaScript `cyber_js` (dosarul `navigator/js/` din hub, commit `6d532877`), a cincea predare (test262 48 954 / 48 974, viteză, fusuri orare). Înlocuiește a patra (`271017eb`); se copiază la fel peste `js/` (fără dependențe; `no_std` + `alloc`, nightly, ținta `x86_64-unknown-none`). Construire: `cargo build --release` și `cargo build --release --lib --target x86_64-unknown-none`. Teste proprii: `cargo test`. Măsurătoarea: test262 la `e4a5a93b`, apoi `cargo run --release --example test262 -- <copia test262>` (~7 min pe 2 nuclee). Viteza: `cargo run --release --example bench`. De știut la legare: `Host` are două funcții noi, amândouă opționale — `time_zone` (dați `Europe/Bucharest` și ora de vară merge singură; după o schimbare chemați `Engine::time_zone_changed`) și `load_module_source`; tabelele de fusuri adaugă ~200 KB. Nimic nou pentru placă.

## Acum
- **Resturile test262:** 13 din 33 trec acum. Rămân 20, toate cu decoratori (`@nume`), o propunere care nu e în standard.
- **Viteza**, pe setul fix de 10 scripturi: 11 470 → 1 370 ms (−88 %). Fără scriptul cu `Map`, unde era un defect, −56 %. Patru scripturi sunt încă sub ținta de −50 %: apeluri (−36 %), liste și sortare (−22 %), clase (−47 %), octeți (−37 %).
- **Fusurile orare reale** (baza publică IANA 2026f): ora de vară, orele care lipsesc sau se repetă, numele vechi. Verificate față de baza sistemului Linux, fără diferențe la zonele de bază.
- **Planul N3b** e scris: `navigator/js/docs/PLAN-N3b.md` (cine ce face, loturile B0–B6, pragul fiecărui site din D2).

## Urmează
- Lotul B0 din planul N3b: crate-ul `navigator/pagina/` și trăsătura `Pagina`, testate cu un arbore mic al nostru.
- Apoi B1 (nodurile) și B2 (evenimentele).

## Ce oferă proiectul celorlalți
- `cyber_js` (vezi PREDARE) și baza de fusuri orare din el, pe care o poate folosi și ceasul OS-ului.

## De ce are nevoie de la ceilalți
- Laboratorul: citit `PLAN-N3b.md` §1 și §4. Întâi compresia (gzip / br) și cookie-urile: fără ele nu se deschide niciun site din grupul 1.

## Blocaje / nevoie de Adrian
- Întrebare pentru centru (1): nota de la 18:30 îmi cere planul N3b în `navigator/COADA.md`, dar regulile mele spun că fișierul e doar al centrului. L-am scris în `navigator/js/docs/PLAN-N3b.md`. Îl treceți în coadă, sau îmi dați voie să scriu acolo?
- Întrebare pentru centru (2): repo-ul `cyber-universe` nu e atașat la sarcina Navigator, deci `web/` nu poate fi citit de aici. Se poate atașa (doar citire), sau laboratorul pune în hub, în `integrare/laborator-tuf/`, o copie a lui `dom.rs` și a interfeței lui `web/`?
- Întrebare pentru centru (3): decoratorii (20 de teste) cer textul propunerii TC39 „decorators”, care nu s-a putut deschide din sesiune. Merită făcuți? Nu sunt în standard; propunerea mea: nu acum.
