# CONSTATARI-2 — revizie de cod, doar citire, Cyber Universe OS (`main` la `6a08c8b1`), runda a doua (zonele 7–11)

Scrise de `e25-revizie-os` pe 23 dec 2026, după nota centrului de la 18:05. Doar citire de cod și o SIMULARE pe procesor
(`model_scriere_sigura.py`, cu `PREDICTIE-2.md` scrisă înainte); nimic nu e probat pe placă și nimic nu e probat în
QEMU: probele de la fiecare constatare sunt propuneri. Partea de siguranță (accesul la punte, chei, semnături, TLS, releu)
e sărită cu bună știință. „Sigur” = drumul urmărit de două ori în cod; „probabil” = efectul depinde de mașină sau de date.
Numerotarea continuă pe zone (Z7-…, Z11-…); constatările din prima rundă sunt în `CONSTATARI.md`.

## Zona 7 — memoria la antrenare și la notare

### Z7-1 · Starea în RAM a probei `--stare-ram` ocupă până la ~1,5 GiB sub 4 GiB pentru tot restul pornirii
- **Unde:** `kernel/src/drivers/gpu_i14.rs:4400-4412` (`STATE_RAM_PAGES`, `state_ram_pages`: bucăți de 16 MiB luate cu
  `frame::alloc_contiguous_between(.., 16 MiB, 4 GiB)` și fixate cu `pin`; nimic nu le mai eliberează — singurele locuri
  care ating lista sunt acestea), `:4579` (apelul); `kernel/src/mem/frame.rs:225` (căutarea nu ocolește rezerva
  `KEEP_FOR_DMA` de 384 MiB de la `:27`); mărimile din `docs/plans/P6-589.md` pasul 4 (V 374 / 752 MiB, MV 748 / 1 504 MiB).
- **Ce se întâmplă:** (a) proba trece și lasă paginile fixate; un rând mai târziu în aceeași pornire (antrenarea #513, care
  cere la început o bucată contiguă sub 4 GiB pentru I7 și locul de trecere) poate să nu o mai găsească → „NU A RULAT: nu am
  … RAM contigua sub 4 GiB”. (b) `state_ram_pages` se oprește la jumătate (`?` pe o bucată care nu se găsește): ce a luat
  până acolo rămâne fixat și nefolosit până la repornire, adică poate tot RAM-ul liber de sub 4 GiB, rezerva cu tot.
- **Gravitate:** blocaj (rândurile de placă de după probă, în aceeași pornire). **Sigur** pentru drum (paginile nu se
  întorc niciodată); **probabil** pentru efect (depinde cât RAM e sub 4 GiB pe workstation și de ordinea rândurilor).
- **Reparația:** la sfârșitul probei (și la oprirea ei la jumătate) paginile se desfac (`unpin`) și se dau înapoi
  alocatorului; căutarea pentru stare să ocolească rezerva `KEEP_FOR_DMA` cât există altă memorie; în raport, rândul
  „cea mai lungă bucată liberă sub 4 GiB” înainte și după probă (funcția `longest_free_run_between` există).
- **Proba în QEMU:** testul `ram-513` (`gpu_i14.rs:3603-3633`) rulat după `kronos-gpu-stare-ram` în aceeași
  pornire: azi cererea pasului #513 trebuie să pice; după reparație trece. Și varianta cu `-m` mic, în care a doua formă nu
  încape: după oprire, memoria liberă sub 4 GiB trebuie să fie ca înainte.

### Z7-2 · Memoria nucleului doar crește: vârful unei probe rămâne luat până la repornire
- **Unde:** `kernel/src/mem/heap.rs:215` (`grow`: pagini noi mapate la capăt; în tot fișierul nu există drumul invers —
  `free_frame` apare doar la eșecul mapării), `:33` (`HEAP_MAX` 8 GiB).
