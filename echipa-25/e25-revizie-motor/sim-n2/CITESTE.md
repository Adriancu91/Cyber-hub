# sim-n2 — rețeta nopții 2 (Kronos, 1 ian 05:15) prin cele două citiri ale OS-ului de pe `cc24ac5`, pe procesor

Scris de `e25-revizie-motor`, sesiunea 83. Doar citire de cod; nimic pe placă, nimic în QEMU.
- Biblioteca `pachet_kronos` din depozitul OS la `cc24ac5` (`noapte::verifica` = `antrenare verifica-pachet`); `gpu-compute` din Cyber-GPU la `29fecfc`
  (`KronosArgs`, `RunConfig::from_kronos`, `check_windows` = copia, `--start-pachet`, `--rata-kronos`).
- Intrarea: `integrare/kronos/C-216/pachet_linia_noua/reteta.json` + `index.json` (noaptea 1). Programul schimbă doar ce schimbă rețeta nopții 2
  (rețeta, minute 720, bucăți, sămânța, rata 3e-4, încălzirea 36, răcirea 180, pașii 126.500), reface comanda și `setari_model` cu funcțiile OS-ului
  și face un `ferestre.bin` de aceeași formă (nu cel adevărat). Patru variante: B-KRONOS, B-K1, A-SCURT, A-ZERO.
- Rulare (căile din `Cargo.toml` după unde sunt clonate depozitele): `cargo run --release -- <reteta.json> <index.json>`. Ieșirea: `rezultat_n2.txt`.
