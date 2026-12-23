# CONSTATARI — revizie de cod, doar citire, Cyber Universe OS (`main`)

Sesiunea `e25-revizie-os`. Totul e **citire de cod** și **SIMULARE pe procesor** (un model de cost), nimic rulat pe placă.
Codul citit: `Adriancu91/cyber-universe`, `main` la `eea08362` (23 dec 2026, după P6-592). Fără observații de stil.
Gravitate: **pierdere de date / blocaj / lent / mărunt**. „Sigur” = drumul urmărit de două ori; altfel „probabil”.

## Zona 1 — scrierea pe stick (FAT) — parcursă 23 dec 2026

Măsurătorile folosite (din hub, nu din memorie): `copiaza` la `cand-801d` a scris 344 457 216 octeți în bucăți de 64 KiB
între 13:32:12 și 13:55:50 (`placa/COADA.md`, 23 dec 14:01; `posta/centru.md` M-4); `antrenare model-pe-stick`
(392 MB, bucăți de 1 MiB, scris + recitit): 778 s și 938 s pe 18 dec, 1102 s pe 21 dec (`rezultate/os-automat/2026-12-18`,
`…/2026-12-21/ciclu-20261221-0157.txt`); citirea de pe stick ~5 MB/s cu comenzi de 4 KiB (`antrenare copiaza-pachet`,
`…/2026-12-20/ciclu-20261220-1256.txt`); `usb citire mare` pe placă: 9800 ms → 1070–1200 ms la aceeași încărcare
(`rezultate/2026-10-29-workstation-kronos-gpu/REZULTAT.md`, `rezultate/2026-11-01-workstation-477-i4/REZULTAT.md`).
Modelul: `model_stick.py` (rezultatul în `rezultat_model_stick.txt`, predicția în `PREDICTIE.md`).

**Răspunsul pe scurt (probabil, din model):** la `cand-801d` timpul copiei se ducea ~53 % în scrierile de date de 4 KiB,
~20 % în scrierile mici de FAT / FSInfo / intrare (câte 6 la fiecare bucată de 64 KiB), ~12 % în parcurgerea lanțului și
~15 % în celelalte citiri. Bucățile de 1 MiB (P6-591) au luat aproape tot câștigul posibil fără schimbarea driverului
(×1,7); P6-592 mai adaugă ~1 % la bucăți de 1 MiB. **Pe `main`, copia de 392 MB ar ține tot ~17–18 minute (~0,37 MB/s).**
Ce a rămas e comanda USB de 4 KiB: ~96 000 de scrieri × ~10 ms. Cu scrieri de 64 KiB pe comandă, între ×1 și ×17
(placa decide; la citire aceeași schimbare a dat ×9 pe placă).

### Z1-1 · Scrierea pe stick merge doar câte 4 KiB pe comandă
- **Unde:** `kernel/src/drivers/usb/storage.rs:11` (`MAX_SECTORS` = un cadru de 4 KiB) și `:437` (bucla `write`: un
  WRITE(10) de cel mult 8 sectoare, cu CBW + date + CSW și așteptare după fiecare).
- **Ce se întâmplă:** orice fișier mare scris pe stick (copia punții, `model-pe-stick`, punctele de control pe stick) →
  ~256 de comenzi pe MiB; pe placă o comandă de scriere iese ~10 ms (potrivit pe cele două măsurători; 4,5–10,4 ms după
  care rulare `model-pe-stick` se ia) → plafon ~0,4 MB/s, oricât de bun ar fi FAT-ul.
- **Gravitate:** lent (cauza principală care a rămas după P6-592). **Sigur** pentru numărul de comenzi; **probabil**
  pentru timpi.
- **Reparația:** scrierile prin cadrul de 64 KiB aliniat pe care îl are deja citirea mare (`alloc_big`, `bot.big`):
  WRITE(10) de până la 128 de sectoare. Ca la citire (D-013): întâi variantă aleasă din consolă („usb scriere mare”),
  probată pe placă cu `usb timp`, abia apoi implicită.
- **Proba în QEMU:** o copie de 24 MiB pe imaginea de stick și rândul `usb timp`: azi ~6 144 de scrieri de date, după
  reparație ~384. Pentru timp: discul de stick al QEMU cu limită de comenzi (`-drive …,throttling.iops-total=100`), ca
  o comandă să coste ~10 ms ca pe placă; copia trebuie să scadă de ~16 ori la același număr de octeți.

### Z1-2 · Explicația „încetineala = parcurgerea lanțului, reparată în P6-592” e doar o parte
- **Unde:** `docs/plans/P6-591.md` („De ce era scrierea pe stick atât de lentă”), comentariul `kernel/src/fs/fat32.rs:49-53`,
  `stare/cyber-universe.md` (hub, rândul „Răspuns”).
- **Ce se întâmplă:** centrul poate crede că după candidatul cu P6-592 `copiaza` de sute de MB se termină în câteva
  minute și o folosește din nou pentru modele; după model ține tot ~17–18 minute (puntea rămâne liberă, P6-591).
- **Gravitate:** lent (și o așteptare greșită la placă). **Probabil** (model potrivit pe 2 măsurători; verificarea:
  `model-pe-stick` prezis 1 073 s, măsurat 778–1 102 s).
- **Reparația:** până la Z1-1, de spus în stare că P6-592 a scos parcurgerea lanțului, dar viteza pe stick rămâne
  ~0,4 MB/s; prima copie mare după candidat să fie măsurată (rândul `copiaza … gata, N octeti, T s` din `punte.txt`).
- **Proba în QEMU:** aceeași copie de 24 MiB cu `CHAIN_STEPS` (testul `fat-mare` îl are) și `usb timp`: pașii prin FAT
  scad, scrierile de date rămân 6 144 — adică partea mare a timpului rămâne.

