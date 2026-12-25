# Predicția trecerii 22 — scrisă 2026-12-25 06:28 (după `TZ=Europe/Bucharest date`), ÎNAINTEA citirii codului nou

Ce știu doar din titluri: OS `main` = `767590ae` (P6-612 `8da513c4`: `--rata-pe-pas`, ceasul rețetei numără pași; 147 de rânduri
în `gpu_i14.rs`, `gpu_tur.rs`, `ciclu.rs`, `shell/mod.rs`; [candidat]; cererea de probă M / Z / O pe 200 de pași, fără `--punct-513`).
`e25-integrator` tura 9 (06:16): R21-1 pus în `note-ec1`, același defect reparat în `desface`, `aplica-toate.sh` cere R16-1.
Ce cred că iese:
1. `--rata-pe-pas` nu scrie nimic pe disc: nici punct, nici model, nici acord; punctul 88.000 neatins de cele trei rânduri M / Z / O (probabil, 85 %).
2. Rata pasului k = rata de la (k − 1) × 0,275 s, aceeași formulă ca rata după ceas, doar alt timp; pasul 1 = 0 (probabil, 80 %).
   Dacă greșesc ceva: o margine (pasul de oprire la buget socotit cu ±1 pas, sau ceasul listei / bugetul de perete ignorat), „mărunt”.
3. Paza cuvântului (doar cu `--rata-kronos`, fără `--punct-513`, fără `--nefinit-unde`, ultimul al rândului) e și în `ciclu.rs` și în
   `verifica-rand.py` / unealta `proba`; poate unealta mea `proba` nu știe încă cuvântul (probabil, 60 % că trebuie o linie nouă la ea).
4. Lanțul de patru (R5-1, R8-1, R8-2, R16-1) + legările integratorului (cu `note-ec1` și `desface` din tura 9) se aplică pe `767590ae`,
   `cargo check` 0 erori (probabil, 70 %; locul de risc: `ciclu.rs` / `shell/mod.rs`, atinse și de P6-612).
5. 0 constatări noi cu pierdere de date a antrenării (probabil, 85 %).
Pragurile: „sigur” doar pentru un drum urmărit de două ori.

## Ce a ieșit (2026-12-25 06:45)
1. `--rata-pe-pas` nu scrie nimic; punctul 88.000 neatins de M / Z / O: **da** (sigur).
2. Rata pasului k la (k − 1) × 0,275 s, pasul 1 = 0: **da**. Ce am găsit e o margine măruntă, dar nu la buget: rândul „pe minut” rămâne pe ceasul de perete (R22-3).
3. Paza cuvântului în `ciclu.rs` și `verifica-rand.py`: **da**; unealta mea `proba` avea nevoie de reparații: **da, chiar două** (R22-1 vechi, de la P6-610, și R22-2 forma cererii).
4. Lanțul de patru + legările pe `767590ae`, 0 erori: **da** (12 legări, 45 / 116 / 108).
5. 0 constatări noi cu pierdere de date: **da**. 5 din 5 (la 2 și 3 locul defectului a fost altul decât cel ghicit).
