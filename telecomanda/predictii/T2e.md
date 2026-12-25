# Predicția pentru T2-e: avertizarea și fila ascunsă, împreună; probele lungi pe pagina de acum — scrisă înainte de probă

**Când:** 25 dec 2026, 01:36. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă; telefonul e imitat).
**De ce:** două goluri rămase după T2-d, nu un pas nou al cozii. (1) Condiția centrului de la 13:32 (la întoarcere pagina spune întâi cât a stat ascunsă, înainte de prima intrare) a fost probată doar fără avertizare, iar avertizarea doar cu fila la vedere. (2) Probele lungi (8, 11, 13 și ~15 minute) n-au mai fost rulate de la T1-d, iar pagina s-a schimbat de atunci.

**Ce văd în cod, înainte de probă:** dacă un rând nou al listei pornește cât fila e ascunsă, la întoarcere e deschisă fereastra de avertizare. Ea stă peste tot restul paginii, deci vorba „a stat ascunsă …” rămâne în spatele ei, întunecată. Vorba mai spune și „ai în continuare controlul”, deși nimic nu trece până la „știu”.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| S1 | control cu placa ocupată, fila ascunsă 5 minute (ceasul OS-ului grăbit) | OS-ul încheie controlul la 300 s; nicio intrare; la întoarcere pagina spune cât și că s-a încheiat controlul | DA 85 % |
| S2 | pagina **de acum**: alt rând al listei cât e ascunsă, întoarcere înainte de 60 s | vorba e în spatele ferestrei: condiția centrului nu e îndeplinită | NU 85 % |
| S3 | la fel, întoarcere după 60 s | controlul încheiat, fereastra închisă, vorba se vede | DA 80 % |
| S4 | Esc întrebat, apoi fila ascunsă: întoarcere înainte și după 30 s | înainte: ca S2 (NU pe pagina de acum); după: Esc n-a plecat, iar pagina o spune | NU / DA 60 % |
| S5 | „știu” ținut apăsat exact la ascundere; butoane apăsate de un program cât e ascunsă | niciun `stiu`, niciun `da`, nicio intrare | DA 85 % |
| S6 | avertizarea cerută, încă fără control, apoi ascunsă și întors | încă se poate răspunde; nimic dat de la sine | DA 80 % |
| S7 | placa se eliberează cât e ascunsă | controlul rămâne, fereastra nu apare, vorba se vede | DA 85 % |
| L1 | fereastră adevărată, ascunsă 8 minute (H7) | aceeași sesiune, controlul rămâne | DA 90 % |
| L2 | ascunsă 11 minute (H8, H2) | închisă de pagină la 600 s ± 15 s | DA 90 % |
| L3 | un fișier de 30 MB în fiecare sens, ascunsă 13 minute (H3) | întregi | DA 85 % |
| L4 | cele 10 minute adevărate cu fișiere mai lungi (Q7) | controlul încheiat la 600–606 s, fișierele întregi | DA 85 % |
| L5 | fereastră adevărată, placa ocupată, ascunsă 6 minute, ceasul adevărat | controlul încheiat la 300–302 s, sesiunea rămâne, vorba o spune | DA 80 % |

**Adăugat după prima rulare și după reparație, înainte de rularea lui:** S8, întrebarea vine la o clipă **după** întoarcere: vorba se citește și atunci, iar la o întrebare de mai târziu nu mai apare. DA 85 %.

**Regula de judecată (nu se schimbă după cifre):** ce iese NU la S1–S7 se repară în pagină, iar proba se rulează din nou, întreagă; L1–L5 se rulează **pe pagina de la capăt**. Pagina se predă dacă S1–S7, L1–L5 și probele vecine (T1-c, T1-d, T1-e, T2-c, T2-d, T5-b, T0-d `--scurt`, T1, T2, T3) = DA. Probele lungi merg două câte două; un NU se judecă după o rulare singură.
**Ce nu pot proba aici:** iPhone-ul, unde fila ascunsă e oprită de tot; un OS adevărat; QEMU.

**Rezultatele:** `../simulator/README.md`, „T2-e”.
