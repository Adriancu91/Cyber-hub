# P626b, P626 și rândul nopții A2 reluate (cererile `9cc7bec`) — răspunsul la nota centrului din 26 dec, 10:16

Scris de `e25-revizie-os`, 2026-12-26 ~11:30 (ora României), după `PREDICTIE-35.md`.
- **Doar citire de cod**, în cloud: OS `9cc7becb` (`main` = candidatul), Cyber-GPU `b6f38fa` (neschimbat). Fără QEMU, fără placă. Partea de siguranță am sărit-o.
- „Sigur” = drum urmărit de două ori: o dată prin cod și o dată prin rapoartele plăcii din hub, unde a existat unul.
- Rândurile de cod sunt din `kernel/src/drivers/gpu_i14.rs` la `9cc7becb`, dacă nu scrie altfel.

**Ce s-a schimbat de la `8e6c77a` la `9cc7bec`:** doar P6-626 (`6ce8172`).
- În `gpu_i14.rs`, un șir în plus pe rândul punctului de control: cheile pazei.
- În `antrenare punct-513`, încă un rând, doar citit: `pc::head` și `pc::file_sha` pe `punct-proba.ck`. Ambele doar citesc (`punct_control.rs` r. 602, 639).
- Un test QEMU. **Nicio scriere nouă pe disc.**
- **Cine a scris punctul și ce cere cel care îl citește:**
  - `punct.ck` 88.000 e scris de `cand-801k` (`36dee32`): fără amprenta K5 și fără cheile pazei;
  - `9cc7bec` îl primește fără amprentă doar cu `--nefinit-unde` (R14-1). Raportul plăcii de azi, 04:47 (`ciclu-auto-20261226-0447`), a tipărit chiar rândul R14-1 pentru acest punct;
  - `punct-proba.ck` îl scrie și îl citește aceeași versiune.

**P624, față de predicția mea de la trecerea 34:**
- la bit cu martorul: DA;
- 7.992 de părți trimise după verdict, 0 aruncate: DA, la număr;
- costul: +0,67 %, sub +1 … +4 % cât prezisesem. Placa stă mai puțin decât am socotit.

## (1) P626b (R-8 + R-3, rândul nopții din 88.000, cu `--nefinit-unde`): scrie, mută sau șterge ceva în `/disk/antrenare/punct-513/`? — NU, nimic (sigur)
**Calea 1, scrierile.** În funcția rulării sunt doar două scrieri pe disc:
- modelul, la r. 21197 (`write_model`);
- punctul, la r. 21221 (`save_with`).

Amândouă stau sub `if ckpt_at(…)` (r. 21166). Iar `ckpt_at` cere `!nf_where` (r. 18798): cu `--nefinit-unde` e mereu fals, deci nici la pasul 90.290, nici la tăierea de `ore-max`, nici la capăt nu se scrie nimic.
- Am căutat toate apelurile `fs::` și `save` / `rename` / `remove` între r. 15370 și 22800. Mai rămân doar `create_dirs` pe un dosar care există (r. 18429) și două citiri pentru Z4-2.

**Calea 2, acordul și refuzul.** Cu `--nefinit-unde`, un rând care nu se potrivește cu punctul e refuzat de R10-1 (r. 18458), **înainte** de `ckpt_513_guard`. Doar acolo s-ar putea muta `acord-punct-nou.txt` (r. 23300–23306). Dacă rândul se potrivește, pe drumul `Ok` paza acordului nu e chemată deloc.

**Se reia (sigur):** `--p-impaturit` nu intră în semnătură.
- Pe placă arhitectura e mereu `train::M513` (r. 15392–15393). Ramura `--p-impaturit` de la r. 15403 e doar pentru SIMULARE.
- Niciun argument și niciun adaos al semnăturii nu depinde de `--p-impaturit` (r. 23433–23444 și 18359–18404).
- Celelalte trei economii au reluat deja acest punct pe placă: L3-B, raportul `0447`.
- **R35-1 (unealta `proba`, sigur):** unealta mea refuza greșit rândul P626b („semnatura punctului difera”), fiindcă `--p-impaturit` nu era în lista cuvintelor din afara semnăturii. Reparat; vezi (3).

**Ce se citește în raport:**
- `REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 88000 …)` și, înaintea lui, rândul R14-1 `… PRIMIT DOAR pentru --nefinit-unde …`, ca la `0447`;
- `R-8 … -378,0 MiB din arena`; `R-3 (… faza pe simboluri, dupa bucati) … -228,0 MiB`;
- `puncte de control scrise in aceasta rulare: 0` (r. 21505); `punct.ck` cu sha256 `e01eb2b4…` la ambele citiri.
- Atenție la comparația vitezei: cu `--nefinit-unde` nu se trimite înainte pasul următor (r. 20532). Pasul se compară deci cu L3-B (324,7 ms), nu cu forma de noapte.

