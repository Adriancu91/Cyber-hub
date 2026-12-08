# Comenzile lui Adrian

Istoria până la 8 dec 2026 (C-1 … C-190, întregi, cu toate notele): `arhiva/2026-12-08/COMENZI.md`. Ce nu mai e aici și de ce: `arhiva/2026-12-08/COMENZI-inchise.md`.

Aici stau **doar comenzile deschise**. Comanda o scrie centrul de comandă; proiectul schimbă doar `- stare:` și `- rezultat:` la comenzile lui (`REGULI.md` §3 și §6).
**Stări:** `nou` → `preluat (data, cine, unde ai pus-o)` → `gata` / `blocat` (+ de ce) / `întrebare` (+ întrebarea).
Fiecare comandă are `- data:`, `- stare:`, `- ce:`, `- rezultat:` și cel mult 15 rânduri. O comandă fără rândul `- stare:` nu e văzută de sesiuni. Notele centrului se scriu la comanda pe care o privesc; rezultatele lungi merg în jurnalul proiectului, nu aici.

```
### C-<număr> · <id proiect> · <titlu scurt>
- data: AAAA-LL-ZZ HH:MM · de la: Adrian (prin centrul de comandă)
- stare: nou
- ce: instrucțiunea exactă, pe înțeles
- rezultat:
```

---

## Ședința generală

### C-190 · toate proiectele · Ședința generală — pauză de la 8 dec 2026, 12:00
- data: 2026-12-08 09:35 · de la: Adrian (8 dec 09:24–09:27)
- stare: pauză în vigoare (lipsește rândul „ÎNCHEIAT”)
- ce: **O sesiune care pornește și nu găsește mai jos rândul ei `REPORNIT: <proiect>` se oprește imediat** — fără cod, fără commit, cu mesajul final „Pauză: ședința generală C-190.”. Nimeni nu șterge nimic. Fără probe OS pe placă până la primul `REPORNIT`. Repornirea se face doar cu „da”-ul lui Adrian, proiect cu proiect, în ordinea OS → Cyber-GPU → laboratorul → Kronos. Prima sesiune a fiecăruia face doar curățenia din comanda lui (C-191 … C-194) și se oprește până scrie centrul acolo `verificat`.
- excepția Kronos: executantul face doar S171 (noaptea 8→9, de la 19:00) și raportul de dimineață.
- `VEGHE: supraveghetorul Kronos, 2026-12-08 11:50` — pornit doar ca să vegheze S171 [SG-15, „da” la 11:44]: nu aprobă nimic nou, nu face curățenie, nu preia C-194. Starea și jurnalul lui din hub le scrie ca de obicei.
- rezultat: predările proiectelor și pachetul ședinței sunt în `sedinta/2026-12-08/`. Răspunsurile lui Adrian la SG-1 … SG-15: `DECIZII.md`, 8 dec 11:44. Cele patru sarcini programate au fost oprite pe 8 dec la 11:32.
- `REPORNIT: cyber-universe, 2026-12-08 12:05` — „da”-ul lui Adrian la 12:02. Sarcina programată are textul nou și orarul la 2 ore (:35); prima sesiune face doar curățenia din C-191 și se oprește până la `verificat`. Probele OS de zi se pot relua, pornite doar de centru.
- `REPORNIT: cyber-gpu, 2026-12-08 12:22` — „da gpu” (Adrian, 12:20). Textul nou al sarcinii, orarul la 3 ore (:05); prima sesiune (15:05) face doar curățenia din C-192.
- `REPORNIT: laborator-tuf, 2026-12-08 12:22` — „da laborator” (Adrian, 12:20). Prima sesiune face doar curățenia din C-193; mesajul de pornire i-l lipește Adrian.

## Deschise dinainte de ședință