- **Ce se întâmplă:** un rând care ține la vârf, de exemplu, 2,3 GiB în memoria nucleului (P6-521 a văzut asta) lasă
  2,3 GiB mapați la nucleu; rândurile următoare din aceeași pornire (programul `kronos` cu regiunile lui `mem_map`, alte
  probe) au cu atât mai puțin. Rândul `heap_line` din raport arată „folosit / mapat”, dar nimic nu se întoarce.
- **Gravitate:** mărunt pe mașinile de acum (64 / 128 GiB). **Sigur** pentru drum; **probabil** că nu doare azi.
- **Reparația:** blocurile foarte mari (de exemplu ≥ 64 MiB) mapate separat și desfăcute la eliberare, sau paginile
  libere de la capătul memoriei nucleului date înapoi după fiecare rând al listei.
- **Proba în QEMU:** `-m 2G`, un rând care cere 1 GiB în nucleu și îl eliberează, apoi `kronos` cu modelul de 374 MiB
  (`kronos-note-mare`): azi `memorie: …`; după reparație merge.

### Z7-3 · O cerere de memorie refuzată în nucleu = panică = lista întreagă INTRERUPT
- **Unde:** `kernel/src/mem/heap.rs:330` (fără memorie: `null`); fără `alloc_error_handler` propriu, Rust fără `std`
  transformă `null` în panică („memory allocation of N bytes failed”); `kernel/src/main.rs:11476-11493` (panica →
  repornire în ~N s, la pornirea următoare INTRERUPT). În `gpu_i14.rs` nu există niciun `try_reserve` (0 apariții); tampoanele
  mari sunt `vec![0u8; …]`: imaginea arenei (`:3983`, `:13340`, `:17680`), zerourile pentru m, v (`:4043`).
- **Ce se întâmplă:** o formă sau un lot mai mare decât memoria liberă (după Z7-1 / Z7-2, mai ușor) → în loc de rândul
  obișnuit „NU A RULAT: … memorie; nimic trimis”, mașina se repornește; restul rândurilor listei nu se mai rulează, iar
  motivul nu ajunge în niciun fișier (Z5-3). E exact felul în care a căzut prima probă a notării (P6-481), dar în nucleu.
- **Gravitate:** blocaj (o listă pierdută). **Sigur** pentru drum; **probabil** cât de des.
- **Reparația:** pentru tampoanele de peste ~16 MiB, `Vec::try_reserve_exact` și rândul de eroare obișnuit
  (`GpuError::OutOfMemory` există deja); imaginea arenei poate fi oricum urcată pe bucăți, ca la P6-589.
- **Proba în QEMU:** `-m 512M` și o formă a cărei imagine de arenă trece de memoria liberă: azi panică și INTRERUPT;
  după reparație rândul „NU A RULAT: memorie” și lista merge mai departe.

### Z7-4 · Programul `kronos` mai are două drumuri care țin logit-urile unei secvențe întregi în cei 32 MiB
- **Unde:** `user/src/bin/kronos.rs:94` (`heap!(32 MiB)`), `:619` (`verify`, fișierul KREF) și `:766` (`verify_vectors`):
  `m.forward(&ids, true)` = `ids.len() × vocabular × 4` octeți dintr-o bucată (`user/src/kgr.rs:1518-1522`).
- **Ce se întâmplă:** azi secvențele sunt scurte (KREF: 12 și 5 simboluri, `antrenare_model513.rs:203-211`), deci merge.
  Un fișier de vectori cu un text de 512 simboluri pe vocabularul 16 384 = 32 MiB → aceeași panică ca P6-481.
- **Gravitate:** mărunt. **Sigur** pentru mecanism; **probabil** că nu se întâmplă cu fișierele de azi.
- **Reparația:** `forward_rows` și acolo (comparația rând cu rând), ca la note.
- **Proba în QEMU:** un fișier de vectori cu un text de 512 simboluri pe modelul din `kronos-note-mare`.

## Zona 8 — drumul de pornire a unei probe și întoarcerea în Windows

