# Predicția pentru T2-d: avertizarea aprinsă în pagină; codul de control, pregătit și oprit — scrisă înainte de cod

**Când:** 24 dec 2026, 23:36. **Unde:** SIMULARE în cloud (biblioteca pe procesor; Chromium ↔ releul Laboratorului ↔ OS-ul de probă; telefonul e imitat).
**De ce:** nota centrului de la 22:39 (`COADA.md`): da la avertizare, la „Repornește” refuzată și la fișierele care așteaptă; codul de control e hotărârea lui Adrian, până atunci se pregătește **oprit, fără să fie legat**.

**Ce fac:** în pagină `AVERTIZARE = true` (tot OS-ul hotărăște: fără cuvântul `avertizare` la salut, pagina se poartă ca azi). Biblioteca `cod/` (partea OS-ului), câmpul din pagină (stins: `COD_CONTROL = false`), OS-ul de probă cu `--cod`.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| A1 | T2-c din nou, cu pagina așa cum se predă (aprinsă) | W2–W10 DA, fără nicio schimbare în pagină în afara cuvântului | 90 % |
| A2 | pagina aprinsă cu un OS care nu spune `avertizare`, și cu OS-ul de azi (`CEC2`) | niciun rând nou, nicio fereastră; „CONTROL REFUZAT”, ca azi | 95 % |
| K1 | biblioteca: 1 milion de lucruri în orice ordine (coduri bune, greșite, stricate, reporniri, scrieri care nu merg) | 0 „da” fără codul pus; niciodată a șasea greșeală; numărul greșelilor nu scade la o repornire | 90 % |
| K2 | o încercare de cod, aici | ≤ 100 ms | 75 % |
| K3 | codul oprit în pagină, în OS, în amândouă | în amândouă și doar în pagină (OS-ul fără cod): nimic nou pe fir; OS-ul cu cod și pagina stinsă: refuzat, cu motivul | 90 % |
| K4 | câmpul codului pe telefon în picioare, culcat și pe calculator | se vede fără derulare, ≥ 44 pixeli pe telefon | 65 % |
| K5 | codul bun; codul greșit; 5 greșite; repornirea OS-ului de probă; deschiderea de la „tastatura calculatorului” | parola, ca azi; spune câte mai sunt; închis, cu motivul; tot închis; merge din nou | 85 % |
| K6 | împreună cu avertizarea: avertizare → cod → parolă; rândul se schimbă cât scrii codul | controlul se dă doar cu toate trei; rând nou: refuzat, „cere din nou” | 80 % |
| K7 | controlul încheiat și cerut din nou, în aceeași sesiune | cere iar codul | 90 % |
| K8 | codul, căutat în jurnalul paginii, în ce ține minte navigatorul, în pagină după trimitere, în tot ce scrie OS-ul de probă și în fișierul lui | nicăieri | 85 % |
| V | T0-d (`--scurt`), T1, T1-b – T1-e, T2 (`fara-ecran`), T2-b, T3–T6, T5-b, împerecherea, decodorul, cu pagina aprinsă | trec; C11 rămâne NU, știut; limita de 100 ms din T1-c poate tremura, știut | 75 % |

**Regula de judecată (nu se schimbă după cifre):** avertizarea e gata de cerut de sesiunea OS dacă A1, A2 și V = DA. Codul e „pregătit” dacă K1–K8 = DA; rămâne oprit oricum. Altfel se scrie ce lipsește.
**Ce nu pot proba aici:** OS-ul adevărat, QEMU, telefonul adevărat (ce propune tastatura lui să țină minte).

**Rezultatele:** `../simulator/README.md`, „T2-d”.