### Z1-3 · Fiecare `write` rescrie de 3 ori aceleași sectoare mici (FAT de 2 ori, FSInfo, intrarea din dosar)
- **Unde:** `kernel/src/fs/fat32.rs:557-583` (`alloc_run`: sectorul FAT citit + scris pe fiecare copie, apoi FSInfo
  citit + scris, `:483`), `:903` (`set_fat_keep`: același sector FAT, iar citit + scris pe fiecare copie), `:907`
  (`update_entry`: citit + scris).
- **Ce se întâmplă:** 6 scrieri de un sector + 7 citiri la fiecare apel `write` care crește fișierul, oricât de mică e
  bucata. La 64 KiB era 27 % din scrieri; pe flash rescrierea aceluiași sector e tiparul cel mai scump (cea mai lungă
  scriere măsurată pe placă: ~770 ms, `usb: scrieri … cea mai lunga 770.0 ms`).
- **Gravitate:** lent (la 1 MiB ~2–3 %; mare pentru cine scrie în bucăți mici). **Sigur** (numărul), probabil (timpul).
- **Reparația:** legăturile noi și legătura vechiului capăt într-o singură citire + scriere a sectorului FAT pe copie;
  FSInfo (doar un indiciu, după specificație) scris la `flush` / `rename`, nu la fiecare bucată. Ordinea date → FAT →
  intrare rămâne.
- **Proba în QEMU:** `fatwrite` / `fat-mare` cu numărarea comenzilor (ca în P6-442, „95 de comenzi SATA pe 2048 de
  clustere”): o bucată de 1 MiB la capăt = 256 de date + 2 scrieri mici în loc de + 6.

### Z1-4 · Fiecare `read` / `write` caută din nou calea, citind dosarele întregi câte 4 KiB
- **Unde:** `kernel/src/fs/fat32.rs:828` (`write`) și `:745` (`read`) → `lookup` → `read_dir` (`:211`): fiecare cluster de
  dosar de pe cale (32 KiB = 8 comenzi de citire).
- **Ce se întâmplă:** `/usb/punte/x` = 16 citiri înainte de fiecare bucată; la citirea punții în bucăți de 64 KiB
  (`READ_MAX`) asta dublează comenzile; un dosar cu multe fișiere (`/usb/auto` cu rapoarte) are mai multe clustere.
- **Gravitate:** lent (mic la 1 MiB, ~1,5 %). **Sigur.**
- **Reparația:** ține minte intrarea ultimului fișier găsit (calea, locul intrării), uitată la orice schimbare de dosar
  (creare, ștergere, redenumire, creșterea dosarului).
- **Proba în QEMU:** numărul de citiri USB la recitirea a 24 MiB în bucăți de 64 KiB: azi ~2× față de date.

### Z1-5 · Citirea mare de pe stick e probată pe placă de două ori, dar tot oprită
- **Unde:** `kernel/src/drivers/usb/storage.rs:19` (`BIG_READS` = false) și comentariul de la `:13-17` (D-013: „devine
  implicită după ce citește corect pe placă”).
- **Ce se întâmplă:** recitirea copiei (faza „recitesc”) = ~96 000 de citiri de 4 KiB ≈ 77 s în loc de ~8 s; la fel orice
  încărcare de pe stick. Pe 29 oct și 1 nov a mers pe placă fără nicio eroare USB, de ~9 ori mai repede.
- **Gravitate:** lent. **Sigur** (codul); câștigul măsurat pe placă.
- **Reparația:** decizia centrului: să devină implicită (sau măcar pentru `copiaza` și `model-pe-stick`).
- **Proba în QEMU:** există deja varianta; scenariul cu `usb citire mare` înaintea unei recitiri de 24 MiB, la octet.

### Z1-6 · Locul liber și prima căutare de clustere citesc FAT-ul sector cu sector
- **Unde:** `kernel/src/fs/fat32.rs:1044` (`space`: tot FAT-ul în cereri de 64 KiB, adică 16 comenzi de 4 KiB fiecare) —
  chemat de 2 ori la fiecare `copiaza` (`punte/src/lib.rs:582`, la început și la `begin_write`); `:532` (`alloc_run`:
  cu indiciul FSInfo necunoscut, 0xFFFFFFFF, pornește de la ultimul cluster și trece prin tot ce e ocupat, un sector de
  512 octeți pe comandă).
- **Ce se întâmplă:** pe un stick de N GB cu clustere de 32 KiB, FAT-ul are N × 128 KiB → `space` ≈ N × 32 de comenzi
  (pe 64 GB: ~2 000, ~1,6 s); prima alocare după pornire poate citi mii de sectoare FAT unul câte unul.
- **Gravitate:** mărunt (secunde, o dată). **Sigur.**
- **Reparația:** numărul de clustere libere ținut în memorie după prima numărare (actualizat la `alloc_run` /
  `free_chain`); căutarea de clustere cu citiri de mai multe sectoare FAT odată.
- **Proba în QEMU:** imagine de stick cu FSInfo pus pe necunoscut și numărul de citiri la primul `write`.

### Z1-7 · Așteptarea unei comenzi USB învârte procesorul și ține încuietoarea tuturor controlerelor
- **Unde:** `kernel/src/drivers/usb/xhci.rs:86` (`wait_ms`: buclă cu `spin_loop`, fără somn) și
  `kernel/src/drivers/usb/mod.rs:130` (`with_controller` ține `CONTROLLERS` pe toată comanda, pentru toate controlerele).
- **Ce se întâmplă:** cât ține o copie de ~17 minute, un procesor e ocupat 100 % doar cu așteptarea stick-ului; tastatura
  (firul de la `usb/mod.rs:106`, la 8 ms) și orice alt dispozitiv USB, chiar de pe alt controler, așteaptă după fiecare
  comandă; o comandă care nu mai vine ține totul până la 3 × 5 s (CBW, date, CSW).
