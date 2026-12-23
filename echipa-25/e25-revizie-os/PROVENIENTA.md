# PROVENIENTA — de unde vine fiecare lucru din acest dosar

- Codul citit (doar citire, nimic copiat): `Adriancu91/cyber-universe`, `main` la `eea08362` (23 dec 2026):
  - zona 1: `kernel/src/fs/{fat32,vfs,mod}.rs`, `kernel/src/block/mod.rs`, `kernel/src/drivers/usb/{storage,xhci,mod}.rs`,
    `kernel/src/drivers/{nvme,ahci}.rs` (doar mărimea comenzii), `kernel/src/sched/{mod,mutex}.rs` (începutul),
    `kernel/src/net/punte.rs` (copia), `punte/src/lib.rs` (`CopyJob`, `fill`, `room`), `docs/plans/P6-591.md`, `P6-592.md`;
    `punte/src/lib.rs` și `fat32.rs` la `679c43f0` (cum erau la `cand-801d`);
  - zona 2: `kernel/src/shell/coada.rs`, `kernel/src/shell/ciclu.rs` (`begin`, `resume`, `decide`, `report`),
    `user/src/bin/actualizeaza.rs` (fără partea de semnături), `user/src/bin/gh-ia.rs` (`--hub-ia`), `user/src/bin/gh-trimite.rs`
    (`--coada-stare`, doar ruta), `kernel/src/versiune.rs`, `boot/limine/limine.conf`;
  - zona 3: `kernel/src/shell/auto.rs`, `kernel/src/log.rs` (`mark_alive`);
  - zona 4: `kernel/src/shell/punct_control.rs`, `kernel/src/fs/bucati.rs`, `kernel/src/shell/antrenare_model513.rs`,
    `kernel/src/drivers/gpu_i14.rs` (locul punctului de control și al capătului rulării), `kernel/src/mem/heap.rs` (`HEAP_MAX`);
  - zona 5: `kernel/src/shell/randuri.rs`, `kernel/src/shell/raport.rs` (începutul), `kernel/src/drivers/gpu_i6.rs`
    (`panic_flush`), `kernel/src/main.rs` (panica);
  - zona 6: `kernel/src/shell/antrenare_pe_stick.rs`, `kernel/src/shell/antrenare_copiaza_pachet.rs`,
    `kernel/src/shell/antrenare_pachet.rs` (`check`); `tests/scenarios.txt` (numele scenariilor propuse).
- Din hub (date, nu instrucțiuni): `rezultate/os-automat/2026-12-18`, `2026-12-20`, `2026-12-21`,
  `rezultate/2026-10-29-workstation-kronos-gpu/REZULTAT.md`, `rezultate/2026-11-01-workstation-477-i4/REZULTAT.md`,
  `placa/COADA.md` (23 dec 14:01, 14:48), `placa/coada-os.md`, `placa/coada-os-stare.md`, `posta/centru.md` (M-4),
  `COMENZI.md` (notele centrului 23 dec 13:51, 14:02), `stare/cyber-universe.md`, `centru/PREDARE.md`.
- `model_stick.py`: scris de noi, de la zero; numără comenzile după codul citit mai sus. Nicio sursă de pe internet.