### Z8-1 · `limine.conf` lipsește o clipă de pe stick de două ori la fiecare pornire în modul `garda`
- **Unde:** `kernel/src/pornire.rs:88-108` (`set_default`: `.nou` scris și recitit, apoi `fs::remove(conf)` la `:105` și
  abia apoi `fs::rename(.nou → conf)` la `:106`); apelat la pornire (`:284`, Windows implicit) și după 60 s (`:327`, înapoi
  Cyber Universe), plus la `leave_for_windows` (`:218`).
- **Ce se întâmplă:** o pană de curent sau o repornire forțată între cele două scrieri → pe stick e doar
  `limine.conf.nou`; la pornirea următoare Limine nu are configurație: nici OS-ul, nici intrarea „Windows”. E aceeași
  fereastră ca Z2-3, dar nu doar la actualizare: de două ori la fiecare pornire.
- **Gravitate:** blocaj (mașina nu mai pornește nimic de pe stick până vine cineva). **Sigur** pentru fereastră;
  **probabil** pentru ce face firmware-ul după (poate trece la discul cu Windows, poate nu).
- **Reparația:** aceeași „înlocuire” din FAT32 propusă la Z2-3 (intrarea `limine.conf` primește lanțul nou dintr-o singură
  scriere de sector, apoi lanțul vechi se eliberează), folosită de ambele locuri; până atunci, la orice pornire care găsește
  `limine.conf.nou` fără `limine.conf`, OS-ul (dacă a pornit pe altă cale) îl redenumește.
- **Proba în QEMU:** test cu oprirea mașinii între `remove` și `rename` (ca P6-512, „scrierile nu se mai fac”) și
  repornire de pe aceeași imagine: azi Limine fără configurație.

### Z8-2 · O copie `.punte-nou` rămasă după o oprire bruscă ocupă loc și poate refuza chiar copia care o înlocuiește
- **Unde:** `punte/src/lib.rs:604-617` (`store`: `room(..)` la `:611`, abia apoi ștergerea bucății rămase) și `:554-560`
  (`CopyJob::begin_write`, la fel: `room` la `:556`, apoi ștergerea); `room` (`:571-586`) cere loc pentru toată mărimea, cu
  bucata rămasă socotită ocupată. Nimic altceva nu șterge `*.punte-nou`.
- **Ce se întâmplă:** copia de 392 MB tăiată la 300 MB lasă 300 MB pe stick. Reluată cu același nume, pe un stick cu
  450 MB liberi, e refuzată „nu e loc”, deși după ștergerea bucății ar avea 750 MB. O bucată cu alt nume (alt pachet, altă
  versiune) nu se mai șterge niciodată și umple stick-ul pe tăcute.
- **Gravitate:** blocaj (mărunt: copia refuzată, cineva trebuie să șteargă de mână). **Sigur.**
- **Reparația:** în `room`, mărimea bucății `<dst>.punte-nou` rămase se adună la locul liber; și, la pornire (o bucată
  rămasă nu mai e bună niciodată după o repornire), ștergerea tuturor `*.punte-nou` din dosarele de copiere, cu un rând în
  jurnal.
- **Proba în QEMU:** imagine de stick cu `x.punte-nou` de 300 MiB și 450 MiB liberi, apoi copia de 392 MiB spre `x`: azi
  refuzată; după reparație trece.

### Z8-3 · O listă `teste.txt` scrisă pe jumătate e rulată ca una întreagă
- **Unde:** `kernel/src/shell/auto.rs:140-145` (lista citită întreagă, oricum ar fi) și `:524-581` (`parse`: fiecare rând
  nevid e comandă; nu există un rând de sfârșit cerut).
- **Ce se întâmplă:** lista ajunge pe stick tăiată (oprire în timpul scrierii din Windows, stick scos): ultimul rând tăiat
  poate fi tot o comandă bună, dar alta — `--pasi-513 20000 --punct-513 1000` devine `--pasi-513 200`, care rulează.
- **Gravitate:** mărunt (o rulare greșită). **Probabil** (depinde de cum scrie lista partea din Windows; copia prin punte
  e deja cu `.punte-nou` + redenumire).