- **Gravitate:** mărunt (blocaj scurt). **Sigur** pentru drum, probabil pentru efectul la tastatură.
- **Reparația:** o încuietoare pe controler; în așteptare, după primele ~100 µs, `yield_now` / somn scurt.
- **Proba în QEMU:** stick cu limită de comenzi (ca la Z1-1) + tastatura QEMU: întârzierea tastelor cât merge copia.

## Zona 2 — `actualizeaza` și coada din hub — parcursă 23 dec 2026

Citit: `kernel/src/shell/coada.rs` (tot), `ciclu.rs` (`begin`, `resume`, `decide`, `report`), `user/src/bin/actualizeaza.rs`
(`main`, `run`, `repair`, mutarea fișierelor; **fără** partea de semnături și chei), `gh-ia.rs` (`--hub-ia`, coduri 404),
`kernel/src/versiune.rs`, `boot/limine/limine.conf`; în hub `placa/coada-os.md` și `placa/coada-os-stare.md`.

### Z2-1 · Versiunea cerută e întrebată pe GitHub înainte să se vadă că e deja pe stick; o lipsă sau o pană de rețea = eșec de ciclu
- **Unde:** `user/src/bin/actualizeaza.rs:555` (`run`: întâi `releases/tags/<tag>`, abia la `:653` comparația cu
  `VERSIUNE` de pe stick; fără nicio reluare la o eroare de rețea) → `kernel/src/shell/ciclu.rs:1481-1486` (`begin`:
  cod ≠ 0 → „CICLU OPRIT la actualizare”) → `coada.rs:287` (`end_of`: ESUAT) → `coada.rs:242-253` (`failures_in_a_row`:
  e numărat ca eșec, nu ca „rand gresit”).
- **Ce se întâmplă:** candidatul de pe stick, cu care OS-ul chiar rulează, e scos de pe GitHub (Q-19, 23 dec 13:18) sau
  GitHub nu răspunde o dată → rândul e ESUAT fără să fi rulat nimic; două astfel de rânduri la rând opresc toată coada
  („2 esecuri la rand”) până la Adrian. Partea de ștergere a fost păzită de laborator (P6-TUF-120), dar OS-ul pică la fel
  la orice altă lipsă (o versiune ștearsă de mână, o pană de rețea, limita de cereri 403).
- **Gravitate:** blocaj. **Sigur** (urmărit de două ori; se potrivește cu rândul Q-19 din `coada-os-stare.md`).
- **Reparația:** (a) înainte de GitHub: dacă rândul cere versiunea pe care o arată deja stick-ul (eticheta ținută minte
  de `actualizeaza` la ultima punere reușită, lângă `VERSIUNE`), testul pornește fără descărcare; (b) 2–3 reluări cu
  pauză la erorile de rețea; (c) un ESUAT „la actualizare, nimic rulat” numărat ca rând neajuns, nu ca eșec de ciclu.
- **Proba în QEMU:** scenariul cozii cu serverul de proba (cel din `update` / `ghpush`) care dă 404 la
  `releases/tags/<tag>` pentru versiunea deja pe imagine: rândul trebuie să ruleze; cu două 404 la rând coada nu se oprește.

### Z2-2 · Dacă fișierul de stare din hub dispare sau e scurtat, rândurile vechi din coadă pornesc din nou
- **Unde:** `kernel/src/shell/coada.rs:554` (`round`: starea lipsă = text gol) și `:391` (`append_state`: starea
  lipsă = fișier nou, doar antetul + rândul de acum, trimis peste cel din hub); `coada.rs:265-270` (`next`: un rând fără
  capăt în stare e „de pornit”). `gh-ia --hub-ia` dă codul 4 la orice 404 (`user/src/bin/gh-ia.rs:108-112`).
- **Ce se întâmplă:** starea are capetele Q-9…Q-19, iar `coada-os.md` păstrează rândurile Q-9…Q-19. Dacă starea e mutată,
  redenumită, arhivată sau scurtată (curățenia unui fișier lung, `REGULI.md` §9) cât coada păstrează rândurile vechi →
  la runda următoare OS-ul ia Q-9, apoi Q-10 (`cand-787a`, o listă de antrenare de ore): pune pe stick un candidat vechi și
  rulează din nou pe placă; iar `append_state` rescrie starea din hub doar cu rândul nou.
- **Gravitate:** blocaj (ore de placă pe o versiune veche; posibil și rezultate amestecate). **Sigur** pentru drum;
  declanșarea e **probabilă** (ține de o mișcare a centrului).
- **Reparația:** OS-ul ține pe stick lista capetelor lui (`Q-<nr>` + capăt), le adună cu cele din hub (oricare spune
  „terminat” = terminat) și nu rescrie niciodată starea din hub de la zero când are o copie locală; la starea lipsă cu
  capete locale: „coada: OPRITA (starea din hub a dispărut)” în loc de pornire.
- **Proba în QEMU:** testul de sine al cozii cu starea golită după GATA: `next` trebuie să dea `Empty` din copia locală;
  scenariul cozii cu serverul de probă care dă 404 la `coada-os-stare.md` după ce a primit capete: niciun rând repornit.

### Z2-3 · Pe stick există o clipă în care `boot/kernel` (sau `BOOTX64.EFI`, `limine.conf`) lipsește
- **Unde:** `user/src/bin/actualizeaza.rs:755-771` (pentru fiecare fișier: vechiul → `.vechi`, apoi `.nou` → numele lui;
  între cele două redenumiri numele nu există); `boot/limine/limine.conf` are o singură intrare, `boot():/boot/kernel`,
  `timeout: 0` (fără intrare spre `boot/vechi/`).
