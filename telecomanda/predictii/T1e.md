# Predicția pentru T1-e: fișierele rămase la rând pornesc doar la un semn al omului — scrisă înainte de cod

**Când:** 24 dec 2026, 17:36. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă).
**De ce:** nota centrului din `COADA.md`, 24 dec 16:45: cât fila e ascunsă se termină doar fișierul care era deja în drum; la întoarcere pagina spune câte au rămas la rând și ele pornesc doar la un semn al omului. Azi pornesc singure la întoarcere.

**Ce fac:** la ascundere, fișierele de la rând se țin pe loc. La întoarcere, peste marginea de jos a ecranului OS-ului stă un rând cu câte au rămas și două butoane, „Pornește” și „Renunță”, până când omul alege. Doar pagina se schimbă; protocolul și `schimb/` rămân.
**Citirea mea la „un semn al omului”:** un fișier ales **după** întoarcere pornește imediat (alegerea e semnul) și nu le trage după el pe cele ținute. Pe unele telefoane chiar lista din care alegi fișierul ascunde pagina: ce alegi acolo pornește singur la întoarcere.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| R1 | trei fișiere alese deodată, ascunsă până ajunge primul, întoarcere | pagina spune „2 fișiere au rămas la rând”; 10 s fără nicio apăsare: 0 rânduri `pune` la OS | 90 % |
| R2 | „Pornește” | ajung amândouă întregi (aceeași SHA-256); rândul dispare | 90 % |
| R3 | „Renunță” | nu pleacă nimic; în listă apar cu „Din nou”, care le trimite | 85 % |
| R4 | primul e încă în drum la întoarcere | merge mai departe și ajunge; când se termină, următorul tot nu pornește | 85 % |
| R5 | un fișier nou, ales după întoarcere; altul ales dintr-o listă care a ascuns pagina | pornesc singure; cele ținute stau pe loc | 75 % |
| R6 | două fișiere luate din OS | la fel ca la trimise | 85 % |
| R7 | ascunsă a doua oară fără răspuns; apoi legătura tăiată; altă dată prima limită trecută | rămân ținute, același număr; după tăiere și după limită rândul dispare, iar fișierele au „Din nou” | 75 % |
| R8 | telefon în picioare și culcat, calculator, tot ecranul | rândul întreg pe ecran, butoane de cel puțin 44 pixeli, nu acoperă vorba de sus; apăsarea lor nu trimite nicio intrare în OS | 70 % |
| R9 | fila ascunsă cât navigatorul încă citește fișierul ales | nici acesta nu pornește singur | 80 % |
| V | T0-d (`--scurt`), T1, T1-b, T1-c, T1-d, T2 (cu fereastra adevărată), T2-b, T3–T6, T5-b, împerecherea, decodorul | trec; C11 rămâne NU, știut; Q3 din T1-d cere acum apăsarea | 80 % |

**Regula de judecată (nu se schimbă după cifre):** gata de predat dacă R1–R9 și V = DA.
**Ce nu pot proba aici:** telefonul adevărat (mai ales lista din care se alege fișierul), un OS adevărat.

**Rezultatele:** `../simulator/README.md`, „T1-e”.
