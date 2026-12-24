# Codul R-3 al Cyber-GPU (`d52979c`) față de pazele mele (Z-5, Z-6, recunoașterea „tăcutei”, R3-9)

**e25-revizie-motor, sesiunea 20, 2026-12-25, 00:33–01:00 (ora României).** Cloud, fără placă. Citire de cod + o probă a mea în
SIMULARE pe procesor (forma MINI a testului lor). Predicția probei, scrisă înainte: `PREDICTIE-R3COD.md`. Codul probei: `proba_z5.rs`
(se lipește la capătul lui `sim_c210_m2_p_comun.rs` și se rulează local; nu e trimis în depozitul lor, l-am scos după rulare).
**Citit:** Cyber-GPU `d52979c`: `src/dead_zones.rs` (tot), `src/train_step.rs` r. 948-975 (`DeadZones`), 1574-1610 (`with_recompute`),
1618-1650 (`with_flash`), 1890-1905 (`build_cap`, `dead: None`), 1908-2022 (`with_dead_zones_out`), 2349-2394 (`resident`), 2481-2510
(`with_batch_slots`), 2622-2624 (`bytes`); `src/grad_accum.rs` r. 55-80; `tests/calc_c210_r3_zone_moarte.rs` r. 1-60, 60-170, 425-460;
`tests/sim_c210_m2_p_comun.rs` (T517c); `integration/cyber-universe/C-210_R3_zone_moarte.md`. OS `main` `49ad128`: `gpu_i14.rs`
r. 16070-16095, 22398 (încă fără R-3 legat).

## 1. Ce au luat din pazele mele și ține în cod
| Paza | În cod | |
|---|---|---|
| Z-2: fereastra fără pagini | doar ca cerință pentru OS (nota, punctul 2); biblioteca nu mapează nimic | corect așa |
| Z-2: verificarea pe lista finală | `dead_zones::check` (`dead_zones.rs` r. 88-161), cerută înaintea pasului 1 | **sigur** |
| „tăcuta” recunoscută după **programul** din comandă, nu după etichetă (§3 al meu) | `prog` citit din QMD (r. 113-114), comparat cu adresele date în `quiet` (r. 124) | **sigur** (închis) |
| eroarea veche `xent` scrie 192 MiB în fereastră | refuzată de `check` oriunde ar sta fereastra (0x38 al unei lansări netăcute → `Qmd`, R3-8) | **sigur**: partea aceasta din Z-5 e închisă |
| Z-6: refuzul înaintea plăcii, nu prin ea | `check` rulează pe gazdă, înaintea pasului 1 (nota, punctul 4) | sigur (rămâne rândul de timeout, §4) |

## 2. Z-5 rămâne deschis în cod: o fereastră pusă în `acc` e primită și nu e văzută. Sigur la MINI, probabil la forma nopții
- `with_dead_zones_out` refuză fereastra doar dacă atinge `[base, base + bytes())` (`train_step.rs` r. 2008-2012). `acc` stă la
  `base + bytes()` (`grad_accum.rs` r. 62), deci **nu e în socoteală**. Două locuri, plus proba: **sigur**.
- Proba (`z5_guard_window_and_acc`, MINI, n = 4, rezultatele față de predicție):

| Caz | Rezultat | Predicția | |
|---|---|---|---|
| A: fereastra la începutul lui `acc` | **PRIMITĂ** de `with_dead_zones_out` | primită, 97 % | împlinită |
| A: `check` | refuzată (micro-loturile 1-3 numesc începutul lui `acc`; micro-lotul 0 nu-l numește deloc) | refuz, 90 % | împlinită |
| B: fereastra la capătul arenei VECHI (= în `acc`) | **PRIMITĂ**; niciun cuvânt trimis nu cade în ea (pentru `acc`) | primită 97 %, `check` trece 60 % | împlinite |
| C: cuvintele trimise care cad în `acc`, pe toate 4 listele | **o singură adresă: începutul lui `acc`** (QMD 100, cbuf + 40 / + 56); golul = tot `acc` (4.802.816 o.), fereastra 4.260.352 o. | golul > fereastra, 60 % | împlinită |

- Ce înseamnă: adunarea și optimizatorul numesc `acc` doar prin început + lungime. O fereastră care începe **oriunde după primul octet al
  lui `acc`** trece și de `with_dead_zones_out`, și de `check`. Pe placă ar avea paginile lui `acc`, deci **paza nu mai păzește** (o scriere
  greșită în `dlogits` / `dwide` ar ajunge peste gradienții adunați, fără eroare). Singură, asta nu strică nimic: pe lanțul nopții nimeni
  nu scrie acolo (T515, R3-5). E paza care dispare în tăcere, nu antrenarea.