- **Ce se întâmplă:** o pană de curent sau o repornire forțată exact între cele două redenumiri ale aceluiași fișier
  (câteva comenzi USB, zeci de ms, de 5 ori la o actualizare) → la pornire Limine nu găsește nucleul / configurația /
  nu există deloc încărcătorul → OS-ul nu mai pornește, deci nici `repair` și nici revenirea nu rulează; placa rămâne în
  Windows până repară cineva de mână.
- **Gravitate:** blocaj (rar). **Sigur** pentru fereastră; **probabil** pentru ce face Limine fără fișier.
- **Reparația:** o operație de „înlocuire” în FAT32: intrarea din dosar a numelui vechi primește dintr-o singură scriere de
  sector primul cluster și mărimea fișierului `.nou`, apoi se șterge intrarea `.nou` și se eliberează lanțul vechi (numele
  există tot timpul); sau, pe stick, o a doua intrare Limine spre `boot/vechi/`.
- **Proba în QEMU:** `actualizeaza` pe imaginea de stick cu oprirea forțată a mașinii (ca P6-512, „scrierile nu se mai
  întorc”) după prima redenumire a lui `boot/kernel`; imaginea trebuie să pornească din nou.

### Z2-4 · Un rând de test pornește pe versiunea care rulează, chiar dacă pe stick e alta
- **Unde:** `kernel/src/shell/ciclu.rs:1495` (repornirea în versiunea de pe stick se cere doar pentru rândul `actualizare`
  sau când stick-ul e „în încercare”); `kernel/src/versiune.rs:33-37` (`restart_needed`).
- **Ce se întâmplă:** stick-ul are deja versiunea cerută (pusă de mână, sau confirmată), dar OS-ul pornit e alta (de pe
  discul propriu, sau din `boot/vechi/`) → `actualizeaza` spune „deja aceasta versiune”, testul rulează imediat pe
  nucleul vechi, iar rezultatul intră în hub sub numele versiunii cerute (cum au fost Q-9 / Q-10 pe os-786, nota din
  `placa/coada-os.md`). P6-569 doar scrie în stare ce OS a citit rândul.
- **Gravitate:** mărunt (rezultat pus pe altă versiune). **Probabil** (depinde de ce citește `record_at_boot` la pornirea
  de pe discul propriu).
- **Reparația:** pentru orice rând, nu doar `actualizare`: dacă `restart_needed()` spune altă versiune, repornire în cea de
  pe stick (cu cheia `coada-reporneste`), altfel ASTEAPTA.
- **Proba în QEMU:** imagine de stick cu `VERSIUNE` schimbat față de cel de la pornire și un rând `uptime`: rândul nu trebuie
  să ruleze pe loc.

### Z2-5 · Un rând nou cu un număr deja folosit e sărit fără niciun semn
- **Unde:** `kernel/src/shell/coada.rs:265-273` (`next`: un `Q-<nr>` care are capăt în stare e sărit; capetele nu țin data).
- **Ce se întâmplă:** centrul curăță rândurile vechi din `coada-os.md` și refolosește un număr (de exemplu un nou Q-5) →
  starea are deja „Q-5 · GATA” din altă zi → rândul nu rulează niciodată și coada spune „nimic de făcut”.
- **Gravitate:** mărunt. **Sigur.**
- **Reparația:** OS-ul scrie în stare, o dată, „Q-<nr> sărit: are capăt de la <ora>” când un rând cu capăt are alt text
  decât cel cu care a pornit (textul rândului ținut lângă capăt, prescurtat).
- **Proba în QEMU:** testul de sine al cozii: rând schimbat sub un număr cu GATA → `next` dă o notă, nu `Empty` mut.

## Zona 3 — lista automată — parcursă 23 dec 2026

Citit: `kernel/src/shell/auto.rs` (tot: `run_if_present`, `parse`, `allowed`, ceasul, `stay_on`, `finish`, `close_list`,
`Report`), cine împinge ceasul (`grep push_safety_clock / keep_alive` în tot nucleul); în hub rândurile Q-7, Q-14, Q-16,
Q-18 din `placa/coada-os-stare.md` (duratele notărilor).

### Z3-1 · Notarea Kronos (`run kronos … --note-kronos`) nu poate împinge ceasul listei, iar ține deja 87 % din maximul lui
- **Unde:** `kernel/src/shell/auto.rs:38` (`MAX_MINUTES` = 120), `:202` (ceasul pus o dată, pentru toată lista), `:1052`
  / `:1064` (`keep_alive`, `push_safety_clock`): îl împing doar testul pe placă, `live`, `lucrare`,
  `antrenare model-513` / `model-pe-stick`, `instaleaza-os` și pasii #513 din nucleu; un program din `/bin` (`kronos`)
  rulat prin `dispatch` (`:387`) nu are cum.
- **Ce se întâmplă:** rândurile de note au ținut 6 135–6 219 s (102–104 min; Q-7, Q-14, Q-16, Q-18) într-o listă cu
  `ceas 120`. O notare cu ~16 minute mai lungă (alt model, mai multe texte, procesorul ocupat de altceva) → ceasul
  repornește calculatorul în mijlocul notării → INTRERUPT, notele pierdute, ~2 h de placă de refăcut; o listă cu note
  după un rând lung nu are deloc loc.
- **Gravitate:** blocaj (o rulare pierdută). **Sigur** pentru mecanism; depășirea e **probabilă**.
- **Reparația:** ceasul împins și de progresul unui program din listă (de exemplu la fiecare rând nou scris de program,
  cum face deja paznicul cu `mark_alive`), cu o limită pe rând; sau `kronos --note-kronos` lăsat să-și împingă ceasul la
  fiecare text notat.
