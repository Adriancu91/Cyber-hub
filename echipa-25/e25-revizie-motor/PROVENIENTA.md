# Proveniența — e25-revizie-motor

Doar citire și socoteli. Nu am scris și nu am copiat cod. Nu am folosit nicio sursă din afara proiectului.

## Ce am citit (toate depozitele doar pentru citire, clonate în cloud pe 23 dec 2026)
- **Hub** (`Adriancu91/Cyber-hub`, `main`):
  - `stare/cyber-gpu.md`
  - `studiu/2026-12-23_programul-x10/PROBE-1.md` și `PROGRAM.md`
  - `placa/record.json`
  - `rezultate/os-automat/2026-12-23/ciclu-auto-20261223-1114.txt`, `ciclu-auto-20261223-0757.txt`
  - `rezultate/os-automat/2026-12-19/ciclu-20261219-1123.txt` (profilul pasului)
- **Cyber-GPU** (`Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie` la `6fd4dce`, și `1599999`, revizia folosită de OS):
  - `crates/nvidia-ga104/src/{train_step,grad_accum,q8_train,opt_step}.rs`
  - `tools/nak/{gnorm.comp,q8_div.glsl}`
  - `docs/{IMPLEMENTATION_STATUS,C-169_PAS_8BITI_PLAN,C-178_TENSOR_RATE,C-198_1.4_LOT6_ADUNARE4,C-205_ZONE_COMUNE,C-173_3a_GOLUL_LANSARILOR}.md`
- **OS** (`Adriancu91/cyber-universe`, `main`):
  - `kernel/src/drivers/gpu_i14.rs` (bucla `train_513_resident` și punctul de control)
  - `kernel/src/shell/antrenare_mini.rs`, `kernel/Cargo.toml`
- **Kronos** (`Adriancu91/cyberspace`): `module/model_gpt.py` (pasul de referință), `module/model_trepte.py`, `teste/test_banc_antrenare.py`.

## Unelte
- Socotelile din `HARTA-PAS.md` sunt făcute cu un program Python scurt, rulat doar local (gruparea profilului). Nu e în hub, pentru
  că nu calculează nimic în afară de sume.
- La căutarea locurilor în cod m-au ajutat agenți de citire (tot Claude). Am verificat eu însumi constatările marcate „sigur”, cap la
  cap. Restul sunt marcate „probabil”.
