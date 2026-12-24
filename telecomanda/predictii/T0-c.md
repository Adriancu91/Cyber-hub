# Predicția pentru T0-c (codorul `CEC3`) — scrisă înainte de orice rulare

**Când:** 24 dec 2026, 02:40, înainte să existe codul. **Unde se rulează:** SIMULARE în cloud (un procesor virtual de ~2,1 GHz, un singur fir), nu workstation-ul.
**Ce se compară:** octeții pe cadru ai formatului nou `CEC3` cu cei ai lui `CEC2` de azi, pe aceleași ecrane, făcute de program. Octeții lui `CEC2` se calculează exact din forma lui (`laborator-tuf/releu/pagina/ecran.js`). Timpul lui `CEC2` **nu** se compară: cifra lui (62 ms) e de pe altă mașină.

| Nr. | Ce | Predicția (1920 × 1080) | Încredere |
|---|---|---|---|
| P1 | dus-întors la octet pe toate scenele, și cu bugetul de octeți | 0 diferențe | 95 % |
| P2 | primul cadru (desktop cu ferestre și text) | ≤ 100 KiB și de cel puțin 4 ori mai mic decât `CEC2` | 75 % |
| P3 | mișcarea mouse-ului, media pe cadru | ≤ 400 octeți | 80 % |
| P4 | o literă scrisă, media pe cadru | ≤ 200 octeți | 75 % |
| P5 | text derulat într-o fereastră, media pe cadru | ≤ 8 KiB și de cel puțin 10 ori mai mic decât `CEC2` | 70 % |
| P6 | fereastră trasă, cu indiciul de mutare | ≤ 8 KiB; fără indiciu ≤ 60 KiB | 60 % |
| P7 | timpul codorului: cadru obișnuit (mouse, literă) | ≤ 4 ms | 70 % |
| P8 | timpul codorului: tot ecranul schimbat, zgomot (cel mai rău) | ≤ 40 ms | 60 % |

**Regula de judecată (nu se schimbă după cifre):**
- `CEC3` merge mai departe dacă P1 = DA și, la fiecare scenă obișnuită (primul cadru, mouse, literă, derulare, fereastră trasă), octeții sunt cel mult jumătate din `CEC2`.
- **DEFLATE (treapta a doua)** se adaugă doar dacă media vreunei scene obișnuite, în afara primului cadru, trece de **32 KiB pe cadru** (= 10 cadre / s la 320 KiB / s), cu indicii pornite.
