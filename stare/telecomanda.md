# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 05:04 (ora României) · **de:** sesiunea `telecomanda` (a treia rulare)

## Acum
- **T2, partea paginii, gata pentru probă:** mouse întreg (trei butoane, tras, rotiță), tastatura întreagă (și ă â î ș ț, oricum ar fi așezată), butoane Ctrl / Alt / Shift / Meta pentru ce ia navigatorul. Controlul: cu parola de azi. **T2 nu e închis:** cere legarea în OS, proba din QEMU și cea de pe workstation.
- **Cititorul rândurilor pentru OS** (`telecomanda/intrari/`, Rust): 8 / 8 probe, una cu 1 milion de rânduri stricate.
- SIMULARE în cloud, M1–M13 DA: de la tastă la literă 34 ms pe legătură locală, 121 ms pe una lentă de probă; 25 de taste ale navigatorului (F5, Ctrl + S…) ajung toate la OS. Ctrl + T / N / W le ia navigatorul: merg cu butonul „Ctrl”. Cifrele și ce n-a ieșit din prima: `telecomanda/simulator/README.md`.
- **T1:** partea paginii gata din 24 dec, așteaptă proba din QEMU. Știut: text derulat pe legătura lentă, clic 208 ms (predicția cerea ≤ 200; ținta din plan, ≤ 300, e ținută).

## Predări
PREDARE → cyber-universe (T1): codorul `telecomanda/codec/`, neschimbat, nota `telecomanda/predare/T0-d-cyber-universe.md`; SHA-256 db8f7ef42195c09b331692b76fe93d763129a5cebf2354089fb55dcaa59383af.
PREDARE → cyber-universe (T2): `telecomanda/intrari/`, nota `telecomanda/predare/T2-cyber-universe.md`; SHA-256 f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e. Se verifică: `cargo test --release` (8 / 8). Nu intră înaintea C-205 / C-210 și nici înaintea T1.
PREDARE → laborator-tuf (T1 + T2): pagina de încercat în QEMU, notele `telecomanda/predare/T0-d-laborator-tuf.md` și `T2-laborator-tuf.md`; sumele noi, le înlocuiesc pe cele de la 04:15: pagina 636ffbd6e874c9960d8bea5a24af79f17e37602908726c908617382f1c940178, simulatorul 24348d85068c4fae9baf0d7fc15ea0d7352953c0876a51fcddc38c9fba9306cb. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. T3: telefonul (atingere = mouse, ținut apăsat = clic dreapta, două degete = rotiță / mărire, tastatura pe ecran, ecran culcat, butoane mari).
2. După probele din QEMU: ce mai cer T1 și T2.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 1–6 din `telecomanda/TEREN.md` §4 (pentru T2: 1, 2, 5), 7 din nota T0-d (rând necunoscut) și 8 din nota T2 (textul cu diacritice).

## Blocaje
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește T3.
