# Predicția pentru T1-f: telecomanda pe înfățișarea nouă a OS-ului — scrisă înainte de cod și de orice cifră

**Când:** 28 dec 2026, 19:23. **Unde:** SIMULARE în cloud. **Nu e un pas nou din coadă:** l-a găsit sesiunea; toți ceilalți pași așteaptă pe altcineva.
**De ce acum:** OS-ul are de azi altă înfățișare (C-215 B, „da”-ul lui Adrian, 15:41 și 18:38): fond aproape negru cu grilă, fereastra de chat cu Kronos. Tot ce am măsurat până acum a fost pe ecrane inventate (scris ca lipsă în `codec/README.md`). În `rezultate/2026-12-28-infatisare/` sunt primele capturi adevărate, din QEMU, 1280 × 800.
**Ce fac:** un program din `simulator/` trece capturile prin codorul predat (neschimbat) și le mișcă: mouse, meniu, fereastră trasă peste grilă, răspunsul lui Kronos scris literă cu literă, tema schimbată. Apoi același ecran în pagină, pe calculator și pe telefonul imitat. Mișcările sunt ale programului; pixelii sunt ai OS-ului.
**Ce bănuiesc că e stricat:** în pagină, locul din jurul imaginii e negru, iar fondul nou al OS-ului e `#060B1A`: marginea ecranului nu se mai vede.

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| N1 | dus-întors, toate scenele, 1280 × 800 și 1920 × 1080 (compus din aceleași bucăți) | 0 pixeli diferiți | DA 98 % |
| N2 | primul cadru al fiecărei capturi, 1280 × 800 | ≤ 36 955 de octeți (cât ecranul inventat de 1280 × 720) și de ≥ 6 ori mai mic decât `CEC2` | DA 80 % |
| N3 | meniul deschis / închis | ≤ 12 KiB pe cadru | DA 75 % |
| N4 | răspunsul lui Kronos: o literă; conversația urcă un rând | ≤ 150 de octeți; ≤ 8 KiB | DA 75 % |
| N5 | fereastra trasă peste grilă, cu indiciu / fără | ≤ 2 KiB / ≤ 12 KiB | DA 65 % |
| N6 | tema întunecată ↔ luminoasă (tot ecranul) | ≤ 48 KiB, deci un singur cadru în bugetul de 64 KiB | DA 75 % |
| N7 | codorul, 1920 × 1080: mediana unui cadru obișnuit (mouse, literă) / cel mai rău cadru | ≤ 1,5 ms / ≤ 12 ms | DA 70 % |
| N8 | pagina, răspunsul lui Kronos, legătura locală și cea lentă (320 KiB / s, 40 ms) | ≥ 14 cadre / s; de la clic la imagine mediana ≤ 100 / ≤ 200 ms; copia identică | DA 80 % |
| N9 | marginea ecranului, pe telefon în picioare și culcat și pe calculator: contrastul dintre margine și ce e lângă ea | pagina de azi: < 1,5 la 1, deci **nu se vede**; după reparație ≥ 3 la 1, pe ambele teme | DA 90 % |
| N10 | reparația nu mută nimic: locul și mărimea imaginii, derularea, clicul | 0 pixeli diferență | DA 92 % |
| V | T0-d (`--scurt`), T1–T6, T1-b – T1-e, T2-b, T2-c, T2-e, T2-f, T5-b, decodorul | trec; C11 rămâne NU, știut; limita de 100 ms din T1-c poate tremura, știut | DA 80 % |

**Regula de judecată (nu se schimbă după cifre):** pagina nouă se predă dacă N1, N9, N10 și V = DA, cu excepțiile știute. N2–N8 se scriu cum ies; codorul **nu** se schimbă în pasul acesta. Dacă o scenă obișnuită (N3–N5) trece de 32 KiB pe cadru (pragul de la T0-c), se redeschide întrebarea DEFLATE, ca pas aparte.
**Ce nu pot proba aici:** OS-ul adevărat, QEMU, iPhone-ul. Capturile sunt din `wip/P6-660`; în `main` se mai pot schimba.

**Rezultatele:** `../simulator/README.md`, „T1-f”.
