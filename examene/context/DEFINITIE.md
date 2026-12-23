# Context mai lung — ce înseamnă „mai bun” (pasul 2, agentul `examene`)

Scris 23 dec 2026. Etapa vine după conversația română (C-205): Kronos trece de la 512 simboluri de context la mai mult.
Modelul de azi (#513, 12 × 768) are **512 simboluri cu poziții învățate**; ce e mai în urmă nu-l vede deloc.

## Ce înseamnă, măsurabil
„Mai bun la context lung” = **textul de departe îl ajută pe model să ghicească ce urmează**, fără să-l strice la
textul scurt. Se măsoară în trei feluri, toate automate, fără alt AI, din biții pe care modelul îi dă unui răspuns:

| parte | ce e | cifra | „mai bun” |
|---|---|---|---|
| **C2** text lung | 183 de ținte de ~500 de octeți din 60 de documente lungi (presă, reviste, biserici, instituții; scrise de oameni, adunate de Common Crawl înainte de dec 2022) | biți pe octet pe țintă, cu 1.000 / 4.000 / 10.000 de octeți de text înainte | `castig_4000`, `castig_10000` = bpb(1.000) − bpb(K) cresc |
| **C3** nume de departe | 163 de nume (cuvinte cu literă mare, nu la început de propoziție) din ținte, care apar **doar departe** în urmă: între 1.000 și 10.000 de octeți înainte, nu în ultimii 1.000 | biți pe octet pe nume, la aceleași 3 contexte | `castig_10000` crește (modelul „își amintește” numele) |
| **C1** dovada departe | 900 de întrebări Belebele (4 variante, scrise și traduse de oameni) despre un pasaj; pasajul pus **la început** (departe) sau **la sfârșit** (aproape), între alte pasaje străine, până la 4.000 / 10.000 de octeți | partea de întrebări unde varianta corectă are cei mai puțini biți pe octet (ghicitul = 25 %) | `departe_K` se apropie de `aproape_K` (`pierdere_K` scade spre 0) |

**Scurgerile scot o parte:** pe fișierul FineWeb-2 din care vine grupa `web` a W2 rămân 107 ținte C2, 82 de nume
C3 și 825 de întrebări C1 (`RISCURI.md` §1); cifra finală o dă rularea pe W2 întreg, la Kronos.

De ce în octeți, nu în simboluri: tokenizerul e al lui Kronos și se poate schimba; 1.000 de octeți (~280 de simboluri
pe W2) încap sigur azi, 4.000 și 10.000 nu. Dacă promptul nu încape, unealta Kronos **taie din stânga** (păstrează
sfârșitul). Așa, pe modelul de azi `castig_4000` ≈ `castig_10000` (amândouă tăiate la fel) — e și verificarea că
tăierea se face corect.

## Ce NU măsoară
- Nu măsoară dacă modelul **înțelege** sau **raționează** (asta e etapa următoare); C1 e doar „găsește și folosește”.
- Nu măsoară viteza sau memoria la context lung (asta e treaba OS-ului și a Cyber-GPU).
- Nu măsoară context peste ~10.000 de octeți (~2.800 de simboluri). Pentru 4.096+ simboluri se adaugă alte trepte.
- Nu înlocuiește `examen_bpb`, română (K1) și EC-1: le stă alături. Paza rămâne româna generală.
- C1 pe un model mic poate sta aproape de ghicit chiar și cu dovada aproape: atunci C1 doar se raportează (vezi praguri).

## Unde e restul
`EXAMEN/` (itemii, regulile, sumele), `program/` (adunare, desfacere, notare, scurgeri, teste), `SURSE.md` (datele
de antrenare pentru context lung), `PRAGURI_PROPUSE.md`, `RISCURI.md`, `MANIFEST_SURSE.json`.