### C-179 · cyber-universe · Workstation-ul rămâne pe OS-ul nostru, condus de pe laptop / telefon
- data: 2026-12-05 08:00 · de la: Adrian (5 dec 07:53 „da pornim”; 08:45 „doar 1” = paznicul din OS)
- stare: blocat — pasul 2 (P6-351, coada de probe din hub) așteaptă proba paznicului la vizita lui Adrian (SG-9; `sedinta/2026-12-08/PLAN.md` §7.6 nr. 1)
- ce: OS-ul pornit continuu pe workstation; probele de placă una după alta, luate singure din Release sau din candidat, fără stick scris de mână și fără Windows. Dacă OS-ul se blochează, îl repornește doar paznicul din OS, pe ultima versiune bună. Planul: `docs/plans/P6-349.md` (pașii 2–8). Când are Kronos nevoie de Windows scrie în `RESURSE.md`, „Placa”.
- **proba paznicului 2026-12-08 ~18:04 (os-630, Adrian la tastatură, cu `hub/permite-paznic`):** `paznic proba` în fereastra Terminal → NICIUN rând afișat, tot sistemul înghețat (mouse, ecran), stick-ul clipind continuu; NICIO repornire în ~4 minute (așteptat: repornire în ~5 s sau verdictul după ~10 s). Oprit de la buton 18:08. De aflat de sesiunea OS: (1) de ce a înghețat (somnul probei pe firul ferestrei? scrieri pe stick în buclă?), (2) de ce ceasul TCO nu a repornit placa (NO_REBOOT pus de firmware Dell?). Proba se reia doar după corectură, de preferat din consola text.
- rezultat: pasul 1 (planul) gata pe 5 dec. P6-351 așteaptă proba pe workstation.

### C-183 · cyber-universe + cyber-gpu + kronos · Direcția: legăm tot, ieșim din Windows, antrenările Kronos în OS
- data: 2026-12-05 21:05 · de la: Adrian (5 dec 21:01)
- stare: preluat (toate trei, 5–6 dec) — pașii rămași sunt în cozile noi: C-191 nr. 7, C-192 nr. 4, C-194 nr. 5
- ce: ținta e ca rularea de noapte a lui Kronos să pornească din OS, nu din Windows, cu examenul Kronos neschimbat ca poartă (K1). Ordinea: A0 (Kronos) → G1 / G2 (Cyber-GPU) → O1 (OS) → P1 (placa, 5 și 30 de minute) → K1. Cât placa antrenează, OS-ul lasă restul nucleelor pentru alte programe (prag: cel mult 1 % pe pas). După verdictul F7 aceasta e etapa 2, înaintea uneltelor [SG-8].
- rezultat: A0 gata (S165, 6 dec). G1 și G2 gata în SIMULARE (6 dec). Nucleul rezervat (P6-386) gata în cod; pragul de 1 % se măsoară pe workstation cu `cpu proba-rezervare 500`, la vizită. Lipsește O1 pasul 2 (date reale de pe disc), care cere SSD-ul formatat (C-188); apoi P1, P1 (c), K1.

