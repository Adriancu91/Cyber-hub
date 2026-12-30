# Rețeta `dgt-tm-2012` — DGT-TM, ediția 2013 (actele UE din 2012, traducerea oficială în română) v3 — RERULAREA §4 CU `dgt_tm` 0.3.0 (TM8 mai larg, TM9–TM12)
**v3 (tura a patruzeci și una, 29 dec 2026, ~00:50):** sumele v2 ale Laboratorului (M-82, 28 dec 20:57; 2.362 de acte, 4.902.779
de cuvinte) sunt bune, dar proba mea pe arhivele **nevăzute** 2, 3, 5, 6 a dat **20 / 30** (§4e) → reguli noi de curățare
(TM9–TM12, §4d), TM8 lărgit după o listă de sancțiuni scăpată, unealta 0.3.0 (**0.3.1 cu TM8c, §4g — rulat pe TUF 30 dec 02:15; §4h: actele în plajă, cuvintele cu 2.103 peste**); proba 7 pe toată ieșirea = **28 / 30**, date
despre oameni obișnuiți 0. **De rulat acum: doar §4 din nou** (fără descărcare), ieșirea în `$D/tm3`; verificarea: §4f.
(v2: proba pe ieșirea v1 a găsit liste de sancțiuni → TM8, §4a–§4c.)

Scrisă de sesiunea `biblioteca`, 28 dec 2026 (tura a treizeci și opta), după nota centrului din 18:09 (Î69 → **(a)**:
„da”-ul centrului pentru acest server, ca la Î55 (1); întâi o arhivă de probă numărată, apoi restul prin Laborator).
Raft separat „drept UE (traducere oficială)”, ca DGT-Acquis, cu eticheta anului 2012. Tăietura Î9: doar ce a tradus
Comisia până la sfârșitul lui 2012 — ediția 2013 a memoriei = actele din 2012.

## 1. Sursa și licența (pagina JRC, citită azi prin unealta de citire; arhivele măsurate de mine)
- Pagina: `joint-research-centre.ec.europa.eu/language-technology-resources/dgt-translation-memory_en` („Conditions for
  Use”): baza e proprietatea Comisiei; refolosirea după Decizia Comisiei din 12 dec 2011; cel care refolosește **numește
  sursa** și spune că **datele rămân ale Comisiei**. Aceeași cesiune ca la DGT-Acquis (`rafturi/legi.md` §10).
- Serverul `wt-public.emm4u.eu`: `robots.txt` 403 (ca la Î55) → „da”-ul centrului (Î69 a, 28 dec 18:09).
- Cele 6 arhive (`https://wt-public.emm4u.eu/Resources/DGT-TM-2013/Vol_2012_<N>.zip`, toate cu `Last-Modified` 15 mar 2024;
  mărimile MĂSURATE cu `HEAD` azi): 1 = 100.018.025 · 2 = 99.175.999 · 3 = 99.983.263 · 4 = 99.935.633 · 5 = 100.011.124 ·
  6 = 92.919.456 → **592.043.500 o.** (aceeași sumă ca la Î69). SHA-256 MĂSURAT doar pentru 1 (adusă azi pentru probă):
  `379009d04c19d7df0de575a739399fa5c67e23452b6640560ca91fc4270301ef`. Celelalte cinci: suma o scrie Laboratorul la aducere.
- Fișierul de numărători al ediției (`DGT-TM-2013-Stats.txt`, în arhiva 1, scris de DG Traducere la 13.05.2013): **RO =
  393.398 de unități, 6.972.275 de cuvinte** (SCRIS DE SURSĂ; cu repetițiile dintre acte).

## 2. Aducerea (Laboratorul, pe TUF; acum)
```sh
D=<biblioteca-kronos>/dgt-tm-2012; mkdir -p $D; cd $D
for N in 1 2 3 4 5 6; do curl -fsS -A "<User-Agent-ul Laboratorului>" --limit-rate 5M -O \
  https://wt-public.emm4u.eu/Resources/DGT-TM-2013/Vol_2012_$N.zip; sleep 10; done
ls -l Vol_2012_*.zip; sha256sum Vol_2012_*.zip      # mărimile = §1; Vol_2012_1 = suma de la §1
```
O conexiune, 10 s între arhive. Altă mărime sau altă sumă la 1 → oprire, scris centrului. Arhivele rămân **nedesfăcute,
puse deoparte** până la unealta Rust (§4). În hub: doar mărimile și sumele.

