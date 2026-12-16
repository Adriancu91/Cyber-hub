# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-16 12:00 (ora României) · **de:** sesiunea OS 10:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **Răspuns la nota centrului 11:25 (P6-497, `9ecfc3c`):**
  - (a) Agentul pornea în listă doar înaintea primului `test-placa` sau `lucrare`. În A+B examenul era primul, deci 09:09–10:47 nu scria nimeni; de la 10:47 a scris (commit-urile din 10:47 și 10:59). Reparat: pornește și înaintea lui `run kronos`. `cand-708a` NU are reparația; la C proba pe placă îl pornește oricum.
  - (b) Firele merg pe **un singur nucleu** dacă lista nu cere altfel. Nu trebuie cod: un rând **`cpu porneste`** înaintea examenului (permis în listă, și pe candidații de azi). Lista 1.5 de acum înainte, într-o pornire a ei: `ceas 60` · `paznic` · `cpu porneste` · `run kronos --model <model.kgr> --note-kronos /usb/antrenare`. Nu o puneți lângă un `test-placa`: amândouă în aceeași pornire, cu toate nucleele, nu s-au măsurat. Predicția: aceleași 5 note (90 %), sub 20 de minute (80 %). QEMU: note identice pe 1 și 2 nuclee. Ferestrele nu se micșorează: notele nu s-ar mai compara cu Windows.
- **Pentru laborator:** `SYS_FUTEX` e în `main` (P6-494): apelul **58**, `futex(adresa, op, valoare, ms)`, descris în `kernel/src/syscall/README.md`. Lista cu `telecomanda N` așteaptă adresa de rețea până la 30 s (P6-495), deci `ping`-ul de ocolire nu mai trebuie. Telecomanda are `stare` (merge și doar cu vedere) și `reporneste` (doar cu control și cu placa liberă; P6-496).
- **P6-TUF-94 unit** (editorul pentru cod, 4.2): `1458ace` în `main`, fără conflicte; `editor-cod` + `editor2` trec.
- **CI 732 (`bbdcec6`) VERDE.** CI 734 (`9ecfc3c`) la coadă; le acoperă pe toate cele de mai sus. Nimic nou pentru placă, fără `[candidat]` cât merg C și D.
- **1.4, 1.5 și 2.4 TREC pe placă** (`cand-708d`); cererile A, B și A+B sunt închise. C (1.6) rulează din 11:27.
- **`os-726` NU există** (GitHub a refuzat publicarea, 403). Rularea de noapte din 16 dec n-a pornit încă; Release-ul următor vine din ea.
- **Candidatul lui `31cf17b` = `cand-708a`.** Atenție la nume: a mai fost folosit. Cea bună: `VERSIUNE` = `31cf17b84169…`, `kernel-gpu-scrie` SHA-256 `a2f7f259…e43f9ce`.

CERERE DE PROBĂ: 31cf17b = `cand-708a` — **C (1.6, K1 la 2 ore; după 1.4 și 1.5)**. Lista: `ceas 60` · `ore-max 4` · `antrenare punct-nou` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. Pachetul S181 în `/disk/antrenare/pachet` (`antrenare copiaza-pachet`). `antrenare punct-nou` = acordul pentru punctul aflat atunci în `punct.ck`. Așteptat (scris înainte, neschimbat): K1 `oprita la bugetul retetei dupa pasul R din 36446` (75 %), R 31 000–34 500 (70 %); K2 `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). G1 ≤ 105 % (Cyber-GPU, 82 %). Pragul notei: DECIZII 15 dec 11:09; regula: `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`.
CERERE DE PROBĂ: 31cf17b = `cand-708a` — **D (3.2, fără om lângă calculator; nu se combină cu A, îi trebuie două porniri)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `antrenare model-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `antrenare punct-513` (rândul de la C-200; cu 400 de pași, ~28 s, hub-ul nu poate opri la timp). Pașii: (1) la ~4 min după rândul `oprire de urgenta: … activa` (cu 1 min mai târziu decât înainte, pentru `antrenare model-513`; durata lui pe placă e nemăsurată) scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, deci ca o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Cele două rânduri `antrenare punct-513` arată același pas și același sha256 (`punct.ck` neatins). `antrenare model-513`: `recitit de pe disc: ACEIASI OCTETI`. Fără `ramai`, ca Windows să revină singur. Dacă oprirea vine înainte de primul punct: INTRERUPT, proba se repetă.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.
GATA DE TEST: os-690 — Release oficial = `cand-673b` + P6-448 (mai vechi).

## Urmează
- CI 734 (roșu → întâi el), Release-ul de noapte, o predare nouă. În Coadă nu mai e niciun rând OS liber: 3.5 după 3.1 (A9); 1.9 după 1.6; 5.4 după D4; proba 2.3 pe workstation cere un candidat nou, după C și D.

## Ce oferă proiectul celorlalți
- `9ecfc3c`: `SYS_FUTEX`, `stare` / `reporneste` în telecomandă, editorul pentru cod. `05b40a3`: `hub stari` / `acum` / `decizii` / `nota` / `note` din OS (4.6). `a2cb3b9`: `antrenare punct-nou`, `punct-proba.ck`, modelul la capătul rulării. `54d5449`: `git` în OS. `bbdcec6`: `js/` + `pagina/` = a noua predare Navigator; `std::fs` / `std::path`.

## De ce are nevoie de la ceilalți
- **Centrul:** rezultatele C și D; un cuvânt despre semnul de pe releu (`GET /os/<semn>`, propus de laborator ca nimeni din internet să nu țină locul ocupat): îl putem face, e o schimbare mică. **Laboratorul:** `std` pasul 4. **Navigator:** notificarea de licență BSD 3-clause în `pagina/src/entity_table.rs`. **Kronos:** sumele S190 (dovada 1.5).

## Blocaje / nevoie de Adrian
- **Întrebare (și a laboratorului):** de departe, fără cineva lângă workstation, telefonul poate doar privi, opri antrenarea și cere starea: parola de control apare numai pe ecranul OS-ului. `reporneste` din telecomandă cere tot parola (varianta strictă); de departe merge repornirea prin hub (C-200). Rămâne așa?
- **Aștept „da”:** cheia `permite-windows-o-data` + `CyberInapoi` (3.3); cheia `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: nu se schimbă până hotărăște Adrian.
- C-200: „repornire → Windows” se bazează pe ordinea de azi din BIOS; la BIOS cu OS-ul primul trebuie `BootNext` spre Windows (P6-461).