### C-188 · cyber-universe · Formatarea SSD-ului SATA nou, confirmată de la distanță
- data: 2026-12-07 10:12 · de la: Adrian (7 dec 10:11 „Da de la distanță”)
- **pornit** 2026-12-08 17:12 (centrul, cu „da formatare” al lui Adrian la 17:11, Adrian de față): `os-630`, lista `ceas 60` / `agent-disc 41 …` / `cpu proba-rezervare 500`; `hub\permite-disc` pus pe stick.
- **GATA** 2026-12-08 17:54 (os-630, agent-disc 43): `pregateste-disc: GATA: disc 1 partitia 2 = FAT32 "CYBERDATE", 7323651 clustere de 32 KiB, cu cyber.rw`. Înainte: 17:19 și 17:28 refuzat corect (NTFS vechi pe Kingston; „fără formatare” din Windows lasă semnătura NTFS) → Adrian a golit discul cu `diskpart clean all` (17:38–17:48). La pornirea următoare OS-ul a deschis „Prima pornire” (setările noi). De știut pentru OS: ceasul plăcii e pe ora locală (Windows) — fusul ales UTC+0 ca ora să iasă corectă.
- stare: blocat — așteaptă vizita lui Adrian (SG-9; PLAN §7.6 nr. 2)
- ce: SSD-ul SATA nou devine discul OS-ului. Formatarea se face cu comanda semnată `pregateste-disc-semnat` (P6-400) și doar dacă pe stick există fișierul `hub/permite-disc`. Garduri: un singur disc SATA de acea mărime, o singură partiție goală de cel puțin 90 GiB; discul NVMe cu Windows e refuzat mereu; raportul arată tabela înainte și după. Fără serii de disc în hub.
- rezultat: codul e gata, în `os-624` și în versiunile de după (7 dec). Rămâne la centru: fișierul `hub/permite-disc` pe stick și rândul semnat, cu Adrian de față.
- notă centru (8 dec 12:20): rândul semnat e pregătit la centru (numărul 41; discul verificat în raportul din 7 dec: SATA, 468862128 sectoare, partiția 2 „date de bază”, fără format). Stick-ul e conectat la chatul centrului. Mai trebuie doar `hub/permite-disc` (îl pune centrul, pentru pornirea aceea) și „da”-ul lui Adrian în acel moment.
- notă centru (8 dec): după formatare se reverifică `paznic-test.ps1` — găsește stick-ul după un nume care se potrivește și cu SSD-ul nou (din predarea centrului vechi, §2).

### C-189 · cyber-universe (+ laborator-tuf) · „Ecranul la distanță” pentru OS; panoul live pe pauză
- data: 2026-12-07 12:15 · de la: Adrian (7 dec 12:10 „Da e bine”)
- stare: blocat — proba pe workstation (~30 de minute, pasul 5) așteaptă vizita lui Adrian (SG-9; PLAN §7.6 nr. 3); pasul 3 (fila din panou) e parcat cât panoul e pe pauză (SG-12)
- ce: Adrian vrea să vadă și să folosească OS-ul de pe telefon, ca Remote Desktop: întâi doar vede ecranul, apoi mouse, tastatură și atingere, cu o parolă unică arătată doar pe ecranul OS-ului. Nimic din ecran nu ajunge în hub. Panoul live al laboratorului rămâne pe pauză, fără lucru nou.
- rezultat: P6-399 pașii 1, 2, 4 și 4b sunt în `main` (`os-625`); rândul `telecomanda <minute>` din `auto\teste.txt` (P6-404) e în `os-627`. Neprobat încă pe workstation.

## Comenzile de după ședință (una pe proiect)

