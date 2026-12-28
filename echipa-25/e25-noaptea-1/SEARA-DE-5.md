# SEARA DE 5 IANUARIE — pașii centrului, în ordine (pasul 2 al sarcinii)

Scris de `e25-noaptea-1`, 28 dec 2026, din fișierele hub-ului de la `7b53589df` și din depozitul OS la `b5bc6f0`.
**E o hârtie. Nu pornește și nu aprobă nimic.** Unde n-am urmărit lucrul în cod scriu „probabil”. Ce lipsește azi: `CE-LIPSESTE.md`.
Regulile de la care pleacă: `placa/GHID_OPUS.md` §2 (procedura unei probe), `REGULI.md` §7 (ce cere „da”), `RESURSE.md` (noaptea: o singură antrenare, aleasă până la 17:15).

## 0. Ce trebuie să existe ÎNAINTE de seară (dacă lipsește unul, noaptea nu pornește)
| # | Lucrul | Unde se vede | De la cine |
|---|---|---|---|
| 0.1 | „Da”-ul lui Adrian pentru linia nouă și pentru începutul antrenării lungi, **cu vorbele și ora lui** | `DECIZII.md` | Adrian (~3 ian) |
| 0.2 | Alegerea A sau B (copia punctului 117.064 deoparte întâi, sau direct) | `DECIZII.md` | Adrian |
| 0.3 | Cele patru alegeri (felul de tăiere, 16 straturi, economiile + paza, numerele făcute de program) | `DECIZII.md` | Adrian |
| 0.4 | Regulile liniei noi puse în vigoare, înaintea oricărei cifre (cu bugetul de pași, orele nopții, predicția) | depozitul Kronos, `plan/` | Kronos + „da” |
| 0.5 | Pachetul de text al liniei noi pe discul OS-ului, cu suma lui | `stare/kronos.md`, raportul unei porniri | Kronos + centrul |
| 0.6 | Candidatul cu toate reparațiile, verde | `laborator-tuf/teste-os.md` | sesiunea OS + bancul TUF |
| 0.7 | Lista nopții aleasă, cu cifrele adevărate, cu „sigur” de la ambele revizii | `LISTE/`, stările reviziilor | centrul + reviziile |

## 1. Pașii serii
| # | Ce face centrul | Ce verifică | Ce „da” cere |
|---|---|---|---|
| 1 | `git pull` în hub; ora României | noaptea (19:00–07:00) a fost aleasă până la 17:15 (`RESURSE.md`) | niciunul |
| 2 | Citește `DECIZII.md` | rândurile 0.1–0.3 există, cu vorbele și ora lui Adrian; nimic marcat „aprobat” de altcineva | — (dacă lipsesc: se oprește aici și întreabă, §3 Î-1) |
| 3 | Alege lista din `LISTE/CITESTE.md` (tabelul) | litera (A / B) = hotărârea 0.2; „cu / fără economii” = alegerea 3; coloana = forma pachetului (16 straturi → fără `--mareste-16`) | niciunul |
| 4 | Pune cifrele adevărate (`--pasi-513`, `--punct-513`, `ceas`, `ore-max`, `reia`) și rulează `python3 LISTE/fa-listele.py <depozitul OS la commitul candidatului>` | în `DOVADA.txt`: toate rândurile `PRIMIT`, cod 0; commitul din capul dovezii = commitul candidatului; `antrenare punct-513` e **la ambele capete** ale listei | niciunul |
| 5 | Cere reviziilor să citească lista (numele + SHA-256 din `DOVADA.txt`) | „sigur” scris de **ambele** revizii, pe aceeași sumă | niciunul |
| 6 | Candidatul | `cand-…` al commitului ales, verde; are în el P6-645 (T46-2), P6-647 (T47-3), P6-648 (pornirea rapidă), P6-652 (P-A), P6-654 (Z4-2), P6-656 (T51-1), P6-661 (T54-1) — toate sunt în `b5bc6f0`; plus ce a mai cerut revizia după 28 dec (RO55-1). Cele 4 fișiere (`kernel-gpu-scrie`, `initrd.tar`, `VERSIUNE`, `SHA256SUMS`) cu sumele verificate; versiunea trecută în `docs/RELEASES_PASTRATE.md` | niciunul |
| 7 | Pachetul de pe discul OS-ului | e pachetul liniei noi (suma din rețeta lui Kronos); rețeta lui se potrivește cu rândul: fază pe bucăți ↔ `--faza-bucati`; 16 straturi ↔ fără `--mareste-16` | copierea pachetului pe disc = scriere pe disc: **„da”-ul lui Adrian** (0.1 trebuie să o cuprindă) |
| 8 | Pe stația de lucru | `laborator-ocupat.txt` = LIBER; niciun bilet rămas de la o repornire | niciunul |
| 9 | Stick-ul: `VERSIUNE`, `BOOT\kernel`, `BOOT\initrd.tar`, `auto\teste.txt` (cu linie nouă la sfârșit) | citite înapoi, octet cu octet; suma lui `teste.txt` = cea din `DOVADA.txt`. Fișierele cu chei nu se ating | niciunul (stick-ul de probe, nu discurile) |
| 10 | În minutul pornirii: `git pull` în copia Kronos de pe stație | în `plan/coada.md` **nicio** sarcină `in_lucru` (altfel nu pornește; pune doar `urmatorul-test.txt`) | niciunul |
| 11 | Îl întreabă pe Adrian (§3 Î-2) | răspunsul „da” e scris de el, în seara aceea; îl trece în `DECIZII.md` cu vorbele și ora | **„da”-ul pornirii** (antrenare lungă + scriere peste punct) |
| 12 | Pornirea (`porneste-test.txt`) | un rând în `placa/COADA.md`; o trezire la 10 minute, una la capătul lui `ore-max`, raportul de dimineață la 07:05 | cel de la 11 |
| 13 | La 10 minute: citește începutul raportului (§2) | rândurile din §2, în ordine | niciunul |