- **Cazul real care o face:** OS-ul socotește fereastra „după arenă” din planul de dinainte de R-3 (cazul B) sau lipită de arenă. Nota lor
  cere „departe de arenă și de toate zonele de după ea”, dar codul nu o verifică.
- **Propun (mic, în bibliotecă):** `check` (sau o funcție lângă el) primește lista intervalelor mapate de OS (arena, `acc`, loturile A,
  zonele `-wq` / `-wqa` / `-cst` / `-pmax`, zona de comenzi, programele, starea în RAM) și refuză o fereastră care atinge vreunul, cu rândul
  `R-3 REFUZAT: fereastra atinge <zona>`. **În OS:** fereastra luată din împărțitorul de adrese (rezervată, nemapată), ca în R3-PAZE §2.
- **Proba care o dovedește (procesor):** cazul B de mai sus, cu lista intervalelor: trebuie refuzat. T517 de azi nu l-ar prinde.

## 3. Două goluri noi: un `with_*` pus DUPĂ R-3 o desface sau o ocolește
- **Z-7. `with_recompute` și `with_flash` desfac R-3 fără niciun cuvânt. Sigur** (cod: `build_cap` pune `dead: None`, r. 1903; cele două
  copiază opțiunile, nu și `dead`, r. 1594-1604 și 1640-1650; proba: `with_recompute` după R-3 dă `Ok`, `dead_zones() = None`).
  Arena revine la mărimea veche, iar `dlogits` / `dwide` iar în ea. Efect: se pierd cei 228 MiB (sau, dacă OS-ul face
  `dead_zones().unwrap()` cum scrie nota, oprire vizibilă). Nu strică numere. **Pe drumul nopții, probabil fără efect:** recalcularea e doar
  pe planuri de simboluri, iar FlashAttention e un cuvânt separat. Dar în OS ordinea e: `build` → `resident` → `batch_slots_513` → `with_flash`
  (`gpu_i14.rs` r. 16084-16091). **Propun:** ca la `resident()` (r. 2390), cele două refac R-3 cu aceeași pază; sau R-3 se leagă în OS
  **ultimul**, după `with_flash`.
- **Z-8. `with_batch_slots` (și `_patches`) după R-3 lungesc arena fără să se uite la fereastră. Sigur la cod, probabil la efect.**
  Al doilea loc de lot se ia de la `self.end` (r. 2493-2507), fără nicio verificare față de `dead`. O fereastră lipită de capătul arenei
  (aliniată doar la 256 o.) ar fi acoperită de al doilea loc. În proba mea, cu alinierea la 2 MiB din nota lor, nu s-au atins (al doilea loc
  e mic), deci azi e o problemă doar dacă fereastra e lipită. **Propun:** aceeași refacere ca la Z-7, sau R-3 ultimul.

## 4. Ce rămâne neschimbat din R3-PAZE
- **Z-6** (o lovitură în fereastră se vede ca lansare care nu se termină, nu cu numele ei): încă de pus în rândul de timeout din OS. Probabil.
- **R3-9** (proba de tipar: `dlogits` și `dwide` umplute cu un tipar, un pas întreg cu adunarea pe 4, tiparul neatins): nefăcută la ei.
  T517c rulează la bit, dar în harnașamentul MINI (eroarea veche) fereastra are pagini și e scrisă, deci nu dovedește „nimic nu scrie acolo”.
- **Lista verificată:** T517a rulează `check` pe lista fără adunare (`plan.step_mixed`, r. 62), T517c pe micro-lotul 0 al harnașamentului.
  Lista nopții cu adunarea pe 4 și eroarea tăcută (cu optimizatorul, în micro-lotul 3) n-a trecut prin `check`. **Propun:** T517 să verifice
  și cele 4 liste ale formei nopții, cum cere nota lor OS-ului. Probabil trec (adunarea nu numește nimic nou în fereastră), dar nu e probat.

## 5. Pe scurt, pentru centru (→ cyber-gpu, cyber-universe)
Codul R-3 a închis recunoașterea „tăcutei” după program și scrierea erorii vechi peste `acc` (refuzată oriunde). Rămâne **Z-5**: o fereastră
pusă în `acc` trece de ambele paze (probat pe procesor: `acc` e numit doar prin început), deci intervalele mapate trebuie verificate.
Nou: **Z-7** (`with_recompute` / `with_flash` desfac R-3 fără cuvânt, sigur) și **Z-8** (al doilea loc de lot poate acoperi fereastra);
amândouă se închid dacă OS-ul leagă R-3 **ultimul** în lanțul `with_*` sau dacă biblioteca reface R-3 ca la `resident()`. Niciunul nu
schimbă numerele pe drumul nopții; predicția mea pentru proba R3a (R3-PAZE §4) rămâne aceeași.
