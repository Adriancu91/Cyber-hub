# PREDARE → cyber-universe și `e25-integrator`: fișierul se termină, controlul nu-l așteaptă (T1-d, C-211)

**Ce:** `telecomanda/schimb/`, cu trei funcții în plus: `allows`, `finish`, `finishing`. **Înlocuiește** predarea dinainte (`4e70b6a1…`). Suma nouă: în `stare/telecomanda.md`.
**De ce:** nota centrului din `telecomanda/COADA.md`, 24 dec, 14:40. Azi OS-ul șterge fișierul început la orice ieșire din control, deci fișierul și controlul nu se puteau despărți doar din pagină.
**Nu e grabă:** legarea de acum (`echipa-25/e25-integrator/legari/telecomanda/schimb/`) rămâne bună. Fără cuvântul `termina` la salut pagina închide totul la 10 minute, ca până azi. Nu intră înaintea C-205 / C-210.

## Ce se leagă
| Unde | Ce |
|---|---|
| poarta rândurilor din §10 | în loc de „are control?”: `exchange.allows(cuvânt, are_control)` |
| rândul nou `vedere termina`, doar în control | ce face `vedere` azi, dar cu `exchange.finish(true)` **în locul** lui `release`; apoi `TXT VEDERE: …` și `MOD vedere` |
| `vedere` simplu, capătul sesiunii | `release`, ca azi |
| placa primește de lucru | dacă `exchange.finishing()`: `release` și `TXT CONTROL OPRIT: <de ce>`, ca atunci când OS-ul ia controlul înapoi. Fără asta fișierul ar scrie pe disc în timpul antrenării |
| `SAL ` | cuvântul `termina`, **abia când toate de mai sus sunt gata** |

Exemplu întreg: `telecomanda/simulator/src/main.rs` (caută `termina` și `finishing`). Regulile: `PROTOCOL.md` §7 și §10.1, rândurile **[T1-d]**.

## Cum se verifică
- `cargo test --release` în `schimb/`: 10 / 10; fără sistem: `cargo build --release --target x86_64-unknown-none`.
- În QEMU, în scenariul `telecomanda-schimb`: jumătate de fișier, `vedere termina`, restul fișierului → întreg; `pune`, `ia`, `lista`, o tastă și un clic după `vedere termina` → refuzate; placă ocupată la mijloc → nimic rămas.
