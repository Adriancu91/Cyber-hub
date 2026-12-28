# PROVENIENȚA — e25-drum24

Tot codul din `diff/` și din `proba/src/main.rs` e scris aici, de noi. Nicio sursă din afara proiectului nu a fost citită.

| Ce | De unde | Cum |
|---|---|---|
| `proba/src/azi.rs`, `antrenare_reteta.rs`, `punct.rs` | depozitul OS `Adriancu91/cyber-universe`, `main` `e34476c` (`kernel/src/shell/antrenare_mini.rs`, `antrenare_reteta.rs`, `drivers/gpu_i14.rs`) | copii scoase de program, neschimbate, ca proba să ruleze chiar codul OS-ului |
| `proba/src/nou.rs`, `marire.rs` | aceleași fișiere după diff-urile noastre 01 și 03 | copii scoase de program |
| biblioteca plăcii (dependență, neschimbată) | `Adriancu91/cyber-gpu`, revizia `367721c` (cea din `kernel/Cargo.toml` al OS-ului) | `Cargo.toml` al probei |
| `verifica-rand-brut.py` | cheamă unealta OS-ului `tools/verifica-rand.py` (neschimbată) și îi arată răspunsul brut, cu textul I9 | scris aici |
| cifrele de comparat | `studiu/2026-12-28_mai-mare/REZUMAT.md`, `echipa-25/e25-revizie-motor/MAI-MARE.md`, `integrare/cyber-gpu/C-215/studiu_C-215_mai_mare_cyber-gpu.md`, `docs/LISTA-NOPTII.md` (OS), `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1809.txt` (r. 198–199), `echipa-25/e25-revizie-motor/gata/LISTA-PF4-73e5bd8.txt` | citite din hub și din depozitul OS |

Cum se reface proba: `cd proba && cargo run --release > ../IESIRE.txt` (aduce biblioteca de pe GitHub la revizia de mai sus).
Cum se reface verificarea rândurilor: `python3 verifica-rand-brut.py <rădăcina depozitului OS> < VERIFICA-RAND-randuri.txt`.
