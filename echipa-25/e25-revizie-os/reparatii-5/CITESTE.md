# Reparațiile rundei a cincea (trecerea 1) — pentru sesiunea OS

Nimic aplicat în depozitul OS. Scrise de `e25-revizie-os`, după codul citit; testate doar pe procesor (`teste/`) și cu `cargo check`.

| Dosar | Constatarea | Baza | Ce schimbă | Ce NU schimbă | Proba în QEMU care mai trebuie |
|---|---|---|---|---|---|
| `R5-1/` | `RUNDA-5.md` R5-1 | `main` `d6a92c82` | `gpu_i14.rs`: brațul rândului DP din numărul de micro-loturi (4 → (b), 8 → (a), altfel „-”, DP-4 „-”) | pierderile, poarta, mărirea, nimic din placă | `tools/test.sh kronos-gpu-antrenare-513-mareste` (rândul DP trebuie să rămână „bratul (b) 6 x 4”) |
| `EC1-1-2/` | `LEGARI-CITITE.md` EC1-1, EC1-2 | `d6a92c82` + `e25-integrator/legari/note-ec1/legare.diff` | `user/src/ec1.rs`: verificările de la capăt **înaintea** celor 20; cele 20 existente numite în raport doar dacă sunt identice; un raport gol la pornire șters ca rămășiță a probei locului | notele, ordinea lor, mesajele de pe ecran (textul vechi rămâne început de rând), refuzurile | `tools/test.sh kronos-note-ec1` (trebuie să treacă neschimbat) + o probă nouă: un raport gol pus pe disc înainte → rularea merge |
| `PK-2/` | `LEGARI-CITITE.md` PK-2 (trecerea 3) | `d6a92c82` + `e25-integrator/legari/pachet/legare.diff` (crate din hub `c76ae3783`) | `antrenare_pachet_refa.rs:82`: `want.get(..12).unwrap_or(want)` în loc de tăierea pe octeți | verificările, verdictul, celelalte mesaje | `tools/test.sh antrenare-pachet-refa` (neschimbat) + o rețetă cu `date.harta.sha256` = `0123456789aș…` → `REFUZAT`, nu panică |
| `R8-1/` | `RUNDA-5.md` R8-1, R8-2 (trecerea 8) | `main` `fa2e17d0` | `gpu_i14.rs`: citirea formei din rețetă (P6-605 L2) mutată înaintea verificării `--lot-513`; `antrenare_mini.rs:1180`: „= forma retetei (N straturi)” | refuzurile, poarta L5, `batch_fits`, startul, ferestrele, punctele | `tools/test.sh kronos-gpu-antrenare-513-start` (neschimbat); pe placă la B rândul `lot 3 x 128` cu arena de 16 straturi |

Verificat aici: `git apply --check` (fiecare pe baza lui); `cargo check --release` al nucleului (R5-1: 0 erori, 44 de avertismente) și
`cargo check --release --bin kronos` în `user/` (EC1-1-2: 0 erori). `teste/`: `cargo run --release` → `IESIRE-TESTE.txt`
(azi pică, reparat trece, la toate patru; PK-2: `cargo check --release` al nucleului, 0 erori, 44). Testele modelează logica într-un sistem de fișiere din memorie; nu înlocuiesc QEMU.
