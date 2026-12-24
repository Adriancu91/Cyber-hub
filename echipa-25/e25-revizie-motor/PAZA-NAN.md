# PAZA-NAN — ce paze se pot pune împotriva unui pas cu număr nefinit, ce schimbă fiecare, cât costă

Nota centrului 24 dec 16:22 (2) și 16:26. Sesiunea 12, 24 dec 16:33–16:50, cloud, **fără placă**: doar citire de cod și de rapoarte.
Pentru Kronos (regula A / B) și pentru sesiunea OS. Completează, nu repetă, nota Cyber-GPU `docs/C-210_NAN_A2.md` (`bed4c46`, `741c90a`:
`nefinit::locate` și `opt_split` / `ScaleGuard`, oprite implicit). Cod citit: Cyber-GPU `g0-g2-fundatie` @ `741c90a`, OS `main` @ `8b2923cc`.

## 0. Ce știm sigur (din rapoarte și din cod)
- **Căderea e deterministă** (sigur, MĂSURAT): reluarea din 88.000 (`ciclu-auto-20261224-1624.txt`) dă aceleași 913 rânduri `pas-lung`
  ca prima rulare (`…-1526.txt`), la octet, inclusiv cele 23 refăcute (88.100…90.289), și același NaN la pasul 90.290 cu pierderea 2,7153902
  (r. 1243). O reluare fără nicio schimbare cade mereu acolo. Asta e și un avantaj: **orice probă de diagnostic se poate repeta exact.**
- **Norma nu poate da singură NaN** (sigur, aritmetică): Σg² pe 98 M de valori cu scara S·n = 65.536 e ~(0,45 × 65.536)² ≈ 9·10⁸, departe
  de limita f32 (3,4·10³⁸). Deci în `g` (sau `acc`) există deja un NaN / infinit; nu vine din calculul normei.
- **Când procesorul vede NaN-ul, pasul s-a făcut deja pe placă** (sigur): `opt_step` e în aceeași listă cu drumul înapoi. `gnorm.comp:60-62`
  face `coef = max_norm / (nrm + 1e-6)` și `coef >= 1.0 ? 1.0 : coef`: la nrm = NaN, coef = NaN (comparația e falsă), iar `opt_step.comp:95`
  înmulțește **tot** gradientul cu el → w, m, v devin NaN în VRAM pe tot modelul. OS-ul se oprește și nu scrie punct, deci discul e curat;
  dar orice pază care vrea să „treacă mai departe” trebuie să oprească `opt_step` **înainte** (de aceea `opt_split` la Cyber-GPU).
- **S e fix, același pentru orice formă** (sigur): OS `gpu_i14.rs:16034` `let scale = ts::LOSS_SCALE_513;` (16.384), și la 12 × 768 și la
  16 × 768, la 6 × 4 și la 3 × 8. Funcția `loss_scale_for` (Cyber-GPU `train_step.rs:3914-3918`) există, dar OS-ul n-o folosește.
- **Kronos în Windows nu are scară deloc** (sigur, `PARITATE.md` r. 22-23): autocast bf16, care are plaja lui f32. La el depășirea asta
  nu există. Deci orice pază schimbă ceva față de un drum care la Kronos nu are nevoie de pază; întrebarea e doar cât de puțin.

