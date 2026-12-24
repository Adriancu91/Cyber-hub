# Pentru centru: ce trebuie măsurat pe workstation (T6, C-211)

**Pașii, cu ce apasă Adrian și ce se scrie în listă:** `../PROBA-T6.md`. Aici rămân regula și predicțiile.

**De ce:** `PLAN.md` cere ca antrenarea să scadă cu cel mult 1 % cu telecomanda pornită. Nimic din ce am rulat noi nu poate spune asta: în cloud nu e placă, iar pașii de aici tremură mai mult decât pragul.
**Ce se știe deja (17 dec, C-198 2.4, workstation):** cu codorul vechi, tot ecranul schimbat de 10 ori pe secundă și **fără rețea**, pasul întreg B / A = 1 002 ‰, 144 din 144 de cadre. Pragul era trecut cu bine.
**Ce a rămas nemăsurat:** codorul nou, trimiterea adevărată prin rețea și cineva care chiar privește.

## Proba 1 — viteza (aceeași probă ca pe 17 dec, cu două lucruri schimbate)
`--ecran-ab`, 8 blocuri de 50 de pași, A / B alternat, dar în B: codorul `CEC3` cu 64 KiB pe cadru și trimiterea adevărată, până la o pagină deschisă pe alt calculator. Plafonul rămâne fix la 10 (`plafon/` doar ascultă și scrie `verdict()`), altfel ar schimba singur ce măsurăm.
**Regula, scrisă înainte (cea de la C-198 2.4):**
| | Cere | Predicția mea |
|---|---|---|
| E1 viteza | pasul întreg B / A ≤ 1 010 ‰ | 999–1 004 ‰, DA 85 % |
| E2 ecranul viu | în fiecare bloc B cel puțin 90 % din cadre, niciun gol peste 1 s | DA 75 % (rețeaua e nouă) |
| E3 rularea | toți pașii, 0 nenumere, TRECE | DA 95 % |
| E4 procesorul (informativ) | codor + criptare, mediana unui cadru | sub 62 ms, cifra veche; DA 90 % |

## Proba 2 — paznicul (abia după ce proba 1 trece)
O antrenare obișnuită de cel puțin o oră, cu `plafon/` pornit și cineva care privește cel puțin 30 de minute un ecran care se schimbă.
**Bine înseamnă:** nicio coborâre de treaptă, sau una cu `verdict()` peste 8 la mie; pauzele „măsor antrenarea” sub 2 % din timp. **Rău:** o coborâre deși B / A din proba 1 e sub 1 004 ‰ = regula e prea sperioasă la zgomotul adevărat; ne trimiteți rândurile `telecomanda: placa: …` și durata tuturor pașilor.
Predicția mea: bine, 70 %.

## Ce hotărăsc cifrele
- Proba 1 DA: T6 se poate închide după proba 2.
- Proba 1 NU: ecranul de departe rămâne oprit cât lucrează placa, doar cu „O poză acum”, până găsim de ce.
- Câteva sute de durate de pași adevărate, cu și fără cadre, ne-ar ajuta oricum: zgomotul din nopțile noastre inventate e luat din doar 11 pași scriși în raport.

**Neatins:** nicio probă nu pornește cât rulează o antrenare a lui Kronos; ordinea și fereastra le hotărâți voi.