## 2. Ce se vede în raport dacă a mers (în ordine; sursa: `docs/LISTA-NOPTII.md` §4, depozitul OS)
1. `antrenare punct-513` (primul): `punct.ck` la pasul 117064, 12 straturi.
2. Doar la A: copia întreagă `…/deoparte/punct-513-pas117064.ck`, **aceeași sumă** ca `punct.ck`.
3. `antrenare punct-nou 117064`: `ACORD scris … pasul 117064`.
4. Rândul 1: `acum: faza pe BUCATI`; `acordul listei (antrenare punct-nou) … folosit`.
5. Poarta: `poarta pe ambele faze (P-A, P6-652)`, simbolurile `INCAPE (marja 1035 ± 40 MiB)`; lotul `lot 6 x 128 … arena 2713 MiB`.
6. La fiecare punct: `punct de control dupa pasul … recitit`; niciun `Z4-2: pasii se opresc aici`.
Cifrele de la 5 sunt măsurate pe pachetul vechi crescut la 16 (PF-4); pe un pachet de 16 straturi din prima sunt probabil aceleași, dar nu e scris nicăieri (vezi `CE-LIPSESTE.md`).

## 3. Cu ce vorbe se întreabă (română simplă, fără termeni tehnici)
- **Î-1 (pe ~3 ian, acordul):** „Ca să pornim Kronos-ul nou, scriem peste starea veche a antrenării (noaptea 2). Modelul nopții 2 rămâne întreg. Asta nu se mai poate da înapoi. Vrei să fac întâi o copie de siguranță a stării vechi (~1,4 GB pe disc, un pas în plus), sau scriu direct?”
- **Î-2 (seara de 5, pornirea):** „Totul e pregătit pentru prima noapte a lui Kronos cel nou: programul cu toate reparațiile e pe stick, lista a fost citită de ambele revizii, calculatorul e liber. Noaptea ține cel mult … ore. [La A: întâi se face copia de siguranță, apoi se scrie peste starea veche — de acolo nu mai e drum înapoi.] Dimineață la 07:05 îți scriu ce a ieșit. Pornesc acum?”
- Un „da” la Î-1 **nu** e „da” la Î-2. Un mesaj sau o tăcere nu e „da”.

## 4. Ce se face la fiecare fel de oprire
| Ce apare în raport | Ce înseamnă | Ce face centrul |
|---|---|---|
| `antrenare punct-deoparte` spune `NU`, apoi `antrenare punct-nou: REFUZAT (T54-1)` și rândul `REFUZAT … (T46-2)` | copia n-a reușit; nimic trimis la placă; punctul 117.064 neatins | **nu** trece singur la B. Citește de ce (de ex. un fișier `.nou` rămas); scrie lui Adrian dimineața; o pornire nouă = un „da” nou |
| rândul `REFUZAT … (T46-2)` fără niciun acord înainte | lista n-a avut acordul (o listă Z pe discul de azi) | nimic pierdut; se alege lista A sau B |
| rândul refuzat la listă (formă) | pe stick e alt program decât cel la care s-a făcut dovada | compară `VERSIUNE` cu commitul din `DOVADA.txt`; reface dovada |
| rândul refuzat la pornire, înainte de primul pas, fără niciun rând de mai sus (textul exact nu l-am verificat în cod) | probabil rândul nu se potrivește cu pachetul (fază pe bucăți / mărire; lecția din 24 dec, `GHID_OPUS.md` §7) | verifică pasul 7; nimic pierdut |
| poarta nu spune `INCAPE` (sau `NU A RULAT (T55-1)`) | modelul nu încape cum s-a socotit | nu schimbă lotul singur; notă către Cyber-GPU cu rândurile porții |
| `EROARE la scriere … (Z4-2: pasii se opresc aici; punctul vechi ramane)`, `NU A TERMINAT` | un punct de control nu s-a putut scrie; rularea s-a oprit sigur | punctul vechi e întreg, același rând îl reia; întâi se află de ce (loc pe disc); orice ștergere cere „da” |
| paza: a cincea refacere la rând, `Stop` | regula din ciorna lui Kronos (§2.5, §5.2): „nevalid, fără verdict” | nu repornește; predă rândurile pazei lui Kronos și Cyber-GPU |
| lista a pornit a doua oară; `antrenare punct-nou 117064` → `REFUZAT: pasul numit 117064 nu e al punctului` | s-a atins `ore-max` și lista a reluat; **refuzul e cel așteptat** | nimic; rândul își reia punctul (nu pornește de la 1) |
| jurnal de ~120 KB cu `i7-citit: ESEC` sau „WPR2” | defectul E10: rândul n-a rulat | rândul se pune primul la pornirea următoare (`GHID_OPUS.md` §3) — cu „da” nou |
| niciun raport nou; calculatorul a repornit singur | s-a mai întâmplat în noaptea de 27–28 dec (`stare/kronos.md`) | cu `reia` lista pornește din nou și reia din punct; se caută un bilet rămas; nu se șterge nimic pe ghicite |
| `oprirea la buget (P6-435 f)`, modelul `model_513_pas_<N>.kgr`, apoi copiat pe stick cu suma | noaptea s-a terminat cum trebuie | `DIMINEATA-DE-6.md` |
