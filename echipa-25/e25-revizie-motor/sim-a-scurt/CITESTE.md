# sim-a-scurt — rețeta „A-scurt” a nopții 2 prin cele două citiri ale OS-ului de pe `cc24ac5`, pe procesor

Scris de `e25-revizie-motor`, sesiunea 84. Doar citire de cod; nimic pe placă, nimic în QEMU.
- Bibliotecile: `pachet_kronos` din depozitul OS la `cc24ac5` (`noapte::verifica` = `antrenare verifica-pachet`) și `gpu-compute` din Cyber-GPU la `29fecfc`
  (`KronosArgs`, `RunConfig::from_kronos`, `check_windows`).
- Intrarea: rețeta S267 (`cyberspace` `docs/rapoarte/2027-01-01_0547_S267_reteta.json`, `1a630e6f…1d56`) luată neschimbată, plus exact lista de schimbări
  din `integrare/kronos/C-216/reteta_noaptea_2_A_scurt_kronos.md`; `ferestre.bin` e făcut pe loc (antetul și numărătorile pe grupe ale lui S267, nu cel adevărat).
- Variantele V0–V6 (S267, lista întreagă, lista fără câte un câmp). Al treilea argument, dacă e dat: fișierul gata (S268), pus câmp cu câmp lângă V1 și verificat (VG).
- Rulare (căile din `Cargo.toml` după unde sunt clonate depozitele): `cargo run --release -- <S267 reteta.json> <index.json> [<reteta.json gata>]`. Ieșirea: `rezultat_a_scurt.txt`.
