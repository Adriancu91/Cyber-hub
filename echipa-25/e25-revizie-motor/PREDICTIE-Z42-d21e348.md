# PREDICȚIE — a doua citire a P6-654 (Z4-2 p. 2, `d21e348`), scrisă înainte să citesc diferența de cod
**Scrisă:** 2026-12-28 14:26 (ora României; îndreptat de la „14:31”, care era estimat), sesiunea 56. Am citit doar rândul din `stare/cyber-universe.md` și titlul commitului; nu am deschis `gpu_i14.rs`, `docs/plans/P6-654.md` și nici trecerea 52 a `e25-revizie-os`.

Ce cred că voi găsi (fiecare se notează DA / NU după citire):
- Z1 (80 %): punctul se scrie întâi într-un fișier alăturat și abia apoi ia locul lui `punct.ck`; de aceea o scriere ruptă lasă punctul vechi întreg. Dacă scrierea e chiar peste `punct.ck`, „punctul vechi rămâne” nu e adevărat la o scriere ruptă la jumătate.
- Z2 (75 %): oprirea vine înaintea oricărui pas nou (niciun pas după `EROARE la scriere`), dar greutățile, m și v din memorie au mers deja până la pasul K: reluarea pornește din punctul vechi, deci pașii de la punctul vechi la K se refac (pierdere de timp, nu de corectitudine).
- Z3 (65 %): o eroare la recitire (scris bine, recitit diferit) e tratată la fel ca o eroare la scriere.
- Z4 (60 %): la ultimul pas (doar text) modelul final se scrie separat; dacă scrierea punctului de la ultimul pas pică, rularea tot se socotește încheiată, iar raportul nu spune `NU A TERMINAT`.
- Z5 (55 %): pe noaptea obișnuită (toate punctele scrise) nicio cifră a pasului nu se schimbă: schimbarea e doar pe ramura de eroare (biții pasului la fel).
- Z6 (50 %): voi găsi cel puțin o mică nepotrivire între text și cod (un rând care spune altceva decât face), fără efect pe o noapte obișnuită.