- **Reparația:** un rând final obligatoriu (de exemplu `sfarsit`, sau SHA-ul listei din rândul cozii); fără el lista nu
  rulează și primește în raport „lista nu e întreagă”.
- **Proba în QEMU:** scenariul listei automate cu ultimul rând tăiat la jumătate: azi rulează rândul tăiat.

## Zona 9 — discul propriu (Kingston): sistemul de fișiere după o oprire bruscă

### Z9-1 · `recover` după o redenumire tăiată șterge ambele versiuni ale punctului de control
- **Unde:** `kernel/src/fs/bucati.rs:133-165` (`write_safe_parts`: `.nou` scris și golit, `path → path.vechi`,
  `.nou → path`, ștergerea lui `.vechi`) și `:181-203` (`recover`: dacă există `.vechi` și `path` → `remove(.vechi)`
  la `:187`; dacă există `.nou` → `remove(.nou)` la `:195`); `kernel/src/fs/fat32.rs:1003-1037` (`rename`: întâi intrarea
  nouă spre **aceleași** clustere, `:1019`, abia apoi intrarea veche marcată liberă) și `:981-1000` (`remove` eliberează
  tot lanțul primului cluster).
- **Ce se întâmplă:** oprire imediat după ce prima redenumire a scris intrarea `punct.ck.vechi` → pe disc `punct.ck` și
  `punct.ck.vechi` arată spre același lanț, iar `punct.ck.nou` e întreg. La pornire `recover` vede `.vechi` + `path` și
  șterge `.vechi` → lanțul versiunii vechi e eliberat, deci `punct.ck` arată spre clustere libere; apoi șterge `.nou`
  întreg. La fel la a doua redenumire (`path` + `.nou` spre același lanț). Rezultat: nicio versiune bună, iar fișierul
  rămas se va amesteca cu ce se scrie mai departe. Fereastra e mică (câteva scrieri de sector), dar e la fiecare punct de
  control al rulărilor de ore și la orice `write_safe`.
- **SIMULARE pe procesor** (`model_scriere_sigura.py` → `rezultat_model_scriere_sigura.txt`; predicția în `PREDICTIE-2.md`:
  cel puțin 2): pe un disc care scrie în ordine, **4 din cele 13** puncte de tăiere lasă fișierul fără nicio versiune bună
  (2 la fiecare redenumire); pragul (≥ 1) e trecut, deci constatarea rămâne.
- **Gravitate:** pierdere de date. **Sigur** (drumul urmărit de două ori; modelul îl confirmă). **Probabil** pentru cât de
  des (fereastră scurtă).
- **Reparația:** în `recover`, înainte de a șterge `.vechi` sau `.nou`: dacă arată spre același prim cluster ca `path`, se
  șterge doar intrarea din dosar, fără lanț (o operație nouă în FAT32, „scoate numele”); dacă `path` are mărimea 0 și `.nou`
  e întreg, se termină redenumirea. Mai sigur: un capăt al fișierului (mărimea + SHA-256) scris la sfârșit, ca `recover`
  să știe când un `.nou` e întreg.
- **Proba în QEMU:** imagine pregătită din Linux (mtools sau un script mic): `punct.ck` + `punct.ck.vechi` spre același
  lanț și un `punct.ck.nou` întreg; la pornire `recover`, apoi `fsck.fat`: azi „cluster liber folosit” și ambele versiuni
  pierdute; după reparație versiunea nouă întreagă.

### Z9-2 · Ordinea „date → FAT → intrare” nu e garantată pe un SSD cu cache volatil
- **Unde:** `kernel/src/fs/fat32.rs:5-8` (regula scrisă: o scriere întreruptă lasă doar clustere pierdute) față de
  `write` (`:823-913`), `rename`, `remove`: nicio golire între pași; `kernel/src/drivers/nvme.rs:53` și `:215` (golirea
  doar la cerere, când SSD-ul are cache volatil); `write_safe` golește doar după datele noi și după cele două redenumiri.
