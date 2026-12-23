# Planificare — ce înseamnă „mai bun” (pasul 4, agentul `examene`)

Scris 23 dec 2026. Etapa vine după raționament (C-205, pasul 4: context → raționament → **planificare** → cod).
A planifica = a ști **ce faci acum ca să ajungi la o țintă**, ținând minte ce s-a făcut deja. Modelul de azi
(#513, 12 × 768, 512 simboluri) nu scrie singur planuri lungi; examenul trebuie deci să vadă **decizii mici** —
alegerea pasului următor dintr-un plan — nu doar „a scris planul întreg corect”, care la el ar sta la zero.

## Ce înseamnă, măsurabil
„Mai bun la planificare” = modelul **alege mai des pasul care apropie ținta**, pe probleme pe care nu le-a văzut.
Totul automat, fără alt AI, din biții pe care modelul îi dă fiecărei variante (ca la EC-1, CTX-1 și RAT-1).

| parte | ce e | cifra | „mai bun” |
|---|---|---|---|
| **PL2 drum** (principală) | 3.613 decizii în 500 de probleme cu blocuri (PlanBench): toate acțiunile posibile acum, corecte = cele după care ținta e mai aproape (le spune simulatorul, după regulile jocului) | partea de decizii bune (`acc_norm`), ghicit ≈ 0,38 | crește: modelul urmărește starea și alege mutarea care duce la țintă |
| **PL2 start** | prima decizie din 321 de probleme (doar enunțul, fără pași în prompt) | la fel, ghicit ≈ 0,45 | crește — partea „cea mai curată” (nimic pus de program în prompt) |
| **PL1 pasul următor** (principală) | 2.536 de alegeri în 500 de rețete Wikibooks: pasul de acum al omului vs. până la 3 pași de mai încolo | `acc_norm`, ghicit ≈ 0,32 | crește: știe ce vine **acum**, nu doar ce e în rețetă |
| **PL1 ordinea** | 500 de rețete: ordinea omului vs. 3 ordini cu doi pași vecini inversați | `acc_brut` (aceiași octeți), ghicit ≈ 0,26 | crește |
| **PL1 pașii** | biți pe octet pe fiecare pas al omului, cu pașii de dinainte în față | `bpb_pasi` | scade (dar scade și doar din stilul rețetelor — de aceea nu e principală) |

De ce așa: PL2 e planificare „curată” (o țintă, reguli fixe, verificare deterministă — nicio părere); PL1 e
planificare „din viață” (ordinea firească a unor pași scriși de oameni). Variantele greșite vin **din aceeași
problemă** (la PL1 pașii aceleiași rețete, la PL2 mutările care chiar se pot face acum), deci nu se pot recunoaște
după cuvinte străine sau după o mutare imposibilă: modelul trebuie să judece ordinea și ținta.

## Ce NU măsoară
- Nu măsoară planul **scris de model** de la cap la coadă (generarea). Asta vine când PL2 drum trece clar de ghicit
  (de exemplu ≥ 0,60): atunci se adaugă o notare a planului generat — simulatorul din `program/comun.py` verifică
  determinist dacă planul ajunge la țintă — cu praguri noi, scrise înainte.
- Nu măsoară planificarea **în română**: n-am găsit planuri pas cu pas în română, publice, scrise de oameni, cu licență
  curată și care să nu fie deja în W2 (`SURSE.md`, „Ce lipsește”). PL1 și PL2 sunt în engleză.
- Nu măsoară planuri lungi (cel mai lung drum din PL2 are 16 pași; rețetele au cel mult 12) și nici planuri cu timp,
  bani sau resurse. Nu măsoară cod (pasul 5).
- PL1 amestecă planificarea cu **cunoștințele de bucătărie**; unele inversări de pași vecini nu schimbă nimic în
  bucătărie (ordinea omului rămâne „corectă” din regulă) — de aceea plafonul la PL1 ordinea e sub 1.
- Nu înlocuiește `examen_bpb`, româna (K1), EC-1, CTX-1 și RAT-1: le stă alături. Paza rămâne româna generală.

## Unde e restul
`EXAMEN/` (itemii, licențele, sumele, cum se rulează), `program/` (adunare, simulator, desfacere, notare, scurgeri,
surse, teste), `SURSE.md` (datele de antrenare pentru planificare), `PRAGURI_PROPUSE.md`, `RISCURI.md`,
`MANIFEST_SURSE.json`.