## 1. Două lucruri noi din cod, importante pentru paze
**1a. Rotunjirea pe 8 biți ascunde un infinit** (sigur pentru scară, urmărit de două ori + emulat pe procesor; probabil pentru ce iese).
`q8_div.glsl:6-7, 9-25, 33-36`: pentru m = +∞ exponentul e 128, `q8_pow2(-128)` = `uint(-1) << 23` = biții lui **−∞**; apoi
`an = ∞ · (−∞) = −∞`, restul `fma(-bn, q0, an) = ∞ − ∞ = NaN`, deci `q8_div(∞, 127)` = NaN, iar `q8_scale` (`s > 0.0 ? s : 1.0`) întoarce
**1,0**. La fel pentru un maxim NaN (probabil rar: maximul pe placă ocolește de obicei NaN-urile). Emularea formulei în f32 pe procesor dă exact asta
(3 → 0,0236; 65.504 → 515,78; ∞ → **1,0**; NaN → 1,0). Rândul se rotunjește atunci cu scara 1: valorile mici devin 0, cele mari ±127, iar
elementul infinit trece prin `clamp(roundEven(NaN))` (rezultat nedefinit în GLSL; pe placă probabil −127 sau 0). **Iese un număr, nu NaN.**
Consecință: o depășire care ajunge doar într-o intrare pe 8 biți devine un gradient greșit, dar finit, și nicio pază pe normă n-o vede.
E K3 din `CORECTITUDINE.md`, acum cu drumul exact. Probabil rar: gradientul pe calea reziduală (f32) duce de obicei infinitul mai departe
până în `g`, deci depășirea se vede oricum; NaN-ul lui A2 a venit probabil pe o cale fără 8 biți (cap, atenție, norme — f16).
**1b. Pragul tăierii depinde de S** (sigur): `grad_accum.rs:375-376` cere ca pragul din lista lui `gnorm` să fie `MAX_NORM × S × n`
(`clip_threshold`, r. 489-490), iar 1/(S·n) stă separat la `res + 16` / `res + 20` (`train_step.rs:3920-3923`). O pază care schimbă S
trebuie să schimbe **ambele**. Dacă se schimbă doar una, tăierea devine în tăcere de 2 ori prea strânsă sau prea largă (pierderea scade
oricum). Cyber-GPU spune „listele următoare cu S nou” — corect dacă listele se refac întregi; de păzit la legarea în OS.

## 2. Pazele posibile, una lângă alta
„Pasul de azi” = același calcul, bit cu bit, ca în nopțile 1 și A2. „Kronos” = ce ar face rețeta lui (bf16, fără scară).

