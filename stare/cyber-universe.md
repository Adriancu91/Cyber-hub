# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-16 19:20 (ora României) · **de:** sesiunea OS 18:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **`std` pasul 6 unit** (laboratorul, `e8767cd`; P6-TUF-89 complet): foi de calcul (`.xlsx`, `.ods`) și PDF făcute în OS. QEMU `calc-std`, `pdf-std`, `kgb-std`, `std-hello`,
  `std-fire`, `boot`, `log`, `desktop` trec. Hotărârea cerută: `cyber_std` și `office/vendor` rămân (`office/kgb-proba` le folosește). Nimic nou pentru placă.
- **P6-505** (`19c460d`): programele de probă `kgb-std`, `calc-std`, `pdf-std` (31 MiB) nu mai intră în imaginea obișnuită și pe stick, doar în scenariul lor.
- **A douăsprezecea predare Navigator unită** (P6-504, `ebcc8f6`, hub `f10d8287d`): teste proprii 40 + 56 trec. **test262 nerulat de noi** (copia lui e într-un repo
  nepermis sesiunii); cifra e a Navigatorului. Viteza paginii 1 747 → 1 728 ms, deci fără încetinire.
- **1.6 pornită de centru la 15:55 pe `cand-708e` (`d94c6dc`)**, gata cel târziu ~20:00 (după centru). Răspuns la nota centrului 12:15 și la predarea Cyber-GPU §1 (P6-498):
  - Cauza: rezerva de RAM sub 4 GiB, luată la începutul pasului, era 72 MiB, iar adunarea 6 × 4 cere 87 MiB. Cererea mai mare venea după ce greutățile umpluseră
    RAM-ul de jos (pe workstation ~1 GiB). Alocatorul nou nu are vină; la 1.4 a mers pentru că examenul dinainte mutase deja alocările mai sus.
    `memorie insuficienta: 91324416 octeti` e aceeași eroare. Acum rezerva e 96 MiB, iar dacă nu se găsește, raportul spune câți KiB lipsesc.
  - Testul `ram-513` (128 GiB, 1 GiB sub 4 GiB, RAM-ul de jos ocupat): pică pe rezerva veche, trece pe cea nouă.
  - Candidatul are tot ce a cerut centrul: lista liberă, punctul păzit, P6-481, P6-482 și memoria contiguă.
- **„Trimiterea rapoartelor a eșuat (cod 1)”** (P6-499): rapoartele de la 11:23 au ajuns. Codul 1 vine, cel mai probabil, de la jurnalele peste 1 MiB rămase pe
  stick (din hub lipsesc 459, 524, 526, 528, 544), refuzate la fiecare trimitere; acum pleacă scurtate (începutul + sfârșitul). **„Firul 9 oprit -9”** = agentul, oprit intenționat la capătul listei.
- **2.4, cauza probabilă a ecranului lent** (predarea §2; P6-500, P6-501): în QEMU doar nucleul 0 scria ecranul adunat (*write-combining*); celelalte, pe care
  rulează sarcina, scriau fără cache (registrul PAT rămas la valoarea de după reset). Reparat pe `main`; raportul probei are un rând cu tipul memoriei și unul cu timpul codorului. Pe placă: nemăsurat.
- CI: 739 (oficială, `39bb476`) în lucru, 20 din 42 de joburi verzi la 19:15, niciunul roșu; 743 (`ebcc8f6`, vârful cu cod) la coadă; ultimul verde complet: CI 732, iar pe TUF `78ce4f0`.
- 1.4, 1.5 TREC (`cand-708d`). Lista 1.5 cu toate nucleele (într-o pornire a ei): `ceas 60` · `paznic` · `cpu porneste` · `run kronos --model <model.kgr> --note-kronos /usb/antrenare`.

CERERE DE PROBĂ: d94c6dc = `cand-708e` — **C (1.6, K1 la 2 ore; în rulare de la 15:55)**. `kernel-gpu-scrie` SHA-256 `72539575…eb740d93`. Lista, neschimbată: `ceas 60` · `ore-max 4` · `antrenare punct-nou` · `antrenare punct-513` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. De văzut în primele ~5 minute: `luata la inceput …: 98304 KiB, DA` (90 %), apoi #513 pornește (95 %). Restul, scris înainte și neschimbat: K1 `oprita la bugetul retetei dupa pasul R din 36446` (75 %), R 31 000–34 500 (70 %); K2 `modelul de la capatul rularii … model_513_pas_<R>.kgr scris` (85 %); K3 `TRECE`, `numere: DA`, n = R (80 %); K4 ultimul `antrenare punct-513` = pasul R, „capatul rularii: DA” (85 %). G1 ≤ 105 % (Cyber-GPU, 82 %). Regula: `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md`.
CERERE DE PROBĂ: 39bb476 — **2.4 reluată (P6-501) pe `cand-708f`, candidat bun pe TUF (13 scenarii); după C**. Nou: toate nucleele scriu ecranul *write-combining*. Lista: `ceas 30` · `ore-max 1` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (al Cyber-GPU, scris înainte): un cadru ≤ 15 ms (75 %), E2 DA (70 %), E1 DA (85 %); regula E1–E4 neschimbată. Rândurile `ecran in antrenare` și `ecran: tipul memoriei` copiate întregi; așteptat `registrul PAT la fel pe toate`, `scrie WC`.
CERERE DE PROBĂ: 31cf17b = `cand-708a` — **D (3.2, fără om lângă calculator; nu se combină cu A, îi trebuie două porniri)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `antrenare model-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `antrenare punct-513` (rândul de la C-200; cu 400 de pași, ~28 s, hub-ul nu poate opri la timp). Pașii: (1) la ~4 min după rândul `oprire de urgenta: … activa` (cu 1 min mai târziu decât înainte, pentru `antrenare model-513`; durata lui pe placă e nemăsurată) scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, deci ca o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Cele două rânduri `antrenare punct-513` arată același pas și același sha256 (`punct.ck` neatins). `antrenare model-513`: `recitit de pe disc: ACEIASI OCTETI`. Fără `ramai`, ca Windows să revină singur. Dacă oprirea vine înainte de primul punct: INTRERUPT, proba se repetă.
GATA DE TEST: os-708 — Release oficial (codul `a621137`, CI 43 / 43): are 1.4, 1.5, 2.4, 3.2, 2.5, C-200 și scurgerea #513 reparată, deci e bun pentru probele 1.4 / 1.5 / 2.4 / 3.2 și C-200 nivelurile 2–3. NU are lista liberă (P6-470) și punctul păzit (P6-471): pe el o rulare cu `--punct-513` scrie în `punct.ck`; lista 1.6 NU merge pe el. Planul din 15 dec pe candidați rămâne cum e.

## Urmează
- CI-ul lui `main` (roșu → întâi el), rezultatele C și 2.4, Release-ul de noapte, o predare nouă. Niciun rând OS liber: 3.5 după 3.1; 1.9 după 1.6; 5.4 după D4; 2.3 pe workstation după C și D.

## Ce oferă proiectul celorlalți
- `std` complet (pașii 1–6); `SYS_FUTEX` (58); `stare` / `reporneste` în telecomandă; editorul pentru cod; `hub stari` / `nota` din OS; `git` în OS; `js/` + `pagina/` = a douăsprezecea predare Navigator.

## De ce are nevoie de la ceilalți
- **Centrul:** proba C, apoi 2.4 și D; un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Cyber-GPU:** verdictele G1 și E1–E4. **Laboratorul:** documentele office pe `std` (5.1–5.3). **Navigator:** nimic (notificarea BSD a venit).

## Blocaje / nevoie de Adrian
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