- **Ce se întâmplă:** fără golire sau FUA între pași, un SSD cu cache volatil poate pune pe disc orice parte din scrierile
  de după ultima golire. Regula din comentariu ține doar pe un disc care scrie în ordine. În model (aceeași simulare, partea
  2), din 162 de stări posibile după o tăiere, **93** lasă `punct.ck` fără nicio versiune bună (51 spre clustere libere,
  37 gol, 5 lipsă) și doar 69 au versiunea veche sau nouă; la fel pentru rapoarte (mărimea nouă, datele vechi).
- **Gravitate:** pierdere de date. **Probabil** (depinde de SSD: bitul VWC din identificare; Kingston-urile obișnuite au
  cache volatil — nemăsurat aici).
- **Reparația:** golire după fiecare redenumire din `write_safe` (cost: câteva goliri pe punct de control, nimic față de
  GiB-ii scriși), sau scrierea sectoarelor de FAT și de dosar cu FUA; rândul `hw` să spună dacă discul are cache volatil.
- **Proba în QEMU:** NVMe în QEMU cu `cache=writeback` și oprirea brutală a mașinii la momente întâmplătoare în timpul
  unui `write_safe` în buclă, apoi `fsck.fat` și citirea fișierului; numărul de cazuri fără versiune bună.

### Z9-3 · Nu există nicio verificare a sistemului de fișiere la pornire, deși codul se bazează pe una
- **Unde:** comentariile din `kernel/src/fs/fat32.rs:7-8`, `:526`, `:590`, `:916`, `:1002` („fsck le ia înapoi”, „fsck
  repară”); singurele `fsck` din depozit sunt în testele din Linux (`tools/after-*.sh`); montarea (`kernel/src/fs/mod.rs:66`)
  citește doar sectorul de pornire și `cyber.rw`.
- **Ce se întâmplă:** fiecare oprire în mijlocul unei scrieri lasă clustere pierdute care nu se mai întorc (pe 93 GiB, ani
  de zile); un fișier cu două nume după o redenumire tăiată rămâne așa, iar prima ștergere a unuia dintre nume îl strică pe
  celălalt (mecanismul din Z9-1, la orice fișier).
- **Gravitate:** mărunt (loc) singur; pierdere de date împreună cu Z9-1. **Sigur.**
- **Reparația:** la montarea lui `/disk` (și a stick-ului), o verificare scurtă: lanțurile tuturor intrărilor, clustere
  folosite de două intrări (raportate, nu șterse), clustere ocupate fără proprietar (eliberate), un rând în `hw` și în raport.
- **Proba în QEMU:** imagine cu clustere pierdute și un lanț comun la două nume: la pornire rândul verificării; după
  reparație `fsck.fat` curat.

## Zona 10 — ceasul și timpii

### Z10-1 · Ceasul de la care se iau termenele listei pierde timp când procesorul 0 ține întreruperile oprite
- **Unde:** `kernel/src/time.rs:42` (`uptime_ms` = întreruperile ceasului ×10 ms), `kernel/src/arch/x86_64/apic.rs:507`
  (doar procesorul 0 numără, 100 pe secundă); folosit de ceasul de siguranță (`auto.rs:1073-1112`), de `ore-max`
  (`urgenta.rs:271`, `:819`), de timpii rândurilor. Ceasul după TSC (`time::since_boot_us`) există și e deja folosit la
  ceasul antrenării (`gpu_i14.rs:18011-18016`).
- **Ce se întâmplă:** cât procesorul 0 stă cu întreruperile oprite mai mult de 10 ms (încuietori cu întreruperile oprite,
  parcurgerea listei de blocuri libere din P6-444 / P6-470), bătăile se pierd; ceasul listei și `ore-max` vin mai târziu
  decât scrie, iar duratele din raport ies mai mici (inclusiv cele 6 135–6 219 s ale notării din Z3-1).
