# Simulările pe placa video a laptopului TUF (COADA-UNELTE, G0–G3)

- **G0 (23 dec 17:12):** driverul NVIDIA 620.73 și PyTorch 2.11 (CUDA) merg deja, în `~/laborator-sim/venv`, pe RTX 3060 Laptop (6 GiB). Nimic instalat, nicio repornire.
  - Limita implicită a plăcii e 80 W.
  - `nvidia-smi -pl` cere drepturi de administrator, așa că limita de 70 W o ține paznicul.
- **G1:** `paznic.py <nume> [--minute N] -- <comanda>`.
  - Pune simularea pe 4 fire (`taskset 0-3`).
  - O pune în pauză la placă ≥ 78 °C sau la o medie pe minut peste 70 W. O reia sub 70 °C, după cel puțin 20 s.
  - Pune pauză și la procesor ≥ 85 °C și cât rulează bancul cu placa ≥ 70 °C.
  - O oprește imediat dacă laptopul trece pe baterie.
  - Scrie un rând de jurnal pe minut în `jurnal-<nume>.txt`.
  - Proba de 2 minute: `jurnal-proba.txt`.
    - placa urcă singură la 80 W sub sarcină plină;
    - procesorul era la 88–95 °C din cauza bancului, așa că simularea a stat în pauză.
- **G3:** `idei/2026-12-23-adrian-memoria-numarata/PASUL-1b.md`. Așteaptă textul (Wikipedia în română, de descărcat cu „da”-ul lui Adrian) și răspunsul centrului despre regula procesorului.
