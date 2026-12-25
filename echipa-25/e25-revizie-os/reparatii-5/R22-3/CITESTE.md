# R22-3 — „pierderea medie pe minut” pe ceasul pașilor, la `--rata-pe-pas` (mărunt)

**Față de:** `767590ae` (P6-612 `8da513c4`). Se aplică și peste lanțul de patru + legările `e25-integrator` (`git apply --check`).
**Ce schimbă:** două rânduri în `kernel/src/drivers/gpu_i14.rs`: cu `--rata-pe-pas`, pasul `step` intră în minutul de pe ceasul pașilor
(`step × 0,275 s`), iar rândul se încheie cu `pași × 0,275 s` — același ceas pe care îl folosesc deja rata, bugetul și rândul „rata după ceas”.
**Ce NU schimbă:** nimic fără `--rata-pe-pas` (ramura `run_secs()` rămâne la octet); nici rata, nici pașii, nici o scriere pe disc; nimic pentru placa video.
**De ce:** comentariul din cod spune „minutul pe ceasul rețetei”; la `--rata-pe-pas` ceasul rețetei numără pași. Altfel două probe cu aceleași rate (M / O)
dau rânduri pe minut diferite (`IESIRE.txt`: 220 față de 222 de pași în minutul 5 la 2.000 de pași).
**Proba pe procesor:** `test/proba.sh <clona OS> azi|reparat` scoate `MINUTES_513` + `Minutes513` din sursă și le dă intrările celor două locuri de apel
(pașii M 272,754 ms, O 269,257 ms, din `rezultate/2026-12-24-workstation-v4/REZULTAT.md`). Azi: PICA; reparat: TRECE. `cargo check --release` 0 erori
(45 de avertismente = baza; cu `qemu-test,test-gpu-sim` 108 = baza).
**În QEMU, pentru sesiunea OS:** în `kronos-gpu-antrenare-513-rata-pas` rândul pe minut trebuie să spună `ceasul la sfarsit 1.1 s` (4 × 0,275), nu ceasul de perete.
