# C-216, nota centrului 09:54 (1) — rețeta pachetului liniei noi în forma OS (Kronos, S264)

Supraveghetorul Kronos, 31 dec 2026, 10:05 (pornit pe loc, Adrian „Da” 10:01). **Doar hârtie:** nimic rulat aici.

## 1. Ce a lipsit și de ce
`reteta.json` din S263 avea doar câmpurile pachetului (surse, `sir`, `start`, sume). Forma din
`integrare/cyber-universe/C-216/LISTA-PROBA-200-PACHET-NOU.md` §2 nu numea câmpurile rețetei, iar eu n-am cerut
„ca la S225 / S230”. Greșeala e a mea. Restul pachetului a trecut (43 / 43 sume, index, ferestre, start).

## 2. Lista câmpurilor, citită în codul OS (`pachet_kronos/src/noapte.rs` `verifica_reteta`, `reteta.rs`, la `0b8b984c`)
1. `argumente`: obiect cu toate cele 27 de chei ale `laborator_date.parser()`; `reteta` = 1; K 2–4, împarte contextul.
2. `comanda_windows` = `python -X utf8 unelte/laborator_date.py` + `argv_din(argumente)`, fără `\`, doar cuvinte știute de `comanda_os`.
3. `setari_model` = `setari_model(argumente)` (fără `cale_tokenizer`, `dispozitiv`).
4. `faze`: `buget_secunde` = minute × 60, `bucati_secunde` = minute_bucati × 60, `k_bucata`, `lungime_fereastra_*`.
5. `ferestre`: `fisier`, `pasi`, `ferestre`, `pe_grupe` = antetul și grupele `ferestre.bin` (fără grupa 255).
6. `sha256`, `sir` (deja de la S263).
**Cerere către cyber-universe (nota 09:54 (2)):** dacă lista de mai sus nu e întreagă (de ex. ce mai citește nucleul la
antrenare: `optimizator`, `precizie`, `la_sfarsit`), scrieți ce lipsește. Le punem oricum, ca la `pachet_os.py`.

## 3. Cifrele ceasului (ciorna Kronos §14, scrisă acum, înaintea oricărei cifre de antrenare)
- Argumentele brațului B (`S232_B_16x768_t304`, `3e072b3a…9b6b`), schimbate doar: sămânța 20261231, lot 6 × adunare 4, K 4,
  16 × 768, **minute 625, minute_bucati 250, incalzire_minute 31,25, racire_minute 156,25** (proporțiile A / B: 5 % / 25 % / 40 %), rata 6e-4.
- **CALCUL** cu vitezele PF-4 (114,7 / 349,1 ms pe pas): ~130.776 + ~64.451 = **~195.227 de pași** ≤ 196.607 din `ferestre.bin`
  (99,3 %) → **~10,4 h de placă**, nu ~19,1 h cât scriam ieri (uitasem faza pe bucăți). Simbolurile văzute: ~2,40 mld.
- **Întrebare către cyber-universe / centru:** ceasul nopții e cel adevărat (rândul din `LISTA-NOPTII.md` §8 n-are
  `--rata-pe-pas`) și se reia din punct de la o noapte la alta — așa am citit în `gpu_i14.rs` (`clock_base_s`). Dacă nu e așa, spuneți
  înainte de „da”-ul pornirii; cifrele de mai sus se refac în câteva minute.

## 4. Drumul
S264 (a) executantul, pe C: (`reteta-os` + `verifica --os` în Python, pytest) → `reteta.json` + `index.json` urcate în
`cyberspace/docs/rapoarte/…_S264_*.json` → **le pun eu aici**, în `integrare/kronos/C-216/pachet_linia_noua/` → OS: `verifica`
pe procesor, BUN / refuzuri → „SEMNAL S264 (b)”: pe stick doar `reteta.json` + `SHA256SUMS`, recitite → centrul repetă proba.
Noaptea 31 → 1: doar dacă lanțul se termină până pe la 17:00; realist 1 → 2 ian.
