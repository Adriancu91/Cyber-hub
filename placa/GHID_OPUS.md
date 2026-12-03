# Ghidul de conducere pentru sesiunile pe Opus (centrul și proiectele)

Scris de centrul de comandă pe Fable, 30 nov 2026, la cererea lui Adrian (14:45: „fă în așa fel să poată manageria direcția […] în
modul Opus”). Direcția e în `idei/2026-11-30-centru-tinta-x5.md` (C-170) și `idei/2026-11-29-centru-calcul-propriu.md` (C-169).
**Aici nu se mai gândește strategia: se urmează pașii și tabelele.** Dacă un caz nu e în tabel → §6.

## 1. Centrul: ce faci la fiecare trezire (în ordinea asta)
1. `git pull` în `cyber-hub`, `cyber-universe`, `cyberspace`.
2. Starea plăcii: `C:\Kronos\cyber-test\laborator-ocupat.txt` (LIBER / OCUPAT), `live/os-agent.md`, ultimul `rezultate/os-automat/<zi>/ciclu-auto-*.txt`.
3. S-a terminat ceva? → scrii `rezultate/<zi>-workstation-<ce>/REZULTAT.md` (cifrele, predicția, verdictul), o notă în `COMENZI.md`, un rând în
   jurnalul din `placa/COADA.md`, un rând în `rezumate/analiza-proiect-2026-11-27.md` §7. Record nou → și `rezumate/evaluare-investitor.md`.
4. Aplici tabelul din §3 pentru rezultatul acela.
5. Placa e liberă? → pornești primul rând din `placa/COADA.md` (procedura din §2). Rulează laboratorul? → pregătești testul următor pe stick
   și pui `urmatorul-test.txt` (regula 3).
6. Programezi trezirea următoare (regula 8): sfârșitul estimat + una la 10 minute după o pornire. **Niciodată fără o trezire în așteptare.**
7. Lui Adrian îi scrii doar la rezultat, la o problemă sau la o întrebare; scurt, fără termeni tehnici; niciun mesaj între 23:00 și 07:00
   (placa lucrează oricum). Raportul de dimineață = trezire separată la 07:05, cu textul scris atunci, nu cu o zi înainte.

## 1b. De reamintit lui Adrian (cerut de el; verifici la raportul de dimineață, în fiecare zi)
- **„Workstation-ul rămâne pe OS-ul nostru, controlat de pe laptop” (Adrian, 3 dec 19:50: „mai stăm la viteze, dar adu-mi aminte când
  aduce un avantaj mai mare și atunci hotărâm”).** Planul: `idei/2026-12-03-centru-harta-mare.md` §4d. **Îi reamintești, cu cifrele
  zilei, când e adevărat MĂCAR UNUL din semnele de mai jos** (o singură dată pe semn, în raportul de dimineață, cu întrebarea „pornim?”):
  1. drumul prin Windows costă mult: într-o zi, peste **1 h 30 de placă** pierdută pe reporniri / așteptat Windows-ul / stick (socotești:
     ~10 min pe test × numărul de teste + golurile dintre teste), sau peste 8 teste OS pe zi;
  2. Kronos nu mai are nevoie de Windows pe workstation câteva zile la rând (nicio sarcină PyTorch aprobată în `plan/coada.md`), sau
     Kronos începe antrenarea în OS (K0);
  3. un test OS trebuie să ruleze ore întregi fără întrerupere (probe lungi, antrenare în OS);
  4. încă o întâmplare ca 2 dec 18:36 (placa blocată / liberă peste 1 h din cauza drumului Windows ↔ OS sau a stick-ului);
  5. cursele de viteză se apropie de capăt (lista „piese rămase” a Cyber-GPU aproape goală) → oricum e prima unealtă din pasul 2.
  Nu pornești nimic din §4d fără „da”-ul lui. Tot acolo așteaptă răspuns: „două rafturi” (§4c) și browserul (§4).

## 2. Procedura unui test OS pe placă (nu sări pași)
1. Rândurile: din `cyber-universe/docs/STATE.md` („GATA DE TEST” = Release publicat + CI verde, verificat cu `gh api …/releases` și `…/actions/runs`).
   Citești STATE, nu textul Release-ului. Fiecare rând prin `python3 tools/verifica-rand.py "<rând>"` → „PRIMIT”.
2. Lista: prima linie `ceas 70` (probe scurte: `ceas 60`); cel mult 3 rânduri cât E10 nu e reparat; rândul important primul;
   **primul rând să nu fie comparația de viteză** dacă al doilea e martorul ei (se compară doar rânduri din aceeași pornire).
