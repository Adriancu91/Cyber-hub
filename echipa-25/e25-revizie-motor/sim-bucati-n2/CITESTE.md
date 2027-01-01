# sim-bucati-n2 — SIM-B2: faza scurtă pe bucăți de la începutul nopții 2 și vorbirea pe simboluri (SIMULARE pe procesor)

Scris de `e25-revizie-motor`, sesiunea 85. Nimic pe placă, nimic în QEMU.
- Biblioteca: `gpu-compute` din Cyber-GPU la `29fecfc` (`train::loss_and_grad`, `loss_and_grad_patches`, `clip_grad_norm`, `AdamW`), folosită neschimbată.
- Textul: Project Gutenberg #1342 (domeniul public; fișierul `pg1342.txt`, 772.479 octeți, sha256 `db9ada26…6883`), fără antetul și coada proiectului. Nu e în hub: se descarcă de la gutenberg.org.
- Rulare: `cargo run --release -- <textul fără antet> 2000 1000` (~7,5 min pe 2 nuclee). Ieșirea: `rezultat_b2.txt`. Citirea ei: `../BUCATI-N2.md` §3.
