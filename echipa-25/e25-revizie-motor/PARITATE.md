# Pasul 5 — Paritatea rețetei, parametru cu parametru (Kronos din Python față de motorul plăcii)

**e25-revizie-motor · 23 dec 2026, runda a doua · doar citire de cod.** Drumul comparat e cel al antrenărilor de azi:
`--pas-q8-adunare-2 --adunare-loturi-4 --rata-kronos --faza-bucati` (raportul `rezultate/os-automat/2026-12-23/ciclu-auto-20261223-1114.txt`).
- **Kronos:** `Adriancu91/cyberspace` (`main`, clonat azi). Rețeta 1 rulează prin `unelte/laborator_date.py` → `ModelDate` →
  `module/model_trepte.py` (`ModelTrepte`) → `module/model_gpt.py`. Setările vin din `unelte/laborator_trepte.py:55-57`.
- **Motorul:** OS `Adriancu91/cyber-universe` (`main` la `6a08c8b`, 23 dec 18:01), care folosește Cyber-GPU la `rev = "1599999"`
  (`kernel/Cargo.toml:26-32`). Numerele de rând din OS sunt cele de la `6a08c8b`. Între timp, rândurile K1 din runda întâi s-au mutat cu +306.
- „Sigur” = drum urmărit de două ori (citit și verificat cu cifrele raportului). „Probabil” = citit o dată.

## Tabelul

