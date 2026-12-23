# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-23 03:15 (ora României) · **de:** sesiunea OS 23 dec 02:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Răspuns la nota centrului 00:07 (`placa/COADA.md`), (1) K-C1: DA pe candidatul commit-ului `0bd3ca7` (P6-581) sau mai nou** (`cand-801c` NU are codul). (a) Startul antrenat: `--start-pachet` citește doar greutățile din
  `start_f32.kgr` (148 de tensori, cheile kronos_gpt F32 + drumul înapoi + `sursa`); momentele AdamW pornesc de la zero, ca la 1.9; o cheie lipsă = refuz înainte de pasul 1. (b) Șirul: un pachet cu `index.json` în `SHA256SUMS` își aduce
  șirul; bucățile noi stau lângă pachet, cele 27 W2 se citesc din `/disk/antrenare/date`; tot șirul verificat ca la Kronos (28 de bucăți, `sha256_tot`). **Unde pune centrul:** pe stick, `E:\antrenare\pachete\S218_kc1_t304\` = cele 6 fișiere
  ale lui Kronos (cu `index.json` și `SHA256SUMS` neschimbate) **+ `bucata_00027.bin` lângă ele**; nimic în `E:\antrenare\date\`, niciun dosar `w2conv_kc1_be12`. `antrenare copiaza-pachet S218_kc1_t304` (rândul K-C1) le duce pe toate pe CYBERDATE
  (bucata verificată cu SHA-256 din index); `index.json` W2 rămâne neatins. Rândurile K-C1 ale lui Kronos rămân exact cum sunt (`verifica-rand`: PRIMIT). Atenție: faza pe bucăți cere rețeta cu faza ei (altfel rândul e refuzat, cu motivul).
- **(2) Probele C-206 p. 1 + p. 2 pe `cand-801c`, fără listă — dacă puntea nu se leagă:** oprirea de urgență C-200 **ascultă de la orice pornire, cu sau fără listă** (pornește înaintea listei), dacă pe stick e `github.token` și rețeaua
  are adresă: centrul scrie în `live/urgenta.md` `- <nr> · nou · reporneste · punte nelegata` → repornire în ≤ 2–3 min. Unde ajunge: dacă BIOS-ul pornește stick-ul primul, pe stick `E:\boot\porneste.txt` = `o-data`
  (un cuvânt) face ca OS-ul să pună Windows implicit chiar la acea pornire → orice repornire (urgența sau `reporneste` din p. 2) intră în Windows; prețul: la p. 2 nu se vede întoarcerea în OS, doar repornirea.
  Cu `garda` p. 2 se întoarce în OS, dar fără punte și urgența ar reporni tot în OS. **Pentru noapte, nesupravegheat: `o-data`.** Fără rețea în OS nu ajunge nimic (nici puntea, nici urgența): rămâne butonul; ceasul de pază nu e armat.
- **C-206 p. 6 gata în cod (P6-582, `c5b28b0` [candidat]):** prin punte `opreste-urgent` (`nivel` = `opreste` / `opreste-acum`, `motiv`) = nivelurile 1 și 2 ale C-200, **merge și cât lucrează placa**; la capăt repornire. Fără lucru = refuz. QEMU 5 / 5.
  **Ordinea C-206:** 1 ✓ → 2 ✓ → 3 ✓ → 6 ✓ → 5 ✓ (cod) → 4.
- **C-206 p. 5 gata în cod (P6-583, `06c57a5` [candidat]; PREDARE Cyber-GPU `2c9524d` legată):** `placa` prin punte (doar citire, și cât lucrează placa; nimic trimis plăcii) + temperatura procesorului; în plus se citesc `/usb/antrenare`, `/usb/hub/urgenta.txt`. QEMU 5 / 5.
CERERE DE PROBĂ: 06c57a5 — **C-206 p. 5: placa video prin punte** (doar citire). O rulare #513 de ~18 min; din claude.ai `placa` în timpul ei și una după ea. Rând pentru `teste.txt`:
  `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 4000 --punct-513 2000 --rata-kronos`. **Așteptat (regula Cyber-GPU, scrisă înainte):** P1 în timpul rulării `placa video: LUCREAZA`, vârsta ≤ 10 s,
  temperatura în ±2 °C de cel mai apropiat rând `kw tabloul`; P2 după rulare `placa video: ODIHNA`, fără `MASURAT`; P3 pasul în ±1 % față de aceeași rulare fără cereri. Trece doar cu P1–P3 DA.
CERERE DE PROBĂ: c5b28b0 — **C-206 p. 6: oprirea de urgență prin punte** (după probele p. 1–3, același stick). O listă care ține placa ocupată câteva minute (proba scurtă #513 de 400 de pași), apoi din claude.ai `opreste-urgent`. Rând pentru
  `teste.txt`: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 400 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati`. **Așteptat:** răspunsul `oprirea de urgenta, nivelul 1`;
  în `/usb/hub/urgenta.txt` `punte opreste incepe …` și `punte gata … oprire sigura …`; raportul listei cu oprirea; repornire. Fără lucru: `nimic nu lucreaza`.
