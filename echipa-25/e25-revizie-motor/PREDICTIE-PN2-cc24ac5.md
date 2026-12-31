# Predicția mea pentru proba de 200 de pași pe pachetul nou, lista finală `54262ede…fb54`, pe un candidat cu `cc24ac5` (P6-717)

Scrisă de `e25-revizie-motor`, sesiunea 77, 31 dec 2026, 08:31 (ora României), **înainte de orice cifră a probei**.
Doar din cod (`cc24ac5`, doar citire) și din rapoartele vechi din hub. Pentru rândul plăcii rămâne neschimbată
`PREDICTIE-PN-08988c7.md` (rândul e același, octet cu octet). Aici doar cele 3 rânduri noi de la început.

| # | ce aștept în raport | sigur / probabil |
|---|---|---|
| Q2-1 | `antrenare copiaza-pachet: sursa /usb/antrenare/pachete/linia_noua_16x768: N fisiere in SHA256SUMS, ~1.513.000.000 octeti` (N = 5 + numărul bucăților; octeții între 1.512 și 1.515 milioane: start 505.534.464 + antet, șirul 965.247.376, ferestrele ~42,5 milioane, restul câțiva KB) | probabil (depinde de fișierele lui Kronos) |
| Q2-2 | apoi `SHA256SUMS vechi de pe disc scos`, câte un rând `… octeti copiati, SHA-256 bun (4 MB/s)` … `(5 MB/s)` pe fișier | probabil |
| Q2-3 | `sirul pachetului (P6-717): <n> bucati in SHA256SUMS, copiate cu pachetul` cu n = N − 5; **niciun** rând `sirul pachetului (P6-581): … bucati langa pachet` | sigur (dacă toate bucățile sunt în `SHA256SUMS`) |
| Q2-4 | `<k> fisiere copiate, <m> gasite deja pe disc, … octeti in T ms` cu T între 280.000 și 380.000 ms (la 4,0–5,4 MB/s, viteza măsurată la copiile din 13–23 dec: ~429 MB în ~89 s) | probabil |
| Q2-5 | `GATA: /disk/antrenare/pachet = PACHET BUN (recitit de pe disc in …)` cu 15.000–30.000 ms (recitirea veche: ~400 MB în ~5,5 s) | probabil |
| Q2-6 | `antrenare verifica-pachet: /usb/antrenare/pachete/linia_noua_16x768: … BUN: pachetul se poate folosi pentru noapte`, cu `16 straturi x 768` și `126383616 parametri` | probabil (cere pachetul lui Kronos în forma din nota 07:17) |
| Q2-7 | `antrenare punct-513` la ambele capete: pasul 117064, aceeași sumă (`20a67755…1c8c`, ca la proba C7) | sigur |
| Q2-8 | toată lista (fără pornire) 13–20 min, sub `ceas 30` | probabil |

Dacă Q2-6 nu iese BUN: rândul plăcii `NU A RULAT: pachetul noptii REFUZAT …; nimic trimis`, lista ESUAT, `punct.ck` neatins (sigur).
Dacă copia e REFUZAT: pe disc nu mai rămâne niciun `SHA256SUMS` (pachetul vechi nu mai contează), rândul plăcii se oprește la
`--start-pachet: LIPSESTE PACHETUL` înainte de primul pas, nimic trimis (sigur, afară de dubla cădere RO77-1 a `e25-revizie-os`).
