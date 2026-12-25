# SIM-A3 — memoria eliberată, cheltuită pe un strat în plus — REZULTAT (SIMULARE pe procesor)

**Pe scurt (2026-12-25 07:20): (b) MAI RĂU.** La aceeași memorie (greutăți + starea optimizatorului) și același timp de ceas,
**modelul de azi cu AdamW** (8 × 256, 120,7 MiB) bate **un strat în plus cu Adam-mini** (9 × 256, 86,7 MiB): pe textul nevăzut
**4,6542** față de **4,7327** nats pe simbol (3 semințe), (b) − (a) = **+0,0785**, marja 0,005; toate trei perechile +0,075…+0,085.
La acest buget mic, stratul în plus nu se plătește: are cu 7 % mai puțini pași (ceasul), pornește mai încet (ca la paza SIM-A2) și
mai poartă și pierderea lui Adam-mini de la SIM-A2 (~+0,018); pe palier, la același pas, 9 straturi nu sunt nici
măcar mai jos decât 8. Răspunsul la întrebarea lui Adrian, **la mic și pe procesor**:
memoria eliberată de Adam-mini, cheltuită pe un strat, **nu** a dat un model mai bun în același timp.

Totul e SIMULARE pe un procesor cu 2 fire, pe mașina comună (PyTorch); nu spune nimic despre placă și nu promite nimic pentru
Kronos. Predicția, pragul și cele două adaosuri (scrise înaintea cifrelor lui (b)): `PREDICTIE.md`. Tabelul: `python3 analizaA3.py`
(ieșirea: `analizaA3-rezultat.txt`). Cifrele: (a) = `../simA2/rezultate/adamw8-s*.json`, (b) = `rezultate/mini9-s*.json`,
ceasul: `rezultate/ceas.json` (+ cele două măsurări nevalide). Codul: `../simA2/antreneazaA2.py`, `ceas3.py`, `lantA3.sh`.

**Pragul (scris de noi înaintea cifrelor; fișa n-are unul):** (b) MAI BUN dacă media (b) < media (a) − marja; MAI RĂU dacă
media (b) > media (a) + marja; altfel NEDOVEDIT; marja = max(0,005; 2 × zgomotul lui (a)) = max(0,005; 0,0050) = **0,005**.

## Tabelul (nats pe simbol pe 997 de ferestre nevăzute, la capătul bugetului)
| braț | pași | s1 | s2 | s3 | media | greutăți + stare (f32) |
|---|---|---|---|---|---|---|
| (a) AdamW 8 × 256 | 4.000 | 4,65173 | 4,65669 | 4,65408 | **4,65417** (abaterea 0,00248) | 120,7 MiB |
| (b) Adam-mini 9 × 256 | 3.713 | 4,72798 | 4,74122 | 4,72881 | **4,73267** | 86,7 MiB |
| (b) − (a) | | +0,0762 | +0,0845 | +0,0747 | **+0,0785** → **MAI RĂU** | |

Biți pe octet (informativ): (a) 1,7255 în medie, (b) 1,7546.

**(c), informativ** (Adam-mini 14 × 256, 116,9 MiB, cât încape în memoria lui (a); o sămânță, nu intră în verdict): **2.732 de pași,
4,99781** nats pe simbol — cu **+0,346** peste (a) la sămânța 1 (am prezis +0,0…+0,06: **nu**). Cheltuită toată pe adâncime, memoria
eliberată dă aici un model mult mai slab: prea puțini pași pentru un model aproape dublu (5,93 la pasul 1.000, 5,35 la 2.000).

## Curba (media semințelor)
| pasul | 250 | 1.000 | 2.000 | 3.000 | 3.500 | capătul |
|---|---|---|---|---|---|---|
| (a) AdamW 8 (răcirea de la 3.000) | 6,922 | 5,815 | 5,253 | 4,952 | 4,770 | 4,654 (4.000) |
| (b) Adam-mini 9 (răcirea de la 2.785) | 6,957 | 5,859 | 5,308 | 4,958 | 4,773 | 4,733 (3.713) |
| Adam-mini 8 din SIM-A2 (informativ) | 6,977 | 5,843 | 5,285 | 4,981 | 4,795 | 4,672 (4.000) |

