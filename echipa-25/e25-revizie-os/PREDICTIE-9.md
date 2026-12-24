# Predicția rundei a cincea, trecerea 7 (24 dec 2026, 15:33, înainte de proba pe procesor)

OS `main` tot la `4022d32b` (nimic nou). Legări noi ale integratorului: `verifica-pachet` (comanda `antrenare verifica-pachet`) și
`note-r4` (programul `note-r4`). Le-am citit înaintea probei; QEMU nu e în acest mediu, deci proba e doar pe procesor, pe logica izolată.

Ce cred că iese:
1. Toate opt legările se aplică în ordine pe `4022d32b`; nucleul și programele se compilează, 0 erori, avertismentele ca baza. 90 %.
   (Văzut înainte de scrierea acestui rând: da. Îl las ca să fie scris.)
2. `sum` din `antrenare_verifica_pachet.rs`, cu un cititor care dă la întâmplare mai puțini octeți decât cere (inclusiv numere care nu se
   împart la 4) și cu începutul datelor nealiniat la bucăți: aceiași octeți dați sumei și același număr de numere nefinite ca socotit pe
   tot fișierul, în toate cele 2 000 de cazuri. Un fișier care se termină mai devreme decât mărimea lui dă eroare, nu o sumă. 90 %.
3. `start_head`: se oprește mereu (și la mărimea 0), nu citește peste 64 MiB și nici peste mărimea fișierului, iar când antetul încape,
   dă un început care îl cuprinde întreg; o citire scurtă dă „nimic”, ca `read_exact` pe Linux. 90 %.
4. `note-r4`, `write_out`: din cele 9 locuri unde poate fi tăiată o rulare, cel puțin unul lasă dosarul fără niciun fișier sub nume (cel
   vechi șters, cel nou rămas `.part`), iar rularea următoare șterge acel `.part` la început. Constatare măruntă (nota se poate reface). 80 %.