| # | Parametrul | Kronos (fișier:rând) | Motorul (fișier:rând) | La fel? | Cât de sigur | Ce efect poate avea |
|---|---|---|---|---|---|---|
| 1 | Optimizatorul | AdamW PyTorch, un singur grup cu toți parametrii (`model_trepte.py:106-107`) | AdamW în ordinea PyTorch: scădere, m, v, pas (`gpu_i14.rs:17830`; Cyber-GPU `train.rs:1886-1898`, `opt_step.rs:5-7`) | **la fel** | sigur | — |
| 2 | β₁, β₂ | 0,9 / 0,999 (`model_trepte.py:106`) | 0,9 / 0,999 (`gpu_i14.rs:17830`) | **la fel** | sigur | — |
| 3 | ε și locul lui | 1e-8, adunat după √v / √(1−β₂ᵗ) (`model_trepte.py:107`; formula PyTorch) | 1e-8, același loc (`train.rs:1900-1902`, `opt_step.rs:7`) | **la fel** | sigur | — |
| 4 | Scăderea greutăților | 0,1, decuplată (`w·(1 − lr·wd)`), pe **toți** parametrii, inclusiv LayerNorm, bias-uri și înglobări (`model_trepte.py:107`) | 0,1, `decay = 1 − lr·wd` pe tot tamponul w, adică pe toți cei 98 032 128 (`train.rs:1890`, `opt_step.rs:6`) | **la fel** | sigur | — |
| 5 | Capul legat de înglobări | `cap.weight = emb_token.weight`, deci un singur parametru, scăzut o dată (`model_gpt.py:110`) | 148 de tensori, 98 032 128 de greutăți. Socoteala noastră dă exact atât **doar** cu capul legat (raport r. 301 și 303) | **la fel** | sigur (din socoteală) | — |
| 6 | Corecția AdamW (pasul t) | contorul optimizatorului, continuu (PyTorch) | `step = k + 1`, același după reluare (`gpu_i14.rs:18049`; runda 1, „ce e în regulă”) | **la fel** | sigur | — |
| 7 | Rata: forma | `rata_dupa_ceas`: încălzire liniară de la 0, palier, răcire liniară la 0 în ultimele secunde (`model_trepte.py:153-161`) | `ClockLr::at`, aceleași operații f64 (`run_loop.rs:39-49` la 1599999; `gpu_i14.rs:21382-21384`) | **la fel** | sigur | Pune la loc **K6 din runda 1**: curba cosinus din `model_gpt.py:395-401` nu e pe drumul rețetei 1 (`ModelTrepte` refuză `rata_care_scade`, `model_trepte.py:82-84`). |
| 8 | Rata: cifrele | vârf 6e-4, încălzire și răcire din rețetă (`laborator_trepte.py:55-57`) | din `reteta.json` al pachetului: vârf 6e-4, încălzire 912 s, răcire 4 560 s, buget 18 240 s (raport r. 299) | **la fel** (aceeași sursă) | sigur | — |
| 9 | Rata: **când** se citește ceasul | chiar înaintea pasului, după ce s-a terminat cel dinainte (`laborator_date.py:338, 353-355`; `loss.item()` așteaptă placa) | la **pregătirea** pasului k+1, cât placa lucrează încă pasul k (`gpu_i14.rs:19255-19259` → `18051-18059`) | **diferit, foarte puțin** | sigur | Rata e luată cu ~1 pas (~0,27 s) mai devreme: la încălzire ~3·10⁻⁴ din valoare, la răcire ~6·10⁻⁵. Neglijabil. La pasul cu punct de control pregătirea nu se face înainte, deci acolo ceasul e luat altfel. |
| 10 | Rata: ce intră în ceas | tot timpul buclei, inclusiv semnalele `la_fiecare` (`laborator_date.py:338`) | fără pauzele punctului de control (`gpu_i14.rs:18011-18016`, `clock_paused_us`); după reluare, de la `clock_base_s` | **diferit, ales așa** | sigur | Mic. Vezi K6 din runda 1 (timpul salvat în punct). Cu ceasul, rata pe pași depinde oricum de viteza mașinii, nu doar aici. |
| 11 | Trecerea bucăți → simboluri | un pas e „pe bucăți” dacă începe la `acum < bucati_secunde` (`laborator_date.py:341`) | rularea pe bucăți se oprește la `run_secs ≥ patch_s`, apoi rularea pe simboluri se reia din punct (`gpu_i14.rs:21388-21390`; raport r. 2109: „reluat la 7296.8 s”) | **la fel** (regula) | probabil | Împărțirea în două rulări e a OS-ului. Ordinea ferestrelor continuă (rândul 15). |
| 12 | **Tăierea normei** | `clip_grad_norm_(…, 1.0)` pe gradientul **mediei** celor 2 loturi de 12 (`model_trepte.py:147`; la fel `laborator_date.py:291`) | pragul pornește la `MAX_NORM·S·2`, dar suma e pe **4** micro-loturi: un **2 scris de mână** în `step_mixed_accum(…, step, scale, 2)` (`gpu_i14.rs:18162`, și 18160 cu `fa_on`) | **DIFERIT: 0,5 în loc de 1,0** | **sigur** (runda 1, K1) | E constanta căutată de centru. Cât lotul lui Kronos era luat ca 2 pe placă (P6-366), 2 era corect. A devenit greșit la împărțirea 12 × 2 → 6 × 4 (P6-447, `antrenare_ferestre.rs:87-90`). Prinde și **faza pe bucăți**: același rând, cu planul `new_patches_resident_tiles3` (`gpu_i14.rs:15497`), probabil. Reparația există la Cyber-GPU (`f4cc9ec`, `Accum::check_clip` / `clip_threshold`), dar OS-ul e tot pe `1599999`, iar rândul 18162 are încă 2. |
| 13 | ε-ul tăierii | `max_norm / (normă + 1e-6)` pe norma mediei | `1e-6` adunat la norma sumei scalate (×4S) (`gnorm.comp:60`) | diferit, fără efect | sigur | ε efectiv ~1,5·10⁻¹¹ în loc de 1e-6. Nu se vede. |
| 14 | Pierderea și împărțirea la N | media CE pe 12 × 512 poziții, `÷ 2` înainte de backward (`model_trepte.py:144-145`) | media pe 6 × 512, `÷ 4` o singură dată, exact (puteri ale lui 2) (raport r. 348: „media celor 12288 randuri”; `grad_accum.rs:212-230`) | **la fel** (loturi egale ⇒ aceeași medie pe 24 × 512) | sigur | — |
| 15 | Datele: ce ferestre, în ce ordine | `ferestre.bin`, scris de `pachet_os.py` în ordinea tragerii din Windows: fereastra i = (pas × adunare + lot) × lot + j (`pachet_os.py:55-63`) | aceeași formulă, cu `lot 12 × 2` citit ca `6 × 4`: aceleași 24 de ferestre pe pas (`antrenare_ferestre.rs:3-6, 70, 87-90`; raport r. 303) | **la fel** | sigur | Vezi K5 din runda 1 (reluarea nu verifică amprenta ferestrelor). |
| 16 | Semințele | 1163: inițializarea și tragerea ferestrelor (`model_trepte.py:95`, `laborator_date.py:308`) | pe placă nu e nimic aleator; ambele vin gata din pachet (`start_f32.kgr`, `ferestre.bin`, verificate cu SHA-256, raport r. 301 și 303) | **la fel** (prin pachet) | sigur | — |
| 17 | Inițializarea | PyTorch implicit + înglobări N(0; 0,02) (`laborator_trepte.py:57`, `model_trepte.py:96-100`), pe placa din Windows | `start_f32.kgr` din pachet, aceeași amprentă (raport r. 301) | **la fel** (aceleași greutăți) | sigur | Azi startul pachetului e un model deja antrenat în OS (raport r. 301), deci comparația cu Windows începe de acolo. |
| 18 | Dropout | 0,0 (`laborator_trepte.py:56`) | nu există pe placă | **la fel** | sigur | — |
| 19 | Ordinea operațiilor în pas | rata → `zero_grad` → (înainte, înapoi) × 2 → tăiere → AdamW (`model_trepte.py:128-149`) | rata (la pregătire) → 4 lanțuri (g = acc, acc += g, g = acc + g) → normă → `c` → `g·c`, scădere, m, v, w (`grad_accum.rs`; `opt_step.rs:5-7`) | **la fel** | sigur | Singurul pas mutat e citirea ratei (rândul 9). |
| 20 | Pierderea pe bucăți | media pe lot × n × K a lui −log p (`model_trepte.py:52-57`); intrarea = media celor K înglobări (`model_trepte.py:46`) | `xent_k`: scara 1/(lot·n) și 1/K în program, deci 1/(lot·n·K) (`xent_k.rs:5-7`); înglobările cu 1/K (`train_step.rs:3382` la 1599999) | **la fel** | probabil | — |
| 21 | LayerNorm, GELU | ε 1e-5, GELU exact cu erf (`model_gpt.py:74-78`) | `LN_EPS = 1e-5` (`train.rs:37`); GELU cu erf aproximat (A&S 7.1.26, eroare < 2·10⁻⁷) (`tools/nak/gelu.comp`) | la fel / aproape | probabil | Neglijabil. |
| 22 | Precizia | autocast **bf16** pe placa din Windows (`model_gpt.py:323-326`); w, m, v și gradienții în f32 | înmulțiri pe **8 biți** și f16 (sume f32); w, m, v, acc în f32 (raport r. 2155 „mixt”) | **diferit, ales așa** | sigur | Alt zgomot de rotunjire. Nu e o greșeală de rețetă, dar e motivul pentru care pierderile nu pot fi comparate pas cu pas cu Windows. Vezi K3 (NaN) și K7. |
| 23 | Scara pierderii | — (bf16 nu are nevoie) | `LOSS_SCALE_513 = 16384`, aleasă pentru 1 024 de simboluri pe lot (`train_step.rs:3909, 3913`); azi sunt 3 072 pe micro-lot, iar pe bucăți 6 × 128 = 768 de rânduri | **constantă legată de forma lotului** | probabil (runda 1, K7) | Mic: dY foarte mici se pierd în f16. Nu schimbă media. |

