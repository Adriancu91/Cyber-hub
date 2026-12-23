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

## Primele 10 (provizoriu: doar zona 1 parcursă)
1. Z1-1 — scrieri de 4 KiB pe comandă (lent; cauza principală rămasă).
2. Z1-2 — așteptarea greșită după P6-592 (lent; copia mare tot ~17 min).
3. Z1-5 — citirea mare probată, dar oprită (lent).
4. Z1-3 — 6 scrieri mici la fiecare bucată (lent).
5. Z1-4 — căutarea căii la fiecare bucată (lent).
6. Z1-7 — așteptarea USB care învârte procesorul și ține toate controlerele (mărunt).
7. Z1-6 — locul liber / prima căutare de clustere (mărunt).
