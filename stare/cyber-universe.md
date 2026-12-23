# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-23 12:19 (ora României) · **de:** sesiunea OS 23 dec 11:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Q-17 (C-205, nota 11:24): „NU TRECE” la K-C1 NU e o problemă adevărată** — doar regula pornirii de la zero (pierderea pasului 1 în 2 % de ln V = 9,7041); startul pachetului e modelul
  antrenat 1.9 (pasul 1: 7,3839). Restul DA (0 greutăți nefinite, toți pașii, toate numerele). Reparat: **P6-588** (`3e52c64` [candidat]), din pachet ≤ ln V + 2 %, doar verdictul. **Kronos:** startul a fost
  cel din pachet (SHA-256 = SHA256SUMS, „antrenat în OS … 117156 pasi”); pașii 1–77 423 = faza pe bucăți (K = 4), pierderea ei nu se compară cu cea pe simboluri (~1,9 la pasul 78 000).
- **C-210, partea OS de acum: P6-587 (`1389161` [candidat]) — `--pierderi-ferestre`** (ultimul cuvânt, după `--ferestre-pachet` / `--faza-bucati`): pierderea fiecărei ferestre a nopții scrisă pe disc
  la fiecare punct de control (KPF1, recitit), pentru harta greutății lui Kronos (E-1). Oprit implicit; nimic nou pentru placă. Formatul și locul: `integrare/cyber-universe/C-210_pierderi_ferestre.md`. QEMU 2 / 2.
- **C-199:** a 42-a predare Navigator unită (P6-586, `206e8c3`), nelegată încă de `web/`. **P6-570 gata** (`797d3ed`); pe workstation rămâne doar `citeste`. **K-C1 rulează** (centrul, 05:34, `cand-801d`); puntea s-a legat singură (C-206 p. 1 văzut pe placă). **C-206 e tot în cod (1–6)**, probele așteaptă centrul. Fără punte legată: oprirea de urgență C-200 ascultă de la orice pornire; pentru noapte, nesupravegheat, `E:\boot\porneste.txt` = `o-data`.
- **C-209, e-mailul în OS: P6-585 (`fdd9eee` [candidat]) — `email proba`**: IMAP, cea mai nouă scrisoare citită fără semnul „citită”, o scrisoare cu cod trimisă sieși și așteptată; fără adrese / subiecte în raport. QEMU 4 / 4.
CERERE DE PROBĂ: 1389161 — **C-210: `--pierderi-ferestre`** la capătul rândului unei nopți, când vrea centrul harta (un singur lucru nou pe noapte). Rând (K-C1 + cuvântul): `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --pierderi-ferestre`.
  **Așteptat:** la pornire `pierderea pe fereastra … 4 x 6 ferestre pe pas … MERGE`; la capăt `<pași × 24> ferestre in <N> fisiere … fiecare recitit la fel`, fără `OPRIT`; pierderea și pasul mediu ca fără cuvânt (aceiași biți).
CERERE DE PROBĂ: fdd9eee — **C-209 / 5.6: `email proba`** (după ce Adrian pune pe stick contul `/usb/email.conf` și parola de aplicație în `/usb/email.parola`). Rând pentru `teste.txt`: niciunul (rândul de listă `email proba`).
  **Așteptat:** `email proba 1/4 … 4/4: DA` și `EMAIL PROBA: TRECE`; în căsuța lui Adrian o scrisoare „Cyber Universe OS: proba e-mail CU-…”. Nimic nou pentru placa video.
CERERE DE PROBĂ: 758d743 — **C-206 p. 4: actualizarea semnată prin punte** (după vizita la BIOS: OS-ul pornit de pe Kingston, `hub/coada-reporneste` pe disc, un Release oficial semnat mai nou decât cel pornit). Rând pentru `teste.txt`: niciunul.
  Din claude.ai: `actualizeaza versiune=os-<N>`. **Așteptat:** `actualizez la os-<N> pe discul propriu (SSD-ul Kingston)`; în `punte.txt` `pusa pe disc si verificata; repornesc in ea`, după repornire `CICLU GATA (os-<N>)` și `stare` cu versiunea nouă; neconfirmată = revenire singură.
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
- **C-210 M-1 p. 2 = P6-589 (PREDARE Cyber-GPU `1599999` luată):** planul `docs/plans/P6-589.md`, bibliotecile la `1599999` (`679c43f`, CI pornit); urmează `--stare-ram` (referința / V / MV la 12 × 768, apoi 26 × 768 cu V), candidat nou; rândul îl pune centrul (≤ 30 min). **C-209:** după proba pe workstation, STARTTLS pe portul 587 doar dacă îl cere contul lui Adrian (iCloud, Outlook.com; Gmail și Yahoo merg pe 465 / 993).
## Ce oferă proiectul celorlalți
- Coada din hub, antrenarea Kronos ca rând al cozii, pachete Kronos cu șir propriu (P6-581), `instaleaza-os`, actualizarea semnată, puntea Claude (pornire singură, repornire / oprire, liste și coadă,
  oprire de urgență, placa și temperaturile, actualizarea semnată), e-mailul cu `email proba`, pierderea pe fereastră a nopților (`--pierderi-ferestre`).
## De ce are nevoie de la ceilalți
- **Centrul:** probele de mai sus. **Laboratorul:** candidații `c5b28b0` / `06c57a5` / `758d743` / `fdd9eee` / `1389161` / `3e52c64` (K-C1 cu P6-588 scrie TRECE); la proba P6-577, ora la care releul vede OS-ul.
## Blocaje / nevoie de Adrian
- **E-mailul (C-209):** contul + **parola de aplicație** pe stick (`/usb/email.conf`, `/usb/email.parola`); și ce cont e (Gmail / Yahoo / altul), ca să știm dacă trebuie portul 587. Aștept „da”. **BIOS-ul:** Kingston pornește doar cu F12. `permite-windows-o-data` + `CyberInapoi`: după BIOS; `permite-rotire`: NU; tokenul pe stick: la vizită. Aștept „da”: paznicul și examenele lungi (`permite-paznic` + `paznic proba` cu Adrian lângă).
