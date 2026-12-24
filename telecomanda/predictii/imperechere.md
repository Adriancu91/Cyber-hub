# Predicția pentru împerechere și pentru îndreptările din proba lui Adrian — scrisă înainte de cod

**Când:** 24 dec 2026, 10:40. **Unde:** SIMULARE în cloud (Chromium ↔ releul Laboratorului ↔ OS-ul de probă, 1920 × 1080; telefonul e imitat).

**Ce se face:** `IMPERECHERE.md` (o propunere, nu cod: hotărârea e a lui Adrian) cu o singură măsurătoare, I1; apoi, în pagină, ce a scos proba de pe workstation și ce a răspuns integratorul din codul OS-ului.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| I1 | codul de 12 semne „întărit” cu 10 000 de treceri HMAC, cu criptarea din pagină, procesorul încetinit de 4 ori | ≤ 1 s | 75 % |
| Z1 | o tastă pe care OS-ul nu o știe (F5, Page Up, Alt + sageată), cu un OS care știe doar tastele de azi | pagina o spune în ≤ 1 s, o singură dată pe tastă; butonul ei se vede stins; tastele știute merg toate | 85 % |
| Z2 | rotița și clicul dreapta la un OS care nu le are | pagina o spune o dată; nimic nu se blochează | 85 % |
| Z3 | text copiat de 64 KiB și de 64 KiB + 1, la un OS care ține 64 KiB | primul ajunge identic; al doilea e refuzat, cu mărimea scrisă și cu sfatul „ca fișier”; nimic nu se lipește trunchiat | 80 % |
| Z4 | „Citeț”, pe telefon de 390 × 844, ecran 1920 × 1080 | dintr-o apăsare, un rând de 16 pixeli din OS are ≥ 11 pixeli ai paginii; cu un deget se plimbă; a doua apăsare duce mai departe, până la tot ecranul | 85 % |
| Z5 | doar vedere: două atingeri în același loc | mărește acolo (locul rămâne sub deget, ≤ 2 px); încă două: tot ecranul; cu control rămâne dublu clic | 75 % |
| Z6 | controlul refuzat de OS, cu motiv | motivul se vede în antet, nu doar în jurnalul de la Comenzi; privitul merge mai departe | 90 % |
| Z7 | probele de dinainte: `schimb/`, T2 fără ecran, T3, T4, T5, T6 | toate ca înainte (C11 = NU, știut) | 75 % |

**Regula de judecată (nu se schimbă după cifre):** îndreptările sunt gata de predat dacă Z1–Z7 = DA. Dacă I1 = NU, în propunere se scrie numărul de treceri care încape într-o secundă.
**Ce nu pot proba aici:** un iPhone adevărat, camera lui, Safari; ecranul fizic al OS-ului.
