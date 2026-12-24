# Rețeta „programare în engleză, partea 2: cărțile Rust” (B7, după Î31) — scrisă 24 dec 2026, de rulat pe TUF după aprobare

Fișa raftului: `biblioteca/rafturi/programare.md`. Hotărârile: **Î31** (23:13: licențele de program permisive puse pe text
— da, cu textul licenței ținut lângă sursă) și tăietura „scris înainte de 2023” (Î10 / Î12 / Î28).
**Aprobarea:** descărcare nouă după 24 dec 23:59 → „da”-ul lui Adrian, adus de centru. Mărimea: **~26 MB** (cele patru
depozite cu istoria lor fără conținut; MĂSURAT), sub pragul de 5 GB.

## Sursele (citite de mine azi, 24 dec, din fișierele depozitelor la commitul de mai jos)
| carte | depozitul, commitul (ultimul înainte de 1 ian 2023, MĂSURAT) | arborele git | licența, unde am citit-o |
|---|---|---|---|
| *The Rust Programming Language* | `github.com/rust-lang/book`, `2bd5d42c9956369132228da6409f0e68da56c51a` (22 dec 2022) | `930ab5d7…` | `COPYRIGHT`: „dual-licensed under Apache 2.0 and MIT terms … at your option”, „The Rust Project Developers”; `LICENSE-APACHE`, `LICENSE-MIT` |
| *The Rust Reference* | `github.com/rust-lang/reference`, `3ae62681ff236d5528ef7c8c28ba7c6b2ecc6731` (4 dec 2022) | `4a007b92…` | `LICENSE-APACHE` și `LICENSE-MIT` în rădăcină (MIT: „Copyright (c) 2010 The Rust Project Developers”); README-ul nu mai spune nimic |
| *Rust by Example* | `github.com/rust-lang/rust-by-example`, `5561d7e3d2cdec5f8a5d05fb6b880bc362a822e3` (29 dec 2022) | `210c54b8…` | README, „License”: „licensed under either of Apache License, Version 2.0 … or MIT license … at your option”; MIT: „Copyright (c) 2014 Jorge Aparicio” |
| *The Rustonomicon* | `github.com/rust-lang/nomicon`, `8ca261268068d80c0969260fff15199bad87b587` (30 dec 2022) | `b5f60b3a…` | `LICENSE-APACHE` și `LICENSE-MIT` în rădăcină (MIT: „The Rust Project Developers”) |
Ce cere licența: anunțul de drepturi și textul licenței (MIT sau Apache-2.0) **ținute lângă date**, pe TUF — le copiem
din fiecare depozit. Pentru Reference și Nomicon licența stă doar în fișierele din rădăcină (fără o frază în README):
după obiceiul depozitelor de program, se aplică întregului depozit; o scriu aici, ca centrul să vadă.

## Ce se ia (regula S3, scrisă aici)
Doar `src/**/*.md` (fără `SUMMARY.md`, cuprinsul), plus fișierele pe care paginile le includ (exemplele din `listings/`
la carte). Afară: `nostarch/` (aceeași carte, varianta tipărită), `first-edition/`, `second-edition/`, `2018-edition/`
(pagini de trimitere), traducerile (la commitul ales, *Rust by Example* nu are încă dosarul `po/`), temele, uneltele.
Numărul de pagini (MĂSURAT): carte 104, Reference 112, Rust by Example 197, Nomicon 63.

## Cum se aduce și se verifică
Pentru fiecare: `git clone --filter=blob:none --no-checkout <depozit>` → `git checkout <commit>` →
`git rev-parse HEAD^{tree}` egal cu arborele din tabel (git verifică singur restul conținutului).

## Curățarea (`biblioteca/unelte/doc_text`, din rădăcina fiecărui depozit)
**Unealta din commitul hub-ului `0433e529ab6bcbfb2d024520de2985ed21b46bf5`** (versiunile de după, 25 dec, pot schimba cifrele din `asteptat-rust-*.json`).
`doc_text --iesire <dosar>/<carte> --incluziuni . --sursa <carte> --licenta "MIT sau Apache-2.0, The Rust Project Developers" $(find src -name '*.md' ! -name SUMMARY.md | sort)`
— la *Rust by Example* cu `--min-cuvinte 60` (paginile ei sunt scurte prin felul lor: un exemplu și câteva rânduri;
cu 200 ar ieși 89 din 197) și `--licenta "MIT sau Apache-2.0, Jorge Aparicio și autorii Rust by Example"`.
Reguli în plus față de partea 1: **D1b** (incluziunile `{{#include …}}` / `{{#rustdoc_include …}}` se desfac din fișierele
alăturate, doar din interiorul depozitului; la `rustdoc_include` doar partea arătată cititorului) și **D4b** (în blocurile
`rust`, rândurile ascunse cititorului, `# …`, ies). Comentariile HTML ies (D8).

## Predicția (scrisă acum, din rularea mea pe aceleași commituri; `numaratori.json` identic cu `asteptat-rust-<carte>.json`)
| carte | pagini intră / prea scurte | cuvinte | bucăți de cod | incluziuni desfăcute | rânduri ascunse scoase |
|---|---|---|---|---|---|
| carte | 91 / 13 | 176.796 | 902 | 676 | 0 |
| Reference | 82 / 30 | 85.020 | 404 | 2 | 385 |
| Rust by Example | 182 / 15 | 48.319 | 331 | 0 | 8 |
| Nomicon | 51 / 12 | 43.336 | 242 | 0 | 176 |
| **total** | **406 / 70** | **353.471** | **1.879** | | |

## Ce intră în hub
`biblioteca/manifeste/programare-rust.json` (adresele, commiturile, arborii, licențele, cele patru `numaratori.json`).
Textele, licențele copiate și `texte.jsonl` rămân pe TUF. Pe raft abia după citirea întreagă de cititori.
