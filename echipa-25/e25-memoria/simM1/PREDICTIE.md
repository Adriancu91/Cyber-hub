# SIM-M1 (proba vocabularului) — scrisă dinainte, 24 dec 2026, 08:30, înaintea oricărei antrenări

`e25-memoria`. SIMULARE pe procesorul containerului (2 nuclee). Nimic de aici nu e despre placă sau despre Kronos.

## Ce se face
- **Text:** Wikipedia RO (CC BY-SA 4.0), același fișier și aceeași împărțire pe articole ca `e25-sim-a/cod/aduce.py` (SHA-256 verificat). A = textul de învățare (8 MB, 2.070 articole), proba = 0,5 MB (133 articole). Din articolele de după A (necitite de model): **reglaj** 0,5 MB (155 articole) și **plus** 16 MB (4.234 articole). Programul: `oracol/aduce_vocab.py`; manifestele în `rezultate/MANIFEST-v*.json`.
- **Vocabular:** BPE (`e25-sim-a/cod/bpe.py`, neschimbat) învățat pe aceiași ~3 MB din A, cu **4.096** și **16.384** simboluri.
- **Modelul:** `e25-sim-a/cod/model.py` (neschimbat), 4 straturi × 256, fereastră 128, lot 16, AdamW lr 1e-3 cu 100 de pași de încălzire, apoi lr constant (ca B0 din e25-sim-a). **Două treceri prin A:** pași = ⌈2 · simboluri(A) / (16 · 128)⌉ (4.096: 2.534 pași; 16.384: 2.007 pași). Ferestre luate la întâmplare din A. **Două semințe (1, 2)** pentru fiecare vocabular.
- **Nota:** biți pe octet (bpb) pe toată proba, tăiată în ferestre fixe de 129 de simboluri, fără suprapunere (128 de ținte pe fereastră). Prezicerea tabelului folosește doar simbolurile din aceeași fereastră (cel mult 4 înainte), ca modelul.
- **Tabelele:** T1 = numărat doar pe A; T2 = A + plus. Contexte 1 … 4, netezirea recursivă cu α și coborâre (crate-ul `numarari`, identic cu oracolul Python). Amestecul: p = (1 − λ)·p_model + λ·p_tabel.
- **Reglajul:** α ∈ {1/16, 1/8, 1/4, 1/2, 1, 2, 4, 8}, λ ∈ {0,05; 0,10; … ; 0,70}, aleși **doar pe reglaj** (aceleași ferestre de 129), separat pentru fiecare model și tabel. Dacă alegerea cade la marginea grilei, programul lărgește grila pe reglaj (α până la 1/256 sau 64; λ până la 0,95) înainte de a calcula ceva pe probă, și notează.
- **Zgomotul:** |bpb(s1) − bpb(s2)| / media lor, la B0, pentru fiecare vocabular. Câștigul = media pe cele două semințe a (bpb_amestec − bpb_B0)/bpb_B0.
- **Paza liniei de bază:** pierderea pe probă trebuie să scadă lin (o notă la fiecare ~250 de pași); B0 la 4.096 trebuie să fie în aceeași zonă cu B0 din e25-sim-a la pași asemănători (~2,0 bpb la 3.000 de pași). Altfel mă opresc și caut greșeala.

## Pragul (din SARCINA, neschimbat)
La **16.384**, câștigul lui **T1** ≥ 2 % **și** peste 2 × zgomotul → „rămâne la vocabular mare”; sub 1 % → „se topește”; între → „scade”.

## Împărțirile (definite dinainte)
- După ținta prezisă (octeții simbolului, decodați): **cifre** = primul caracter după un spațiu opțional e cifră; **nume** = primul caracter după un spațiu opțional e literă mare; **început de cuvânt** = începe cu spațiu (și nu e cifre/nume); **continuare** = tot restul (fără spațiu în față: bucăți de cuvânt, semne, rânduri noi).
- **Văzut / nevăzut:** ținta e „văzută” dacă cele 12 simboluri care se termină cu ea (11 înainte, din șirul probei, + ținta) apar undeva în A, în aceeași ordine; altfel „nevăzută”. Pozițiile cu mai puțin de 11 simboluri înainte în probă intră la „nevăzut” numai dacă nu se pot verifica — de fapt sunt doar primele 11 din toată proba; le număr la nevăzut.

## Ce cred că iese (predicția mea)
| | 4.096 | 16.384 |
|---|---|---|
| B0 (bpb) | ~1,95 | ~1,85 (mai puține ținte, fiecare mai grea) |
| zgomot B0 | ~0,3 % | ~0,4 % |
| câștig T1 | −8 % | **−4 %** (deci „rămâne”) |
| câștig T2 | −15 % | −10 % |
| partea câștigului lui T1 din „continuare” | ~65 % | ~45 % (mai puține bucăți de cuvânt) |

Cred că vocabularul mare **scade** câștigul cam la jumătate, dar nu-l topește. Dacă iese sub 1 %, înseamnă că tabelul ajuta mai ales la lipirea bucăților de cuvânt, pe care vocabularul mare le face deja.