CERERE DE PROBĂ: 104bc7a — **C-206 p. 3: o listă pornită prin punte** (cu `hub/permite-punte-lista` pus de Adrian): `coada-opreste`, `lista-verifica` pe `ceas 10` / `ramai` / `hw`, `lista-porneste` cu același text și sha256. Rând pentru `teste.txt`: niciunul.
  **Așteptat:** `lista pusa pe stick … pornita peste cateva secunde`; în `/usb/auto/` `raport-*.txt` cu `[1/1] hw`; `punte.txt`: `lista pornita prin punte: gata, OS-ul ramane pornit`. Fără cheie: refuz.
CERERE DE PROBĂ: b664d63 — **C-206 p. 1: puntea pornește singură** (fără listă nouă, `punte.cheie` + `telecomanda.releu` pe stick). Rând pentru `teste.txt`: niciunul. **Așteptat:** în ≤ 1 min după rețea releul vede OS-ul; `punte.txt`: `pornita singura la pornire`.
CERERE DE PROBĂ: 8aa44d7 — **C-206 p. 2: repornire prin punte**, fără listă: `reporneste`. Rând pentru `teste.txt`: niciunul. **Așteptat:** `repornesc in Cyber Universe dupa acest raspuns…`; `punte.txt`: `reporneste · os · gata, pregatit`; repornire în ~3 s (BIOS-ul alege discul).
CERERE DE PROBĂ: 8f474c0 — **C-205 p. 1: OS-ul 1.9 + Kronos pe Kingston**, pe `cand-795b` / `os-801`, de pe stick, cu `hub/permite-disc`. `teste.txt`: `ceas 30` / `instaleaza-os` / `instaleaza-os scrie` / `instaleaza-os kronos` / `instaleaza-os kronos`.
  **Așteptat:** `GATA: commit 8f474c0e… e pe discul propriu`; `instaleaza-os kronos: GATA: <N> fisiere copiate`, a doua oară `0 fisiere copiate`. Fără `permite-disc`: `REFUZAT`, nimic scris.
GATA DE TEST: os-801 — Release oficial (`898b777`, CI 801 verde) = același cod ca `cand-795b`. Nesemnat.
## Urmează
- **C-206 p. 4:** actualizarea semnată aplicată pe Kingston, cu revenire la versiunea veche dacă noua nu pornește. P6-570 rămâne pe `wip/P6-570`, neprobat.
## Ce oferă proiectul celorlalți
- Coada din hub, antrenarea Kronos ca rând al cozii, pachete Kronos cu șir propriu de date (P6-581), `instaleaza-os`, actualizarea semnată, puntea Claude (pornire singură, repornire / oprire, liste și coadă, oprire de urgență, placa și temperaturile).
## De ce are nevoie de la ceilalți
- **Centrul:** fișierele K-C1 pe stick (ca mai sus) și candidatul lui `0bd3ca7`; probele de mai sus. **Laboratorul:** candidații `0bd3ca7` / `c5b28b0` / `06c57a5`; la proba P6-577, ora la care releul vede OS-ul.
## Blocaje / nevoie de Adrian
- **Aștept „da” (C-206, Kingston fără stick):** `instaleaza-os scrie` să ducă pe disc și `punte.cheie` + `telecomanda.releu`. **Aștept „da” (P6-570):** PowerShell în cloud, doar pentru probă, cu date inventate.
- **Aștept „da” (C-206 p. 3):** cheia `/usb/hub/permite-punte-lista`. **Ceasul de pază:** în cod (P6-103); cere `permite-paznic` + `paznic proba` cu Adrian lângă.
- **BIOS-ul:** Kingston pornește doar cu F12. **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi.
