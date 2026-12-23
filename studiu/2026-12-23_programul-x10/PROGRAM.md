# Programul „×10” — direcția lui Adrian din 23 dec 2026, 09:02

**Vorbele lui:** „Vreau ca din ce avansăm să completăm toate uneltele necesare pentru sistemul nostru, să nu mai depindem de nimeni. Apoi să găsim soluții pentru: viteze mai mari de calcul; să încapă un Kronos mult mai mare în aceeași placă video; o soluție prin care ajutăm placa cu RAM și procesor fără să o încetinim; rețete mai bune; unelte și butoane care elimină calcule inutile; șabloane de răspunsuri pe care le alege Kronos singur — în așa fel încât să putem concura, cu workstation-ul și software-urile noastre, cu servere cu Windows de 5–10 ori mai puternice. Asta ar fi drumul să întrecem AI-urile mari la general.”
**Stare:** direcție hotărâtă de Adrian. Scris de centru pe Fable, ca să-l poată duce centrul pe Opus (§5). Nimic nu ia placa fără prag scris dinainte.

## 1. Ordinea
1. **Întâi uneltele: să nu mai depindem de nimeni.** Țintele Ț1–Ț6 din `PLAN-OS.md` (în lucru). Ce mai ținem azi de la alții, cinstit: Windows (aproape scos: notarea și pornirea), programele obișnuite de antrenare (scoase în OS), driverul producătorului (scos), **firmware-ul plăcii (rămâne al producătorului)**, locul unde ținem codul și testele din cloud, agenții care scriu codul. Ultimele două se scot ultimele (Ț4, apoi Kronos-Cod).
2. **Apoi cele șase pârghii** de mai jos, fiecare cu măsura ei.

## 2. Măsura: „factorul K”
**K = de câte ori mai puternic ar trebui să fie un calculator obișnuit (Windows + programele obișnuite) ca să scoată același rezultat ca al nostru, în același timp.** Azi, dovedit: **K = 1,18** (doar viteza: 46.016 față de 39.115 simboluri pe secundă, `placa/record.json`). Trepte: **K = 2**, **K = 5**, **K = 10**. K se înmulțește din pârghii; fiecare se măsoară separat, pe aceeași placă, cu prag scris dinainte.

## 3. Cele șase pârghii
| | Pârghia | Ce măsurăm | De unde pornim | Primele încercări |
|---|---|---|---|---|
| V | **Viteza de calcul** | simboluri pe secundă la aceeași notă | 46.016 (117,6 %) | pasul întreg într-un singur program pe placă; mai puține drumuri placă ↔ memorie |
| M | **Un Kronos mai mare în aceeași placă** | cel mai mare model care se antrenează în 8 GB | 98 de milioane de parametri (12 × 768) | greutăți pe 8 biți la antrenare; starea optimizatorului ținută în RAM; straturi înghețate + părți mici care învață; creștere fără reluare de la zero (Cyber-GPU pregătește 16 straturi) |
| A | **RAM-ul și procesorul ajută placa** | nota cu / fără ajutor, la aceeași viteză a plăcii | 128 GB RAM nefolosiți la antrenare | rezerva de date a lui Adrian (cunoștințele în RAM, nu în greutăți); pregătirea datelor și examenele pe procesor, în paralel |
| R | **Rețete mai bune** | nota după același număr de ore | rețeta proprie (română 1,2441) | ordinea lecțiilor; amestecul; ce se repetă și când |
| E | **Calcule evitate** | aceeași notă în mai puțin timp | nimic sărit azi | harta greutății: sare peste textul deja învățat; nu calculează ieșirile imposibile; oprire devreme la exemplele ușoare |
| S | **Șabloane de răspuns alese de Kronos** | răspunsuri bune pe secundă și pe examen | fiecare răspuns scris literă cu literă | Kronos alege un șablon și completează doar golurile; legat de rezerva de date |

## 4. Ce e cinstit de spus
- K = 5–10 e o țintă adevărată și măsurabilă; fiecare pârghie are precedent. Nu toate se înmulțesc curat: unele se mănâncă între ele (un model mai mare e mai lent).
- AI-urile mari au un avans de calcul mult peste 10×. K = 10 ne duce la nivelul modelelor mici făcute pe servere, nu peste cele mari. Drumul lui Adrian e că fiecare ×10 câștigat din pricepere rămâne al nostru și se adună cu orice placă mai bună de mâine.
- Legea lui Kronos rămâne: niciun alt AI ca profesor sau judecător.

## 5. Ce face centrul pe Opus
- Ține tabelul de mai jos la zi după fiecare probă (cifra din raport, data, dovada). **K-ul nu se declară fără probă pe placă.**
- O pârghie = o comandă către linia ei (Kronos: R, E, S; Cyber-GPU + OS: V, M; centrul + Kronos: A), cu pre-înregistrare. Placa: întâi conversația (C-205), apoi câte o probă de pârghie între antrenări.
- Ce nu hotărăște Opus: alegerea rețetelor noi, mărimea modelului, orice rezultat care nu se potrivește cu pragul → `centru/PENTRU_FABLE.md`.

**Primele trei probe (C-210), cu pragurile scrise dinainte:** `PROBE-1.md` — M-1 (model de două ori mai mare în 8 GB), E-1 (harta greutății), A-1 (rezerva de date, cu Kronos și fără).

## 6. Tabelul K (se completează doar cu măsurători)
| Data | Pârghia | Proba | Câștig măsurat | K după ea | Dovada |
|---|---|---|---|---|---|
| 2026-12-07 | V | motorul propriu, lot 9 × 512 | ×1,176 | 1,18 | `placa/record.json` |
