# Planul până pe 5 ianuarie 2027 — „tot ce mai trebuie terminat și reparat”

Scris de centru, 27 27 dec 11:07, după angajamentul lui Adrian de la 11:06 (DECIZII.md): el aduce text de calitate până pe 5 ianuarie; noi terminăm și reparăm; **5 ianuarie = începutul antrenamentelor Kronos-ului nou** (cu „da”-ul lui). Fără idei noi de arhitectură; textul vechi de învățare nu se mai repară. O linie = un lucru care trebuie să fie „gata, probat” înainte de pornire; cine îl face; cum se vede că e gata.

## A. Motorul și sistemul (sesiunea OS + Cyber-GPU; reviziile citesc; centrul rulează probele)
1. **Urcarea pazei `--garda-creste 250`** — probă pe placă: la bit fără depășire; din copia 88.000 trece de 90.290 și urcă la loc în ~750 de pași. *(Adrian, 26 dec 20:52)*
2. **ZERO-ACC** (a doua scriere a zerourilor la pornire scoasă: ~66–85 s la fiecare pornire) — la bit pe placă.
3. **Rândul adevărat al nopții la 16 × 768**: cu faza pe bucăți și ferestrele pachetului nou, toate economiile + paza, puncte de control cu amprenta datelor și cheile pazei — probă scurtă (câteva mii de pași, `punct-proba.ck`).
4. **Oprire și reluare la 16 straturi** (`ore-max`, a doua pornire a aceleiași liste) — probată, ca la 12 straturi pe 25 dec.
5. **Drumul de după noapte la 16 straturi**: notele (`run kronos --note-kronos`) și modelul pe stick merg pe modelul mărit.
6. **Pornirea unei linii noi de la zero** (fără `start_f32` al nopții 1): cum se face modelul de pornire, `antrenare punct-nou` pe discul de azi fără să piardă punctul 117.064 și copia 88.000 (se pun deoparte întâi).
7. **Ceasul ratei** (diferența de ~63 s între rânduri, 26 dec) lămurit; întrebările deschise ale reviziilor închise (R36-2, R40-1, R41-1 …).
8. Fiecare candidat nou: CI verde, `verifica-rand.py` compilat, lista reviziei cu sha256.

9. **Adaosul Cyber-GPU (27 dec, `integrare/cyber-gpu/C-210/raspuns_C-210_p*.md`):** L-1 tokenizerul liniei noi rămâne la **vocabular 16.384, fereastră 512** (biblioteca nu primește altceva; alt vocabular = muncă nouă + probă, nu încape până pe 5 ianuarie) — Kronos spune V-ul până pe 29 dec; L-2 proba A3 trece și peste trecerea bucăți → simboluri și dă liberul pe ambele faze; L-3 proba A6 numără refacerile pazei din primii ~2.000 de pași, cu regulă scrisă înainte; L-4 ZERO-ACC doar cu condiția ei (rând fără `--zone-comune` = păstrează scrierea sau REFUZAT); L-5 notele la 16 straturi: OS spune dacă folosesc placa.
- **Făcut:** A1 urcarea pazei — TRECE (27 dec 11:44–12:44, `rezultate/2026-12-27-workstation-gc/REZULTAT.md`). **A4 oprire și reluare la 16 straturi (pe bucăți) — TRECE** (28 dec, `rezultate/2026-12-28-workstation-a4/REZULTAT.md`; cu ea și poarta pe bucăți, R45-1: ÎNCAPE). **A2 ZERO-ACC — TRECE** (27 dec 22:53–23:54, `rezultate/2026-12-27-workstation-zq/REZULTAT.md`; de unit `wip/P6-639` în `main`). **A3 rândul nopții la 16 × 768 pe faza pe bucăți — TRECE** (27 dec 18:53–19:11, `rezultate/2026-12-27-workstation-a3/REZULTAT.md`; rămân: poarta LA LIMITĂ pentru un rând care nu e probă, trecerea la simboluri doar în QEMU).

