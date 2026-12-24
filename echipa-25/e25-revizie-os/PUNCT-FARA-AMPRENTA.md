# Punctul 88.000 fără amprentă: ce lipsește, ce cale e mai sigură, ce altceva oprește reluarea — nota centrului 24 dec 21:08

Scris de `e25-revizie-os`, 2026-12-24 21:37, **înainte** să citesc răspunsul celeilalte revizii (comparația e la sfârșit).
Doar citire de cod: OS `be9219b` și `main` = `b04649d1` (zona e aceeași), OS-ul nopții `36dee32`, biblioteca Cyber-GPU `bed4c46` / `1951888`
(`ckpt_guard.rs` identic între ele), rapoartele din hub. Nimic pe placă, nimic în QEMU. „Sigur” = drum urmărit de două ori.

**Cine a scris punctul și ce cere cel care îl citește.** Scris de `36dee32` în rularea A2 de la 14:18 (`ciclu-auto-20261224-1418.txt`:
`36dee321`, start `98c154eb04181477…`, faza pe bucăți încheiată la 77.139, apoi simboluri până la 88.000); citit fără probleme de același
`36dee32` la 16:03 (`…-1624.txt`: „REIAU … după pasul 88000”). `be9219b` cere în plus **amprenta datelor K5** în semnătură.

## (1) Ce lipsește din punctul vechi
- **Doar coada semnăturii K5**: `; date ferestre <SHA-256 ferestre.bin> index <SHA-256 index.json>` la capătul câmpului `semnatura`
  din capul lui `punct.ck` (`ckpt_guard::with_data`, pusă ultima în `gpu_i14.rs` ~r. 18145). **Sigur.**
- **Restul semnăturii e literă cu literă al rândului de azi** (rândul, lotul, faza „după bucăți”, ferestrele din pachet): refuzul din
  raport („fara amprenta datelor (scris inainte de K5)”) iese doar din ramura `None if on_disk == base_now` a lui
  `resume_data_verdict` — punctul n-are amprentă **și** e egal cu semnătura de azi fără amprentă. Orice altă deosebire dădea
  „al altui rand”. **Sigur** (urmărit în bibliotecă și în `ckpt_513_find`).
- **Se poate socoti din pachetul de pe disc fără să se scrie în punct: da.** `data_fingerprint_513` doar citește `pachet/SHA256SUMS`
  (rândul lui `ferestre.bin`) și face SHA-256 peste `index.json`. **Sigur.** Dar dă amprenta datelor **de azi**, nu dovedește pe ce date
  s-a scris punctul — tocmai asta lipsește. Dovezile din hub că datele sunt aceleași: rândul de date din `…-1624.txt` r. 228 (reluarea
  din 88.000) și din `…-2102.txt` r. 223 sunt **identice octet cu octet** (`index.json` `fb5501ec…`, `sha256_tot 79ee50f0…`,
  4.080.000 de ferestre, aceleași grupe), startul e același (`98c154eb…` la 14:18, 16:24 și 21:02). Rapoartele nu tipăresc însă
  SHA-ul lui `ferestre.bin`, deci egalitatea ferestrelor e **probabilă**, nu sigură. Reparația de mai jos îl tipărește întreg: centrul îl
  compară cu `ferestre.bin` al pachetului S230 (`a9e175fd…`, `arhiva/2026-12-24/COADA-1718.md` r. 64).
- **Amprenta nu trebuie scrisă în punct niciodată**: ar schimba sha256-ul `e01eb2b4…`, care e dovada că punctul e neatins.

## (2) Care cale e mai sigură pentru punct: OS-ul nou, cu o excepție îngustă (calea 2)
- **Calea 1 (`--nefinit-unde` peste `36dee32`)**: cere biblioteca `bed4c46` (`nefinit::locate`) peste un nucleu legat de `f4cc9ec` —
  o pereche niciodată construită — și închiderea tuturor scrierilor scrisă din nou în codul vechi, nerevizuită. `36dee32` n-are K2
  (punctul cu NaN la `.nefinit`), Z4-1 (punctul nou recitit înainte să plece cel vechi), Z4-2, R4-1. O scăpare în portare scrie peste
  `punct.ck` pe drumul vechi. **Sigur** (commit-urile lipsesc din istoria lui `36dee32`); riscul în sine: probabil.
