# Predicția pentru T0-d (pagina și simulatorul) — scrisă înainte de orice rulare

**Când:** 24 dec 2026, 03:36, înainte să existe pagina și simulatorul.
**Unde se rulează:** SIMULARE în cloud, 2 procesoare virtuale, Chromium fără ecran; „OS-ul de probă” e un program al nostru, nu OS-ul. Nimic de aici nu spune că merge în OS sau pe workstation.
**Drumul probei:** pagina (Chromium) ↔ releul adevărat al Laboratorului (`releu.py`, neschimbat) ↔ OS-ul de probă, cu salutul și criptarea de azi. Ecranul: 1920 × 1080.
**Două legături:** „locală” (fără frână) și „lentă” = 320 KiB / s și 40 ms pe sens, făcută de simulator (cifra Laboratorului pentru urcarea TUF; cele 40 ms sunt presupuse de noi).

| Nr. | Ce | Predicția | Încredere |
|---|---|---|---|
| D1 | decodorul din pagină față de cel din Rust, pe același șir de cadre (și stricate) | 0 diferențe: aceeași sumă după fiecare cadru, aceleași cadre refuzate | 90 % |
| D2 | `verifica` în sesiunea vie, la capătul fiecărei scene | copie identică, de fiecare dată | 90 % |
| D3 | cadre pe secundă, legătura locală, ritmul cerut 15, scenele obișnuite (mouse, scris, derulare, fereastră trasă) | ≥ 13 | 80 % |
| D4 | de la clic la imaginea desenată, legătura locală | mediana ≤ 90 ms, p95 ≤ 150 ms | 75 % |
| D5 | legătura lentă, aceleași scene | ≥ 10 cadre / s; de la clic la imagine mediana ≤ 200 ms, p95 ≤ 300 ms | 65 % |
| D6 | aceeași legătură lentă cu formatul de azi (`CEC2`), text derulat | ≤ 3 cadre / s | 85 % |
| D7 | legătura lentă, poze noi de 640 × 480 una după alta (cel mai greu) | clicul se vede în ≤ 700 ms (p95): frâna ține coada scurtă | 60 % |
| D8 | pagina: desfacerea și desenarea unui cadru obișnuit / primul cadru | ≤ 5 ms / ≤ 60 ms (mediana) | 65 % |

**Regula de judecată (nu se schimbă după cifre):**
- T0-d e gata dacă D1 și D2 = DA, iar pe legătura locală sunt ≥ 10 cadre / s și mediana de la clic la imagine e ≤ 300 ms (țintele din `PLAN.md`).
- Dacă pe legătura lentă o scenă obișnuită nu ajunge la 10 cadre / s, se scrie ca atare și se caută cauza la T4 („calitate după legătură”); nu oprește predarea.
- Cifrele simulatorului **nu** se predau ca cifre ale OS-ului: luarea imaginii și criptarea din OS au alt preț.