| # | Paza | Ce schimbă în matematica pasului | Față de Kronos (regula A / B) | Viteza | Codul | Sigur / probabil |
|---|---|---|---|---|---|---|
| **P0** | **Lotul sărit, de mână**: reluarea din 88.000 cu o opțiune nouă de listă „sari pasul 90.290” (cele 24 de ferestre se consumă, nicio actualizare) | pașii 1…90.289 **identici** cu azi (determinist); un singur pas lipsă; restul nopții = motorul de azi | o actualizare lipsă din ~117.000 (24 de ferestre din ~2,8 M): efect neglijabil, dar e o abatere scrisă, nu o rotunjire | 0 | mic, doar în OS (cititorul de ferestre sare 24 de poziții; contorul `t` al lui AdamW: la pasul 90.000, 1 − 0,999ᵗ = 1 la 39 de zecimale, deci nu contează dacă sare sau nu) | sigur că refacerea până la 90.289 e aceeași; probabil că nu mai cade (altă cădere ar cere iar o reluare de mână) |
| **P1** | **Pas sărit automat** (`opt_split` la Cyber-GPU): procesorul citește norma înainte de `opt_step`; dacă nu e număr, nu-l trimite | fără depășire: **exact pasul de azi**; cu depășire: ca P0, dar singur, oricât de des | ca P0 (fiecare pas sărit e o actualizare lipsă) | Cyber-GPU: ~0,1–1 ms din 278,6 (≤ 0,4 %, DEDUS). **Atenție:** azi OS trimite părțile pasului următor cât placa lucrează (`--doua-locuri`, raportul `1624` r. 1242: 18.320 de părți). Cu P1, pasul următor nu poate fi trimis înainte de hotărârea despre `opt_step` (ar rula pe w vechi); dacă OS-ul uită asta, e o greșeală **tăcută** (pas pe greutăți vechi). Costul real = cât stă placa între norma citită și `opt_step` trimis: de măsurat | OS: lista tăiată în două, așteptarea normei, oprirea pre-trimiterii pe granița pasului; `t` neschimbat; numărul de pași săriți în punct și în raport | sigur că nu atinge w, m, v (N3 la Cyber-GPU, SIMULARE); probabil costul |
| **P1g** | **Pas sărit pe placă**: `opt_step` (sau `gnorm`) nu scrie nimic dacă coef / norma nu e număr; un cuvânt „sărit” citit cu norma | ca P1 | ca P1 | ~0 (nicio așteptare, pre-trimiterea rămâne) | un program nou (o comparație în `opt_step.comp` înaintea primei scrieri) → probă pe placă, ca orice program nou; procesorul află la citirea normei | probabil (necitit un astfel de program; e o singură ramură) |
| **P2** | **Scara dinamică** (`ScaleGuard`): la nefinit pas sărit și S / 2; după 2.000 de pași buni S × 2, plafon 16.384, podea 1.024 | fără depășire: exact azi. După: câteva mii de pași cu S mai mic. **S se schimbă doar cu puteri ale lui 2**, deci: înmulțirile pe 8 biți dau **aceiași biți** (scara pe rând se înjumătățește exact, `q8_div` rotunjește corect; sigur din formulă, cu excepția numerelor sub cel mai mic normal f32, care nu apar aici); părțile f16 dau aceiași biți împărțiți la 2, **cu excepția valorilor care cad sub 6,1·10⁻⁵ (subnormale f16)**, care pierd câte un bit | față de P1: aproape aceeași matematică după săritură (probabil); diferența e doar la gradienții foarte mici ai capului (vezi K7) | ca P1 | ca P1 + S și contoarele în punctul de control + **pragul tăierii și 1/(S·n) schimbate împreună** (§1b) | probabil (efectul subnormalelor nemăsurat) |
| **P3** | **Pasul refăcut cu S / 2** (doar pe pasul acela, apoi S înapoi): la nefinit, `opt_step` nu se trimite, cele 4 micro-loturi se refac cu S / 2 (apoi S / 4…, de cel mult 3 ori), abia apoi `opt_step` | nicio actualizare pierdută; pasul refăcut = pasul fără depășire, cu aceeași rotunjire (puteri ale lui 2, ca la P2) | **cel mai aproape de Kronos**: la bf16 pasul acesta s-ar fi făcut, nu s-ar fi sărit (probabil, dacă gradientul adevărat e obișnuit; vezi §3 c) | ca P1 + un pas (~279 ms) la fiecare depășire | ca P1 + refacerea: loturile pasului trebuie să fie încă în zonele lor (azi 6 zone de lot pentru 2 locuri, `1624` r. 272; al 4-lea micro-lot e pe zona planului, deci probabil trebuie recitit de pe disc — necitit) | probabil |
| **P4** | **Cap, atenție, norme pe 32 de biți** | rotunjirea se schimbă **la fiecare pas**, nu doar la depășire | departe de A2 și de noaptea 1: perechea A / B s-ar compara pe două drumuri numerice diferite, dacă nu le schimbi pe amândouă | pierzi câștigurile f16: capul −2,3…−3,0 ms, atenția −2,2…−4,0 ms (predicțiile Cyber-GPU scrise în raport, `1624` r. 44 și 50; DEDUS, nemăsurate de mine) → ~+5–7 ms pe pas (~2 %) | parțial doar din listă (fără `--atentie-tc16`, cu `--pas-q8-fara-cap`; probabil, necitit drumul până la capăt); normele f16 rămân | probabil; nu are rost înainte de §3 (nu știm că e acolo) |
| **P5** | **S fix mai mic, ales după formă** (de ex. 8.192 la 3 × 8) | putere a lui 2 → ca la P2: aceiași biți pe 8 biți, aceiași biți ÷ 2 pe f16 în afara subnormalelor; marginea de sus se dublează | aproape nimic; la B face **mărimile cu scară la fel ca la A** (S / rânduri pe micro-lot: 16.384 / 3.072 = 5,33 la A; 8.192 / 1.536 = 5,33 la B), deci perechea A / B se aseamănă mai mult, nu mai puțin | 0 | mic: o opțiune în OS în locul constantei (`gpu_i14.rs:16034`) + raportul s-o scrie; pragul tăierii vine din același S (§1b) | sigur aritmetica S / rânduri; probabil că ajunge (nu știm cât a depășit) |
| P6 | Saturare în loc de infinit (f16 tăiat la ±65.504) | elementul care depășește devine greșit, dar finit | ascunde exact ce vrem să vedem | ~0 | programe noi | **nu recomand** (ar face din NaN o greșeală tăcută, ca la §1a) |
| P7 | **Steagul de depășire** în `q8_scale` / `q8_wmax` (m nefinit → un cuvânt pus pe 1), citit cu norma | nimic (doar detectează) | nimic | ~0 | programe noi (aceleași, + o scriere) | sigur că închide golul de la §1a |

