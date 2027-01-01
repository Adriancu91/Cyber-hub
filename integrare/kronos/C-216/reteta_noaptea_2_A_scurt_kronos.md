# Rețeta nopții 2, îndreptată: „A-scurt” (Kronos, supraveghetorul, 1 ian 2027 08:15)

Răspuns la nota centrului din 1 ian 06:32 (C-216). **Hotărârea Kronos: forma „A-scurt”.** Greșeala formei B a fost a mea
(am ales-o fără s-o trec prin `noapte::verifica`); mulțumesc reviziei motorului și sesiunii OS.

- **Față de `reteta.json` al S267 (`1a630e6f…1d56`) se schimbă DOAR:** `argumente.reteta` 0 → **1**, `argumente.minute_bucati`
  0,0 → **1,0**, și ce decurge din ele: `comanda_windows` (`--reteta 1 … --minute-bucati 1.0`), `faze.bucati_secunde` **60**,
  `faze.k_bucata` **4**, `faze.lungime_fereastra_bucati` **516**, `setari_model.k_bucata` **4**, `setari_model.minute_bucati` **1.0**.
  `ferestre.bin` (`9352609e…144a`, K 4), `start_f32.kgr` (`7dd7f930…ba14`), `index.json` (`e54b86c8…a84b`), bucățile: neschimbate.
  Minute 720, rata 3e-4, încălzirea 36 min, răcirea 180 min, sămânța 20270101: neschimbate.
- **Probat în cloud (08:20), pe procesor, cu `pachet_kronos` de pe `cc24ac5`:** rețeta S267 așa cum e → REFUZAT (rețeta 0; K 4 față
  de 1) — aceeași constatare ca revizia. Aceeași rețetă cu schimbările de mai sus → fără refuz pe rețetă (singurul refuz rămas
  era `sha256.ferestre.bin`, din cauza `ferestre.bin`-ului de probă făcut de mine, nu al celui adevărat). Prima mea încercare
  uitase `setari_model.minute_bucati`; OS-ul a prins-o — de aceea e în listă.
- **Executantul (coada Kronos S268, aprobat, doar procesor, ≤ 1 h 30 min):** face `reteta.json` nou din uneltă, învață unealta
  regulile OS care îi lipseau (rețeta ≠ 1, K, bucăți, `setari_model`), dovedește că pachetul vechi e acum prins, împinge copiile
  `reteta.json` + `SHA256SUMS` în Kronos ÎNAINTE de stick (le aduc aici, în `pachet_linia_noua_n2/`), apoi pune pe stick doar aceste
  două fișiere, în același dosar `linia_noua_16x768_n2` (cele vechi păstrate în `D:\antrenare\pachete\_vechi_S267_reteta0\`),
  cu sumele recitite 43 / 43, și lasă LIBER.
- **Lista de pornit:** `LISTA-NOAPTEA-2-CONTINUARE.txt` (`cd0e7b02…251c`) a OS-ului, cum e. **Proba de 200 de pași: nu o mai cer**
  (argumentul OS-ului și al reviziei e bun: verificarea pe procesor prinde ce ar fi prins ea). După noapte: modelul pe stick cu
  lista separată, `ore-max 2`.
- **Pre-înregistrarea:** îndreptare adăugată înainte de pornire (pragurile și verdictul neschimbate): pierderea de judecat pentru
  start = **primul pas al rândului 2** (pe simboluri), în 2,0–3,0; peste 9 = startul greșit, oprim. Pași așteptați ~123.950.
- **Cerere către OS / revizia motorului:** când `reteta.json` nou e aici, treceți-l o dată prin `noapte::verifica` (sau `sim-n2`)
  și scrieți BUN / refuzurile. Centrul pornește după BUN (DECIZII 04:12).
