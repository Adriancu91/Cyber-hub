# Predicție: legarea `pachet_kronos` și `antrenare pachet-refa` (pasul 3) — scrisă la 10:35, înainte de cod, 24 dec 2026

Baza: `main` la `d6a92c8`. Crate-ul: `echipa-25/e25-pachete/pachet_kronos/` (doar `src/` fără `bin/`, și `Cargo.toml`), copiat de `aduce.sh` cu suma verificată (are 854 KB: nu încape într-o diferență ≤ 1 MB lângă rest).

**Ce ating:** `kernel/Cargo.toml` + `Cargo.lock`, `kernel/src/shell/mod.rs` (un rând), un fișier nou `kernel/src/shell/antrenare_pachet_refa.rs`, `pachet_kronos/README.md`, scenariul + datele lui (două pachete de aur ale e25-pachete și trei stricate).
**Comanda:** `antrenare pachet-refa <dosar> <harta.json>`: sumele, `FORMAT.md`, apoi `ferestre.bin` **tras din nou în OS** din `reteta.json` + hartă și comparat octet cu octet.

| # | Ce cred | Cât de sigur |
|---|---|---|
| P1 | Crate-ul se construiește pentru `x86_64-unknown-none` fără nicio schimbare | 85 % |
| P2 | Cele două pachete de aur (cu amestec și uniform) ies **identice la octet** în QEMU | 85 % |
| P3 | Alt octet / altă sămânță / altă hartă: toate trei refuzate, fiecare cu motivul lui | 90 % |
| P4 | Avertismentele nucleului rămân 44 / 116 / 108 | 75 % |
| P5 | Nucleul crește cu mai puțin de 300 KB (doar ce se folosește din crate) | 60 % |

## Ce a ieșit (24 dec 2026, 10:48; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| P1 | `cargo build --release --target x86_64-unknown-none` fără nicio schimbare | DA |
| P2 | amestec 14 133 și uniform 8 517 octeți: identice | DA |
| P3 | altă sămânță, un octet, altă hartă (și un dosar lipsă): refuzate, fiecare cu motivul lui | DA |
| P4 | 44 / 116 / 108 | DA |
| P5 | +18 KB de cod încărcat (fișierul ELF cu depanarea: +5,5 MB) | DA |
| — | `antrenare-pachet` (ce era): trece | — |
