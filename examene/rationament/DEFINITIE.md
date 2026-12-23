# Raționament — ce înseamnă „mai bun” (pasul 3, agentul `examene`)

Scris 23 dec 2026. Etapa vine după context mai lung (C-205, pasul 4: context → **raționament** → planificare → cod).
Modelul de azi (#513, 12 × 768, 512 simboluri) e un model mic de limbă: nu „gândește cu voce tare” și nu are unealtă
de calcul. Examenul trebuie deci să vadă **pași mici** de raționament, nu doar răspunsul final, altfel stă la zero.

## Ce înseamnă, măsurabil
„Mai bun la raționament” = modelul **duce corect un pas** (un calcul, o consecință, o alegere de bun-simț) când are
în față ce trebuie, și asta se vede pe probleme **pe care nu le-a văzut**. Totul automat, fără alt AI, din biții pe
care modelul îi dă unui răspuns (ca la EC-1 și CTX-1).

| parte | ce e | cifra | „mai bun” |
|---|---|---|---|
| **R2 calcule** (principală) | 4.693 de rezultate scrise după „=” în rezolvările a 1.319 probleme GSM8K (aritmetică în 2–8 pași, scrise de oameni, engleză) | biți pe octet doar pe rezultat, cu enunțul și pașii de dinainte în față | `bpb_calcule` scade: modelul socotește mai bine pasul |
| **R2 rezolvare** | aceleași 1.319 rezolvări întregi | biți pe octet pe toată rezolvarea | `bpb_rezolvare` scade (dar scade și doar din stilul rezolvărilor — de aceea nu e principală) |
| **R2 variante** | răspunsul final direct, fără pași: corect + 3 numere din aceeași problemă | partea de probleme unde corectul are cei mai puțini biți (ghicit 25 %) | `acc_brut` crește — cere calculul „în cap”; la un model mic va sta jos, e plafonul |
| **R1** bun-simț, în română | 100 de situații din Global PIQA ron_latn (scrise de vorbitori nativi, fără model), 2 continuări | partea unde continuarea corectă are mai puțini biți pe octet (ghicit 50 %) | `acc_norm` crește |
| **R3** știință școlară | 2.376 (ușoare) + 1.172 (grele) întrebări ARC, 3–5 variante | la fel (ghicit ≈ 25 %) | `acc_norm` crește |

De ce așa: la un model de 100 de milioane de parametri, „a rezolvat problema” e aproape mereu „nu” (GSM8K e greu și
pentru modele mult mai mari). Biții pe rezultatul unui pas, cu pașii omului în față, se mișcă de la primele
progrese: modelul care a învățat să adune scrie „16 − 3 − 4 = **9**” cu mai puțini biți decât unul care ghicește
cifre. Variantele greșite de la R2 sunt numere **din aceeași problemă** (rezultate intermediare, numere din enunț),
deci copiatul unui număr nu ajută.

## Ce NU măsoară
- Nu măsoară raționamentul **scris de model** (lanțul de pași generat de el) — doar cum prezice pașii omului. Pentru
  generare trebuie altă notare (răspunsul final extras și comparat); vine când modelul trece clar de ghicit la R2 variante (de exemplu ≥ 35 %).
- Nu măsoară **aritmetica în română**: n-am găsit probleme rezolvate în română, publice, scrise de oameni și cu licență
  curată (`SURSE.md`, „Ce lipsește”). R2 și R3 sunt în engleză; doar R1 e în română și are doar 100 de itemi
  (o abatere de ±10 puncte e încă zgomot).
- Nu măsoară demonstrații, logică formală, planificare (pasul 4) sau cod (pasul 5).
- R3 amestecă raționamentul cu **cunoștințele** de știință; e o cifră de însoțire, nu principala.
- Nu înlocuiește `examen_bpb`, româna (K1), EC-1 și CTX-1: le stă alături. Paza rămâne româna generală.

## Unde e restul
`EXAMEN/` (itemii, licențele, sumele, cum se rulează), `program/` (adunare, desfacere, notare, scurgeri, surse, teste),
`SURSE.md` (datele de antrenare pentru raționament), `PRAGURI_PROPUSE.md`, `RISCURI.md`, `MANIFEST_SURSE.json`.
