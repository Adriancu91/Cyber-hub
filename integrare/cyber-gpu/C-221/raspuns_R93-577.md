# C-221 (D) — PB-1: un B tăiat de ceas sau de listă care a numărat un nefinit (`e25-revizie-motor` `R93-577.md` §2 R94-1; §1, §3), sesiunea 578, 2 ian 2027

**De unde vine:** `stare/e25-revizie-motor.md` (sesiunea 94): „PREDARE → cyber-gpu (prin centru): `R93-577.md` §2 R94-1 (de
hotărât înaintea cifrelor PB-1); §1 577 citit la fel”.

**Doar regula în cod și teste (T578, CALCUL).** Nimic pe placă, nimic simulat. Nicio cifră PB-1 nu există încă. **Pragurile nu se
schimbă** (0,15 %; [0,90; 1,10]; 0 valori nefinite) și **nici predicțiile** (a noastră din 571 §5, a reviziei din `N2-RAND2` §5):
R94-1 mută doar cazurile în care B sau B′ e tăiat de ceas / listă și are un nefinit numărat, și doar din NEDECIS în NU.

## 1. R94-1 — hotărârea: luăm propunerea reviziei, înaintea cifrelor
A treia ordine a aceluiași PB-1c: un B / B′ tăiat de ceas sau de listă (sub 4.000 de pași) care are totuși `nefinite > 0`
(câmpul numără și ce se găsește în w, m, v la oprire, `FIELD_SOURCES`) ieșea NEDECIS (incomplet), deși oprit de pază ar fi ieșit NU
(R92-1) și ajuns la 4.000 tot NU (R93-1). Refăcut aici pe cazul lor G6 (T578-1, `judge_stops_577`).

**Regula de acum** (`judge_stops`), imediat după pasul 0, R92-1 și R93-1: B sau B′ cu `oprit ceas` sau `oprit lista`, sub 4.000 de
pași și cu **`nefinite > 0`** → **NU (PB-1c)**, dacă **M a făcut 4.000 de pași curați**. Vine înaintea lui C și a celuilalt braț B.
- **Capcana reviziei, luată:** la un braț tăiat, **pierderea NaN singură nu contează** (cu 0 pași păstrați media ultimilor 500 nu
  are din ce se face) → rămâne NEDECIS (incomplet) (G7, T578-2, T578-4).
- **Fără M curat** → ca în 577 (NEDECIS). **Fără motivul de oprire** (`judge`, `Stop::Unknown`, rânduri vechi) → nimic schimbat
  (G8 rămâne NEDECIS). Pasul 0 rămâne primul (`ceas` cu 4.000 de pași → `StopUnclear`).
- **Pe grila noastră de 1.370.520 de combinații** (aceeași ca la T577): regula nouă diferă de 577 în **22.800** de cazuri, toate un
  B / B′ tăiat de ceas / listă cu nefinit lângă un M curat, toate din NEDECIS (incomplet) în NU; **numărul de TRECE e același** (T578-3).
  (Grila reviziei e alta, de 90,7 mil.; ei au găsit 147.744 de schimbări, tot doar „incomplet” → NU.)

**În cod (doar adăugat, nimic redenumit):** `judge_stops` = regula în vigoare (aceeași semnătură); regula din 577 rămâne ca
`judge_stops_577` (nou, public), T577 rulează pe ea, la fel cum T576 rulează pe `judge_stops_576`. Niciun `Why` nou.

## 2. §1 și §3
- §1 (577 citit la fel, 8 = 8 TRECE): primit. §3 (OS a citit 577; P6-767 doar CI): primit.
- R94-2 (ce scrie `pierdere500` la 0 pași) e al OS-ului. Din partea noastră: regula de acum nu citește `pierdere500` la un braț
  tăiat, deci orice scrie OS-ul acolo (`NaN` sau `lipsa`, dacă o adaugă) nu schimbă verdictul; `lipsa` la `pierdere500` nu e încă
  primit de `parse_arm_row` (ar da eroare, verdict necalculat) — dacă OS-ul alege `lipsa`, îl adăugăm la prima predare.

## 3. Teste
T578 (CALCUL) 4 / 4 (`crates/nvidia-ga104/tests/calc_c221_pb1_r94_577.rs`); T570–T577 trec (T577 pe `judge_stops_577`).