## Ce iese de aici

1. **O singură diferință de rețetă care contează:** tăierea normei (rândul 12, K1). Toate celelalte sunt la fel sau diferă cu
   mult sub zgomotul rotunjirii pe 8 biți (rândurile 9, 13, 21). Precizia (22) e diferită, dar așa a fost aleasă.
2. **Constante scrise de mână legate de numărul de micro-loturi sau de forma lotului** (cererea centrului):
   - `gpu_i14.rs:18160` și `18162`: `…, scale, 2)`. **Greșit** cu 4 micro-loturi, sigur.
   - `train_step.rs:3909`: `LOSS_SCALE_513` pentru 1 024 de simboluri. Efect mic, probabil.
   - `antrenare_ferestre.rs:87-90`: `if lot == 12 { (6, 2 * acc) }`. **Corect** azi: păstrează cele 24 de ferestre. Dar o rețetă
     Kronos cu alt lot (de exemplu 24 × 1) ar fi citită „așa cum e”. N-ar strica în tăcere: ar refuza la încărcare dacă nu încape. Doar de știut.
   - N-am găsit alte constante de acest fel pe drumul rețetei. Mesajele cu `acc_n == 2` (`gpu_i14.rs:17412`, `17793`) doar scriu în raport.
3. **K6 din runda 1 se închide:** forma ratei e a lui Kronos (rândul 7). Rămân doar cele două mărunțișuri despre ceas (rândurile 9–10).

## Propunerea (în cuvinte)
- OS: `acc_n` în loc de 2 pe rândurile 18160 și 18162, sau trecerea la Cyber-GPU `f4cc9ec` cu `clip_threshold`. Înainte de
  trimitere, o verificare: pragul din lista pasului = `MAX_NORM · S · acc_n`.
- Proba: testul T501 de la Cyber-GPU (SIMULARE, lista cu 2 taie la 0,5). Pe lista OS, după reparație, trebuie să dea `c = 1`
  pentru o normă a mediei între 0,5 și 1,0.
- Rândul 9 (rata luată cu un pas mai devreme) nu merită reparat. Ajunge o propoziție în raport.
