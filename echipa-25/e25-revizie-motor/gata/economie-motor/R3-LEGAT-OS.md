# R-3 legat în OS (P6-613) față de pazele mele, plus suma deplasărilor pe drumul nopții
e25-revizie-motor, sesiunea 28, 2026-12-25 ~08:45. **Doar citire de cod**, în cloud, fără placă; nimic rulat aici.
Cod citit: OS `main` @ `017a301b` (P6-613: `3c7a01ab`, `kernel/src/drivers/gpu_i14.rs`, `shell/ciclu.rs`, `docs/plans/P6-613.md`),
Cyber-GPU `g0-g2-fundatie` @ `d52979c` (cel legat de OS; `train_step.rs`, `mmu.rs`, `tools/nak/colsum_*.comp`).
Leagă: `R3-PAZE.md` (Z-5, Z-6), `R3-COD.md` (Z-7, Z-8), `BUGET-FATA-IN-FATA.md` §2 (cele trei paze), `RATA-PE-PAS.md` §2 (RP-1).
Rândurile de cod sunt la `017a301b`.

## 1. Pazele cerute: ce a intrat
| Paza | Ce face OS-ul acum | Sigur / probabil |
|---|---|---|
| Z-2 / pagina de pază | fereastra la `VA_BASE + VA_SIZE` = `0x1010_0000_0000` (r. 14927), adică imediat după tot ce împarte alocatorul (`mmu.rs` r. 41-42 și 292); înaintea pasului 1 fiecare pagină a ferestrei e căutată în tabelele plăcii și ale RAM-ului (`lookup` și `lookup_sys`, r. 19805-19810) | sigur |
| **Z-5** (fereastra peste `acc`) | **închisă**: fereastra nu mai e socotită din plan, deci `acc`, loturile A și orice mapare de după ea nu o pot primi (toate vin din alocator); exact varianta propusă | sigur |
| Z-1 / scoaterea hotărâtă de plan | `with_dead_zones_out` ultimul în `build` (r. 16068); `resident()` și `with_batch_slots` o refac cu aceeași pază (`train_step.rs` r. 2390-2392) | sigur |
| verificarea pe lista finală | `dead_zones::check` după toate rescrierile și după scoaterea copiilor de greutăți, pe zonele lanțurilor A0 … A(n−2), G și pe cele 5 tabele scrise o dată; un QMD care nu cade în nicio zonă = refuz (r. 19795-19840) | sigur |
| **Z-7** (`with_flash` / `with_recompute` desfac R-3) | `--pas-atentie-fa` refuzat cu cuvântul (r. 15957); `with_recompute` nu apare deloc în OS (o căutare) | sigur |
| **Z-8** (al doilea loc de lot peste fereastră) | fără obiect: fereastra nu mai e lipită de arenă | sigur |
| Z-6 (lovitura în fereastră arată ca „nu s-a terminat”) | **încă deschisă**: rândul de timeout nu spune că R-3 e pornit | probabil (o căutare) |
| RP-1 | cu `--rata-pe-pas`, rândul `rata pe pas (RP-1): … SHA-256 …` din pierderi + norme, apoi cu greutățile (r. 20825-20880) — cum l-am cerut | sigur |

Am urmărit toate QMD-urile lanțului cu adunarea pe 4 (copia `acc = g`, `adunare:acc`, copia pierderilor lotului A, `adunare:final`,
rotunjirile pe 8 biți din `q8_train::finish`, care scrie în aceeași zonă): toate cad în zonele date lui `check`. Deci nu văd un motiv
pentru care `check: DA` ar fi refuzat pe placă din socoteala zonelor (probabil: drumul acesta nu se poate rula în SIMULARE, cum spune planul).