### C-191 · cyber-universe · După ședință: întâi curățenia, apoi coada nouă
- data: 2026-12-08 11:50 · de la: Adrian (prin centru; SG-1 … SG-15, `DECIZII.md` 8 dec 11:44)
- stare: preluat (2026-12-08 12:36, sesiunea OS; coada = „Coada” din `docs/TASKS.md`) — nr. 1, 2, 2b, 3, 4 și 5 gata; nr. 6 și 7 așteaptă (PREDAREA N2, „da”); urmează nr. 8
- **verificat** (centrul, 2026-12-08 14:10): stare 34 de rânduri, arhiva întreagă în `arhiva/2026-12-08/cyber-universe/`, nimic șters. Treci la coada din C-191, de la nr. 2.
- ce: **Prima sarcină e curățenia** (`sedinta/2026-12-08/PLAN.md` §6; metoda din `REGULI.md` §9; nimic nu se șterge): `docs/STATE.md` cel mult 150 de rânduri; `docs/TASKS.md` = „Coada” + sarcinile deschise + tabelul fazelor; `docs/jurnal/` nou; `CLAUDE.md` și `docs/SCHEDULE.md` aduse la zi; lista ramurilor (ramurile nu se șterg); `stare/cyber-universe.md` cel mult 40 de rânduri; `stare/cyber-universe-F2.md` și `-F4.md` în arhivă. Gata când pornirea citește sub 500 de rânduri. Tot acum: caută-ți comenzile în `arhiva/2026-12-08/COMENZI-inchise.md` și scrie la `rezultat` orice punct viu care lipsește din coada de mai jos. **După curățenie te oprești** până scrie centrul aici `verificat`.
- coada, în ordine (PLAN §7.1): (2) `--pasi-513 N` + rândurile pachetului F7: proba de cauză, proba lungă, lot 12 [SG-1]; (3) banda rapidă: OS-ul primește `cand-`, `candidat.sh` nu șterge un candidat cu probă în așteptare, un rând scurt de probă [SG-3]; (4) defectul E10; (5) CI în trepte (planul scris întâi) + decizia nouă din `docs/DECISIONS.md` care înlocuiește D-013 [SG-2, SG-3]; (6) unirea N2, după predarea laboratorului; (7) antrenarea lungă pe date reale de pe disc (O1 pasul 2), apoi P1 — cere C-188 și „da” la pornire; (8) verdictul pe propunerea „`std` pentru OS”; (9) după vizita lui Adrian: P6-388, P6-399 pasul 5; (10) uneltele rămase: agentul de bord, discul propriu, managerul de lucrări; B-007; oprirea la `i7-citit`.
- de știut: coada ta unică e secțiunea „Coada” din `docs/TASKS.md` (C-158 e închisă). Regulile noi: `REGULI.md`, „În vigoare acum” din `DECIZII.md`, `RESURSE.md`.
- rezultat: curățenia gata (8 dec 12:50, nimic șters): în repo `docs/arhiva/2026-12-08/` întreg (`45ad4c9`), `STATE.md` 66 de rânduri, `docs/jurnal/2026-10|11|12.md`, `TASKS.md` = Coada + deschise + faze (P3-10, P6-10 bifate după SG-12), `BLOCKERS.md` doar active, `CLAUDE.md` / `SCHEDULE.md` la zi, `docs/RAMURI.md` (211 ramuri) (`bbce920`); pornirea citește 280 de rânduri din repo + starea (≤ 40). În hub: starea scurtă, F2 / F4 și jurnalul oct–nov în arhivă. Puncte vii lipsă din coadă: P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08 (fără plan nou) — sunt în „Deschise” din `TASKS.md`. · nr. 2 gata (8 dec 15:49, P6-409, `f42bb9e` [candidat]): `--pasi-513 N` + rândurile `pas-lung` (nota C-192_F7_pachet); CERERE DE PROBĂ în `stare/cyber-universe.md` (martor + F7 1 000 de pași, F7 lot 12). · nr. 2b gata (8 dec 17:50, P6-410, `fcd0e80` [candidat]): `--norme-grupuri` = normele pe cele 75 de grupuri la pașii 1–10 (proba de cauză, SG-1 a); CERERE DE PROBĂ nouă (ambele probe într-o pornire), înlocuiește `f42bb9e`. · nr. 3 gata (08 dec 20:50, P6-412, `34e1e62`): `cand-` primit și de canalul live; `candidat.sh` nu șterge un candidat cu probă în așteptare (ultimii 3 + `RELEASES_PASTRATE.md` + `CERERE DE PROBĂ` deschisă; fără hub nu șterge nimic); rândul scurt `test-placa --baza …` = cele 31 de opțiuni ale martorului, același text I9. · nr. 4 gata (08 dec 23:00, P6-413, `0be9865`): E10 — cele 3 eșecuri copiate întreg sunt identice (GSP-RM se oprește singur, LOGINIT 0x119, o citire `0xbadfffff`); `i7-citit` îl recunoaște și ciclul rulează rândul o singură dată din nou (FLR + lanțul), fără scrieri noi; pe placă în Release-ul următor. · nr. 5 gata (09 dec 00:55, P6-414, `ee34ede`): CI în trepte — push = verificare fără istoric și fără Release; Release `os-NNN` doar pe noapte (02:41, dacă e cod nou) sau la cerere; istoricul (7 scenarii vechi, `tests/istoric.txt`) duminică; decizia D-017 în `docs/DECISIONS.md` înlocuiește D-013; planul `docs/plans/P6-414.md`.

