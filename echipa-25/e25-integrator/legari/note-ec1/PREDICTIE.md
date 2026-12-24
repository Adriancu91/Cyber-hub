# Predicție: legarea notelor EC-1 în OS (scrisă înainte de cod, 24 dec 2026, 08:20)

Baza: `Adriancu91/cyber-universe` `main` la `bb77acc6`. Pragurile de aici nu se schimbă după ce văd cifrele.

**Ce ating:** 4 fișiere existente pentru program (`user/Cargo.toml`, `user/Cargo.lock`, `user/src/bin/kronos.rs`, un fișier nou
`user/src/ec1.rs`) + dosarul nou al crate-ului, neschimbat; pentru probă: un scenariu nou de QEMU (`kernel/Cargo.toml`,
`kernel/src/main.rs`, `kernel/src/tests/`, `tools/build.sh`, `tests/scenarios.txt`, un `tools/after-…`, date de probă inventate).
Niciun fișier al drumului DP / #513 la care lucrează acum sesiunea OS (`gpu_i14.rs`, `ciclu.rs`, `bucati.rs`), nimic din acces / criptare.

| # | Ce cred | Cât de sigur |
|---|---|---|
| P1 | `cargo check` al programelor: 0 erori, același număr de avertismente ca baza; nucleul la fel | 85 % |
| P2 | Pe un model mic cu greutăți oarecare, N2, N3, N4, N5, răspunsurile și fișierul celor 20 din QEMU = unealta Kronos adevărată pe același model, **la literă** (prag: 0 diferențe) | 75 % |
| P3 | N1: \|OS − Kronos\| ≤ 1e-5 biți pe octet pe total și pe fiecare fel (prag) | 85 % |
| P4 | Lista de cuvinte adevărată (8 MB, 615.020 de rânduri) NU încape ca arbore în memoria programului `kronos` (32 MiB): fără o citire pe bucăți, N5 ar cădea acolo | 80 % |
| P5 | Refolosirea cheilor / valorilor între simboluri dă aceleași răspunsuri ca pornirea de la gol la fiecare simbol | 90 % (două logituri aproape egale ar putea schimba un simbol) |

**Ce cred că pică la prima încercare:** memoria (P4) și ceva mărunt în scenariu (limita de timp ori numele de fișiere pe FAT).

## Ce a ieșit (24 dec 2026, 08:42; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| P1 | 0 erori; nucleul 44 / 116 / 108, programele 12, ca baza | DA |
| P2 | 0 diferențe la N2–N5, la răspunsuri și la cele 20 | DA |
| P3 | cel mult 2,5e-7 | DA |
| P4 | fără tăiere programul cade la N5, cu o listă de 615.020 de rânduri | DA |
| P5 | aceleași răspunsuri cu și fără refolosire, pe modelul mic (54 de răspunsuri) | DA, doar pe atât |

**Unde am greșit:** credeam că pică prima rulare din scenariu; a trecut din prima. Fișiere: tot 4 + unul nou în plus (`ec1_date.rs`, despărțit
ca să se poată testa pe gazdă) și `office/kgb-proba/Cargo.lock`, pe care îl schimbă singură construirea imaginii.