## 2. Constatări noi
- **L-1. Pe o rulare reluată dintr-un punct, `dead_zones::check` nu rulează deloc, dar raportul spune că a rulat. Sigur (cod, citit de două ori).**
  - `dead_now = dead_on && k < (1 sau 2)` (r. 19531), iar `k` e numărul pasului **din toată rularea** (`prepare(st, k)` citește `data.get(k)`,
    pasul = k + 1, r. 18778-18781; bucla pornește de la `start = r.done`, r. 18363 și r. 20009). La o reluare din 88.000, k pornește de la 88.000.
  - Urmarea: nicio listă nu e verificată, iar rândul de la pornire (r. 16237) scrie oricum „lista finala verificata inaintea pasului 1
    (dead_zones::check)”. Singurul semn: lipsește rândul de la capăt `R-3: … check: … DA` (r. 21134, pus doar dacă `dead_seen` e setat la k = 0).
  - Azi nu se poate atinge pe noapte (vezi L-3); devine real când R-3 intră într-un rând lung cu `--punct-513` fără faza pe bucăți, care se reia.
  - **Propun:** `k < start + numărul de locuri` (ca la rândul „comenzile unui pas”, r. 20109, care folosește deja `k == start`), `dead_seen`
    pus la primul pas al rulării, și rândul de pornire să spună „va fi verificata”, nu „verificata”.
  - Aceeași formă, altă urmare (sigur): masca lui `--greutati-o-data` se ia doar la `k == 0` (r. 19762-19766). La o reluare cu cuvântul,
    primul pas iese „NU A RULAT: greutati o data: lipsesc semnele copiilor” — vizibil, nimic stricat, dar reluarea nu pornește. În `prepare`
    sunt 28 de locuri `k == 0`; n-am urmărit fiecare (probabil cele mai multe sunt doar rânduri de raport).
- **L-2. Cu `--doua-locuri` (rândul nopții îl are), a doua verificare vine după ce pasul 1 a plecat spre placă. Probabil.**
  Pasul următor se pregătește cât placa lucrează la cel de acum (r. 20140); verificarea locului 2 e la k = 1. Dacă ar refuza acolo, pasul 1
  a rulat deja, iar rândul spune „NU A RULAT, nimic trimis”. Nu se scrie nimic pe disc (eroarea iese înaintea oricărui punct), deci doar
  textul e greșit. Propun: textul „refuzat la pasul 2 (pasul 1 a rulat)” sau verificarea ambelor locuri înaintea pasului 1.
- **L-3. R-3 nu poate intra azi în rândul nopții. Sigur.** Rândul nopții (`ciclu-auto-20261225-0737.txt`, antetul) are `--faza-bucati`;
  OS-ul refuză cuvântul și în faza pe bucăți, și în faza a doua (`patch_k > 0 || after_k > 0`, r. 15959; `after_k` = 4 la schimbarea fazei,
  r. 15386). Cei −228 MiB se văd deci doar în proba Z / O cerută (rulare nouă de la pasul 0, unde `check` rulează). Pentru noapte trebuie
  întâi R-3 pe planurile de bucăți (Cyber-GPU).
- Mic (sigur, fără efect azi): `with_dead_zones_out` mută adresele presupunând `dlogits` înaintea lui `dwide` (`train_step.rs` r. 1938-1946),
  fără să verifice asta; `build_cap` le pune mereu în ordinea aceasta (`train_step.rs` r. 1841 și 1845). O verificare `dl < dw` ar închide-o.

## 3. Suma deplasărilor pe drumul nopții (la ipoteza centrului din C-210, nota 07:51)
Centrul bănuiește o depășire la suma pe coloane a deplasărilor. **Pe drumul nopții suma e toată pe 32 de biți. Sigur (două programe citite,
plus regula din `q8_train`):** cu `--pas-q8-cst` orice sumă trebuie să fie împărțită (`q8_train.rs` r. 1901-1950 refuză un `colsum` neîmpărțit),
deci merge `colsum_part.comp` (intrare și ieșire `float`, r. 13-14) și apoi `colsum_tab.comp` (`float s`, aceleași adunări ca `colsum`).
O sumă f32 de numere finite de mărimea gradienților (cel mai mare |g| din raport 1,3·10⁵ în unitățile lui S) nu poate trece de ~3,4·10³⁸.
Deci ±inf și NaN erau deja în dqkv; locul de pază e înaintea sumei (atenția înapoi, `NEFINIT-A.md` §3), nu la sumă. Asta corectează și
`NEFINIT-A.md` §2, unde citisem `colsum.comp`: pe noapte programul e `colsum_tab`, dar precizia e aceeași (f32), deci concluzia rămâne.
Proba (b) `--scara-513 8192` are deci rost: lovește exact locul rotunjirii la f16 (probabil).

## 4. Ce ar dovedi
- L-1: în SIMULARE, o rulare scurtă cu `--punct-513`, oprită și reluată, cu `--zone-comune --fara-zone-moarte`: azi lipsește rândul `R-3: … check`
  la reluare; după îndreptare apare (și refuzul din scenariul `-refuz` apare și la reluare).
- L-2: același scenariu `-refuz` cu `--doua-locuri` și o greșeală pusă doar în lista locului 2.
- La proba Z / O pe placă: rândul `R-3: -228,0 MiB …, check: N QMD …: DA` la capăt și liberul din rândul RP-1 cu ~228 MiB mai mare decât la Z fără cuvânt.