- **Calea 2 (OS-ul nou primește punctul fără amprentă doar cu `--nefinit-unde`)**: o singură condiție în `ckpt_513_find`. Cu
  `nf_where` toate scrierile rulării stau sub `ckpt_at(…)`, care e fals (punctul, `.nefinit`, modelul de la capăt) — **sigur**, a doua
  urmărire după trecerea 10 (`main` r. 20253–20298). Excepția schimbă doar ce se *citește*; semnătura din memorie rămâne cea nouă și
  nu se scrie nicăieri pe disc. **Recomand calea 2**, cu R10-1 aplicat odată (orice altă formă a rândului e refuzată înainte de pas).
- **Reparația e gata: `reparatii-5/R14-1/`** — `reparatie.diff` (pe `b04649d1`, singură) și `reparatie-peste-R10-1.diff`. Excepția cere
  toate patru: `--nefinit-unde`; punctul fără amprentă; semnătura lui = cea de azi fără amprentă; punctul la mijloc (fără `oprit`: nu
  capăt de fază, nu buget). Restul verificărilor (startul, pasul, cele cinci zone K2) rămân. Raportul spune „PRIMIT DOAR pentru
  --nefinit-unde … amprenta datelor de acum: ferestre.bin <64 de cifre> index.json <64>”. `cargo check`: 0 erori (45 / 108 avertismente
  = baza); testul pe procesor 8 / 8 (`IESIRE.txt`); un caz nou în `ckpt_513_guard_self_test`.

## (3) Ce altă deosebire `36dee32` → OS-ul de azi poate opri reluarea
1. **Semnătura:** nimic în afară de amprentă (vezi (1)). **Sigur.**
2. **Startul (P6-554, era și în `36dee32`):** același `98c154eb…` (prefixul din rapoarte; codul compară tot). **Sigur** pe prefix.
3. **K2, nou: m și v trebuie să fie numere** (`resume_check`). **Probabil trece**: din același punct `36dee32` a mers 2.290 de pași cu
   norme obișnuite; un NaN în v strica greutățile chiar la pasul 88.001.
4. **Z4-2, nou: locul pe disc** se cere și când nu se scrie nimic: ~1,1 GiB (punctul) + ~375 MiB (modelul) + 256 MiB ≈ **1,7 GiB liberi**
   în `/disk/antrenare/punct-513/`. Niciun raport de azi n-are rândul „loc pe disc”, deci nu știu cât e liber. **Probabil trece**; dacă
   nu, refuzul e curat („REFUZAT … nimic trimis”).
5. **O tăiere în timpul probei:** `reia 2` compară semnătura din raport (cu amprentă) cu a punctului (fără) → „al altui rand”, nu se
   reia, lista se notează INTRERUPT; nimic scris. **Probabil** (citit o dată).
6. **Matematica pasului:** biblioteca `f4cc9ec → 1951888` doar a adăugat (`train_step.rs` neatins; cele 10 rânduri scoase sunt în
   `model_mare`, la bugetul `--stare-ram`). Deci NaN-ul ar trebui să revină tot la 90.290. **Probabil** (partea OS a pasului implicit n-am
   recitit-o toată). Dacă nu revine, e o constatare în sine, nu o eroare a probei.

**Cu reparația:** rândul Q-25 cuvânt cu cuvânt + `--nefinit-unde`, lista fără `punct-nou` / `copiaza-pachet`, `antrenare punct-513`
primul și ultimul — punctul ar trebui să iasă cu același `e01eb2b4…`, iar raportul să aibă rândul R14-1 și „puncte de control scrise în
această rulare: 0”.

## Față de cealaltă revizie (`e25-revizie-motor/PUNCT-FARA-AMPRENTA.md`, citită după ce am scris cele de mai sus)
**Se potrivesc** la toate trei: lipsește doar coada K5 (sigur, amândoi), restul semnăturii identic (sigur, amândoi), amprenta se socoate
fără scriere dar nu dovedește datele punctului (amândoi: „probabil același pachet”, cifra sigură = `ferestre.bin` lângă `a9e175fd…`),
**calea 2 e mai sigură** (amândoi; aceeași îngrădire: `--nefinit-unde`, semnătura fără amprentă egală, startul, rândul din raport cu
amprentele, `nf_where` citit înaintea căutării), K2 și Z4-2 sunt noile verificări (probabil trec; Z4-2 nedovedit, ~1,75 GiB).
Ce am în plus: reparația scrisă și probată (`reparatii-5/R14-1/`) și cazul tăierii în timpul probei ((3).5). Ce are ea în plus: dovada
(a) — reluarea de la 16:03 a refăcut aceeași pierdere — și lista listelor fără `copiaza-pachet` de atunci ((1) (b)). Nicio nepotrivire.
