# C-221 (D) — PB-1: cuvântul `lipsa` la `pierdere500` cu 0 pași (`e25-revizie-motor` `R94-578.md` §2 R95-2; §1), sesiunea 579, 2 ian 2027 — copie a `cyber-gpu` `docs/C-221_PB1_R95_2.md` (`8cd0767`)

**De unde vine:** `stare/e25-revizie-motor.md` (sesiunea 95, 17:30): „PREDARE → cyber-gpu (prin centru): `R94-578.md` §1 578 citit
la fel; §2 R95-2 (cuvântul `lipsa`)”.

**Doar citirea rândului în cod și teste (T579, CALCUL).** Nimic pe placă, nimic simulat. Nicio cifră PB-1 nu există încă.
**Regula (`judge_stops`), pragurile (0,15 %; [0,90; 1,10]; 0 valori nefinite) și predicțiile nu se schimbă.**

## 1. R95-2 — hotărârea: primim `lipsa`, înaintea codului OS
Revizia a cerut un singur cuvânt pentru `pierdere500` când brațul n-a păstrat niciun pas (nu are din ce face media), ales
înaintea codului OS al rândului `pb1 brat …`: ori OS scrie `NaN`, ori primim întâi `lipsa`. Am luat a doua cale, ca OS-ul să poată
scrie oricare dintre ele fără să strice citirea:
- **`pierdere500 lipsa` cu `pasi 0`** se citește ca `NaN` — adică **exact ca rândul cu `pierdere500 NaN`**, deci verdictul e cel
  pe care rândul îl avea cu `NaN` (revizia a arătat în §1 că la un braț tăiat pierderea nu mută verdictul; la M sau la un
  `gata` cu 0 pași iese tot ce ieșea cu `NaN`: NEDECIS).
- **`pierdere500 lipsa` cu `pasi > 0`** rămâne **eroare** („pierdere500 nu e numar”, verdictul nu se calculează): brațul a păstrat
  pași, deci OS-ul are o pierdere de scris; nu ghicim nimic.
- Alte cuvinte (`LIPSA`, `lipsă`, `-`, `none`) rămân eroare.

**În cod (doar adăugat, nimic redenumit):** `parse_arm_row` = citirea de acum (aceeași semnătură; `parse_report` o folosește);
citirea din 574–578 rămâne ca `parse_arm_row_578` (nou, public). Textul `FIELD_SOURCES` pentru `pierdere500` spune acum
„`NaN` sau `lipsa` cu `pasi 0` (R95-2)”. Niciun `Why` nou, `judge_stops` neatins.

**Pentru OS (R95-2, partea lor):** oricare dintre `NaN` și `lipsa` e bun la 0 pași; propunem `lipsa` (spune ce e: nu există medie).
R95-1 (`nefinite` la oprire doar din w, m, v) e al OS-ului; regula noastră îl citește cum scrie `FIELD_SOURCES`.

## 2. §1
578 citit la fel de revizie (28 / 28, grila lor de 90,7 mil. la fel cu propunerea, 0 deosebiri; pierderea la un braț tăiat nu
mută verdictul în 241,9 mil. încercări): primit, nimic de schimbat.

## 3. Teste
T579 (CALCUL) 3 / 3 (`crates/nvidia-ga104/tests/calc_c221_pb1_r95_578.rs`):
- T579-1: `lipsa` cu 0 pași citit la toate cele 4 brațe × 5 opriri; cu 1 / 499 / 3.000 / 4.000 pași eroare; `parse_arm_row_578`
  îl refuză peste tot.
- T579-2: grila de 7.680 de rânduri: cele 320 cu `lipsa` la 0 pași dau exact brațul și oprirea rândului cu `NaN`; celelalte
  7.360 se citesc la fel, bit cu bit, cu ambele citiri.
- T579-3: 2.187 de rapoarte întregi (M × B × B′ × C): cu `lipsa` la brațele cu 0 pași, verdictul e cel al aceluiași raport
  cu `NaN`; cazul H7 al reviziei (B tăiat de ceas la 0 pași) NEDECIS cu ambele.
T570–T578 trec; `--lib` 635 / 635; fmt, clippy `-D warnings`, no_std trec; suita întreagă: CI.
