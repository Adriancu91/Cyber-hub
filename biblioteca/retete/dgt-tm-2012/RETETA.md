# Rețeta `dgt-tm-2012` — DGT-TM, ediția 2013 (actele UE din 2012, traducerea oficială în română) v1 — ADUCEREA ȘI PRELUCRAREA ACUM (Î69 a)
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