- **Proba în QEMU:** scenariul `auto` cu `ceas-test-secunde 5` și un rând de program care scrie câte un rând pe secundă
  timp de 10 s: azi lista e tăiată (INTRERUPT); după reparație se termină.

### Z3-2 · Dacă marcajul `in-lucru.txt` nu se poate scrie, lista pornește din nou la fiecare repornire
- **Unde:** `kernel/src/shell/auto.rs:203-204` (crearea marcajului: rezultatul e ignorat, `let _ = …`); paza „lista nu
  rulează de două ori” (`:163-193`) se bazează doar pe marcaj.
- **Ce se întâmplă:** stick-ul plin (de exemplu după copii parțiale de sute de MB) sau o scriere refuzată → marcajul nu
  există → un rând care blochează sau ceasul de siguranță repornește mașina → la pornire `teste.txt` e tot acolo, fără
  marcaj → lista rulează iar de la început (inclusiv `test-placa`), din nou și din nou.
- **Gravitate:** blocaj (bucle de reporniri; teste pe placă repetate). **Sigur** pentru drum, **probabil** pentru
  declanșare (cere un stick plin sau o eroare de scriere).
- **Reparația:** dacă marcajul nu se scrie și nu se recitește, lista nu pornește: se redenumește (sau se șterge, ca în
  `close_list`) și rândul spune de ce; cel puțin rândurile `test-placa` refuzate.
- **Proba în QEMU:** scenariul `auto` cu stick-ul care refuză scrierile (`test_refuse_writes`, există) înainte de marcaj,
  plus `test-blocheaza`: după repornire lista nu trebuie să ruleze a doua oară.

### Z3-3 · Un `ceas` peste 120 (sau greșit) taie lista la 10 minute
- **Unde:** `kernel/src/shell/auto.rs:533-540` (`parse`: în afara 1–120 rămâne limita de dinainte, implicit 10 min, doar cu
  un rând „atentie” în raport).
- **Ce se întâmplă:** o listă pusă de mână în `teste.txt` cu `ceas 180` (de exemplu pentru două notări) → ceasul rămâne la
  10 minute → repornire după 10 minute, INTRERUPT. Rândurile cozii sunt păzite (`check_row` refuză orice „atentie”), dar
  lista de pe stick nu.
- **Gravitate:** mărunt (o rulare pierdută). **Sigur.**
- **Reparația:** o listă cu un rând de setare greșit nu pornește deloc (redenumită, cu motivul în raport), ca la coadă.
- **Proba în QEMU:** scenariul `auto` cu `ceas 500`: lista trebuie refuzată întreagă, nu rulată cu 10 minute.

### Z3-4 · Repornirea ceasului de siguranță nu golește discurile
- **Unde:** `kernel/src/shell/auto.rs:1108-1110` (ramura „lista nu a terminat la timp”: `reboot` fără `fs::flush_all()`;
  ramura `telecomanda` de la `:1105` îl are).
- **Ce se întâmplă:** ce se scria în acel moment pe discul propriu sau pe stick (un punct de control, rândurile unei rulări
  lungi) poate rămâne doar în memoria discului; după P6-512 `flush_all` nu mai așteaptă o încuietoare ocupată, deci nu
  e un risc să-l chemi aici.
- **Gravitate:** mărunt. **Probabil** (depinde dacă discul își golește singur memoria la repornire).
- **Reparația:** `let _ = fs::flush_all();` înainte de `reboot` și în această ramură.
- **Proba în QEMU:** scenariul `auto` cu ceasul depășit: în log apare rândul „golirea discurilor” înainte de repornire.

## Zona 4 — punctele de control și modelele pe discul propriu — parcursă 23 dec 2026

Citit: `kernel/src/shell/punct_control.rs` (`save_inner`, `load`), `kernel/src/fs/bucati.rs` (tot: `write_safe`,
`recover`, bucățile), `kernel/src/shell/antrenare_model513.rs` (`write_atomic`, `write_model_with`, `model_path`),
locul din `kernel/src/drivers/gpu_i14.rs:19215-19250` unde rularea #513 își scrie punctul și modelul; căutat
`fs::space` în tot nucleul.

### Z4-1 · Punctul de control într-un singur fișier e recitit abia după ce versiunea veche a fost ștearsă
- **Unde:** `kernel/src/shell/punct_control.rs:357` (`write_safe_parts`: `.nou` scris, apoi vechiul → `.vechi`, `.nou` →
  numele, `.vechi` șters — `kernel/src/fs/bucati.rs:146-162`), abia apoi `:364-367` (`load` + `same_bits`). Rularea #513
  merge pe acest drum: `gpu_i14.rs:19232` cheamă `save_with(…, CHUNK_MAX)`, iar 1,1 GB < `CHUNK_MAX` (4 GiB).
- **Ce se întâmplă:** o scriere care iese greșită pe disc (un sector stricat, o eroare de memorie, o scriere tăiată fără
  eroare) → recitirea spune „recitit, dar diferit” sau SHA-256 greșit → **punctul bun de dinainte e deja șters**, pe disc
  rămâne doar cel stricat; rândul din raport spune totuși „pasii continua; punctul vechi ramane” (`gpu_i14.rs:19247`),
  iar o reluare după o pană (`reia`) nu mai are de unde porni: orele de până atunci sunt pierdute.
- **Gravitate:** pierdere de date. **Sigur** (drumul urmărit de două ori; la forma în bucăți recitirea e corect înaintea
  indexului, `:415-444`).
- **Reparația:** la un singur fișier, recitirea (SHA-256 pe bucăți, ca la forma în bucăți) se face pe `.nou`, după golire
  și **înainte** de redenumiri; abia dacă e bun, vechiul iese.
