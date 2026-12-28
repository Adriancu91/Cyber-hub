# Rețeta `dgt-tm-2012` — DGT-TM, ediția 2013 (actele UE din 2012, traducerea oficială în română) v2 — DOAR RERULAREA §4 CU `dgt_tm` 0.2.0 (TM8)
**v2 (tura a patruzecea, 28 dec 2026, ~20:50):** aducerea (§2) și prima prelucrare (v1) sunt făcute pe TUF (M-80, 19:25–19:41;
`laborator-tuf/biblioteca/dgt-tm-2012/SUME.md`, 6 / 6 sume). Proba mea pe ieșire a găsit un act cu liste de sancțiuni (nume,
date de naștere, pașapoarte) → regula nouă **TM8** (§4b) și unealta 0.2.0. **De rulat acum: doar §4 din nou** (fără nicio
descărcare; arhivele desfăcute sunt deja pe TUF), cu ieșirea în `$D/tm2` și `$D/tm2-martor`; verificarea: §4c.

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
de acte, 149.094 de cuvinte** (8,6 % din cuvintele românești; 29 de liste de sancțiuni sau de persoane, 2 formulare, 6 acte de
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
cuvintele românești ale ediției, cu dublurile TM5 schimbate puțin), `TM8_acte_persoane` 80–200. Dacă iese în afara plajei,
nu schimb regula după cifră: scriu de ce. Pașii: ca la §4, cu `cargo test` = **3 teste verzi** și ieșirile `$D/tm2`,
`$D/tm2-martor`; `cmp` la fel; `sha256sum $D/tm2/*`. În hub: `tm2/numaratori.json` și sumele. „Gata” la sume: punctul 8
(centrul semnează în `GATA-PENTRU-KRONOS.md`).
