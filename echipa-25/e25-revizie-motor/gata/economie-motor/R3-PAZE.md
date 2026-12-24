# R-3 al Cyber-GPU (`f2fb153`, `docs/C-210_R3_ZONE_MOARTE.md`) față de pazele Z-1 / Z-2

**e25-revizie-motor, sesiunea 19, 2026-12-24, 23:35–00:00 (ora României).** Doar citire, în cloud, fără placă. Codul R-3 nu e scris
încă (la `f2fb153` sunt doar planul și predicțiile T517). Citesc deci **planul** lor față de codul de azi pe care se va sprijini.
**Citit:** Cyber-GPU `f2fb153`: `docs/C-210_R3_ZONE_MOARTE.md`; `train_step.rs` r. 1060-1064 (`alloc`), 1806-1820 (ordinea zonelor), 2470-2472
(`bytes`); `grad_accum.rs` r. 55-80 (`Accum::new`); `v10_xent_o16.rs` r. 64-74 (`named_by`); `v10_head.rs` r. 95-196; `mm_tc_v10.rs`
r. 176-190; `tools/nak/out/xent*.sm86.txt`; testul `sim_c168_v10_f4e.rs`. OS `main` `49ad128`: `gpu_i14.rs` r. 4699, 14232-14255,
16120-16137, 16205-16225, 18140-18175, 22405-22440; `gpu_i11.rs` r. 143-145.
**Etichete:** sigur = drum urmărit de două ori (două locuri care spun același lucru). Probabil = citit o dată sau cod încă nescris.

## 1. Ce am verificat și ține
| Ce spune planul lor | Ce am găsit | |
|---|---|---|
| `xent` citește câmpul `dlogits` (cbuf 0x38 / 0x3c); `xent_o16`, `xent_r`, `xent_r3`, `xent_ko16` nu | numărate în listări: `xent` 2 (r. 248-249), `xent_h16` 2, `xent_k` 2; cele patru „tăcute” 0 | **sigur** (am numărat fiecare fișier) |
| copia f16 a capului nu stă în `dlogits` (deci `dlogits` chiar e mort) | `v10_head.rs` refuză copia peste `dlogits` („copia peste dlogits”, r. 137-138); cap-dW și cap-dX primesc `a = f16_base` (r. 156, 180) | **sigur** (plan + rescriere) |
| `xent_h16` și `xent_k` rămân în afara listei „tăcute” | corect: amândouă scriu `dlogits` f32; un rând de fază pe bucăți fără rescrierea ko16 ar rula `xent_k` → refuzat de `check` | sigur |
| mutarea adreselor nu atinge punctele de control | semnătura (`ckpt_513_signature` r. 22440 și toate adăugirile r. 18148-18175) n-are nimic despre arenă; punctul ține greutățile, m și v ca numere, nu ca adrese | **sigur**: un punct scris fără R-3 se reia cu R-3 și invers (întrebarea „cine a scris punctul și ce cere cel care îl citește”: aici nu cere nimic nou) |
| la forma nopții nu se scrie peste capătul unei zone (deci zonele moarte nu ascund o depășire) | înmulțirile v10 cer m, n, k multipli de bloc (`fits_layout`); 3.072, 768, 16.384 sunt; `alloc` lasă 256 B gol după fiecare zonă | probabil fără risc (n-am citit toate programele vechi) |