- **Proba în QEMU:** `proba_bucati` / testul punctului de control cu o scriere stricată la octet după `write` (un comutator
  de test ca `test_refuse_writes`, care schimbă un octet): după eroare, vechiul punct trebuie să se încarce întreg.

### Z4-2 · O rulare lungă nu verifică dacă are loc pentru punctele ei de control
- **Unde:** niciun `fs::space` pe drumul rulării #513 (`gpu_i14.rs`, `punct_control.rs`; singurele verificări de loc
  sunt la copierile de date / pachete / modele pe stick). Un punct într-un fișier cere loc pentru vechi + nou (2 × 1,1 GB),
  modelele de la capăt se adună (`model_path`, până la `MODELS_MAX` pe pas), iar ștergerea lor cere cheia lui Adrian.
- **Ce se întâmplă:** discul propriu aproape plin → fiecare punct de control dă „EROARE la scriere … pasii continua” timp de
  ore → la o pană nu există punct nou de unde să se reia; la capăt, dacă și modelul dă „disc plin”, greutățile există doar
  în memorie și se pierd la repornire.
- **Gravitate:** pierdere de date (o rulare de ore). **Sigur** că verificarea lipsește; **probabil** că discul se umple
  (nu știu mărimea discului).
- **Reparația:** la pornirea rulării lungi: loc ≥ 2 × mărimea punctului + modelul + o rezervă, altfel rândul refuzat cu
  motivul (nimic scris în placă); la primul punct de control nereușit, un rând „pe parcurs” vizibil și oprirea la un loc
  sigur în loc de ore fără punct.
- **Proba în QEMU:** discul de test umplut până aproape de capăt și o rulare #513 de simulare: trebuie refuzată la început.

### Z4-3 · Un singur fișier de punct de control ține de 2–3 ori mărimea lui în memorie
- **Unde:** `kernel/src/shell/punct_control.rs:352-367` (tot fișierul în `bytes`, cât încă există punctul `c`; apoi `load`
  citește din nou tot fișierul și îl decodează într-un al doilea punct, pentru `same_bits`); `HEAP_MAX` = 8 GiB
  (`kernel/src/mem/heap.rs:33`).
- **Ce se întâmplă:** la 1,1 GB: ~2,2 GB la scriere și ~3,3 GB la recitire, pe lângă greutățile rulării; un model de ~2,5
  ori mai mare ar trece de 8 GiB la recitire → alocarea pică → panică → repornire în mijlocul rulării. Forma în bucăți
  (`:380-444`) merge deja pe bucăți, fără copia întreagă.
- **Gravitate:** blocaj la modele mai mari (azi încape). **Sigur** pentru copii; pragul e un calcul.
- **Reparația:** și la un singur fișier, `encode_stream` direct în `.nou` și recitirea cu SHA-256 pe bucăți (merge împreună
  cu Z4-1).
- **Proba în QEMU:** rândul `heap` al listei înainte și după un punct de control mare de simulare: vârful trebuie să scadă.

### Z4-4 · Modelul cu aceleași greutăți e rescris, cu o clipă în care lipsește
- **Unde:** `kernel/src/shell/antrenare_model513.rs:483-488` (`model_path` întoarce fișierul existent când greutățile
  sunt aceleași) → `:533` (`write_atomic` îl rescrie oricum) → `:173-176` (vechiul șters, apoi `.part` → numele);
  `:150-151` (un `.part` rămas e șters la scrierea următoare, nu pus la loc).
- **Ce se întâmplă:** `antrenare model-513` rulat a doua oară pe același punct rescrie ~392 MB fără nevoie; o pană exact
  între ștergere și redenumire lasă modelul doar ca `.part`, pe care scrierea următoare îl șterge.
- **Gravitate:** mărunt. **Sigur.**
- **Reparația:** aceleași greutăți (și aceleași chei) → nimic de scris; altfel înlocuirea dintr-o scriere (ca la Z2-3) sau
  un `.part` complet pus la loc la pornire.
- **Proba în QEMU:** `antrenare model-513` de două ori pe același punct de test: a doua oară zero scrieri pe disc
  (contorul de comenzi SATA, ca în P6-442).

## Zona 5 — rapoartele: ce se pierde la o oprire bruscă — parcursă 23 dec 2026

