# Predicția pentru T1-b: ce a găsit revizia OS-ului și ține de pagină — scrisă înainte de cod

**Când:** 24 dec 2026, 12:37. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă, 1920 × 1080).
**De ce:** `echipa-25/e25-revizie-os/LEGARI-CITITE.md`: TC-1 (fila lăsată în fundal), IN-1 (textul lung oprit la jumătate) și proba care lipsea (mărimea ecranului schimbată în mijlocul sesiunii). Ține de T1 și T2 din coadă; OS-ul nu are nimic de schimbat.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| H1 | pagina **de azi**, într-o fereastră adevărată de Chromium cu frânele lui obișnuite, 10 minute în spatele altei file | sesiunea ține ~5 minute, apoi se pierde (revizia are dreptate): navigatorul trezește fila o dată pe minut, OS-ul închide după 30 s | 80 % |
| H2 | întoarcerea la filă după cele 10 minute, pagina nouă | imaginea nouă în ≤ 4 s, copia identică; dacă avea control, pagina spune mare că s-a încheiat și de ce; controlul nu se reia singur | 85 % |
| H3 | un fișier care vine și unul care pleacă, cu fila ascunsă tot timpul, peste 6 minute | ajung întregi, sesiunea nu cade cât merg | 60 % |
| H4 | un text de 3 000 de semne, într-un program din OS care se oprește din luat taste | pagina de azi: text cu găuri; pagina nouă: doar începutul, fără nicio gaură, iar pagina spune cât a intrat; un Enter apăsat după text nu mai ajunge la OS | 80 % |
| H5 | același text, într-un program care ia tot | întreg și în ordine, cu ce s-a apăsat după el la urmă; ≤ 1 s pe legătura locală, ≤ 3 s pe cea lentă (320 KiB / s, 40 ms) | 80 % |
| H6 | mărimea ecranului schimbată în mijlocul sesiunii (1920 × 1080 → 1280 × 720 → 2560 × 1440), pe calculator și pe telefon, cu imaginea mărită | aceeași sesiune, copia identică, 10 clicuri din 10 la pixelul cerut după fiecare schimbare, nicio eroare în pagină | 75 % |
| V | probele de dinainte: T0-d (`--scurt`), T1–T6, T5-b, împerecherea | trec; C11 rămâne NU, știut | 75 % |

**Regula de judecată (nu se schimbă după cifre):** pagina e gata de predat dacă H2, H4, H5, H6 și V = DA. H1 e o măsurătoare: iese cum iese. Dacă H3 = NU, se scrie cât ține și pagina o spune înainte.
**Ce nu pot proba aici:** Safari de pe un iPhone (acolo fila ascunsă e oprită de tot, ca la L4), un OS adevărat cu tastatura plină.

## Adăugat la 12:42, după ce H1 a ieșit pe pagina de azi și înainte de codul de mai jos
**H1 = pierdută la 81 s**, nu la ~5 minute: predicția a greșit timpul. Navigatorul trece la o trezire pe minut foarte repede după încărcarea paginii. 81 s în altă filă și controlul s-a dus: nu ajunge ca pagina s-o spună, trebuie să țină legătura.
**Ce fac:** cât fila e ascunsă, semnul de viață îl bate un fir separat al paginii (Web Worker, standardul HTML), pe care navigatorul nu-l rărește. Cel mult **10 minute**: apoi pagina închide ea sesiunea, ca o filă uitată să nu țină locul telefonului și nici controlul deschis. Cât merge un fișier, limita așteaptă. OS-ul nu are nimic de schimbat; releul are un cuvânt în plus în antetul paginii (`worker-src blob:`), iar fără el pagina se poartă ca azi.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| H7 | fila ascunsă 8 minute, pagina nouă | aceeași sesiune, controlul rămâne, imaginea nouă în ≤ 1 s de la întoarcere | 75 % |
| H8 | fila ascunsă 11 minute | sesiunea închisă curat de pagină la 10 minute ± 15 s; la întoarcere ca la H2 | 80 % |
| H9 | releul fără cuvântul în plus | pagina merge ca azi; nicio eroare care să oprească ceva | 85 % |

Regula se întregește: H7, H8 și H9 = DA.

**Rezultatele:** `../simulator/README.md`, „T1-b”.