## 2. Două goluri în paze, înainte de cod
- **Z-5. Fereastra poate cădea peste `acc`, și verificarea propusă n-ar vedea. Sigur pentru așezare; probabil pentru verificare (încă nescrisă).**
  - `acc` (4 × numărul de greutăți, câteva sute de MiB) stă **imediat după arena planului**: `Accum::new` îl pune la `base + bytes()`
    (`grad_accum.rs` r. 62). Zonele loturilor A ale adunării vin după `acc` (OS r. 16132-16135 și 16217-16220). Sigur: două locuri.
  - `bytes()` al planului **nu cuprinde `acc`** (r. 2470-2471). Deci refuzul „fereastra peste arenă” din R3-4 se uită doar la plan.
  - Cu R-3, planul se micșorează cu 228 MiB, iar `acc` coboară exact în locul eliberat. O fereastră socotită „după arena veche”, sau
    lăsată în urma arenei, ar cădea **în `acc`**: are pagini, deci paza Z-2 dispare în tăcere. Iar un rând cu eroarea veche ar scrie
    192 MiB peste gradienții adunați.
  - Verificarea pe lista finală nu salvează neapărat situația. `named_by` (`v10_xent_o16.rs` r. 64-74) caută **cuvinte-adresă care cad
    în fereastră**. Optimizatorul și adunarea numesc `acc` doar prin începutul lui și o lungime (lucrează pe tot șirul). O zonă care
    începe **înaintea** ferestrei și o acoperă nu e găsită. Dacă `dead_zones::check` folosește aceeași regulă, nu vede suprapunerea.
  - **Propun:** fereastra se ia din împărțitorul de adrese al plăcii (cel din `alloc_mapped`, fără maparea paginilor), nu socotită din plan.
    Așa, nicio mapare de mai târziu din aceeași pornire nu o poate primi. OS-ul nu demapează nimic într-o pornire (r. 4699). Plus o
    verificare pe **intervale**: fereastra nu atinge `varena` întreagă (plan + `acc` + loturile A), programele, zona de comenzi și paginile
    stării în RAM. Și un rând în raport: `fereastra de paza … : in afara oricarei zone mapate: DA`.
  - **Proba (pe procesor):** R3-4 cu un caz în plus: fereastra pusă la `base + bytes()` al planului R-3, cu adunarea pe 4. Trebuie refuzată.
- **Z-6. Lovitura în fereastră se vede, dar nu cu numele ei. Probabil.**
  - În OS n-am găsit nicio citire a greșelilor de pagină ale plăcii (o căutare în `gpu_*.rs`). O scriere în fereastra fără pagini ar
    apărea probabil ca o lansare care nu se termină: `GpuError::Timeout`, rândul „… nu s-a terminat”. Nu ca „scriere în zona de pază”.
  - Asta e tot o eroare vizibilă (nimic stricat în tăcere). Pasul nu se încheie, deci nici punctul de control nu se scrie. Doar că cine
    citește raportul nu știe de ce s-a oprit.
  - **Propun:** când R-3 e pornit și un pas se oprește cu timeout, raportul să adauge „R-3 pornit: o scriere în fereastra de pază arată
    tot așa”. Iar `check` să ruleze înaintea pasului 1, ca refuzul să vină înaintea plăcii, nu prin ea.

## 3. Două lucruri mici la planul lor
- **Lansarea „tăcută” se recunoaște după adresa programului din comandă, nu după eticheta `eroarea`.** Eticheta e aceeași la `xent` și la
  `xent_o16`. Planul nu spune după ce se recunoaște. Dacă după etichetă, un rând cu `xent` vechi ar trece de paza statică (rămâne doar Z-6).
  Probabil, codul nu e scris.
- **O probă de conținut, lângă inventarul de adrese (R3-9 propus).** „`dlogits` nescris” se sprijină pe cine numește adresa (T347) și pe o
  singură lansare umplută cu un tipar (`sim_c168_v10_f4e.rs`, E2). Propun pe arena veche, în SIMULARE: `dlogits` și `dwide` umplute cu un
  tipar, un **pas întreg** al listei nopții la forma mini (adunare pe 4), apoi tiparul neatins la octet. Așa se dovedește direct că nimic nu
  scrie acolo, nici printr-o depășire. Ieftin; nu schimbă nimic din R-3.

## 4. Predicția mea pentru proba R3a pe placă (doar `dlogits` + `dwide`, ca la ei), scrisă acum, înaintea oricărui cod
- pierderile și normele la bit față de rândul fără R-3: 90 %;
- liberul plăcii crește cu +226…+230 MiB: 85 %;
- pasul ±1 %: 90 %;
- dacă fereastra se ia din împărțitorul de adrese (Z-5): niciun refuz al lui `check` pe rândul nopții: 85 %.
Pragurile nu le schimb după cifre. Cea pentru R-3 întreg (+380…+395 MiB) rămâne cea din `BUGET-FATA-IN-FATA.md` §2.

## 5. Pe scurt, pentru centru (→ cyber-gpu, cyber-universe)
Planul R-3 al Cyber-GPU a luat toate cele trei paze ale mele și le-am găsit bune în cod (listările, copia capului, punctele de control).
Rămâne **Z-5**: fereastra trebuie luată din împărțitorul de adrese și verificată pe intervale față de tot ce e mapat (`acc` stă imediat după
arenă și coboară în locul eliberat). Plus Z-6 (rândul din raport la timeout), recunoașterea după programul din comandă și proba de tipar R3-9.