3. Fișierele: `gh api` REST → `kernel-gpu-scrie`, `initrd.tar`, `VERSIUNE`, `SHA256SUMS` într-un dosar nou din `/mnt/user-data/outputs/`;
   `sha256sum -c`; `cp kernel-gpu-scrie kernel`; nucleul trimis cu SendUserFile (îi dă un fileUuid).
4. Pe workstation: citești `laborator-ocupat.txt` (trebuie LIBER) și vechile `E:\VERSIUNE`, `E:\BOOT\kernel`, `E:\BOOT\initrd.tar` (pentru ora lor);
   scrii în ordinea VERSIUNE, kernel, initrd.tar, `E:\auto\teste.txt`; le citești înapoi și le compari octet cu octet (`cmp`).
5. Pornirea: `C:\Kronos\cyber-test\porneste-test.txt` (cu force). Pentru predarea automată după laborator: același lucru, dar fișierul se numește `urmatorul-test.txt`.
6. Nota în `COMENZI.md` („pornit …, ce aștept”), rândul în `placa/COADA.md`, trezirea de verificare.
7. Cifrele: rândurile `valoare kt …` din `gpu-jurnal-N.txt` sunt în hexa (ns sau µs); pasul: `us pe pas placa (median)`, `simboluri/s placa`,
   `pasi in fereastra de viteza maxima`; jurnal de ~120 KB cu `i7-citit: ESEC` sau „WPR2” = E10 (rândul nu a rulat).

## 3. Tabelul de decizie (rezultat → ce faci)
| Ce a ieșit | Faci |
|---|---|
| **os-535 v10: poarta G-v10 trecută** (0,684 ms, 822 ‰) | ceri Cyber-GPU / OS v10 pe dX / dW și în pas (F3); rândul în pas se măsoară cu martorul P3p în aceeași pornire |
| **S138 (3) refăcută: câștigă** (română ≤ 1,5243 și `examen_bpb` ≤ 0,5444) | îi spui lui Adrian; antrenarea lungă v2 e aprobată după porți — o pune supraveghetorul în coadă; tu îi dai rândul plăcii |
| S138 (3): la fel / pierde | piciorul M se închide (scrii în C-169); laboratorul trece la S144 Q3 |
| S138 (3): oprită iar la memorie | nu se mai reia până nu e paza nouă K1 (C-170 p.1); laboratorul trece la S144 Q3 |
| **S144 Q3 ține** (română ≤ baza + 0,010, `examen_bpb` ≤ baza + 0,005) | **poarta P-II trecută** → prioritatea 1 pe placă devine pasul pe 8 biți (Release-urile S2 / S3 ale Cyber-GPU / OS); îi spui lui Adrian |
| S144 Q3 pică | Q1, apoi Q2. Q1 pică → 8 biți rămâne doar la scris; ținta V coboară la v10 + fereastra (×0,9–1,1); îi spui lui Adrian și ceri Fable (§6) |
| **Fereastra de viteză: pașii în fereastră ≥ 3 % mai rapizi** decât în afara ei | viteza de croazieră (C-170 p.5b) devine prioritatea 2; recordurile se refac în fereastră |
| Fereastra: diferență < 1 % | punctul se închide; recordurile de până acum rămân bune |
| Reînnoirea cererii: temperatura trece de 80 °C | ceasul termic face ce știe; ceri OS o treaptă mai jos ținută constant; nu ridici pragurile |
| **Rețeta (C-171, „scara bugetelor”)** | urmezi tabelul din `idei/2026-12-01-centru-reteta-scara-bugetelor.md` §2: T40 → T-conf / T30 / T50; o rețetă se judecă doar la bugetul la care a rulat întreagă |
| T40: nicio rețetă nu bate baza-40 cu ≥ 0,03 | regula de oprire: îi spui lui Adrian că rămân V și D; ceri Fable (§6) |
| S2 pe 8 biți: aceeași formă merge repede într-un loc și încet în altul | nu e forma, e starea plăcii (ceas / memorie): aștepți proba cu cererea de viteză (os-543) înainte de a cere reparații de programe |
| Pasul pe 8 biți pe placă: aceleași numere ca oracolul S144 și mai rapid decât martorul | record → `evaluare-investitor`; următorul: lotul mai mare (memoria de 4 ori mai mică) |
| Pasul pe 8 biți: numere diferite de oracol | nu e record, e eroare: Cyber-GPU / OS repară; niciun timp nu se raportează |
| Un rând pică cu E10 | îl repui primul în pornirea următoare; a treia oară la rând pe același nucleu → notă prioritară către OS |
| Un Release întârzie (CI) | umplutura din `placa/COADA.md`; nu aștepți |
| O predicție ratată | o scrii ca ratată lângă cifră; a doua la rând pe același subiect, fără explicație → §6 |