Citit: `kernel/src/shell/auto.rs` (`Report`, `progress`), `kernel/src/shell/randuri.rs` (`save`, `copy_pending`),
`kernel/src/drivers/gpu_i14.rs:20570-20592` (capătul rulării #513), `kernel/src/drivers/gpu_i6.rs:327-357`
(`panic_flush`), `kernel/src/main.rs:11455-11500` (panica), `kernel/src/log.rs` (inelul din memorie), începutul lui
`kernel/src/shell/raport.rs`.

**Ce rămâne după o oprire bruscă (sigur):** raportul listei până la ultimul `add` (fiecare bucată e scrisă și golită pe
loc), rândurile „pe parcurs” (la fiecare punct de control), pierderile ferestrelor (KPF1, P6-587, la fiecare punct),
jurnalul `gpu` (rândurile ținute se scriu și la panică, dacă discurile sunt libere). **Ce se pierde:** vezi mai jos.

### Z5-1 · Rândurile unei rulări lungi stau în memorie până la capătul ei
- **Unde:** `kernel/src/drivers/gpu_i14.rs:20586` (`randuri::save(board, lines)` doar după ultimul pas); `lines` se
  umple pe toată rularea (745 de locuri `lines.push` în fișier); `kernel/src/shell/randuri.rs:76` (`save` scrie tot o dată).
- **Ce se întâmplă:** o rulare #513 de 6 ore oprită de paznic, de o panică, de ceasul listei sau de o pană → se pierd
  toate rândurile pașilor; rămân doar rezumatele de la punctele de control. La 1.6 s-au pierdut 5 010 rânduri la scrierea
  de la capăt (nota `C-201_jurnalul_gol`); P6-510 a păzit acel moment, nu orele dinainte.
- **Gravitate:** pierdere de date (rândurile de diagnostic ale nopții). **Sigur.**
- **Reparația:** rândurile adăugate pe parcurs în fișierul de pe discul propriu (de exemplu la fiecare 100 de rânduri sau la
  fiecare punct de control, în același fișier `…-randuri-513.txt`), iar `save` de la capăt doar completează și copiază pe
  stick.
- **Proba în QEMU:** rularea de simulare `test-placa-sim --sim-randuri` tăiată de ceas în mijloc (`ceas-test-secunde`): la
  pornirea următoare fișierul de rânduri există pe disc și are rândurile până la tăiere.

### Z5-2 · O singură scriere nereușită a raportului oprește tot restul raportului listei
- **Unde:** `kernel/src/shell/auto.rs:1145-1151` (`Report::add`: la prima eroare `ok = false`; toate `add`-urile de după,
  până la `REZULTAT`, nu mai scriu nimic, fără reîncercare).
- **Ce se întâmplă:** o comandă USB refuzată o singură dată în mijlocul unei liste de 6 ore → raportul de
  pe stick (care intră și în raportul ciclului din hub) se oprește acolo; restul rândurilor și `REZULTAT` apar doar pe ecran.
  Rândurile „pe parcurs” încă se scriu (alt `Report` la fiecare apel), deci raportul arată că lista a mers, dar nu ce a dat.
- **Gravitate:** pierdere de date (raportul). **Sigur.**
- **Reparația:** la eroare, o reîncercare la `add`-ul următor (nu oprire definitivă); după două la rând, raportul continuă pe
  discul propriu (`/disk/raport`), cu un rând care spune unde.
- **Proba în QEMU:** scenariul `auto` cu `test_refuse_writes(true)` pentru o singură scriere a raportului, apoi oprit: rândul
  `REZULTAT` trebuie să fie în raport.

### Z5-3 · Motivul unei panici pe placă nu ajunge în niciun fișier
- **Unde:** `kernel/src/main.rs:11477-11498` (mesajul doar în inel și pe portul serial; `raport.rs:9-10` spune de ce nu se
  scrie raport); `kernel/src/drivers/gpu_i6.rs:327-340` (`panic_flush` scrie deja, fără să aștepte vreo încuietoare, rândurile
  ținute ale jurnalului `gpu`, dar nu și rândul „PANIC …”).
- **Ce se întâmplă:** o panică în lista nesupravegheată → repornire după câteva secunde → raportul spune doar „INTRERUPT”,
  fără fișierul și rândul panicii; pe placă nu se vede ecranul, deci cauza se pierde.
- **Gravitate:** mărunt (diagnostic pierdut). **Probabil** (nu am urmărit dacă rândurile `error!` intră și în jurnalul `gpu`).
- **Reparația:** pe același drum fără încuietori ca `panic_flush` (doar când `vfs::idle()`), încă un rând: mesajul panicii și
  locul ei, în jurnalul `gpu` sau într-un fișier mic `auto/panica.txt` citit la pornirea următoare.
- **Proba în QEMU:** scenariul `auto` cu `test-panica` (există): după repornire, raportul are rândul panicii.

## Zona 6 — `antrenare model-pe-stick` și `antrenare copiaza-pachet` — parcursă 23 dec 2026

Citit: `kernel/src/shell/antrenare_pe_stick.rs` (tot), `kernel/src/shell/antrenare_copiaza_pachet.rs` (tot),
`antrenare_pachet.rs` (`check`: recalculează SHA-256 al fiecărui fișier de pe disc). Ce e bine și rămâne: ambele scriu
printr-un nume provizoriu (`.part` / `.tmp`), recitesc sau verifică înainte să spună „bun” și nu scriu peste un fișier
altfel decât prin redenumire; `copiaza-pachet` scoate întâi `SHA256SUMS`, ca o copie tăiată să nu fie luată drept pachet.

### Z6-1 · `model-pe-stick` nu verifică modelul de pe disc față de suma din momentul scrierii lui
- **Unde:** `kernel/src/shell/antrenare_pe_stick.rs:136-138` (suma sursei se calculează din ce se citește acum, iar copia e
  comparată doar cu ea); suma de la scriere există doar ca text în raportul rulării
  (`kernel/src/shell/antrenare_model513.rs:546`, „modelul KGR1 F32 scris: … SHA-256 …”), niciun fișier lângă model.
- **Ce se întâmplă:** un model stricat pe discul propriu după scriere (un sector, sau rescris ca la Z4-4) → e copiat pe stick,
  rândul spune „COPIAT SI RECITIT … ACEIASI OCTETI”, iar centrul îl duce la Kronos cu `cmp OK` (care compară tot cu stick-ul).
- **Gravitate:** mărunt (rar; dar ajunge la notare). **Sigur** pentru drum.
- **Reparația:** `write_model` scrie lângă model un `<model>.sha256` (o linie); `model-pe-stick` compară sursa cu el înainte de
  copie și trece suma în rândul lui, ca centrul să o poată pune în `placa/COADA.md`.
- **Proba în QEMU:** scenariul `antrenare-model-pe-stick` cu un octet schimbat în modelul de test după scriere: rândul trebuie
  să spună REFUZAT.

### Z6-2 · `model-pe-stick` ține 13–18 minute pe model (Z1 în practică)
- **Unde:** `kernel/src/shell/antrenare_pe_stick.rs:84-107` (`pass`: bucăți de 1 MiB scrise pe stick, apoi recitite), cu
  driverul de la Z1-1 / Z1-5.
- **Ce se întâmplă:** măsurat pe placă: 778 s, 938 s, 1 102 s pentru 392 MB; fără numere de pași (`antrenare model-pe-stick`)
  copiază toate modelele din `punct-513`, adică N × ~17 minute de listă. Modelul (Z1) spune ~1 000 s și pe `main`.
- **Gravitate:** lent. **Sigur** (măsurat).
- **Reparația:** cea de la Z1-1 (scrieri mari) și Z1-5 (citiri mari); până atunci, în listele centrului doar cu pașii ceruți.
- **Proba în QEMU:** cea de la Z1-1 (discul de stick cu limită de comenzi).

### Z6-3 · `copiaza-pachet` nu împinge ceasul listei
- **Unde:** `kernel/src/shell/antrenare_copiaza_pachet.rs:97-147` (`copy_file`) și verificarea de la capăt (`pk::check`, toate
  fișierele recitite): niciun `push_safety_clock` (`model-pe-stick` îl are, `:103`).
- **Ce se întâmplă:** copia vine de pe stick cu ~5 MB/s (citiri de 4 KiB, Z1-5), apoi se recitește tot de pe disc; un pachet de
  câțiva GB (bucăți de date pe lângă cei 392 MB ai startului) mănâncă din ceasul întregii liste înainte de primul test pe placă
  (care împinge ceasul doar de la pornirea lui) → o listă cu `ceas 30` poate fi tăiată chiar la copie.
- **Gravitate:** mărunt. **Sigur** pentru lipsă, **probabil** pentru tăiere (depinde de mărimea pachetului).
- **Reparația:** `push_safety_clock` la fiecare bucată, în copie și în recitire, ca la `model-pe-stick`.
- **Proba în QEMU:** scenariul `antrenare-copiaza-pachet` cu `ceas-test-secunde` mai scurt decât copia: azi INTRERUPT, după
  reparație se termină.

### Z6-4 · Locul liber cerut de `copiaza-pachet` nu numără fișierul vechi care stă până la redenumire
- **Unde:** `kernel/src/shell/antrenare_copiaza_pachet.rs:195-217` (`need` și `kept`: doar fișierele identice sunt scăzute);
  `copy_file` șterge fișierul vechi de același nume abia după ce `.tmp` e scris întreg (`:139-143`).
- **Ce se întâmplă:** alt pachet pe disc, cu un `start_f32.kgr` diferit (392 MB), și loc „la limită” → `SHA256SUMS` vechi e
  scos (`:226`), apoi copia startului dă „disc plin” → pe disc nu mai e niciun pachet bun (nici cel vechi, nici cel nou),
  iar antrenarea refuză până la o nouă copie. Sigur, nu greșit, dar pachetul vechi e pierdut fără nevoie.
- **Gravitate:** mărunt. **Sigur.**
- **Reparația:** după scoaterea `SHA256SUMS` vechi, fișierele vechi cu alt conținut nu mai valorează nimic: șterse înainte de
  copie (eliberează locul), sau numărate în `need`.
- **Proba în QEMU:** discul de test cu un pachet vechi și loc pentru un singur start: copia trebuie să reușească.

## Primele 10 (toate cele 6 zone parcurse), în ordinea gravității
Ordinea: pierdere de date, apoi blocaj, apoi lent; în aceeași treaptă, „sigur” înaintea lui „probabil”.
1. **Z4-1** — punctul de control #513 (un singur fișier) e recitit după ștergerea celui vechi: la o scriere greșită nu mai
   rămâne niciun punct bun, deși rândul spune „punctul vechi ramane” (pierdere de date, sigur).
2. **Z4-2** — rularea lungă nu verifică locul pentru punctele ei; pe un disc plin merge ore fără niciun punct (pierdere de
   date, probabil).
3. **Z5-1** — rândurile rulării #513 stau în memorie până la capăt; o oprire în timpul nopții le pierde pe toate (pierdere
   de date, sigur).