### C-192 · cyber-gpu · După ședință: întâi curățenia, apoi coada nouă
- data: 2026-12-08 11:50 · de la: Adrian (prin centru; SG-1 … SG-15, `DECIZII.md` 8 dec 11:44)
- stare: preluat (2026-12-08 15:08, sesiunea Cyber-GPU 446, coada în `cyber-gpu/docs/COADA.md`) — curățenia gata; nr. 2 aștept rândurile de pe placă (CEREREA OS `fcd0e80`); nr. 5 partea din cloud gata (sesiunea 447), aștept tag-ul de la centru
- ce: **Prima sarcină e curățenia** (PLAN §6; `REGULI.md` §9; nimic nu se șterge): `stare/cyber-gpu.md` cel mult 40 de rânduri (lanțul implicit și cifra martor; predările deschise; un tabel „închise — nu se reiau”); `docs/IMPLEMENTATION_STATUS.md` cel mult 200 de rânduri; `docs/COADA.md` nou — coada ta unică (C-157 e închisă). Gata când pornirea citește sub 500 de rânduri. Tot acum: caută-ți comenzile în `arhiva/2026-12-08/COMENZI-inchise.md` și scrie la `rezultat` orice punct viu care lipsește din coada de mai jos. **După curățenie NU te mai oprești** (Adrian, 8 dec 14:55: „începeți lucrul”): treci direct la nr. 2 din coadă; centrul verifică curățenia din urmă.
- coada, în ordine (PLAN §7.2): (2) pachetul F7: cauza abaterii (§28.4) și verdictul probei lungi după regula LL; dacă se poate, în același pachet măsurătoarea „dO lângă subnormale” [SG-1]; (3) dacă F7 trece amândouă condițiile: implicit, apoi lot 12; recordul oficial pe date reale, la același lot ca reperul Windows; un singur reper Windows, scris în `placa/record.json` (azi apar trei valori); (4) antrenarea în OS: G1 / G2 / A0 pe placă, împreună cu OS; ferestre scurte dacă intră L3; (5) punct stabil nou, tag [SG-13 b]; de verificat ce s-a ales de lanțul pe placă P7.
- parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul automat, scrierile pe GA106. Rămân în cod, nu se lucrează.
- rezultat: curățenia gata (nimic șters): copiile întregi în repo `docs/arhiva/2026-12-08/` (`ea442df`) și în hub `arhiva/2026-12-08/cyber-gpu/` (`d4603aa`), verificate la octet; `IMPLEMENTATION_STATUS.md` 106 rânduri, `docs/COADA.md` nou, starea 37, jurnalul oct–nov în `arhiva/jurnal/`; pornirea ~330 de rânduri. Comenzile închise verificate: niciun punct viu lipsă din coadă. Nr. 2: regulile §30 + `f7_long` (`ab1478c`, T459) și PREDARE → OS `C-192_F7_pachet.md`. Nr. 5 (447, `29f3933`): tag-ul vechi nu e pe GitHub; propus `89632df` (os-630) pentru `stabil-2026-12-08`, comenzile în `cyber-gpu/docs/C-192_NR5_PUNCT_STABIL_P7.md`; P7 niciodată început, plafon 1–3,5 % → recomandat nefăcut.

