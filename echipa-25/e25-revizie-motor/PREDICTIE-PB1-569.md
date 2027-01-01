# Predicția pentru SIM-PB1 (scrisă înainte de orice rulare), sesiunea 87, 1 ian 2027 17:30

**Întrebarea:** PB-1 în forma nouă a Cyber-GPU (569) pornește din `punct.ck` al unei nopți, deci dintr-un v deja „așezat” (nu de la zero ca proba mică a studiului), și ține 4.000 de pași. Se vede în atât timp înțepenirea lui v la brațul „u8.8 fără zar”? Adică PB-1b (mediana `v_braț / v_f32` în [0,90; 1,10]) pică brațul stricat și lasă brațul cu zar?

**Simularea (cod scris acum de mine, `sim-pb1/sim_pb1.py`, numpy, pe procesor; doar v, nu un model):** 100.000 de valori; gradientul fiecărei valori g ~ N(0, σ²), σ diferit pe valoare (log-uniform pe 6 decade); β2 = 0,999; v pornește din v_f32 „așezat” (după 20.000 de pași f32 de încălzire, același pentru toate brațele, apoi codat o dată). Apoi 4.000 de pași: martorul f32, brațul „cu zar” (adaos = 15 biți aleatori pe valoare și pas), brațul „fără zar” (adaos 0x4000). Cod: `(biții f32 + adaos) >> 15`, citire `cod << 15`, pasul în f32 din valoarea citită. Trei scenarii: (S1) σ constant; (S2) σ scade cu 30 % în cei 4.000 de pași (capătul nopții); (S3) σ crește cu 30 %.

**Ce cred că iese (mediana v_braț / v_f32 la pasul 4.000):**
- cu zar: 0,98 … 1,02 în toate trei (90 %);
- fără zar: S1 ≥ 1,20 (70 %); S2 ≥ 1,30 (75 %); S3 între 1,00 și 1,15 (60 %: când g² urcă, v urcă și la u8.8, deci înțepenirea se vede mai puțin);
- PB-1b (prag [0,90; 1,10]) pică brațul fără zar în S1 și S2 (70 %), nu neapărat în S3.

**Regula (neschimbată după cifre):** PB-1b „poate vedea” brațul stricat în 4.000 de pași doar dacă, în S1 și S2, brațul fără zar iese > 1,10 și brațul cu zar în [0,90; 1,10].