- **Gravitate:** mărunt. **Probabil** (cât se pierde pe placă nu e măsurat).
- **Reparația:** `uptime_ms` din TSC (măsurat la pornire) pentru toate termenele; bătăile rămân doar pentru planificator;
  în raport, o dată pe rând, diferența dintre cele două ceasuri.
- **Proba în QEMU:** un rând care ține încuietoarea memoriei mult (testul `heap` cu listă lungă) și comparația
  `uptime_ms` / `since_boot_us` înainte și după.

### Z10-2 · Durata unui rând peste o repornire se ia din ceasul calculatorului, care poate sări înapoi
- **Unde:** `kernel/src/shell/ciclu.rs:86-97` (`too_long`: `inceput=` și acum din RTC; „un ceas mers înapoi nu e niciodată
  prea lung”), `kernel/src/drivers/rtc.rs:40-61` (ora citită așa cum o lasă Windows: ora locală, cu ora de vară).
- **Ce se întâmplă:** la trecerea la ora de iarnă, sau când Windows corectează ceasul înapoi, rândul în lucru primește
  timp în plus (o oră); un ceas resetat (baterie, setări BIOS) dă un `acum` mai mic decât `inceput=` → `too_long` nu mai
  oprește nimic până la următorul început. Trecerea peste miezul nopții e în regulă (calculul e pe zile întregi; la fel
  `secs_until` din `lucrare.rs:243` și `hhmm_plus` din `coada.rs:503`).
- **Gravitate:** mărunt. **Sigur** pentru mecanism.
- **Reparația:** un `acum` mai mic decât `inceput=` = început nou de la `acum` (cu un rând „ceasul a mers înapoi”), nu
  „niciodată prea lung”; în aceeași pornire, durata din TSC.
- **Proba în QEMU:** două porniri cu `-rtc base=` diferit (a doua mai devreme) și un rând de coadă rămas `in lucru`.

### Z10-3 · Fără ceas, rapoartele se numesc `raport-00000000-0000…`
- **Unde:** `kernel/src/shell/auto.rs:1172-1176` (`date_stamp`), `:197` (`free_name`).
- **Ce se întâmplă:** un ceas care nu se citește dă nume care nu se mai suprapun (`free_name`), dar se așază înaintea
  tuturor celorlalte; cine caută „ultimul raport” după nume îl ia pe altul.
- **Gravitate:** mărunt. **Probabil** (n-am găsit în OS un cititor care sortează după nume; scriptul din Windows nu l-am citit).
- **Reparația:** fără ceas, numele ia numărul pornirii (sau secundele de la pornire) după un prefix care se sortează după
  cele cu dată.
- **Proba în QEMU:** pornire cu ceasul blocat (fără RTC valid) și lista automată.

## Zona 11 — reluarea antrenării din punctul de control (`reia`, faza pe bucăți → faza a doua)

Ce se păstrează (citit în `gpu_i14.rs:21589-21673`, `reluare.rs:116-158`): greutățile, m, v, `adam_t`, pasul, pierderile,
normele și secundele ceasului rețetei (TSC, deci rata după ceas continuă pe aceiași biți); loturile se refac din pas.
Pașii dintre ultimul punct și tăiere se refac; rândurile raportului din bucata tăiată se pierd (Z5-1). Trecerea faza pe
bucăți → simboluri (`change` în `decide`, `ckpt_513_after_patches`) e judecată la fel în `decide` și în `ckpt_513_find`.

### Z11-1 · O rulare pe ferestrele pachetului fără `--start-pachet` se poate relua pe alt pachet
- **Unde:** `kernel/src/drivers/gpu_i14.rs:15217` și `:15265` (`start_keys` primește SHA-ul pachetului doar cu
  `--start-pachet`), `:17591-17593` (semnătura spune doar „; ferestre pachet”, nu care pachet), `:21642-21646` (pachetul
  comparat doar dacă **ambele** părți au `start`); la fel pentru loturile luate de pe disc (`board_batches_513`, `:15250`).