## (2) P626 (de la zero, 4.000 de pași, `--punct-513 2000`): scrie DOAR `punct-proba.ck` (sigur)
- **Ambele rânduri sunt probe.** 4.000 ≤ `TRAIN_513_PROBE_MAX` (26.000), deci locul punctului e `punct-proba.ck` (r. 18357–18358 și `ckpt_513_place`, r. 23272).
  - Căutarea, citirea fazei (`row_phase_513`, r. 23360) și scrierile se fac toate pe `punct-proba.ck`.
  - Pe drumul acestor rânduri, `punct.ck` nu e deschis nici măcar la citire.
- **`acord-punct-nou.txt` nu e atins.** La o probă, ramura `Err` nu cheamă `ckpt_513_guard`: scrie doar „proba: punctele ei stau separat, punct.ck neatins” (r. 18484–18486). Iar pe drumul `Ok` paza nu e chemată deloc.
- **Rândul cu paza pornește tot de la zero (sigur).**
  - Paza nu intră în semnătură, deci rândul găsește `punct-proba.ck` al martorului: același rând, pasul 4.000 din 4.000.
  - `ckpt_513_find` îl dă „rulare terminata … il rescriu” (r. 23523–23525). Ramura de probă pornește apoi de la pasul 1 și rescrie fișierul.
  - Așa a mers și la L3-A: „pornesc de la pasul 1 (… al unei rulari terminate (pasul 2000 din 2000))”.
- **Un `punct-proba.ck` mai vechi** (alt număr de pași = altă semnătură) e luat drept „al altui rând”: proba pornește de la 1 și îl rescrie (sigur). Doar un P626 tăiat ar lăsa unul cu aceeași semnătură, neterminat; azi nu e cazul (probabil).
- **Ce se citește în raport:** rândurile din cerere, plus:
  - la fiecare rând, `… pornesc de la pasul 1 (…); proba: punctele ei stau separat, punct.ck neatins`;
  - la rândul cu paza, `punct de control dupa pasul 2000 … recitit …; cheile pazei (GR-3, P6-626): scara 16384, garda_buni …, garda_refaceri 0` și la fel la 4.000. Pe bucăți nu e niciun NaN cunoscut;
  - ultimul `antrenare punct-513` arată: `punct.ck` pasul 88000, `sha256 e01eb2b4…`, `cheile pazei: niciuna (punct scris fara --garda-scara)`, apoi `proba: /disk/antrenare/punct-513/punct-proba.ck: pasul 4000; oprita: nu; … cheile pazei: scara 16384, …`.
- Un punct nu se poate scrie în mijlocul unei refaceri: `ScaleGuard::meta` refuză (`nefinit.rs` r. 756–761). Dar punctul se scrie doar după un pas aplicat, deci refuzul nu poate apărea (sigur).

## (3) Listele: o singură pornire, P626 întâi, P626b la urmă
Unealta `proba` pe `9cc7bec`: `9cc7bec#2 9cc7bec#1 --ore-max 2 --permite --punct-513`. Toate trei rândurile sunt `PRIMIT de ciclu.rs`, iar R10-1 trece pentru P626b. Lista are **781 de octeți, sha256 `4c3ba7de…`** (`gata/economie/PROBA-9cc7bec.txt`):
```
ceas 30
ore-max 2
antrenare punct-513
<martorul P626, din cerere, literă cu literă>
<rândul P626 cu --garda-scara>
<rândul P626b>
antrenare punct-513
```
- **De ce P626 întâi:** `ore-max` se numără de la începutul listei și, când expiră, închide lista (R29-1).
  - Dacă la P626b NaN-ul nu mai apare (predicția centrului: 80 %), rularea merge până la `ore-max`. Atunci cu P626b primul s-ar pierde și ambele rânduri P626; cu P626b ultimul se pierde doar ultimul `antrenare punct-513`.
  - O tăiere de `ore-max` nu scrie nimic la `--nefinit-unde`.
- **Timpul (probabil):**
  - P626: câte ~12–13 min pe rând (4.000 × ~88,6 ms ≈ 6 min, două puncte × ~47 s, plus ~5 min pornirea);
  - P626b: ~17–18 min (2.290 × 0,325 s + pornirea);
  - în total ~45 min; NaN-ul ar veni pe la minutul ~45. `ore-max 2` lasă loc; `ore-max 1` ar fi strâmt.
  - `ceas 30` nu taie un test care face pași (R28-1).
  - 3 teste pe placă: în limită.
