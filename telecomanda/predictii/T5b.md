# Predicția pentru pagină (T5-b) și pentru împerechere, oprită implicit — scrisă înainte de cod

**Când:** 24 dec 2026, 12:00. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă, 1920 × 1080; telefonul e imitat).
**De ce:** nota centrului de la 11:16. Mărirea cu două degete, plimbarea și „doar privesc” există deja (P6, Z4, Z5, F5); aici se face ce le lipsea. Împerecherea se construiește după `IMPERECHERE.md`, **oprită**, până hotărăște Adrian.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| N1 | butoanele „Repornește” și „Oprește antrenarea” | nu se văd când se deschide „Comenzi”; cer întâi o deschidere în plus; la ≥ 24 de pixeli de orice buton obișnuit și unul de altul; 200 de atingeri la întâmplare pe restul paginii: niciun cod cerut | 85 % |
| N2 | ce mod e: privit / control / fără legătură | scris în cuvinte și în „Tot ecranul”, pe telefon și pe calculator; o atingere fără control spune de ce nu se întâmplă nimic; două atingeri care măresc nu spun nimic | 85 % |
| N3 | fereastră trasă dincolo de marginea imaginii mărite | ecranul merge după deget; locul final la ≤ 1 pixel al OS-ului de ce e sub deget; 0 butoane rămase | 75 % |
| N4 | harta mică a ecranului mărit | arată partea văzută la ≤ 2 pixeli; dispare în ≤ 2 s; nu ia nicio atingere | 85 % |
| N5 | legătura tăiată cu ecranul mărit | după reluare, același loc și aceeași mărime, ≤ 1 pixel | 80 % |
| B1 | pătratul de scanat: 300 de texte de 1–180 de octeți, plus poze strâmbe și neclare | un cititor străin de noi citește toate cele drepte, identic; din cele strâmbe ≥ 95 % | 75 % |
| B2 | cheia de împerechere, cheia aparatului și cele 4 cifre: Rust față de pagină, 200 de cazuri; cheia de împerechere și față de Python | 0 diferențe | 90 % |
| B3 | un telefon nou, de la codul scanat până la imagine | ≤ 5 s fără timpul omului; apoi se leagă singur, și după reîncărcare; cheia veche merge mai departe | 75 % |
| B4 | codul moare: la 5 minute, la 3 greșeli, la Esc, la prima folosire, la legătura căzută înainte de Enter | în toate 5, iar pagina spune de ce sau ce e de făcut | 80 % |
| B5 | în sesiunea de împerechere | niciun cadru; niciun rând în afară de `impereche` nu face nimic | 90 % |
| B6 | lista aparatelor: 1 milion de rânduri stricate; fișierul tăiat la fiecare octet | nicio cădere; niciodată un aparat cu altă cheie sau cu mai multe drepturi decât cel scris | 85 % |
| B7 | regula controlului (`IMPERECHERE.md` §4), toate combinațiile | exact tabelul; în 0 cazuri control cât lucrează placa | 90 % |
| B8 | oprită | în pagina de azi nu se vede nimic din împerechere și nu pleacă niciun rând nou | 95 % |
| B9 | codul din pătrat | nu rămâne în adresa paginii, nu ajunge la releu și nu e în jurnalul lui | 90 % |
| V | probele de dinainte: T0-d (`--scurt`), T1–T6, T2-b, decodorul | trec; C11 rămâne NU, știut | 70 % |

**Regula de judecată (nu se schimbă după cifre):** pagina e gata de predat dacă N1–N5, B8 și V = DA. Împerecherea e „gata de legat” dacă B1–B9 = DA; altfel se scrie ce lipsește.
**Ce nu pot proba aici:** camera și Safari de pe un iPhone, pictograma lui, tastatura și monitorul adevărate ale OS-ului.