## B. Kronos (supraveghetorul)
1. **Pre-înregistrarea liniei noi**, scrisă înaintea oricărei cifre: mărimea, rețeta, G-ul pazei, bugetul nopților, regulile de verdict, examenele.
2. **Constructorul de pachet pentru amestecul nou**: textul lui Adrian apăsat (~16 treceri: un sfert la început, un sfert pe drum, jumătate la sfârșit), prieteni, cărți, Wikipedia + web, cod; fără texte scrise de alte AI și fără conversația din șabloane.
3. **Setul de validare pus deoparte** din textul lui Adrian (1 din 10 fișiere întregi) + măsura „recită sau a înțeles”.
4. **Examenele liniei noi**: R4 zero (regula scurgerilor), CM-1 (conversația mică) — primite sau schimbate; româna și examenul vechi ca repere păzite.
5. Cele **patru alegeri de la pornire** pregătite pentru Adrian, fiecare cu recomandare și cifră: tokenizerul, 16 straturi din prima, economiile + paza din primul pas, numerele făcute de program.

6. **Adaosul echipei de examene (27 dec, `examene/PANA-PE-5-IANUARIE.md` §2):** unealta de biți pe item (o singură unealtă pentru R4 și CM-1; fără ea examenele sunt „gata, dar nenotabile”); CM-1 se construiește înaintea pachetului B2 (dă lista de scos din antrenare); `surse_zero.json` al amestecului nou; scurgerile pe amestecul final într-o fereastră Windows pe ~3–4 ianuarie; martorul CM-1 = modelul 513; pragurile fixate în pre-înregistrare.
- **Hotărât de Kronos (27 dec):** recomandarea pentru tokenizer = cel de azi, V = 16.384, fereastra 512 (alegerea finală a lui Adrian la pornire).

## C. Biblioteca (+ Laboratorul pentru rulări pe TUF)
1. **Primirea textului lui Adrian** (`retete/text-adrian/`, unealta `primire_text`): gata de rulat pe TUF, cu raport pe care îl citește Adrian; drumul de la telefonul lui până în `<biblioteca>/primire/adrian/` scris pas cu pas.
2. **Raftul `prieteni`**: voia fiecăruia, cititorul doar cu „da”-ul lui Adrian.
3. **Cărți și alt text scris de oameni** (pârghia cea mai mare): rafturile aduse la „gata” cu licența citită; descărcări publice sub 1 GB (aprobarea din 25 dec 09:47); peste 1 GB → întrebare la Adrian. Ținta: cât mai mult text nou față de cele ~590 de milioane de simboluri de azi; numărătoarea în hub, textul nu.

## D. Examene
1. R4 zero și CM-1 construite pe workstation când le primește Kronos; totul cu sume.

## E. Centrul
1. Probele pe placă la rând (A1 → A2 → A3 …), fiecare doar cu „sigur” de la ambele revizii, LIBER, fără sarcini Kronos `in_lucru`; placa nu stă degeaba când e ceva de măsurat.
2. **Reviziile `e25-revizie-os` și `e25-revizie-motor` rămân până pe 5 ianuarie** (fără ele nu pornesc probe); restul Echipei 25 se închide luni 28 dec 19:30.
3. Lui Adrian, în jurul datei de **3 ianuarie**: lista „gata / nu e gata”, cele patru alegeri de la pornire și întrebarea pentru „da”-ul pornirii. Până atunci doar ce e important.
4. Datoriile vechi (COMENZI.md, SIM-8 / SIM-C / SIM-G3 / SIM-1b, Telecomanda T6): după A–D, nu înaintea lor.

## Ce nu depinde de noi
Câte pagini aduce Adrian (pragul lui Kronos: ~200 de pagini, ~100 de fișiere). Dacă sunt mai puține pe 5 ianuarie, Kronos spune dinainte ce se poate porni cu ele și ce se amână — fără să schimbăm regula după cifre.

## Mai târziu
Upgrade de hardware: discuție după ~o lună de antrenamente (începutul lui februarie). De știut de pe acum: sursa stației (950 W) nu are cabluri libere pentru încă o placă.

