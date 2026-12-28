# Predicția pentru C-215 (C), „mai mare”: scrisă ÎNAINTEA socotelii

e25-revizie-motor, sesiunea 57, 2026-12-28 15:45 (ora României; îndreptat după commitul `c96425a`, unde scrisesem din greșeală 15:58). Cloud, fără placă. Încă n-am rulat nimic. Socoteala va folosi metoda T535 a Cyber-GPU (`calc_c210_poarta_pe_faze.rs`), lărgită de noi la alte forme: biblioteca `cyber-gpu` `8099672` (planurile, `acc`), zonele după formula din `model_mare.rs`. Liberul pe 8 GB: 7.474 MiB MĂSURAT. Pe 24 / 48 GB: DEDUS, nemăsurat.

Ce cred că iese (lotul 6 × 4 cu zonele comune, ca noaptea; poarta pe faza pe simboluri e cea mai strâmtă):
- **MM-1:** pe 8 GB, 20 × 768 la 6 × 4 **NU ÎNCAPE** pe simboluri (cer ~7.400 MiB față de 7.218 peste rezervă); la 3 × 8 e cel mult LA LIMITĂ. (70 %)
- **MM-2:** pe 8 GB, 24 × 768 și 16 × 1.024 **NU ÎNCAP** la niciun lot cu starea AdamW pe placă. (80 %)
- **MM-3:** pe 8 GB, faza pe bucăți încape la toate formele până la 20 × 768 (e de ~2 ori mai mică decât pe simboluri). (75 %)
- **MM-4:** pe 24 GB (liber ~23.800 MiB, DEDUS) încap la 6 × 4 toate formele cerute, până la 24 × 1.024. (85 %)
- **MM-5:** pe 48 GB încap și 32 × 1.024 la 6 × 4. (80 %)
- **MM-6:** pasul pe simboluri pe placa de azi crește cam ca aritmetica: 20 × 768 ~430 ms, 24 × 768 ~510 ms, 16 × 1.024 ~590 ms (±15 %, DEDUS); pe bucăți 16 × 768 rămâne ~116 ms (MĂSURAT) și crește cu ~6 ms pe strat.
- **MM-7:** la aceeași noapte de ~5 h, 24 × 768 are cu ~35–40 % mai puțini pași decât 16 × 768.

Pragurile nu se schimbă după cifre. Rezultatele negative se scriu.
