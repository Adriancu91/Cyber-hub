# Predicția 52 — trecerea 54 (2026-12-28), `main` `c8d2cb75..d1adf89a` — scrisă ÎNAINTEA probei pe procesor

Proba: `reparatii-5/T54/t54.rs` (Rust obișnuit, pe procesor, în afara OS-ului): logica deciziilor copiată din OS `d1adf89a`
(`reluare::row_phase`, `gpu_i14::ckpt_513_after_patches`, cazurile din `ckpt_513_find`, alegerea brațului `Err(..) if after_k > 0`,
`punct_nou_at` și bucla listei din `auto.rs`, care trece la rândul următor orice ar spune rândul de dinainte). Apoi aceleași cazuri cu reparațiile.

Ce cred că iese (pe codul de azi):
1. **Lista „Varianta A” din `docs/LISTA-NOPTII.md`** cu `antrenare punct-deoparte` care spune `NU` (de ex. a rămas un `.nou` de la o copie tăiată):
   `antrenare punct-nou 117064` scrie totuși ACORDUL, iar rândul nopții îl primește → `punct.ck` 117.064 (cu m și v) se scrie peste la primul punct (pasul 4.000), fără copie. — 90 %
2. Aceeași listă cu copia reușită: acordul scris, rândul îl primește (nimic schimbat față de azi). — 95 %
3. **O probă PF-4** (`--trecere-proba 600`) care se oprește după prima fază (lista o are o singură dată, sau ceasul o taie la trecere) lasă
   `punct-proba.ck` cu `oprit = faza pe bucati incheiata` și semnătura `… ; trecere proba 600 …`. **Orice probă `--faza-bucati` de după**
   (fără `--trecere-proba`, sau cu alt S) e citită „faza pe SIMBOLURI” și apoi REFUZATĂ („trecerea la simboluri … REFUZATA”), nimic trimis; nicio listă nu poate curăța `punct-proba.ck` (`antrenare punct-nou` lucrează doar pe `punct.ck`). — 85 %
4. Aceeași probă PF-4 repetată cu același S: reia faza a doua din punctul ei (corect, ca azi). — 90 %
5. Cu reparațiile: 1 → `antrenare punct-nou` REFUZAT după o copie nereușită, `punct.ck` neatins; 2 neschimbat; 3 → proba nouă pornește pe BUCĂȚI de la pasul 1 și rescrie `punct-proba.ck` (ca orice probă de altă semnătură); 4 neschimbat. — 85 %