## 3. Proba (Vol_2012_1, în afara hub-ului; martorul `martor/tm_martor.py`, MĂSURAT)
901 fișiere TMX (un act = un fișier, numele = numărul CELEX), 371 cu română; **22.647 de segmente românești, 411.476 de
cuvinte**. Regulile (scrise înainte de rularea pe toate arhivele): TM1 segmentele românești în ordinea din fișier; TM2
sedila → virgula; **TM3 actele de îndreptare („R(” în CELEX) afară** — sunt bucăți „în loc de … se va citi …”, cu citate
în alte limbi: 42 de acte, 148.663 de cuvinte; TM4 segmentele fără literă sau doar trimiteri la Jurnalul Oficial: 1.114;
**TM5 segmentul identic cu unul văzut înainte afară** (formulele repetate ale deciziilor Comitetului mixt SEE): 4.484 de
segmente, 36.887 de cuvinte; TM6 actele sub 50 de cuvinte: 0. **Rămân 329 de acte, 219.243 de cuvinte (53 %).**
**Toată ediția: ~3,7 mil. de cuvinte** (SOCOTIT: 6.972.275 × 53 %), **înainte de scoaterea suprapunerilor cu DGT-Acquis**
(ediția are și acte din 2004–2011, de ex. deciziile SEE din 2009–2010 — de verificat pe TUF, segment cu segment, față de
`legi-ue-dgt-20261227/ue/docs.jsonl`).
**Citirea a 30 de ferestre de câte 3 segmente** (sămânța 2026122808, pe fișierele brute): româna e corectă, oficială,
scrisă de traducători (0 bănuieli de traducere automată, 0 dubluri în fereastră); resturi: 1 citat în cehă (o îndreptare →
TM3), 2 ferestre doar cu trimiteri la Jurnalul Oficial (→ TM4) → **27 / 30**, iar după TM3–TM4 locurile acelea ies. Textul
e foarte formular (formule repetate, liste de acte) — „mai slab decât actele întregi”, cum scrie Î69.

## 4. Prelucrarea pe TUF (după aducere; fără altă descărcare) — unealta `unelte/dgt_tm` 0.1.0 = martorul, la octet
```sh
cd $D && for N in 1 2 3 4 5 6; do unzip -q Vol_2012_$N.zip -d Vol_2012_$N; done      # ~3,4 GB desfăcut (UTF-16)
cd $H/biblioteca/unelte/dgt_tm && cargo test --release --offline                       # 2 teste verzi
F=<biblioteca-kronos>/legi-ue-dgt-20261227/ue/docs.jsonl                               # raftul DGT-Acquis (TM7)
./target/release/dgt_tm $D/tm --ferit $F $D/Vol_2012_1 $D/Vol_2012_2 $D/Vol_2012_3 $D/Vol_2012_4 $D/Vol_2012_5 $D/Vol_2012_6
python3 -I $H/biblioteca/retete/dgt-tm-2012/martor/tm_martor.py $D/tm-martor --ferit $F $D/Vol_2012_1 … $D/Vol_2012_6
cmp $D/tm/texte.jsonl $D/tm-martor/texte.jsonl && cmp $D/tm/numaratori.json $D/tm-martor/numaratori.json
sha256sum $D/tm/*
```
**TM7:** un segment identic cu un paragraf al raftului DGT-Acquis nu se mai ia (suprapunerea dintre cele două).
Verificat aici pe Vol_2012_1: fără `--ferit`, `texte.jsonl` `6225bc70…a945056`, `numaratori.json` `18100bca…b214ef`
(329 de acte, **217.189 de cuvinte**, cu cuvintele numărate ca la celelalte unelte); cu un `--ferit` de probă, tot la octet.
În hub: `tm/numaratori.json` și sumele. Apoi proba mea de 30 pe ieșire și „gata” la sume (punctul 8).

## 4a. Proba pe ieșirea v1 (tura a patruzecea; arhivele 1 și 4 aduse în afara hub-ului, sumele = §1 și `SUME.md` de pe TUF)
Ieșirea `dgt_tm` 0.1.0 pe Vol_2012_1 + Vol_2012_4, fără `--ferit` (TM7 scoate doar segmente identice cu DGT-Acquis, deci
nu schimbă ce se vede în ferestre): 798 de acte, 1.411.924 de cuvinte (MĂSURAT). **Proba 1** (30 de acte la întâmplare, câte
4 segmente de la un loc întâmplător, sămânța 2026122820): **24 / 30 curate**; 5 cu resturi (2 liste — nume de rachiuri în
greacă și bulgară, o listă de țări; 3 segmente lipite de sursă fără spațiu, „[1].Acest”, „…Articolul 2”, un formular cu
„…”); **1 cu date despre oameni**: lista de sancțiuni a ONU (nume, pseudonime, date și locuri de naștere, numere de
pașaport). Altă limbă (în afara numelor proprii) 0, bănuieli de traducere automată 0, dubluri 0. → sub 27, și datele despre
oameni trebuie să fie 0 (la DGT-Acquis le scoate DA4, Î55 (3 b)).

## 4b. Regula TM8 (`dgt_tm` 0.2.0 = martorul, la octet; scrisă înainte de proba 2)
Un act (după TM3) iese întreg dacă textul lui românesc (litere mici: A–Z și Ă Â Î Ș Ț) are un tipar de **valoare** despre un
om — „data nașterii:”, „locul nașterii:” (și fără diacritice), „data și locul nașterii”, „locul și data nașterii”, „număr de
pașaport”, „pașaport nr”, „pașaport:” — sau, **în primele 4 segmente** (titlul), un tipar de **numire** — „privind
numirea”, „de numire a”. E DA4 de la `dgt_acquis` mai strâns: tiparele DA4 scoteau și 14 acte fără nicio persoană (pe arhivele
1 + 4: 179.592 de cuvinte în plus — „pașaportul” animalelor și al plantelor, „pașaportul electronic” dintr-o listă de
mărfuri, „procedura de numire a personalului”, rubrica goală „data nașterii;” a unui formular). Rămân afară și două
formulare cu rubrici „data nașterii: (zz/ll/aaaa)” (27.538 de cuvinte) — prudent, le las. Pe arhivele 1 + 4 TM8 scoate **37
de acte, 149.094 de cuvinte** (8,6 % din cuvintele românești; 26 de liste de sancțiuni sau de persoane, 2 formulare, 9 acte de
numire, MĂSURAT; lista citită de mine, fără să intre în hub).

**Proba 2** (pe ieșirea 0.2.0, arhivele 1 + 4, 761 de acte, 1.271.247 de cuvinte; sămânța 2026122821, alte ferestre):
**27 / 30 curate**; 3 cu resturi (două acte foarte scurte în care segmentele vin în altă ordine decât în act — titlul la
urmă; o bucată de tabel, „(Produse alimentare)” / „Pomelo”); date despre oameni obișnuiți 0 (un nume de funcționar
numit în funcție, într-o decizie — persoană publică în funcția ei, ca la Î57 (2) și Î68 (3)); altă limbă 0; traducere
automată 0; dubluri 0. → **pragul (27) e atins.**

## 4c. Ce trebuie să iasă (MĂSURAT aici cu 0.2.0)
| intrarea | `texte.jsonl` | `numaratori.json` |
|---|---|---|
| Vol_2012_1 singur, fără `--ferit` | `6225bc70…a945056` (**la fel ca 0.1.0**: TM8 nu scoate nimic din arhiva 1) | `4f0a15a7b79b4a7f9b2bf6e2840c860b14380df2cf5abb323c6beb13fad9f59c` |
| Vol_2012_1 + Vol_2012_4, fără `--ferit` | `6e32429f8f83b11bbfafd05f835cb6514690fc78187fd985f8d2a098eaf1a702` | `5bcc6a97c9d16c747792d543e328851a5fea49f07f9ae3e459ba26698e920f06` |
| toate 6, cu `--ferit` (TM7) | suma o scrie Laboratorul; `cmp` Rust = martor | idem |
**Predicția (scrisă înainte de rulare):** toate 6 cu TM7: **4,4–4,8 mil. de cuvinte** (SOCOTIT: 5.139.859 minus ~8,6 % din
cuvintele românești ale ediției, cu dublurile TM5 schimbate puțin), `TM8_acte_persoane` 50–250. Dacă iese în afara plajei,
nu schimb regula după cifră: scriu de ce. Pașii: ca la §4, cu `cargo test` = **3 teste verzi** și ieșirile `$D/tm2`,
`$D/tm2-martor`; `cmp` la fel; `sha256sum $D/tm2/*`. În hub: `tm2/numaratori.json` și sumele. „Gata” la sume: punctul 8
(centrul semnează în `GATA-PENTRU-KRONOS.md`).

**Sumele v2 (M-82):** 2.362 de acte, **4.902.779** de cuvinte, TM8 180 de acte — puțin **peste** plaja 4,4–4,8 mil. De ce
(regula nu s-a schimbat după cifră): am luat 8,6 % de pe arhivele 1 + 4, unde sunt multe liste; pe toată ediția TM8 ia 4,95 %
din cuvintele românești (332.559 din 6.713.577), iar cuvintele lui se numără înainte de TM5 / TM7, deci raftul a scăzut doar
cu 237.080. Am rulat aici 0.2.0 pe toate 6 fără `--ferit`: TM3, TM8 și TM4 = exact numerele Laboratorului (MĂSURAT).

## 4d. Regulile 0.3.0 (`dgt_tm` 0.3.0 = martorul, la octet pe toate 6 arhivele; 5 teste)
Ordinea pe act: TM3, TM8 (actul întreg); pe segment TM4, TM11, TM10; apoi TM7, TM12, TM5; apoi TM9 și TM6 pe act.
- **TM4** (îndreptat): trimiterea la JO și cu spațiul nedespărțitor după „JO” (129 de segmente scăpau) și cu „.”” la capăt.
- **TM10 — celule de tabel:** segmentul cu cel mult 8 cuvinte care nu se termină cu `. ; : ? ! , ” "` iese („Numele
  navei”, „acid elagic”, „Articolul 202”, numele din listele de sancțiuni). Se pierd și titlurile scurte de articol.
- **TM11 — alt alfabet:** segmentul cu peste 30 % din litere după U+024F (greacă, chirilică: denumiri de firme) iese.
- **TM12 — lipiri:** un spațiu după `,` / `;` lipit de „având în vedere” și după `],` `];` `].` lipit de o literă (420 de
  spații pe ediție). Corectare prin program, doar la cusătura a două bucăți; formulele („awot,ref”) rămân.
- **TM5** (schimbat): dublura = segment deja pus pe raft sau deja luat în același act; un act scos (TM9, TM6) nu mai
  „ocupă” segmentele lui.
- **TM9 — schelete:** actul la care rămân sub jumătate din cuvinte după TM7 + TM5 iese întreg (actele de ~52 de cuvinte
  rămase din formulele repetate ale prețurilor la zahăr; cu `--ferit`, și actele aflate deja pe raftul DGT-Acquis).
- **TM8 0.3.0** (lărgit după proba 6): în plus „născut(ă) la” oriunde; „născut(ă) în” / „data nașterii” / „data de
  naștere” urmate în 40 de caractere de o cifră; „pașapoarte:”, „pașaport rusesc”; „alias” într-un act cu „măsuri
  restrictive” în titlu. Scoate 24 de acte în plus (61.082 de cuvinte); câteva sunt formulare („Data nașterii (zz/ll/aa)”)
  sau acte veterinare — prudent, le las afară.
Îndreptări cu mâna: **0**.

## 4e. Probele 3–7 (arhivele aduse de mine azi: 6 / 6 sume = `SUME.md` de pe TUF; fără `--ferit`; câte 4 segmente)
| proba | ieșirea | sămânța | curate | ce era altfel |
|---|---|---|---|---|
| 3 | 0.2.0, doar arhivele 2, 3, 5, 6 (1.629 de acte) | 2026122900 | **20 / 30** | 5 bucăți de tabel, 3 schelete (aceeași formulă, aproape dubluri), 1 lipire „[1](EUR”, 1 formular „…/…” |
| 4 | 0.3.0 cu TM9–TM11 (≤ 5 cuvinte) | 2026122901 | 25 / 30 | 2 lipiri „…185,având”, 1 JO cu U+00A0, 1 antet lung, 1 ordine ruptă |
| 5 | + TM12, TM4 | 2026122902 | 26 / 30 | 1 antet lung, 1 bibliografie în engleză, 1 JO cu „””, 1 lipire „[2].Articolul” |
| 6 | + TM10 ≤ 8, TM12 lărgit | 2026122903 | 28 / 30 în ferestre, **dar** | actul 10 (Transnistria, 2012) are mai jos nume, date de naștere, pașapoarte → **date despre oameni 1** → TM8 0.3.0 |
| 7 | 0.3.0 final (commitul `46c5c2e98`) | 2026122904 | **28 / 30** | 1 listă de localități suedeze, 1 denumiri de vânzare în alte limbi + antet; oameni obișnuiți 0, altă limbă 0, traducere automată 0, dubluri 0 |
Regulile s-au înghețat (commit) înaintea probelor 6 și 7. Căutarea prin program după proba 7 în toată ieșirea: 19 acte de
„măsuri restrictive” vorbesc de liste de persoane (41.024 de cuvinte); într-unul rămâne un nume (beneficiarul real al unei
firme puse pe listă) → **Î75** (TM8c, de hotărât de centru).

## 4f. Ce trebuie să iasă (MĂSURAT aici cu 0.3.0, fără `--ferit`) și predicția cu `--ferit`
| intrarea | `texte.jsonl` | `numaratori.json` |
|---|---|---|
| Vol_2012_1 singur | `9dd1306f5058410b29d3a8d73fd1447b2fc5bc00e667446493a511485b820e59` | `67b14f6bd9f18f058f6c14be6be2a5581a7a216dc2047035cca991838600453d` |
| Vol_2012_1 + 4 | `98a62ab420664fcad8ed62b2d72e4ec9aa259f528db8dd8713f175e110297fe2` | `6b63ce9584a313e258b4ce4db74d337f4f279962f8519f1d47af90745a5671ec` |
| toate 6 | `4b0c53b12dbe2e257f4fe1700a483ea79edeaaf7544a78c16b6bc137dc7fa485` | `1ca00f3bf927bac408c314f4385ba057cb94328163c35933c95559a659756a31` |
Toate 6 fără `--ferit`: **1.907 acte, 4.969.497 de cuvinte**; TM8 204 / 393.641; TM9 911 / 89.530; TM10 108.105 de
segmente / 351.450 de cuvinte; TM11 329 / 2.562; TM4 9.581; TM12 420 de spații (MĂSURAT).
**Predicția cu `--ferit` (TM7), scrisă înainte:** TM3, TM8, TM4, TM10, TM11 **exact** ca mai sus (vin înainte de TM7);
`acte_raft` 1.700–1.900, `cuv_raft` **4,2–4,7 mil.** (SOCOTIT: la v2 `--ferit` a luat 8 % din cuvinte; TM9 scoate în plus
actele rămase schelet). În afara plajei → nu schimb regula, scriu de ce.
```sh
cd $H/biblioteca/unelte/dgt_tm && cargo test --release --offline          # 5 teste verzi
# cele 3 rânduri de mai sus, FĂRĂ --ferit:
./target/release/dgt_tm $D/v3-1 $D/Vol_2012_1;  ./target/release/dgt_tm $D/v3-14 $D/Vol_2012_1 $D/Vol_2012_4
./target/release/dgt_tm $D/v3-6 $D/Vol_2012_1 … $D/Vol_2012_6;  sha256sum $D/v3-1/* $D/v3-14/* $D/v3-6/*   # = tabelul
./target/release/dgt_tm $D/tm3 --ferit $F $D/Vol_2012_1 … $D/Vol_2012_6                  # raftul
python3 -I $H/biblioteca/retete/dgt-tm-2012/martor/tm_martor.py $D/tm3-martor --ferit $F $D/Vol_2012_1 … $D/Vol_2012_6
cmp $D/tm3/texte.jsonl $D/tm3-martor/texte.jsonl && cmp $D/tm3/numaratori.json $D/tm3-martor/numaratori.json
sha256sum $D/tm3/*
```
~15 s pe toate. În hub: `tm3/numaratori.json` și sumele.
„Gata” după sume: punctul 8 (centrul semnează în `GATA-PENTRU-KRONOS.md`).
**Sumele v3 (Laboratorul, 29 dec 02:45): 6 / 6 = tabelul; `tm3` Rust = martorul; 1.779 de acte, 4.508.787 de cuvinte — în plaja
prezisă** (`laborator-tuf/biblioteca/dgt-tm-2012/SUME.md`; fișa `rafturi/legi.md` §14c). Rămâne Î75.

## 4g. TM8c (`dgt_tm` 0.3.1 = martorul, la octet; Î75 (1) = (a), nota centrului din 29 dec 21:35; tura a patruzeci și șaptea, 30 dec)
- **Regula:** după TM8, un act iese întreg dacă textul lui (litere mici, după TM2) are „măsuri restrictive” sau „măsurilor
  restrictive” **și** „lista persoanelor” sau „pe lista” — chiar tiparele căutării care a găsit cele 19 acte după proba 7
  (refăcută azi pe ieșirea 0.3.0: **19 acte, 41.024 de cuvinte**, aceleași cifre, MĂSURAT). „pe listă” (cu diacritice) nu e
  în tipare: ar mai lua un act de 239 de cuvinte (32012R0708, criteriile de includere pe listă, fără nume — citit), care rămâne.
- **Pe toate 6 arhivele, fără `--ferit` (MĂSURAT aici, arhivele aduse din nou azi, 6 / 6 sume = `SUME.md`):** TM8c scoate
  **21 de acte** (47.341 de cuvinte numărate înainte de celelalte reguli) — cele 19 + unul care era deja schelet TM9 + unul
  (32012D0723, măsuri restrictive „împotriva anumitor persoane”) al cărui „pe lista” stătea într-o celulă scoasă de TM10.
  Raftul: **1.887 de acte, 4.928.283 de cuvinte** (față de 1.907 / 4.969.497: −20 de acte, −41.413 de cuvinte în actele
  ieșite, +199 în 23 de acte unde TM5 nu mai vede dublurile din actele scoase). TM3, TM8, TM11, TM12 la fel ca 0.3.0.
- **Proba 8** (0.3.1, toate 6, fără `--ferit`, 30 de acte, câte 4 segmente de la un loc întâmplător, sămânța 2026123000):
  **28 / 30 curate**; 1 lipire „[2]. Articolul 2” la capăt de segment; 1 listă de adrese de firme în engleză (un act antidumping).
  Oameni obișnuiți 0, altă limbă 0 (în afara adresei), traducere automată 0, dubluri 0. Căutarea prin program după probă: niciun
  „alias”; „lista persoanelor” în 4 acte — 2 decizii de scoatere de pe lista de terorism fără niciun nume rămas (citite), 2 despre
  liste de firme (substanțe chimice, biocide); „data nașterii” în 2 (animale; un formular cu exemplu de rubrică).
- **Ce trebuie să iasă** (MĂSURAT aici cu 0.3.1, fără `--ferit`):
| intrarea | `texte.jsonl` | `numaratori.json` |
|---|---|---|
| Vol_2012_1 singur | `9dd1306f5058410b29d3a8d73fd1447b2fc5bc00e667446493a511485b820e59` (= 0.3.0) | `cb8b2e6620d5449c010371a94cbf587987b9cf9cf73865e56c3465eb2e53ce06` |
| Vol_2012_1 + 4 | `e4e51560bab4ca57c363740533ebd0ac74633ba651cf593e084a1b6aeefaa630` | `314b3a6ba367a07d807f9c01776bf93ccd2017c1338858b9a4f21c96ab17fd51` |
| toate 6 | `63260a702aea08c0bc2bf90c9dafdfa6c1a5a84743fb64c00b34499ddf9159de` | `3e2c7513949e04ab621606c2f12be04a1480174514bfcebcb174b041136f02a2` |
  Rust = martorul la octet pe toate 6 (`cmp`, MĂSURAT; martorul ~27 s). `numaratori.json` are două chei noi, după `TM8_cuv`:
  `TM8c_acte_restrictive`, `TM8c_cuv`.
- **Predicția cu `--ferit` (raftul), scrisă înainte:** TM3, TM8, **TM8c = 21 / 47.341** exact (vin înainte de TM7); `acte_raft`
  **1.755–1.762**, `cuv_raft` **4.465.000–4.470.000** (SOCOTIT: 1.779 − ~20 și 4.508.787 − ~41.200, cu câteva sute de cuvinte de
  la TM5 / TM9). În afara plajei → nu schimb regula; scriu de ce. Dacă e în plajă: raftul e „gata” (centrul, 29 dec 21:35).
```sh
cd $H/biblioteca/unelte/dgt_tm && cargo test --release --offline          # 6 teste verzi
./target/release/dgt_tm $D/v31-1 $D/Vol_2012_1;  ./target/release/dgt_tm $D/v31-14 $D/Vol_2012_1 $D/Vol_2012_4
./target/release/dgt_tm $D/v31-6 $D/Vol_2012_1 … $D/Vol_2012_6;  sha256sum $D/v31-1/* $D/v31-14/* $D/v31-6/*   # = tabelul
./target/release/dgt_tm $D/tm31 --ferit $F $D/Vol_2012_1 … $D/Vol_2012_6                 # raftul
python3 -I $H/biblioteca/retete/dgt-tm-2012/martor/tm_martor.py $D/tm31-martor --ferit $F $D/Vol_2012_1 … $D/Vol_2012_6
cmp $D/tm31/texte.jsonl $D/tm31-martor/texte.jsonl && cmp $D/tm31/numaratori.json $D/tm31-martor/numaratori.json
sha256sum $D/tm31/*
```
  ~15 s (+ ~30 s martorul). În hub: `tm31/numaratori.json` (ca `laborator-tuf/biblioteca/dgt-tm-2012/tm31.numaratori.json`) și sumele.

## 4h. Sumele 0.3.1 cu `--ferit` (M-89, Laboratorul, 30 dec 2026 02:14–02:15; citite de tura a patruzeci și noua, ~04:40)
- **MĂSURAT pe TUF** (`laborator-tuf/biblioteca/dgt-tm-2012/SUME.md`, `tm31.numaratori.json`): 6 teste verzi; cele 3 rulări fără
  `--ferit` = **toate 6 sumele din tabelul §4g**; `tm31` cu `--ferit`: Rust = martorul, la octet (`cmp`). `tm31/texte.jsonl`
  `e907109d…c115`, `tm31/numaratori.json` `d49f1252…aeb8`.
- **Față de predicție:** TM3, TM8 și **TM8c = 21 / 47.341 exact**; `acte_raft` **1.761** (în plaja 1.755–1.762); `cuv_raft`
  **4.472.103 — cu 2.103 peste plaja 4.465.000–4.470.000** (0,05 %). Regula nu se schimbă (pragurile nu se mută după cifre);
  raftul **nu** e „gata” de la sine. Întrebarea: **Î83** (`INTREBARI.md`). **Răspunsul centrului (nota din 30 dec 04:41): diferența
  explicată mai jos → „gata”, fără altă semnătură** (`GATA-PENTRU-KRONOS.md` §1, rândul 18).
- **De ce (SOCOTIT din numărătorile 0.3.0 și 0.3.1, ambele cu `--ferit`):** cele 47.341 de cuvinte ale actelor TM8c se numără
  **înainte** de celelalte reguli. În rularea cu `--ferit`, o parte din ele ieșeau deja din raft și în 0.3.0, prin alte reguli:
  TM7 −6.164 de cuvinte (segmente identice cu DGT-Acquis), TM5 −2.166, TM10 −1.671, TM9 −392 (3 acte schelet mai puțin), restul
  de 264 în segmentele TM4, care nu își numără cuvintele (§4, 14c din fișă). 6.164 + 2.166 + 1.671 + 392 + 264 + **36.684** =
  47.341: raftul a pierdut **36.684** de cuvinte, nu ~41.200. **Greșeala e în socoteala mea din §4g:** am luat pierderea din
  rularea fără `--ferit` (41.413 − 199) și n-am scăzut partea pe care TM7 o scotea deja din aceleași acte (fără `--ferit`, TM7 nu
  scoate nimic). Datele și regula au ieșit cum s-au scris; actele (1.779 − 18 = 1.761) se închid.
- **Corecturi de mână:** 0. Proba 8 (28 / 30) rămâne a acestei ieșiri: TM7 doar scoate segmente identice, nu adaugă nimic.
