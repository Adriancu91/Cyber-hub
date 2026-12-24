# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 04:15 (ora României) · **de:** sesiunea `telecomanda` (a doua rulare)

## Acum
- **T0-d gata:** pagina `telecomanda/pagina/telecomanda.html` (pornită de la cea a Laboratorului, cu tot ce face ea) și OS-ul de probă `telecomanda/simulator/`, legate prin releul Laboratorului neschimbat. SIMULARE în cloud, 1920 × 1080: 15 cadre / s și 37–49 ms de la clic la imagine pe legătură locală; pe una lentă de probă (320 KiB / s, 40 ms pe sens) 13–15 cadre / s și 120–207 ms. Formatul de azi, pe aceeași legătură, la text derulat: 1,4 cadre / s.
- **T1, doar partea paginii, gata pentru probă:** se reia singură după o cădere (~1 s), se potrivește la ecran, arată starea legăturii. **T1 nu e închis:** cere proba din QEMU și pe cea de pe workstation.
- O greșeală găsită și reparată: după o cădere, imaginea veche putea părea vie. O predicție picată (L8): text derulat pe legătura lentă, cu panoul deschis, ~19 % mai lent decât la T0-d; țintele din plan sunt ținute. Cifrele: `telecomanda/simulator/README.md`.

## Predări
PREDARE → cyber-universe: codorul `CEC3` pentru T1 (`telecomanda/codec/`), nota `telecomanda/predare/T0-d-cyber-universe.md`; SHA-256 db8f7ef42195c09b331692b76fe93d763129a5cebf2354089fb55dcaa59383af. Se verifică: `cargo test --release` (8 / 8). Nu intră înaintea C-205 / C-210.
PREDARE → laborator-tuf: canalul rămâne neschimbat; pagina de încercat în QEMU, întâi cu OS-ul de azi, nota `telecomanda/predare/T0-d-laborator-tuf.md`; SHA-256 pagina c24f0b2a96beec68e5bdb60a3c0c95caeafeb741987830ec05b658c1530237a6, simulatorul 3398ab627bb1740432b9c2d9b1581fb03012210d07d2482f9e24844e6e98c66f. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. T2: mouse și tastatură de pe calculator (tras, dublu clic, rotiță, modificatori), cu parola de azi, în simulator.
2. După proba din QEMU: ce mai cere T1.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările din `telecomanda/TEREN.md` §4 (pentru T2: 1, 2, 5) și întrebarea 7 din nota de predare (ce face OS-ul de azi cu un rând necunoscut).

## Blocaje
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește T2.