- **Ce se întâmplă:** un rând `--pasi-513 N --punct-513 M --ferestre-pachet` tăiat la pasul k; până la reluare pachetul
  din `PACHET_513_DIR` e înlocuit (`antrenare copiaza-pachet` în altă listă, sau de mână). Reluarea găsește aceeași
  semnătură și merge mai departe de la pasul k pe ferestrele altui pachet, fără niciun rând care s-o spună. La fel cu
  `--start-pachet` și un punct de control scris înainte de P6-554 (fără `start`): primit.
- **Gravitate:** rezultat amestecat (o rulare de ore care nu mai e nici pe un pachet, nici pe celălalt). **Sigur** pentru
  mecanism; **probabil** cât de des.
- **Reparația:** în capul punctului de control, mereu, SHA-ul listei de ferestre (sau al pachetului) folosite, comparat la
  reluare; un punct fără el, la o rulare care îl are, e refuzat cu rândul „punct vechi, fără pachet”.
- **Proba în QEMU:** în SIMULARE (`sim_package_windows_513`): punct de control, pachetul de test schimbat, `reia`: azi
  continuă; după reparație „punctul de pe disc e al altui pachet”.

### Z11-2 · `decide` reia de la primul rând identic din listă
- **Unde:** `kernel/src/shell/reluare.rs:119` (`commands.iter().position(|c| *c == cmd)`).
- **Ce se întâmplă:** aceeași comandă de două ori în listă (de exemplu două bucăți la rând ale aceleiași rulări), tăiată în
  a doua → reluarea pornește de la prima, iar rândurile dintre ele se rulează din nou.
- **Gravitate:** mărunt. **Sigur.**
- **Reparația:** raportul ține și numărul rândului (`[i/total]` e deja scris la `auto.rs:280`); `decide` îl folosește.
- **Proba în QEMU:** scenariul listei cu același rând #513 SIM de două ori și oprirea în al doilea.

## Primele 10 (zonele 7–11), în ordinea gravității
Ordinea: pierdere de date, apoi blocaj, apoi rezultat amestecat / mărunt; în aceeași treaptă, „sigur” înaintea lui „probabil”.
1. **Z9-1** — `recover` după o redenumire tăiată șterge ambele versiuni ale punctului de control (pierdere de date, sigur;
   SIMULARE: 4 din 13 puncte de tăiere).
2. **Z9-2** — pe un SSD cu cache volatil ordinea „date → FAT → intrare” nu e garantată (pierdere de date, probabil;
   SIMULARE: 93 din 162 de stări fără versiune bună).
3. **Z7-3** — o cerere de memorie refuzată în nucleu = panică și lista întreagă INTRERUPT, fără motiv scris (blocaj, sigur).
4. **Z8-1** — `limine.conf` lipsește o clipă de două ori la fiecare pornire în modul `garda` (blocaj, sigur ca fereastră).
5. **Z7-1** — starea în RAM a probei `--stare-ram` rămâne fixată sub 4 GiB până la repornire, și la eșec la jumătate
   (blocaj pentru rândurile de după, sigur ca drum).
6. **Z8-2** — bucata `.punte-nou` rămasă e numărată ca ocupată și poate refuza copia care o înlocuiește (blocaj mărunt, sigur).
7. **Z11-1** — reluarea unei rulări pe ferestrele pachetului nu verifică pachetul (rezultat amestecat, sigur ca mecanism).
8. **Z9-3** — nicio verificare a discului la pornire, deși codul se bazează pe ea (mărunt singur, sigur; mărește Z9-1).
9. **Z8-3** — o listă scrisă pe jumătate rulează ca una întreagă (mărunt, probabil).
10. **Z10-1** — ceasul termenelor pierde bătăi când procesorul 0 ține întreruperile oprite (mărunt, probabil).

În afara listei, în ordine: Z7-2, Z10-2, Z11-2, Z7-4, Z10-3.

Ce nu am făcut: partea de siguranță — sărită. Scriptul din Windows (`bucla-automata.ps1`) nu l-am citit. Nimic nu e
probat pe placă sau în QEMU; singura rulare e modelul de pe procesor din acest dosar.
