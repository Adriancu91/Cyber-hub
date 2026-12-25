# Predicția pentru T2-f: codul de control scos din pagină — scrisă înainte de cod

**Când:** 25 dec 2026, 10:36. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă; telefonul e imitat).
**De ce:** nota centrului, 25 dec, 09:47: Adrian a spus nu codului de control. Telecomanda rămâne doar cu cheia de azi.
**Ce fac:** câmpul, butonul, rândul `cod …` și mesajul `COD` ies din pagină cu totul (până acum erau acolo, stinse). În plan, în protocol și în predări: scos. Rămân neatinse, ca idee parcată: `cod/` și partea lui din OS-ul de probă (nu șterg dosare).
**Ce nu se schimbă:** salutul, cheia, parola de azi, avertizarea.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| F1 | pagina, căutată după tot ce ținea de cod | nimic | DA 97 % |
| F2 | rândul de control: OS-ul de azi, cel nou, cel cu avertizare | `control`, `control`, `control avertizare`, ca înainte; controlul se dă cu parola de azi | DA 95 % |
| F3 | un OS care ar cere totuși un cod | refuzat, cu motivul scris; parola nu apare; privitul merge | DA 92 % |
| F4 | un mesaj `COD` primit totuși | trecut cu vederea: nicio eroare, imaginea merge mai departe | DA 90 % |
| F5 | panoul „Comenzi”, înainte și după, pe telefon în picioare, culcat și pe calculator, cu câmpul parolei deschis | aceleași locuri și aceleași mărimi, la pixel | DA 92 % |
| V | probele vecine: T0-d (`--scurt`), T1–T6, T1-b – T1-e, T2-b, T2-c, T2-e, T5-b, împerecherea, decodorul; în fereastră adevărată T2, T1-b (11 minute) și T2-e (6 minute) | trec; C11 rămâne NU, știut; limita de 100 ms din T1-c poate tremura, știut | DA 80 % |

**Regula de judecată (nu se schimbă după cifre):** pagina se predă dacă F1–F5 și V = DA, cu cele două excepții știute. Un NU la F se repară, iar probele F se rulează din nou, întregi. Un NU la V se judecă după o rulare singură; dacă iese NU și pe pagina de dinainte, se scrie ca atare.
**Ce nu pot proba aici:** iPhone-ul, un OS adevărat, QEMU.

**Rezultatele:** `../simulator/README.md`, „T2-f”.