- **28 dec 19:10 — PF-4 pe placă: trecerea bucăți → simboluri la 16 × 768 a mers** (`rezultate/2026-12-28-workstation-pf4/REZULTAT.md`; toate cifrele prezise ținute; verdictul îl scrie Cyber-GPU). Din partea A rămân: A5 / A6 (vin cu primul model de 16 straturi și cu pachetul lui Kronos) și candidatul cu toate reparațiile pe stick.

- **29 dec 03:19 — proba-24 (în paralel cu planul, C-216):** 24 × 768 încape în memoria plăcii cum s-a prezis, dar n-a făcut niciun pas: comenzile unui pas nu încap în zona de comenzi (`rezultate/2026-12-29-workstation-proba-24/REZULTAT.md`). Nu atinge pornirea de 16 straturi din 5 ianuarie.

- **29 dec 08:50 — proba „fără acc” (C-216, în paralel cu planul):** +434 MiB liberi pe placă la 16 × 768, exact cât s-a prezis; „la bit” nejudecabil pe lista asta (rata după ceas) → de reluat cu `--rata-pe-pas` (`rezultate/2026-12-29-workstation-fara-acc/REZULTAT.md`). Nu atinge pornirea din 5 ianuarie; dacă trece, economia poate intra în lanțul nopții doar cu hotărârea lui Adrian de pe 3 ian.

- **29 dec 12:01 — „fără acc” reluată cu rata pe pas: IDENTIC la bit, +434 MiB liberi** (`rezultate/2026-12-29-workstation-fara-acc/REZULTAT-reluare.md`; verdictul: Cyber-GPU). Intră în lanțul nopții doar cu hotărârea lui Adrian de pe ~3 ian — de adăugat ca alegere în `centru/PENTRU-ADRIAN-3-IAN.md`.

- **29 dec 12:30 — proba-24 reluată:** comenzile încap; 24 × 768 a făcut primii 10 pași pe placă (~237 ms pe bucăți), apoi oprire la pasul 11, identic la ambele rânduri (`rezultate/2026-12-29-workstation-proba-24/REZULTAT-reluare.md`). Rămâne în lucru la Cyber-GPU / OS; nu atinge pornirea de 16 straturi.

- **29 dec 17:46 — proba R-4 (C-216):** `--act-comun` și `--ln-comun` identice la bit cu martorul; +557 și +270 MiB liberi la 16 × 768; pasul cu 3–4 % mai lent (`rezultate/2026-12-29-workstation-r4/REZULTAT.md`; verdictul: Cyber-GPU). Folosul e loc pentru un model mai mare; lanțul nopții de 16 straturi nu se schimbă.
- **29 dec 18:19 — proba-24 a treia (lămuritoare):** 24 × 768 se oprește tot la pasul 11, la lansarea 2868 din 7633; defect MMU (Xid 0x1f), adresă în afara oricărei zone. Cauza: de găsit de Cyber-GPU. Linia de 16 straturi nu e atinsă.
- **29 dec 21:55 — proba a doua R-4:** `--act-comun` și perechea `--act-comun --ln-comun` identice la bit; +557 și +827 MiB liberi la 16 × 768; pasul +3,9 % și +6,4 %. Loc pentru 20 de straturi; lanțul nopții de 16 nu se schimbă.
- **30 dec 01:35 — proba-24 a patra: 24 × 768 MERGE pe placă** (reparația tranzitului micro-loturilor, P6-680): 4.000 / 4.000 pași pe ambele faze; 237,7 ms pe bucăți, 566,9 ms pe simboluri; rezerva 1.079 MiB. Linia de 5 ianuarie rămâne la 16 straturi; de aflat de la Cyber-GPU dacă P6-680 trebuie și în candidatul nopții de 16 (R69-2).
- **30 dec 05:54 — reparația tranzitului (P6-680) pe forma nopții de 16 × 768: GATA** — 200 de pași identici la bit cu martorul, spațiul nou 77.824 B; intră în candidatul de 5 ianuarie (`b976dc1` sau urmașul lui). Spațiul pe faza pe bucăți se citește în primele minute ale primei nopți.
- **30 dec 17:55 — candidatul nopții 1 `7cfb89d` probat pe placă (C7-0…C7-5 DA), pe stick; textul bibliotecii: „trimite” dat Laboratorului (A + B + C, 1,004 GB).**