**Ce aș propune (doar propunere; regula o hotărăște Kronos):**
- **Pentru A2, acum:** întâi diagnosticul (§3 a, b — 30 de minute), apoi **P0** (cea mai mică schimbare: tot restul nopții e motorul de azi)
  sau **P3** pe un singur pas (dacă §3 c arată că pasul e obișnuit și Kronos nu vrea o actualizare lipsă).
- **Pentru B:** **P5 (S = 8.192)** și **P1 / P1g** înaintea nopții. Fără ele, o cădere a lui B nu se mai poate repara prin reluare: cade iar
  la același pas (determinist, §0). P2 doar dacă P5 nu ajunge; P4 doar dacă §3 arată un loc anume, pe amândouă brațele.

## 3. Ce se poate citi de pe placă (în ordinea costului)
- **a. `--nefinit-unde`** (Cyber-GPU, `nefinit::locate`): primul tensor nefinit din `g` / `acc` în ordinea drumului înapoi și micro-lotul
  (ultimul / unul dinainte). Bun și ieftin (~30 min). **Două completări:** (1) „unul dinainte” nu spune care din cele 3; dacă contează, se
  citește `acc` după fiecare micro-lot (aceeași listă tăiată de 3 ori, ~3 × 16 s). (2) Dacă doar tabelul simbolurilor e stricat, sunt **două**
  surse: dW al capului (legat) și adunarea rândurilor de intrare pe același simbol (`emb_back.comp`, segmentul unui simbol foarte repetat).
  Fereastra de vină se vede în Windows: pozițiile 2.166.936…2.166.959 din `ferestre.bin` S230 (micro-lotul ultim = …954…959).
- **b. Proba S / 2** (o opțiune nouă pentru S, P5): reluarea din 88.000 cu S = 8.192, ~11 min. Trece de 90.290 → depășire a unei valori
  cu scară (f16). Cade tot → nu e scara: altă cauză (de ex. o împărțire 0 / 0), iar P1–P5 nu ajung. Cele mai ieftine ~11 minute care
  despart cele două cazuri. Pașii 88.001–90.289 vor fi aproape, nu exact, cei de azi (subnormalele, P2).
- **c. Pasul adevărat, în Windows:** un punct de control după pasul 90.289 (azi punctele sunt la 4.000; trebuie o opțiune mică) dus la
  Kronos, care face pasul 90.290 cu codul lui (bf16 / f32, aceleași 24 de ferestre). Norma lui obișnuită (~0,5) → NaN-ul e doar al
  rotunjirii noastre (P3 / P5 sunt atunci cele fidele); normă uriașă → un lot cu adevărat ciudat (P0 / P1 pierd puțin).
- **d. Marginea pe tensor, de rutină:** maximele parțiale pe rânduri / coloane pe care drumul pe 8 biți le face oricum la fiecare pas
  (`q8_wmax`, `q8_colmax`) dau, fără calcul nou, cât de aproape e fiecare intrare de limită; pentru părțile f16 ar trebui o reducere nouă.
  Un rând la 100 de pași, lângă `pas-lung`, ar arăta dacă marginea scade încet (avertisment) sau dacă depășirea e bruscă.

**Predicția mea (scrisă înaintea cifrelor; nu o schimb):** (a) primul nefinit în cap / ultimul LN sau în atenția ultimelor 2 straturi, pe
un singur micro-lot — 65 %; (b) cu S = 8.192 pasul 90.290 trece — 70 %.

## 4. Ce cere fiecare (pe scurt)
- **Kronos:** dacă un pas sărit / un lot sărit e permis în regula A / B și pe ce brațe; dacă P5 (S după formă) e „aceeași rețetă”.
- **OS:** P0 (opțiunea „sari pasul”), opțiunea pentru S (P5, probe b), legarea lui `--nefinit-unde`; la P1: oprirea pre-trimiterii pe
  granița pasului și pragul tăierii schimbat odată cu S.
- **Cyber-GPU:** P1g / P7 dacă se vrea paza fără așteptare; o probă de SIMULARE pentru §1b (după S / 2, `coef` = cel de la S fix pentru
  același gradient) și una pentru §1a (un infinit plantat într-o intrare pe 8 biți trebuie să apară în raport).
