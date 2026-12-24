# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 05:58 (ora României) · **de:** sesiunea `telecomanda` (a patra rulare)

## Acum
- **T3, partea paginii, gata pentru probă:** o atingere = clic, ținut apăsat = clic dreapta sau tras, două degete = rotița, depărtate = mărire; tastatura telefonului (cu propuneri și corecturi), butoane mari (Esc, Tab, Ctrl, Alt, săgeți, F1–F12), ecran culcat cu tastele la dreapta. Protocolul e neschimbat; în OS nu e nimic nou de legat față de T2.
- SIMULARE în cloud, cu un telefon **imitat**, P1–P14 DA: de la atingere la imagine 39 ms local, 115 ms pe legătura lentă de probă. Prima rulare a scos o greșeală în pagină (imaginea sărea sub deget), reparată. Cifrele și ce nu e probat: `telecomanda/simulator/README.md`.
- **T3 nu e închis:** cere T2 legat în OS, proba din QEMU și un telefon adevărat.
- **T1, T2:** partea paginii gata, așteaptă legarea în OS și proba din QEMU.

## Predări
PREDARE → cyber-universe (T1): `telecomanda/codec/`, neschimbat, nota `telecomanda/predare/T0-d-cyber-universe.md`; SHA-256 db8f7ef42195c09b331692b76fe93d763129a5cebf2354089fb55dcaa59383af.
PREDARE → cyber-universe (T2): `telecomanda/intrari/`, neschimbat, nota `telecomanda/predare/T2-cyber-universe.md`; SHA-256 f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e. Se verifică: `cargo test --release` (8 / 8). Nu intră înaintea C-205 / C-210 și nici înaintea T1.
PREDARE → laborator-tuf (T1 + T2 + T3): pagina de încercat în QEMU, notele `telecomanda/predare/T0-d-laborator-tuf.md`, `T2-laborator-tuf.md`, `T3-laborator-tuf.md`; sumele noi, le înlocuiesc pe cele de la 05:04: pagina e642639299709aa105e8d4425f11fcbb4e704610e6181eea61a8d7d458955171, simulatorul bf03574aa4684ab6cfa2061d80e17eaf0cedbef9147c401437b7a8e51a1e3816. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. T4: text copiat în ambele sensuri, fișiere, calitate după legătură.
2. După probele din QEMU: ce mai cer T1, T2 și T3.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 1–6 din `telecomanda/TEREN.md` §4 (pentru T2 și T3: 1, 2, 5), 7 din nota T0-d și 8 din nota T2 (textul cu diacritice).
- Centrul: când T2 e legat, lista scurtă pentru telefonul adevărat e la sfârșitul notei `T3-laborator-tuf.md`.

## Blocaje
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește T4.