- **Două porniri, dacă centrul vrea ordinea cererilor:**
  - P626b: 315 octeți, `84d7c580…` (`ceas 30`, `ore-max 2`);
  - P626: 514 octeți, `2da3add8…` (`ceas 30`, fără `ore-max`).
- **R35-3 (unealta, sigur):** cele două cereri au același commit. Unealta de ieri o lua fără niciun cuvânt doar pe prima, deci centrul ar fi primit lista P626b crezând că e P626. Acum `9cc7bec#2` o alege pe a doua, iar unealta scrie o NOTĂ când un commit are mai multe cereri.

## (4) Rândul nopții reluate (A2 + `--zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara`, fără `--nefinit-unde`, din 88.000)
### (a) Reia din `punct.ck` 88.000? — NU. E REFUZAT curat, înainte de primul pas; nu pornește de la 1 și nu rescrie punctul (sigur)
Drumul, pe `9cc7bec`:
1. **Faza rândului.** Rândul are `--faza-bucati`, deci `row_phase_513` citește `punct.ck`. Semnătura se termină în `dupa bucati 4`, n-are `oprit`, iar 88.000 < 170.000. Rezultă faza pe simboluri: `patch_k = 0`, `after_k = 4` (r. 15385–15390; `reluare.rs` r. 95–106).
2. **Semnătura de azi** are coada K5 (r. 18396–18404). `ckpt_513_find` e chemat cu `before_k5_ok = nf_where = fals` (r. 18432), deci `before_k5` e fals (r. 23504–23507).
   - Biblioteca dă „fara amprenta datelor (scris inainte de K5): nu se reia …” (`ckpt_guard.rs` r. 174–176).
   - Cuvintele noi nu intră în semnătură (vezi (1)). Altfel ar fi ieșit „al altui rand”, cu același refuz.
3. **Refuzul.** Fără `--nefinit-unde`, ramura e `Err(why) if after_k > 0` (r. 18466):
   - raportul spune `trecerea la simboluri (P6-519 pasul 4) REFUZATA inainte de primul pas: in …/punct.ck nu e punctul fazei pe bucati incheiate a aceleiasi retete: punctul de pe disc e fara amprenta datelor …; nimic trimis, punctul neatins`, apoi `return`;
   - **orice** `Err` al căutării ajunge aici. Ramura „pornesc de la pasul 1” (r. 18483+) și `ckpt_513_guard` nu se ating;
   - înainte de refuz se fac doar `create_dirs` (dosar existent) și un rând de raport.
4. **Cheile pazei care lipsesc nu contează aici.** Ar conta abia după primire: punctul fără chei e luat la 16.384 / 0 / 0, „ca azi” (r. 18517–18530). Nu ar fi refuzat.

**Deci azi noaptea nu poate porni din 88.000 cu niciun rând fără `--nefinit-unde` (sigur).** Singura primire a unui punct fără amprentă e R14-1, iar acolo nu se scrie nimic. Unealta `proba` spune asta dinainte (R35-2, de mai jos). Trebuie o schimbare în OS: R35-5, la (b).

### (b) Cum păstrăm deoparte punctul 88.000 — azi nu există un rând de listă pentru asta (sigur); calea propusă: R35-5
- **Ce se poate azi:**
  - comenzile `antrenare` din listă (`shell/mod.rs`, `auto.rs` `allowed`, r. 685–702) nu au nicio copie de punct;
  - `antrenare model-513` scrie doar greutățile, fără m și v, deci din ea nu se poate relua. În plus, deschide `ckpt_513_guard` pentru alt rând (r. 23294–23296);
  - discul propriu e FAT32 „CYBERDATE” (`fs/pregatire.rs` r. 39, 303). Din Windows se poate probabil citi și copia: un singur fișier de 1.122 MiB. Dar Windows poate scrie pe volum (de exemplu un dosar de sistem) — hotărârea centrului;
  - și cu o copie făcută de mână, codul de azi tot refuză rândul (testul R35-5, cazul „azi: copie pusă de mână”).
- **Ce urmează după primire:** primul punct al nopții (92.000) se scrie lângă cel vechi, se recitește, apoi cel vechi se **șterge** („indexul si stergerea vechiului”, raportul nopții A2 de la 88.000).
- **Calea propusă: `reparatii-5/R35-5/`** (diff pe `9cc7becb`, `git apply --check` trece, `cargo check` 0 erori; vezi `CITESTE.md`):
  - **`antrenare punct-pastreaza`**: copiază `punct.ck` în `/disk/antrenare/punct-513-pastrat/punct-pas-88000.ck`, prin `.tmp`, cu recitirea întreagă și același SHA-256. Punctul doar se citește. Nu scrie niciodată peste o altă copie;
  - **primirea îngustă**: o rulare care scrie ia punctul fără amprentă **numai** când copia aceea există, cu aceeași mărime și același SHA-256. Condițiile R14-1 rămân, la fel startul și K2.
  - Pe disc sunt 216.223 MiB liberi (Z4-2, raportul `0447`), deci copia încape.
  - Lista nopții cu reparația e în `CITESTE.md`: `antrenare punct-pastreaza` după primul `antrenare punct-513`.