## 4. Ordinea când sunt mai multe lucrări gata
1. Ce deschide o poartă (S144 Q3, fereastra de viteză, pasul pe 8 biți). 2. Rândurile unui Release nou. 3. Probele scurte de rețetă (R0–R3).
4. Umplutura. Laboratorul și testele OS alternează: după o probă de laborator, un test OS (cel pregătit pe stick), apoi iar laboratorul.

## 5. Ce nu hotărăște o sesiune Opus (merge la Adrian, cu o întrebare scurtă)
Praguri de siguranță (temperaturi, limite de memorie), orice în `kronos/` sau la examen, începutul unei antrenări lungi (îi spui când pornește),
piese / cumpărături / cheltuieli, ștergeri, drumul pentru „2 din 4 sărite” (pus în sertar).

## 6. Când ceri modelul Fable (și cum)
Ceri când: (a) pică o poartă și trebuie ales alt drum (P-II, regula de oprire a rețetei); (b) două predicții la rând ratate pe același subiect;
(c) trebuie proiectat un lucru nou mare care nu e în plan; (d) două proiecte cer lucruri care se bat cap în cap.
Cum: îi scrii lui Adrian „am nevoie de Fable pentru <un rând>”, **te oprești doar pe subiectul acela** și continui restul cozii; după ce
Adrian schimbă modelul și scrie „continuă”, faci partea aceea și treci ghidul la zi.

## 7. Pentru sesiunile proiectelor (Opus): pașii următori, fără interpretări
**`kronos` (executant + supraveghetor)** — 1) reluarea (3); 2) K1: paza pe două trepte + martorul de memorie pe program (C-170 p.1);
3) K2: predarea automată (redenumirea `urmatorul-test.txt`); 4) S144 B Q3 când e rândul în `placa/COADA.md`; 5) K3: **C-171 scara bugetelor** (T40 blocul A, test OS, blocul B, apoi tabelul de decizie). La fiecare probă: pre-înregistrare → proba de 3 minute → proba → verdict după praguri →
raport în `docs/rapoarte/` → rând în `placa/COADA.md`. Oprire devreme = predare pe loc. Nimic în `kronos/`, examenul neschimbat.
**`cyber-universe`** — 1) cererea de viteză înaintea pașilor #513 + rândul „în fereastră / în afara ei”; 2) E10; 3) leagă predările Cyber-GPU
(v10 în pas, pasul pe 8 biți S2 / S3); 4) reînnoirea cererii sub cheia `viteza maxima continua aprobata`; 5) adunarea loturilor + conducta de
date; 6) răspunsul la „candidatul de placă”. Un lucru nou pe Release; anunțul „GATA DE TEST” cu rândul verificat.
**`cyber-gpu`** — 1) compararea os-535 (v10) și predarea v10 pe dX / dW + în pas; 2) pasul pe 8 biți S2 / S3 în SIMULARE, cu predicții;
3) G4: documentul despre cererea de viteză; 4) adunarea loturilor și bugetul de memorie al pasului; 5) C-169 IV. Predicția scrisă înainte, mereu.

**Programul plăcii îl așază centrul, zi și noapte, și pentru laborator** (Adrian, 30 nov 14:56). Placa mică pentru ecran vine joi / vineri (3–4 dec): după ce e montată, se remăsoară memoria de bază a plăcii mari și limita laboratorului.

## 8. Lecții care nu se repetă
- Placa liberă mai mult de 20 de minute = greșeala centrului. - „GATA DE TEST” se citește din STATE, nu din textul Release-ului.
- Diferențele sub 0,5 ms se judecă doar față de martorul din aceeași pornire. - Ce s-a măsurat în afara ferestrei de viteză se spune ca atare.
- O înmulțire rapidă nu înseamnă pas rapid: recordul e doar pasul întreg, cu aceleași numere ca oracolul.
- Lui Adrian: cifra, ce înseamnă, ce urmează; estimările se numesc estimări.
- O probă scurtă nu alege rețeta pentru un timp lung (R0, 1 dec): compari doar rulări întregi la același buget.
- Înainte de `porneste-test.txt`: **`git pull` în cyberspace chiar în minutul pornirii**, apoi `laborator-ocupat.txt` **și** `plan/coada.md` (o stare `in_lucru` = nu pornești; pui `urmatorul-test.txt`). Greșit de două ori pe 1 dec (00:21 și 14:03).
- Aceeași formă cu timpi diferiți = starea plăcii, nu programul. **O stare a plăcii (ceasul care cade în pauze) se repetă identic la fiecare pornire** — „identic la microsecundă” NU exclude ceasul. Proba care decide: cererea de viteză reînnoită (os-543: fc / proj ×13–17).

- (2 dec) `urmatorul-test.txt` doar cu `E:\auto\teste.txt` proaspăt pus și verificat (cmp): un test pornit fără rânduri ține calculatorul în Cyber Universe fără raport (18:36–20:00).