Pe palier, la același pas, (b) e chiar puțin **peste** Adam-mini 8 (+0,013…+0,023 la pașii 1.000–2.500): la acest buget stratul
în plus încă nu ajută (cum arăta și paza SIM-A2). De la pasul 2.785, (b) intră în răcire mai devreme și coboară repede, dar se oprește
la 3.713. Pierderea lui (b) scade lin, fără NaN; tăierea lucrează la fel de des ca la SIM-A2 (aproape toți pașii de după 2.000).

## Ceasul — cum s-a hotărât bugetul (citește înainte de cifre)
- Pe mașina din nor, viteza se schimbă cu 10–20 % de la un sfert de oră la altul. Două măsurări „pe rând” au dat un AdamW 9 × 256
  **mai rapid** decât AdamW 8 × 256 (cu 2 % și cu 21 %) → nevalide (`rezultate/ceas-1-nevalid.json`, `ceas-2-nevalid.json`;
  Adaosurile 1 și 2). A treia, cu brațele alternate (5 runde × 50 de pași, mediana), a dat tot AdamW 9 (0,730 s) sub AdamW 8
  (0,744 s): paza n-a trecut, deci, după regula scrisă înainte, **bugetul vine din raportul calculului**: 9 straturi = 1,0774 × 8 →
  **3.713 pași**; 14 straturi = 1,4643 × → 2.732.
- Ce înseamnă: „același ceas” aici e „același calcul”, cel mai aproape de placă, unde optimizatorul e o parte mică a pasului. Pe acest
  procesor, Adam-mini-ul nostru e cam cât AdamW la viteză (mediana mini 9: 0,710 s, AdamW 9: 0,730 s), deci și pe ceasul procesorului
  bugetul ar fi fost apropiat.
- Prima rulare (b) a pornit de două ori și a fost oprită după câteva minute (o dată cu 4.110, o dată cu 4.280 de pași), fără să-i fi
  citit jurnalul; cifrele de mai sus sunt doar din rulările cu 3.713 pași.
- Pe 25 dec ~07:35 sesiunea a fost repornită și lanțurile oprite; (c) a reluat din starea salvată la pasul 951 (reluarea dă aceleași
  greutăți, `../simA2/verifica_reluare.txt`).
- **Informativul:** centrul a cerut oprirea lui la 2026-12-25 13:02 (nota din `../SARCINA.md`); rulările se terminaseră deja (ultima, Adam-mini β2 0,95, la ~13:05, înainte să citesc nota). Cifrele lor rămân doar ca semn, nu schimbă verdictul.

## Față de predicție
- Ceasul: am prezis ~3.600–3.700 de pași pentru (b) → 3.713 **da** (dar din calcul, nu din ceasul măsurat). (c): 2.700–2.900 → 2.732 **da**.
- (b) − (a) în [−0,03; +0,02] → **+0,0785: nu**, mult mai rău. Verdict prezis NEDOVEDIT (~55 %), MAI RĂU doar ~15 % → **nu**.
- Ce n-am socotit: la acest buget, un model mai mare abia ajunge din urmă pe cel mic (paza SIM-A2: 8 × 256 trece de 4 × 256 abia la
  pasul ~3.000), deci 7 % pași mai puțini costă mult mai mult decât câștigă un strat.

## Ce nu spune proba
- Nimic despre Kronos: acolo modelul e mare și datele multe, iar un strat aduce mai mult; acolo memoria eliberată e cât **~1 strat**
  (`../simA/PENTRU-CYBER-GPU.md` §2), nu 6 ca aici. Aici modelul e mic, cu 40 % din greutăți în tabel și 8 mil. de simboluri.
- Nimic despre loturi mai mari (cealaltă cale de a cheltui memoria: lucrarea Adam-mini își ia viteza de acolo) — n-am încercat.
- Nimic despre placă și nici despre viteza ei; ceasul de aici e calculul socotit, nu un ceas măsurat bun.

## Cum se reface
Din `echipa-25/e25-sim-d/simA3/`, după SIM-A2 (textul: `../simA2/aduceA2.py`): `bash lantA3.sh` (ceasul cu `ceas3.py`, apoi 3 + 1
rulări × ~50 min, în bucăți de 18 min) și `python3 analizaA3.py`.
