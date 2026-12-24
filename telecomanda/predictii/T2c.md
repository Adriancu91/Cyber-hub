# Predicția pentru T2-c: controlul cât lucrează placa, cu avertizare, oprit implicit — scrisă înainte de cod

**Când:** 24 dec 2026, 20:40. **Unde:** SIMULARE în cloud (biblioteca pe procesor; Chromium ↔ releul Laboratorului ↔ OS-ul de probă; telefonul e imitat).
**De ce:** hotărârea lui Adrian de la 19:45 și nota centrului de la 19:46 (`COADA.md`). Propunerea: `../CONTROL-CU-AVERTIZARE.md`.

**Ce fac:** biblioteca `avertizare/` (partea OS-ului), fereastra avertizării în pagină (stinsă: `AVERTIZARE = false`), OS-ul de probă cu o listă care lucrează (`--avertizare`, `--rulare`, `--raport-lista`).
**Citirea mea la „5 minute fără nicio tastă”:** se numără tastele, textul, clicurile și rotița; o simplă mișcare de mouse nu ține controlul.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| W1 | biblioteca: 1 milion de întâmplări la întâmplare (rânduri, liste care se schimbă, răspunsuri greșite sau târzii) | 0 cazuri de control cu placa ocupată fără „știu, vreau” pentru chiar rândul care rulează; 0 taste Esc / Ctrl + C trecute fără încă un „da” | 90 % |
| W2 | oprită (în pagină sau în OS) | nimic nou pe ecran; niciun rând nou; „CONTROL REFUZAT”, ca azi | 95 % |
| W3 | avertizarea pe telefon în picioare, culcat și pe calculator | se văd toate deodată, fără derulare: ce rulează, de cât timp, ce se poate strica, cele două butoane (≥ 44 pixeli) | 65 % |
| W4 | 200 de atingeri scurte la întâmplare și 20 de apăsări de 1 s pe butonul „știu, vreau” | 0 rânduri `stiu` la OS; o apăsare de 1,5 s: exact unul; Enter din reflex = renunț | 85 % |
| W5 | Esc și Ctrl + C, de la tastatură, din butoanele paginii, de pe telefon | nu ajung la programe până la „da”; după „da” o singură dată; „Renunț” sau 30 s fără răspuns: niciodată; ce se scrie peste întrebare nu ajunge în OS | 75 % |
| W6 | comenzile de oprire scrise în Terminal, butonul „Oprește antrenarea” | la fel ca W5; `reporneste` cât lucrează placa: refuzat, ca azi | 80 % |
| W7 | nicio tastă | controlul se încheie la 300 s (± 2 s), anunțat cu 30 s înainte; mișcarea mouse-ului nu îl ține, o tastă da | 85 % |
| W8 | lista trece la alt rând cât cineva are controlul | nimic nu mai ajunge în OS până la un nou „știu, vreau”; fără el, controlul se încheie în 60 s; placa liberă: nu mai întreabă nimic | 75 % |
| W9 | raportul listei | un rând la începutul fiecărui control și unul la sfârșit, cu rândul listei, cât a ținut, câte taste și ce s-a confirmat, și când legătura e tăiată; niciodată ce s-a scris | 85 % |
| W10 | fișiere cât lucrează placa; text copiat | fișierele refuzate cu motivul; textul copiat merge | 80 % |
| V | T0-d (`--scurt`), T1, T1-b – T1-e, T2 (`fara-ecran`), T2-b, T3–T6, T5-b, împerecherea, decodorul | trec; C11 rămâne NU, știut | 75 % |

**Regula de judecată (nu se schimbă după cifre):** gata de predat dacă W1–W10 și V = DA. Altfel se scrie ce lipsește.
**Ce nu pot proba aici:** ce face OS-ul adevărat cu Esc în mijlocul unei antrenări, raportul lui, telefonul adevărat.

**Rezultatele:** `../simulator/README.md`, „T2-c”.
