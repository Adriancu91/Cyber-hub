# Examenul de planificare PLAN-1 (PL1 + PL2) — cum se folosește

Pregătit de agentul `examene`, 23 dec 2026. Nimic de aici nu e scris de un model și nimic nu e scris de mine:
rețetele sunt ale contribuitorilor Wikibooks (copia din **1 mai 2022**, dinainte de modelele de chat), problemele cu
blocuri sunt cele 500 de enunțuri Blocksworld din PlanBench (stări din generatorul lui Slaney și Thiébaux, propoziții
din șabloanele autorilor PlanBench). Variantele greșite nu sunt scrise de nimeni: la PL1 sunt **pașii aceleiași
rețete**, mutați; la PL2 sunt **celelalte acțiuni care se pot face** în acea stare, după regulile jocului.

## Ce e în dosar
| fișier | ce e | limba | licența |
|---|---|---|---|
| `pl1_retete.jsonl` | 500 de rețete (titlu, ingrediente, 3–12 pași numerotați), cu variantele de ordine și de „pasul următor” | engleză | CC BY-SA 3.0 + GFDL (Wikibooks) |
| `pl2_blocuri.jsonl` | 500 de probleme cu blocuri (3–5 blocuri; stare de început + țintă), cu deciziile pe drumul cel mai scurt | engleză (șabloanele PlanBench) | MIT |
| `PROVENIENTA.json` | pentru fiecare sursă: adresa fixată, SHA-256, licența, autorii, data | — | — |
| `LICENTE.md` | atribuirile și textul licenței MIT | — | — |
| `MANIFEST.json`, `SHA256SUMS` | sumele fișierelor de aici, ale programelor și ale fișierului desfăcut | — | — |

Fiecare item are `id`, `examen`, `sursa` (cheia din `PROVENIENTA.json`) și `id_sursa` (titlul paginii Wikibooks, cu
`rev` = revizia, sau `instance-N` din PlanBench). Orice item se poate reface din sursă cu `../program/aduna.py`
(descarcă la adresa fixată și verifică suma; copia Wikibooks are 183 MB).

## Pașii, pe workstation (procesor)
1. `python ../program/construieste.py --examen . --iesire itemi/` → `itemi_plan.jsonl` (24.602 de rânduri, ~21 MB);
   refăce cu simulatorul toate deciziile PL2 și spune „ok” doar dacă suma e cea din `MANIFEST.json` → `desfacute`.
2. Scurgerile: `python ../program/scurgeri.py --examen . --antrenare <W2 + conversație + hrana> --iesire scurgeri.json`.
3. Unealta Kronos dă, pentru fiecare rând, biții răspunsului (`raspuns`) după prompt (`prompt`):
   `{"id": …, "biti": …, "octeti": …}` într-un JSONL. Toate rândurile au `format: "brut"` (fără șablonul
   Întrebare / Răspuns). Peste context: **se taie din stânga**. Rândurile cu același `grup` au același prompt.
4. `python ../program/noteaza.py --examen . --itemi itemi/ --raspunsuri biti.jsonl --excluse scurgeri.json --iesire nota.json`.
   Refuză dacă o sumă, un id sau o lungime nu se potrivește.

## Ce se măsoară (rândurile din `itemi_plan.jsonl`)
- **PL1 pasul următor** (`pl1-NNNN-uK-vJ`, 2.536 de alegeri): titlul + ingredientele + pașii 1…K−1, apoi „K. ”;
  variantele = pasul K al omului (v0) + până la 3 pași **de mai încolo** din aceeași rețetă. Alegerea = cei mai puțini
  biți pe octet. Cere să știi ce urmează acum, nu doar ce e în rețetă. Ghicitul ≈ 1 / numărul de variante.
- **PL1 ordinea** (`pl1-NNNN-o-vJ`, 500 de alegeri): după titlu și ingrediente, toți pașii — în ordinea omului (v0) sau
  cu doi pași vecini inversați (3 variante, poziții alese fix). Aceiași octeți la toate; alegerea = cei mai puțini biți.
- **PL1 pașii** (`pl1-NNNN-pK`, 3.036 de rânduri): biți pe octet pe fiecare pas al omului, cu pașii de dinainte în față.
- **PL2 acțiunea** (`pl2-NNNN-dT-vJ`, 3.613 decizii): enunțul + „[PLAN]” + acțiunile deja făcute pe drumul cel mai scurt;
  variantele = **toate acțiunile care se pot face acum**; corecte = cele după care ținta e cu un pas mai aproape
  (pot fi mai multe). Doar deciziile cu măcar o variantă corectă și una greșită. Ghicitul ≈ 0,38.
  `start` = prima decizie (321 de probleme), unde promptul e doar enunțul PlanBench, fără niciun pas pus de program.

## De ce în engleză
Rețete sau planuri **pas cu pas în română**, scrise de oameni, publice și cu licență curată, care să nu fie deja în
W2, nu am găsit (`../SURSE.md`, „Ce lipsește”). Wikibooks românesc nu are carte de bucate; wikiHow e NC.
Când apare o sursă românească bună, intră ca PL3, fără să schimbe PL1–PL2.
