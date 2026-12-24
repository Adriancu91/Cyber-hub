# PREDARE → cyber-universe: text copiat, fișiere și codorul cu un pas în plus (T4, C-211)

**Ce, două lucruri:**
1. **`telecomanda/schimb/`** — biblioteca `cyber_telecomanda_schimb` (Rust, `no_std + alloc`, fără dependențe, fără `unsafe`): textul copiat în ambele sensuri și fișierele. Nouă; se leagă după T2.
2. **`telecomanda/codec/`** — aceeași bibliotecă din T1, cu o funcție în plus, `Encoder::look_at(x, y)`. **Înlocuiește** predarea T0-d. Forma cadrelor și octeții ies la fel ca înainte cât timp funcția nu e chemată.

**Sumele dosarelor:** în `stare/telecomanda.md`; `sh telecomanda/predare/suma.sh schimb`, la fel `codec`.
**Forma octeților și regulile:** `telecomanda/PROTOCOL.md` §10 (schimbul) și §5, rândurile **[T4]**. Nu intră înaintea C-205 / C-210 și nici înaintea T1 și T2.

## Ce se leagă, pe scurt
**Codorul (odată cu T1 sau T2):** după un clic sau o tastă, la fiecare cadru din următoarele 300 ms, cheamă `look_at` cu locul mouse-ului (la tastă: locul cursorului de text, dacă îl știți) înainte de `frame`. Ajută doar când bugetul taie cadrul.

**Schimbul:** pașii sunt în `telecomanda/schimb/README.md`. Pe lângă ei:
- la salut, în `SAL `: `copiere` și `fisiere`, fiecare separat, doar când e gata. Fără ele pagina nu arată butoanele;
- rândul `b` are până la 4096 de octeți: limita rândurilor trebuie ridicată pentru el;
- **un singur dosar**, făcut pentru telecomandă; care anume hotărâți voi cu centrul. Biblioteca nu lasă să treacă nicio cale;
- fișierul început stă sub alt nume până e întreg (`create` … `keep`); la pornirea OS-ului, unul rămas după o pană se șterge;
- memoria de copiere trece doar în `MOD control`, în ambele sensuri.

Un exemplu întreg: `telecomanda/simulator/src/dosar.rs` (dosarul) și `main.rs` (rândurile, `COP `, bucățile între cadre). E pentru probă.

## Cum se verifică
- `cargo test --release`: `schimb/` 7 / 7, `codec/` 9 / 9. Fără sistem: `cargo build --release --target x86_64-unknown-none`, amândouă.
- În QEMU, cu pagina nouă: lista din `T4-laborator-tuf.md`.

## Întrebări (un rând la rezultatul C-211 ajunge)
Rămân cele din notele dinainte (1, 2, 5, 7, 8). Una nouă:
**9.** OS-ul are deja `copiaza` / `lipeste` și `primeste` / `trimite` (P6-460, P6-462). Forma lor nu e scrisă în hub, așa că rândurile noi au alte nume. Rămân cele vechi doar pentru unealta voastră de pe calculator, sau le potrivim într-unul singur?
