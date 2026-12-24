# Predicția pentru T1-c: cele două condiții ale centrului pentru fila ascunsă — scrisă înainte de cod

**Când:** 24 dec 2026, 13:37. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă, 1920 × 1080).
**De ce:** nota centrului din `COADA.md`, 24 dec 13:32: cele 10 minute rămân, dacă (1) cât fila e ascunsă pagina nu trimite nicio intrare, doar ține sesiunea; (2) la întoarcere, înainte de prima intrare, pagina arată că a fost ascunsă și cât.

**Ce văd în cod, înainte de probă:** pagina de azi ridică tastele și butonul mouse-ului la ascundere, dar un text lung pornit din „Comenzi” și o lipire începută **merg mai departe** cu fila ascunsă; iar la o întoarcere cu sesiunea vie pagina nu spune nimic.
**Ce fac:** la ascundere pleacă un singur rând, `sus`; ce era în coadă (text, lipire, taste) se aruncă, nu se amână. De atunci până după întoarcere, o singură poartă în pagină lasă să treacă doar ce ține sesiunea și fișierele deja cerute. La întoarcere poarta se deschide abia după ce vorba „a stat ascunsă …” a fost desenată.
**Lucrul ales mai strict:** până acum, cât mergea un fișier, limita de 10 minute aștepta. Centrul a aprobat 10 minute, deci la 10 minute se închide și atunci; fișierul spune că s-a oprit.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| J1 | pagina **de dinainte**: text lung și lipire în curs, apoi fila ascunsă | textul se scrie până la capăt cu fila ascunsă; lipirea la fel | 85 % |
| J2 | pagina nouă, fereastră adevărată: tastă ținută, buton de mouse ținut, text de 3 000 de semne în curs, lipire în curs | după `sus`, OS-ul nu mai primește niciun rând de intrare până la întoarcere; nimic ținut; textul fără găuri | 80 % |
| J3 | pagina nouă, telefonul imitat: deget care trage, buton mare ținut, rotița cu două degete, lipire prinsă în primele 150 ms; plus taste, clicuri și butoane apăsate anume de un program cât pagina e ascunsă | la fel: niciun rând de intrare | 75 % |
| J4 | OS-ul de dinainte (formatul vechi), text și taste cerute cât pagina e ascunsă | niciun rând | 85 % |
| J5 | întoarcerea cu control: vorba cu durata (± 2 s), desenată înainte de prima intrare primită | taste apăsate de program la fiecare 5 ms de la întoarcere: prima care ajunge în OS e după desenare; poarta stă închisă ≤ 100 ms | 75 % |
| J6 | după întoarcere: clic, tras, tastă, text | merg toate ca înainte, la pixelul cerut | 85 % |
| J7 | fila ascunsă 8 minute / 11 minute (cifra adevărată) | ca H7 și H8 / H2; vorba spune și cât | 85 % |
| J8 | un fișier mai lung decât limita (limita scurtată doar pentru probă, la 60 s) | sesiunea închisă la limită, lista spune că fișierul s-a oprit, „din nou” îl trimite întreg | 70 % |
| V | probele de dinainte: T0-d (`--scurt`), T1–T6, T1-b, T5-b, T2-b, împerecherea | trec; C11 rămâne NU, știut | 75 % |

**Regula de judecată (nu se schimbă după cifre):** pagina e gata de predat dacă J2–J8 și V = DA. J1 e o măsurătoare.
**Ce nu pot proba aici:** Safari de pe iPhone, unde fila ascunsă e oprită de tot (sesiunea cade, iar la întoarcere pagina se leagă din nou, fără control).

**Rezultatele:** `../simulator/README.md`, „T1-c”.
