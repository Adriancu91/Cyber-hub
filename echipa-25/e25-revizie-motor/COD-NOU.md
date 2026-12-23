# Pasul 6 — Codul nou de azi: starea AdamW în RAM (M-1) și mărirea 12 → 16 straturi (G-1)

**e25-revizie-motor · 23 dec 2026, runda a doua · doar citire de cod.** Am pus aceleași întrebări ca la pasul 2: unde s-ar strica
învățarea fără nicio eroare vizibilă.
- **Cyber-GPU** `g0-g2-fundatie` la `58ba2a9`: `1599999` (M-1), `c48bad0` (G-1 `grow`), `6fd4dce` (`judge_grow_probe`), `f4cc9ec` (K1/K4).
- **OS** `main` la `6a08c8b`: M-1 e legat **doar în probă** (`state_ram_probe`, `gpu_i14.rs:4143-4900`). G-1 nu e încă în OS:
  nu există niciun apel `grow`.
- **Kronos**, ca reper: `unelte/creste_model.py` (mărirea S77a, făcută la Kronos în PyTorch).
- „Sigur” = urmărit de două ori; „probabil” = citit o dată. CALCUL = socoteala noastră, nemăsurată.

## N1 — SIGUR (diferență de rețetă), efect CALCUL: după mărire, straturile noi nu au corecția AdamW

- **Ce spune nota de legare:** `integration/cyber-universe/C-210_G1_marirea.md:13` (Cyber-GPU): „`grow` pe greutăți și pe m, v;
  **contorul de pași AdamW se păstrează**”. Straturile noi primesc m = v = 0 (`NewLayer::Zeros`, `model_mare.rs:469-520`).
- **Ce face Kronos la aceeași mărire:** `creste_model.py:15` și `:99`: AdamW **gol**, `pasi_total = 0`, iar încălzirea ratei
  pornește din nou. Pe placă, AdamW are un singur contor `t` pentru tot tamponul (`opt_step`, un singur șir de scalari pe pas).
  Așa că, dacă `t` continuă, straturile noi pornesc cu m = v = 0, dar fără corecția (1 − βᵗ) ≈ 1.
- **Ce se poate întâmpla (CALCUL, pentru un gradient constant):** pasul real al unui parametru nou, față de cel corect
  (AdamW proaspăt), e (1 − 0,9ᵏ) / √(1 − 0,999ᵏ) după k pași de la mărire: **3,2× la k = 1, 6,5× la k = 10, 3,2× la k = 100,
  1,3× la k = 1 000**. Dacă și rata merge mai departe pe palier, fără o nouă încălzire, ieșirile straturilor noi, pornite de la zero, primesc pași
  de câteva ori mai mari exact la început. Urmarea poate fi un vârf al pierderii sau straturi noi „arse” devreme. Nimic nu dă eroare.
  Proba G-1a (examene fără niciun pas) nu poate vedea așa ceva. DP-3 (media pașilor 151–200 față de 1–50) poate trece chiar și așa.
- **Propunerea:** la mărire, ca Kronos: m = v = 0 **peste tot**, `t` de la 1 și ceasul ratei de la 0 (cu încălzirea). Altfel,
  dacă se vrea păstrată starea straturilor vechi, e nevoie de un contor pe bucăți (de exemplu `t` separat pentru bucățile noi din
  `adam_ram::chunks`, la `opt_launches` pe bucăți). Asta e cod nou, deci decizia e a centrului. Proba de SIMULARE: modelul mini 2 → 4, 20 de pași după
  mărire. Raportul |Δw| straturi noi / |Δw| la un AdamW proaspăt trebuie să fie ≈ 1. Predicția noastră pe nota de azi: ~3–6.

## N2 — SIGUR: proba M-1 nu rulează pasul de antrenare de azi (scara și tăierea diferă)

- `gpu_i14.rs:4473`: `let s = ts::LOSS_SCALE;` = **1 024** pentru toate formele, și la 12 × 768 și 26 × 768. Antrenarea de azi
  folosește `LOSS_SCALE_513` = 16 384 (`gpu_i14.rs:15553` → `train_step.rs:3909`). Rata probei e fixă, 5e-5 (`gpu_i14.rs:4260`), nu ceasul.
- Tăierea: proba trece prin `micro_mixed_shared` / `micro_mixed_shared_ram` → `step_mixed_accum…(…, self.n)`, deci **1,0 corect**
  (`train_step.rs:4328` la `58ba2a9`). Antrenarea are încă pragul 0,5 (K1, `gpu_i14.rs:18162`).
- **Ce se poate întâmpla:** M-1a („aceiași biți”: placa, V, MV) și M-1b (viteza relativă) rămân valabile, pentru că toate cele trei forme
  au aceeași scară. Dar (a) la S = 1 024 cu 3 072 de simboluri pe micro-lot, d(logits) ≈ S/(V·N) ≈ 2·10⁻⁵ e sub cel mai mic număr
  f16 normal (6·10⁻⁵). Capul învață deci mai prost în probă decât în antrenare (probabil), iar M-1c („pierderea scade”) e mai slab
  decât pare. (b) Când V va fi legată în antrenarea lungă prin `micro_mixed_shared_ram`, tăierea se va schimba **singură** de la 0,5 la 1,0.
  O comparație „cu V / fără V” pe drumul vechi ar pune pe seama lui V o diferență care vine de la K1.
- **Propunerea:** în probă, `loss_scale_for(vocab, bsz·tl)` (sau `LOSS_SCALE_513`) la formele mari. Iar K1 reparat **înainte**
  de orice comparație cu V în antrenarea lungă.

## N3 — PROBABIL (de păzit): ordinea „calcul → copia în jos” a lui v se sprijină pe WFI, nu pe o așteptare

- `adam_ram.rs:436-470` (`encode_step_v`): pentru fiecare bucată, v urcă, iar canalul **așteaptă** înregistrarea (`acquire_geq`).
  Apoi lansarea și ștampila ei cu WFI, apoi v coboară. Pentru copia în jos nu există o așteptare explicită pe ștampilă. Doc-ul
  modulului o scrie el însuși **DEDUS** (`adam_ram.rs:18-20`). Copiile sunt „nepipelinate” (`pipelined = false`, `ram_vram.rs:182-188`),
  deci urcarea bucății k+1 în același loc nu începe înainte să se termine coborârea bucății k. Asta e în regulă.
- **Ce se poate întâmpla:** dacă WFI-ul nu acoperă motorul de copiere, v-ul unei bucăți coboară pe jumătate vechi. Pierderea se
  vede abia peste mulți pași, ca o deriva. În probă se vede (M-1a compară v la bit), dar într-o rulare lungă nu ar mai compara nimeni.
- **Propunerea:** un `acquire_geq` pe ștampila lansării înaintea copiei în jos (câteva cuvinte pe bucată). Sau, la rularea
  lungă, o verificare la fiecare N pași: suma v din RAM față de o copie de control.

## N4 — PROBABIL: punctul de control cu v (sau m, v) în RAM

- Azi, punctul de control citește m, v din arenă (`gpu_i14.rs`, drumul K2). Cu forma V, v stă în RAM (`RamV.v`), iar locul
  `plan.v` din arenă nu mai e folosit. Legarea în antrenarea lungă nu e făcută încă. Dacă punctul de control citește tot
  `plan.v`, va salva zerouri sau gunoi. La reluare, AdamW ar porni cu v = 0 și t mare (aceeași problemă ca la N1, pe tot modelul).
- **Propunerea:** semnătura punctului să conțină forma (placa / V / MV), iar citirea lui v să meargă după formă. Proba: o reluare
  la pasul 50 dintr-o rulare V trebuie să dea aceiași biți ca rularea neîntreruptă.

## Ce am verificat și e în regulă (pe scurt)

- **M-1, bucățile** (`adam_ram.rs:59-94`): tabelele, cele 12 straturi, LayerNorm-ul final acoperă tot tamponul, cap la cap,
  fiecare pe 16 octeți. `opt_step` lucrează element cu element, iar scalarii și factorul de tăiere sunt aceiași pentru toate
  bucățile (`..*a`). Sigur.
- **M-1, copia `acc = g`:** proba din OS o face după micro-lotul 0 (`gpu_i14.rs:4826-4830`, `first_copy`). K4 nu lovește aici.
  La Cyber-GPU e acum și lipită de listă (`micro_mixed_shared_all`, `f4cc9ec`). Sigur.
- **M-1, forme suprapuse:** `RamV::new` refuză m, v și locul de pe placă suprapuse (`adam_ram.rs:330-345`). Sigur.
- **G-1, ce se zerourește:** indicii 4, 5, 10, 11 din cei 12 tensori ai stratului = `out_proj.weight`, `out_proj.bias`, `mlp.2.weight`,
  `mlp.2.bias`. Ordinea PyTorch `named_parameters` a blocului e ln1, `in_proj_weight`, `in_proj_bias`, `out_proj`, ln2, mlp.0, mlp.2
  (`model_gpt.py:72-79`). E exact lista `NULE` a lui Kronos (`creste_model.py:42`). Sigur.
- **G-1, unde intră straturile noi:** „printre”, 12 → 16 = după straturile 2, 5, 8, 11 (`model_mare.rs`, `grow_map`). E exact
  `planul(12, 16)` al lui Kronos (`creste_model.py:57-67`: ⌊(j+1)·4/12⌋ − ⌊j·4/12⌋ = 1 la j = 2, 5, 8, 11). Sigur.
- **G-1, restul:** înglobările, LayerNorm-ul final și capul legat rămân neschimbate. Copia stratului de dedesubt include și ln1/ln2.
  Ca la Kronos.
- **G-1 și K1:** la forma 3 × 8 (`judge_grow_probe`, DP), același rând `gpu_i14.rs:18162` ar tăia la 2/8 = 0,25, dacă se
  leagă pe drumul de azi (probabil). DP-1 compară pierderile pasului 1, dinaintea oricărei actualizări, deci nu e atins.
  Comparația brațelor A/B (6 × 4 cu 3 × 8) ar fi însă atinsă. La fel ca în `MEMORIA.md` §3.