4. **Z5-2** — o singură scriere refuzată a raportului listei oprește tot restul raportului, cu `REZULTAT` cu tot (pierdere
   de date, sigur).
5. **Z2-1** — versiunea lipsă de pe GitHub / o pană de rețea = eșec de ciclu fără nimic rulat; două la rând opresc coada
   (blocaj, sigur, s-a întâmplat la Q-19).
6. **Z2-2** — starea cozii din hub mutată / scurtată = rândurile vechi (candidați vechi, antrenări de ore) pornesc din nou
   (blocaj, sigur ca drum).
7. **Z3-2** — marcajul listei nescris (stick plin) = lista rulează din nou la fiecare repornire (blocaj, sigur ca drum).
8. **Z3-1** — notarea Kronos nu poate împinge ceasul listei și e deja la 87 % din maximul de 120 de minute (blocaj, probabil).
9. **Z2-3** — la actualizare, o clipă în care nucleul / încărcătorul / configurația lipsesc de pe stick (blocaj rar).
10. **Z1-1** — scrierile pe stick merg câte 4 KiB pe comandă: cauza principală a încetinelii care a rămas după P6-592
    (lent, sigur ca număr de comenzi; împreună cu Z1-2: copia de 392 MB tot ~17 minute pe `main`).

În afara listei, în ordine: Z4-3 (memorie la modele mai mari), Z1-2, Z1-5, Z6-2, Z1-3, Z1-4, Z2-4, Z6-1, Z6-3, Z6-4, Z3-3,
Z3-4, Z4-4, Z5-3, Z1-7, Z1-6, Z2-5.

Ce nu am făcut: partea de siguranță (punte, chei, semnături, TLS, releu) — a centrului, sărită cu bună știință. Nimic nu
e probat pe placă; probele propuse sunt pentru QEMU.