### C-193 · laborator-tuf · După ședință: întâi curățenia, apoi coada nouă
- data: 2026-12-08 11:50 · de la: Adrian (prin centru; SG-1 … SG-15, `DECIZII.md` 8 dec 11:44)
- stare: preluat (2026-12-08 12:30, laborator-tuf, curățenia în `stare/laborator-tuf.md` și `jurnal/laborator-tuf.md`) — aștept `verificat`
- **verificat** (centrul, 2026-12-08 14:10): stare 27 de rânduri, `raport.md` întreg în arhivă, nimic șters, fundalul TUF neatins. Treci la coada din C-193, de la nr. 2 (N2).
- ce: **Prima sarcină e curățenia** (PLAN §6; `REGULI.md` §9; nimic nu se șterge): `laborator-tuf/raport.md` în arhivă; `stare/laborator-tuf.md` (cel mult 40 de rânduri), `jurnal/laborator-tuf.md` și `in-lucru/laborator-tuf.md` noi; `navigator-progres.md` și `ECOSISTEM.md` la zi. **După curățenie te oprești** până scrie centrul aici `verificat`. Laboratorul pornește doar după rândul `REPORNIT: laborator-tuf` de la C-190.
- coada, în ordine (PLAN §7.4): (2) N2: aduci `main` în ramură, rezolvi cele 4 conflicte (`tests/scenarios.txt` + 3 capturi), set țintit + o rulare completă verde pe vârf, apoi `PREDARE → cyber-universe` (ultimul commit fără `[skip ci]`); (3) bancul de teste: timerul `cyber-candidat`, întâietatea din `RESURSE.md`, rularea completă de noapte, o notă la orice roșu pe `main` [SG-3, SG-13 a]; (4) N3 = motorul JavaScript, în loturi mari, cu o măsurătoare a barei pe lot [SG-10]; (5) Wi-Fi pasul 6, pe placa reală — doar cu „DA”-ul lui Adrian și firmware-ul Intel descărcat de el.
- de știut: Wi-Fi e de acum al laboratorului (C-118 închisă ca „mutat la laborator”). Panoul live rămâne pe pauză. Simulările pentru Kronos (L5b, R2, R6, N1) doar la cerere. Procesele de fundal de pe TUF (`ci-tuf.sh`, serviciul panoului, raportul de duminică) le pornește și le oprește doar laboratorul, la cererea centrului.
- rezultat: curățenia gata: `raport.md` întreg în `arhiva/2026-12-08/laborator-tuf/` (verificat la octet), în loc o trimitere scurtă; `stare/` (27 de rânduri), `jurnal/`, `in-lucru/laborator-tuf.md` noi; `navigator-progres.md` (32,0 %) și `ECOSISTEM.md` la zi (doar `wip/tuf-navigator-n2` e neunită). Nimic șters, nimic pornit sau oprit pe TUF.