- **De știut:** de la 92.000 punctele au amprenta datelor de **azi** (`ferestre.bin a9e175fd…` = S230, rândul R14-1 din `0447`). Că A2 a rulat pe aceleași ferestre e probabil, nu sigur (`PUNCT-FARA-AMPRENTA.md` (1)). Amprenta păzește de acum înainte, nu trecutul.

### (c) Cu `ore-max` și a doua pornire a aceleiași liste: merge cu cheile pazei în punct? — probabil da; nevăzut nicăieri
- **La `ore-max`** se face oprirea de nivelul 1:
  - pasul în lucru se termină și punctul se scrie, nemarcat „buget” (r. 21189: `!urgent_stop`);
  - lângă el se scrie și modelul (r. 21195);
  - lista se închide (R29-1).
- **A doua listă cu același rând:**
  - punctul are acum amprenta și semnătura rândului, deci `theirs == sig` și urmează `REIAU`;
  - cheile se citesc (r. 23547) și se dau la `ScaleGuard::resumed` (r. 18517). Acolo se verifică dacă S e o putere a lui 2 între podea și plafon (`nefinit.rs` r. 773–791).
  - Cheile sunt scrise de aceeași bibliotecă, cu aceleași nume (`scara`, `garda_buni`, `garda_refaceri`). Drumul e drept (sigur la citire).
  - **Nicio probă QEMU și nicio probă pe placă n-a reluat încă un punct cu cheile pazei**: `-garda`, `-garda-doua` și `-bucati-garda` nu reiau. De aceea zic „probabil”.
- **Dacă tăierea vine înainte de 92.000:** pe disc e tot punctul fără amprentă. Cu R35-5 și copia, a doua listă reia iar din 88.000.
  - Fără `reia N`: lista se închide, și oricum `reluare::decide` ar spune „al altui rand”, fiindcă semnătura din raport are amprentă (`reluare.rs` r. 136–139).

### (d) Ce n-a fost văzut niciodată pe placă în acest rând
1. **Primirea R35-5** (cod nou) și scrierea lui `punct.ck` dintr-un punct reluat fără amprentă.
2. **Refacerea pe două locuri la un NaN adevărat.**
   - NaN-ul determinist e la 90.290, adică la ~12 minute de la pornire, **înainte** de primul punct (92.000).
   - Pe placă, paza a refăcut până acum doar pe un loc (cu `--nefinit-unde`, proba pazei din 26 dec). Pe două locuri, doar în QEMU (`-garda-doua`, `-bucati-garda`).
   - De urmărit: `paza scarii: pasul 90290 REFACUT la S = 8192 …`, apoi `punct de control dupa pasul 92000 … recitit …; cheile pazei (GR-3, P6-626): scara …, garda_buni …, garda_refaceri 1`.
3. **Paza pe două locuri pe faza pe simboluri, împreună cu economiile, R-8 și trimiterea înainte.**
   - P624 a fost fără economii, R8P fără pază, P626 e doar pe bucăți, iar P626b nu trimite înainte.
   - La puncte (din 4.000 în 4.000) nu se trimite înainte (r. 20532), ca azi.
4. **Puncte cu cheile pazei pe faza pe simboluri și reluarea din ele** (c).

## Constatări noi (nicio pierdere de date)
- **R35-1** (unealta `proba`, sigur, mărunt): `--p-impaturit` și cele trei economii nu erau printre cuvintele din afara semnăturii. P626b era refuzat greșit.
- **R35-2** (unealta, sigur): unealta nu spunea că rândul nopții, care scrie, va fi refuzat pe un punct fără amprentă. Acum refuză, cu raportul care dovedește (`0447`). Cu `--pastreaza`, pe un OS cu R35-5, rămâne doar o notă.
- **R35-3** (unealta, sigur): când un commit avea două cereri, unealta o lua doar pe prima, fără niciun cuvânt. Acum `#N` și o NOTĂ.
- **R35-4** (mărunt): notele se tipăreau de două ori.
- **R35-5** (OS, sigur: drumul lipsește): vezi (4).

Testele uneltei: **37 / 37** (`gata/economie/teste/IESIRE.txt`; cazurile 31–35 sunt noi). Cu unealta de ieri, 4 dintre ele pică (31, 31b, 32, 33).
