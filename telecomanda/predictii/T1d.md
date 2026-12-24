# Predicția pentru T1-d: fișierul pornit se termină și cu fila ascunsă — scrisă înainte de cod

**Când:** 24 dec 2026, 15:45. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă).
**De ce:** nota centrului din `COADA.md`, 24 dec 14:40: un fișier pornit de om cât fila era la vedere se lasă să se termine, cel mult 60 de minute de la ascundere, apoi pagina închide; controlul se închide la 10 minute, ca acum; nimic nou nu pornește cât fila e ascunsă; la întoarcere pagina spune ce s-a întâmplat.

**Ce văd înainte de probă:** în protocol, un fișier merge doar cât OS-ul are `MOD control`; la `vedere` el șterge fișierul început. Deci „controlul se închide, fișierul merge” nu se poate face cinstit doar din pagină: OS-ul ar crede până la 60 de minute că are cineva controlul.
**Ce fac:** un rând nou, `vedere termina`: OS-ul ia controlul înapoi, dar fișierele deja începute se termină; nimic nou nu poate începe. Pagina îl trimite doar unui OS care spune `termina` la salut. Un OS care nu-l știe: la 10 minute se închide tot, ca până acum (varianta mai strictă).
**Citirea mea la „nimic nou”:** din mai multe fișiere alese deodată, cele care stau încă la rând **nu** pornesc cât fila e ascunsă; pornesc singure la întoarcere, dacă mai e controlul.

Limitele sunt scurtate pe o copie a paginii pentru Q1–Q6 (10 min → 20 s, 60 min → 50 s); Q7 e cu cifrele adevărate.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| Q1 | un fișier mai lung decât prima limită, în fiecare sens | la limită (± 6 s) OS-ul primește `vedere termina` și nu mai are control; fișierul ajunge întreg (aceeași SHA-256); apoi sesiunea se închide în cel mult 10 s | 75 % |
| Q2 | întoarcerea cu fișierul încă în drum | pagina spune cât a stat ascunsă, că s-a încheiat controlul și unde a ajuns fișierul; fișierul merge mai departe, și dacă se cere din nou controlul | 70 % |
| Q3 | trei fișiere alese deodată | ascunsă, al doilea nu pornește; la întoarcere înainte de limită pornesc singure și ajung toate; după limită apar ca nepornite, cu „Din nou” | 75 % |
| Q4 | limita a doua | sesiunea închisă la limită (± 6 s), nimic rămas în dosarul OS-ului, pagina spune de ce | 80 % |
| Q5 | un OS fără `termina` | la prima limită se închide tot, ca la J8 | 90 % |
| Q6 | OS-ul ia singur controlul, sau omul apasă „Doar vedere”, cu un fișier în drum | fișierul se oprește în amândouă părțile, ca înainte | 85 % |
| Q7 | cifrele adevărate: un fișier de ~13 minute, fila ascunsă | controlul încheiat la 600–606 s, fișierul întreg, sesiunea închisă imediat după | 80 % |
| Q8 | biblioteca `schimb/`: 1 milion de rânduri la întâmplare după `vedere termina` | nu începe niciun lucru nou, textele se opresc, nicio cădere | 90 % |
| V | probele de dinainte: T0-d (`--scurt`), T1–T6, T1-b, T1-c, T2 în fereastră adevărată, T2-b, T5-b, împerecherea, decodorul | trec; C11 rămâne NU, știut | 75 % |

**Regula de judecată (nu se schimbă după cifre):** gata de predat dacă Q1–Q8 și V = DA.
**Ce nu pot proba aici:** limita de 60 de minute cu cifra ei adevărată (doar scurtată), Safari de pe iPhone, un OS adevărat.

**Rezultatele:** `../simulator/README.md`, „T1-d”.