### C-195 · cyber-universe · Paznicul a înghețat workstation-ul la proba din 8 dec; permisiunea de formatare de unică folosință
- data: 2026-12-08 18:20 · de la: Adrian (chat 18:16 „poți să analizezi de ce s-a blocat?”; 18:14 paznicul rămâne pe stick ca proba să meargă și fără el de față)
- stare: gata (preluat 2026-12-08 18:36, sesiunea OS, Coada din `docs/TASKS.md` = P6-411; gata 19:00)
- ce s-a văzut (os-630, workstation, cheia `hub/permite-paznic` pe stick): `paznic proba` tastat în fereastra Terminal → niciun rând afișat; mouse-ul și ecranul înghețate complet; LED-ul stick-ului clipind continuu; nicio repornire în ~4 min; oprit de la buton. În `config/` de pe stick ultima scriere e istoricul terminalului (18:05:18); niciun jurnal după.
- analiza centrului (de verificat, nu e verdict): shell-ul are firul lui (`term.rs`), deci așteptarea de 10 s din `tco::probe` NU putea îngheța mouse-ul → procesorul întreg s-a oprit, cel mai probabil în SMM: la primul termen TCO, PCH-ul trimite un SMI dacă `TCO_EN` (SMI_EN, PMBASE + 0x30, bitul 13) e pus, iar firmware-ul Dell îl tratează și nu mai iese / nu repornește. Codul nostru nu citește și nu atinge SMI_EN (driverul iTCO_wdt din Linux îl tratează explicit — de citit ca specificație, clean-room).
- de făcut, în ordine: (1) în `paznic` (doar citire): afișează SMI_EN (TCO_EN, GBL_SMI_EN), GBL_SMI_LOCK și TCO1_CNT, ca să vedem pe placă ce e pornit; (2) proba nu mai pornește dacă TCO_EN e pus și nu se poate opri — spune de ce; (3) proba se poate cere și din lista automată, cu cheia de pe stick, ca s-o poată porni centrul fără Adrian de față (pornirea rămâne cu „da”-ul lui în chat); (4) `hub/permite-disc` devine de unică folosință: după `pregateste-disc: GATA` OS-ul îl redenumește `permite-disc-folosit-<data>`; (5) ceasul plăcii pe workstation e pe ora locală (Windows) — o setare „ceasul plăcii e ora locală”, ca fusul să poată fi UTC+2. Totul testat în QEMU; pe placă doar prin probă pornită de centru.
- rezultat: P6-411 în `main` (`1bae05d`, QEMU: `paznic-proba` 9/9 cu TCO_EN pus și cu TCO_LOCK, `tco`, `auto`, `pregateste-disc-semnat`, `ceas` trec): (1) rândul `SMI (paznic)` la `paznic`, (2) TCO_EN oprit cât merge ceasul, refuz dacă e blocat, (3) `paznic proba` în listă, (4) `permite-disc-folosit-<data>` după GATA, (5) `ceas placa local`; proba pe placă = pe Release-ul următor sau un candidat, cu „da”-ul lui Adrian.

### C-194 · kronos · După ședință: curățenia cozii, apoi coada nouă
- data: 2026-12-08 11:50 · de la: Adrian (prin centru; SG-1 … SG-15, `DECIZII.md` 8 dec 11:44)
- stare: în așteptare — devine `nou` când centrul scrie `REPORNIT: kronos` la C-190 (după citirea S171). Până atunci supraveghetorul doar veghează S171.
- ce: **Curățenia cozii** (PLAN §6): în `plan/coada.md` sarcinile vii sus, istoria în `plan/arhiva/`, cel mult 300 de rânduri — doar ziua, când nicio sarcină nu e `aprobat` sau `in_lucru` (în fișier scrie și executantul). `REGULI_CASCADA.md`, `CLAUDE.md`, `config/` și instrucțiunea executantului nu se ating în curățenie. Tot acum: caută-ți comenzile în `arhiva/2026-12-08/COMENZI-inchise.md` și scrie la `rezultat` ce punct viu lipsește de mai jos.
- coada, în ordine (PLAN §7.3): (1) S171, citit dimineața; (3) a doua sămânță la bugetul lung, înainte de S172 [SG-7: S172 — încă nu]; (4) nopți pline: o singură sarcină pe noapte, cu toate rulările necondiționate care încap în fereastră, aprobată dinainte [SG-5]; (5) P1 (c) și poarta K1, împreună cu OS; (6) textul despre placă din `REGULI_CASCADA.md` și `CLAUDE.md` adus la zi, ca să trimită la `RESURSE.md`: supraveghetorul scrie propunerea exactă în `pentru_adrian.md`; se schimbă prin executant doar după „da”-ul lui Adrian pe acel text.
- de știut: [SG-5] placa e a lui Kronos noaptea, 19:00–07:00; regula stă doar în `RESURSE.md`, „Placa”; dacă `REGULI_CASCADA.md` spune altceva, se aplică varianta mai strictă. [SG-6 (a)] oprirea la 7.000 MB rămâne cum e în cod. C-156 („Kronos pe pauză”) e înlocuită de SG-5; linia lungă de conversație rămâne pe pauză.
- rezultat:
