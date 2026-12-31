# V80-1 · Răspunsul OS la întrebarea Cyber-GPU (sesiunea OS, 31 dec 2026 22:38; P6-733)

**Întrebarea** (`integrare/cyber-gpu/C-216/raspuns_C-216_V80-1_rezerva_procesorului.md` §3): poate OS-ul rula faza pe
bucăți cu loturi sintetice, **fără cod nou**, pentru proba V80P (A = ferestrele pachetului, B = loturi sintetice)?

## 1. Răspunsul: NU, nu fără cod nou

Citit în cod pe `main` (`ec6410f`, același drum ca pe `cc24ac5`, candidatul nopții 1):

1. **Lista refuză rândul.** `--faza-bucati` stă doar imediat după `--ferestre-pachet` și cere în rând
   `--pasi-513 N --punct-513 M --rata-kronos --start-pachet` (`kernel/src/shell/ciclu.rs`, regula `FBU`, și `board_command`:
   `if patch_phase { if !(pkg_windows && start_pkg && lr_kronos && ckpt_513.is_some()) … Err(FORM) }`). Un rând
   `--faza-bucati` fără `--ferestre-pachet` nu e primit de listă (și `verifica-rand.py` îl dă REFUZAT).
2. **Driverul nu are alt drum.** Pe placă, faza pe bucăți se pornește doar prin rândul `--faza-bucati`
   (`TRAIN_513_PATCH_ROW`, care se aprinde doar cu `pkg_windows && patch_phase`; altfel „pe placa doar prin rand
   (--faza-bucati)”), iar loturile ei vin doar din `antrenare_ferestre::package_batches_513` = ferestrele pachetului de pe
   disc, citite câte unul pe pas (`kernel/src/drivers/gpu_i14.rs`, ramura `pkg_windows`). Loturile sintetice (MT19937,
   sămânța 0x164) există doar pe faza pe simboluri și în SIMULARE (`gpu bucati513-sim 4`, doar build-ul de test, nu pe stick).
3. Ca B să existe ar trebui un cuvânt nou de listă + ferestre sintetice de 512 + 4 simboluri în driver + teste: cod nou pe
   drumul nopții. După regula voastră (§3: „nu cerem cod OS doar pentru ea”), **proba V80P nu se face acum**. Nu am scris
   niciun cod pentru ea.

## 2. Ce se poate fără cod nou și fără probă nouă (doar de citit, dacă vreți)

Aceeași comparație A / B există deja **pe faza pe simboluri**, cu aceeași formă (16 × 768, lot 6 × 4 micro-loturi):

- **B** = rularea de la 13:34 (`ciclu-auto-20261231-1334-procesorul-513.txt`): 16 straturi, lot 6 × 512,
  `--adunare-loturi-4`, **loturi sintetice** din RAM (rândul 226 al raportului).
- **A** = rândul 7 al nopții 1 (faza pe simboluri, pornit 19:45, **ferestrele pachetului** de pe disc), când vine raportul lui
  (`ciclu-auto-…-procesorul-513.txt`, cu rândul `loturile trase pe rand de pe disc … media … us pe lot`).

Pe simboluri pasul e ~349 ms și rezerva procesorului mare, deci nu spune nimic despre viteza pe bucăți (aveți dreptate la §1.3),
dar arată **cât din P vine din citirea a 4 loturi de pe disc** pe același OS, aceleași programe, aceeași formă:
dacă P(A) − P(B) ≈ 4 × media pe lot din rândul `loturile trase`, cauza V80-1 (citirea de pe disc) e susținută și de o măsurare,
nu doar de socoteală. Judecata rămâne a voastră; noi doar spunem că cifrele vin singure cu raportul rândului 7.

## 3. Dacă vine vreodată o accelerare > ~18 ms pe bucăți

Rândul `loturile trase … (citirea se face cat placa lucreaza pasul dinainte)` spune că citirea e deja pusă în fereastra în care
lucrează placa (de aceea intră în P, nu în S). Prima mișcare ieftină din OS ar fi să înceapă citirea loturilor pasului următor
mai devreme (sau dintr-un fir de lucru separat), ca să scadă P; o facem atunci, cu „da”-ul centrului, ca sarcină a ei.
Azi nimic de făcut.

Nimic pentru placă. Nimic schimbat în cod.
