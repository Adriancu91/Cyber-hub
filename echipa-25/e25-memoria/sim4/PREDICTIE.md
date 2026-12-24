# Pasul 4 (numărări + vecini împreună) — pragul și predicția, scrise înaintea oricărei rulări

`e25-memoria`, 24 dec 2026, ~10:00. SIMULARE pe procesor (2 nuclee). Pragul e al meu (SARCINA: „prag scris dinainte de tine”).

## Ce se face
- **Modelele:** B0 4 × 256, vocabular 4.096, două treceri prin A, semințele 1 și 2 (aceleași ca la SIM-M1).
- **Vecinii:** codul lui e25-sim-b, `e25-sim-b/cod/sim6.py`, **rulat neschimbat** (dintr-o copie în afara hub-ului): cheia = ieșirea `ln2` din ultimul bloc, pe 16 biți, căutare exactă L2. **Magazia = doar A** (cazul lui Kronos: fără text în plus; ca T1). Întrebările: primele 160 de ferestre de 129 din probă (20.480 de poziții) — aceleași ferestre și aceleași ținte ca la SIM-M1; reglajul: primele 160 de ferestre din textul meu de reglaj. Modelul e dat lui `sim6.py` în forma pe care o cere (`{"straturi", "model"}`), fără nicio altă schimbare.
- **p_vecini** după formula din `e25-sim-b/cod/note6.py` (citită; o scriu din nou în programul meu, fiindcă note6 nu se poate importa): ponderi ∝ exp(−d/τ) pe cei k vecini, suma ponderilor cu valoarea = ținta.
- **Brațele** (pe aceleași 20.480 de poziții, fiecare sămânță față de propriul B0):
  - **N** = doar numărările: T1 cu α, λ aleși pe reglaj (aceeași grilă ca SIM-M1, reluată pe aceste ferestre de reglaj).
  - **K** = doar vecinii: k ∈ {8, 16, 32, 64}, τ ∈ {¼, ½, 1, 2, 4} × mediana primei distanțe pe reglaj, λ ∈ {0,05; 0,10; … ; 0,5} (k și τ ca în grila lui SIM-6; λ în pași de 0,05).
  - **N + K** = p = (1 − λ_N − λ_K)·p_model + λ_N·p_T1 + λ_K·p_vecini, cu α al lui N și k, τ ai lui K, iar λ_N ∈ {0; 0,05; …; 0,6}, λ_K ∈ {0; 0,05; …; 0,5}, λ_N + λ_K ≤ 0,9, alese pe reglaj.
- **Zgomotul:** |B0(s1) − B0(s2)| pe aceleași poziții, în biți pe octet.

## Pragul (al meu, scris acum)
Câștigurile în biți pe octet, media celor două semințe: G_N, G_K, G_NK; G_max = cel mai mare dintre G_N și G_K, G_min = cel mai mic.
- **„Se adună”:** G_NK ≥ G_max + 0,75·G_min **și** G_NK − G_max > 2 × zgomotul.
- **„Se suprapun”:** G_NK < G_max + 0,25·G_min **sau** G_NK − G_max ≤ 2 × zgomotul.
- Între: **„se adună în parte”**.
Paza: cu λ_N = λ_K = 0 nota trebuie să fie exact B0.

## Ce cred că iese
- G_N ≈ −8 % (ca la SIM-M1 pe 4.096), G_K ≈ −6 % (SIM-6 a dat −7,8 % cu magazia A, la un model ceva mai bun decât al meu).
- Cred că **se suprapun în mare parte**: amândouă câștigă mai ales la terminarea cuvintelor și pe textul care seamănă cu A. Predicția mea: G_NK ≈ G_max + 0,35·G_min → **„se adună în parte”**, aproape de granița cu „se suprapun”.
- λ_N ales în N + K mai mic decât în N singur.

## Ce nu va spune proba
Doar vocabularul de 4.096 (codul lui SIM-6 are modelul fix la 4.096), doar magazia A, doar un sfert din probă. Nimic despre Kronos, viteză pe placă sau text în plus.
