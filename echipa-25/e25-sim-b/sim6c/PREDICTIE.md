# SIM-6c · Costul vecinilor: chei mici și căutare pe grupe — pragul și predicția (scrise 2026-12-24 05:10, înaintea oricărei cifre)

SIMULARE pe procesor, model mic. Sarcina: nota centrului din 24 dec 04:44 (`SARCINA.md`). Proba de referință: `sim6b/` (căutare exactă, −14,7 %).
Se rulează după SIM-5 varianta (2). Nicio cifră a SIM-6c nu există la scrierea acestui fișier.

## Pragul (scris de centru, copiat neschimbat)
> fiecare cu pragul „păstrează cel puțin 80 % din câștigul lui SIM-6b” și cu milisecundele pe poziție și GB-ii măsurați.

Citirea mea, fixată acum: brațul trece dacă câștigul lui (b) A + B, în procente, pe aceeași sămânță și aceleași 20.480 de poziții,
e **cel puțin 0,8 × câștigul căutării exacte** refăcute aici (la SIM-6b, s1: −14,7 % → pragul ≈ −11,8 %).

## Cum se face (hotărât acum, nu se schimbă după cifre)
- **Modelul și textele:** exact ca SIM-6b, **sămânța 1** (4 × 256, 12.000 de pași, `cod/lant6b-antr.sh` doar pentru s1; magaziile A și A + B,
  reglajul de 77 de articole, primele 160 de ferestre din proba nevăzută). O singură sămânță: brațele de aici compară feluri de căutare pe
  același model, iar zgomotul între semințe e deja măsurat la SIM-6b (0,66 %).
- **Paza:** căutarea exactă refăcută aici trebuie să dea **la bit** notele SIM-6b s1 (fără magazie 1,8428…, (b) 1,5716…); λ = 0 = nota fără magazie.
  Dacă nu, mă opresc și caut greșeala înaintea brațelor.
- **Brațul 1 — chei mici:** cheile de 256 de numere pe 16 biți → **64 de numere pe 8 biți**. Proiecția: componentele principale (PCA) calculate
  pe 200.000 de chei luate la întâmplare din A (sămânța 25), niciodată din probă sau reglaj; apoi fiecare din cele 64 de numere pe 8 biți cu
  semn, cu o scară pe coloană = cel mai mare |x| din același eșantion / 127 (valorile mai mari se taie). Căutarea exactă în spațiul mic.
- **Brațul 2 — căutare pe grupe:** cheile întregi (256, 16 biți) împărțite în **1.024 de grupe** (k-means, 10 treceri, pe aceleași 200.000 de chei
  din A; apoi fiecare cheie din A și B în grupa celui mai apropiat centru). O întrebare caută doar în **cele mai apropiate 8 grupe** (~0,8 % din
  magazie), exact înăuntrul lor. Fără prag, doar raportate: 2 și 32 de grupe; și brațul 1 + 2 împreună (chei mici în 8 grupe).
- **Parametrii (k, τ, λ):** aleși din nou pentru fiecare braț, **doar pe reglaj**, cu aceeași grilă și aceleași reguli de lărgire ca la SIM-6b
  (`cod/note6b.py`); k nu trece de 256 — dacă iese 256, notez „la marginea lui k” și nu lărgesc (cum a cerut centrul).
- **Costul, măsurat:** milisecunde de căutare pe poziție (2 nuclee; căutarea exactă măsurată în aceeași sesiune, pe aceeași mașină, ca reper),
  GB de magazie (chei + următorul simbol + centrele grupelor). Nu se măsoară nimic pe placă.
- **Împărțirea** văzut / nevăzut: ca la SIM-6b, doar lămurire.

## Ce cred dinainte
- **Brațul 1 (64 × 8 biți):** păstrează **85–95 %** din câștig (−12,5 … −14 %); trece cu ~80 %. Magazia: 0,68 GB de chei (față de 5,44 GB, de 8 ori
  mai mică). Timpul: cam o pătrime din căutarea exactă (~10–15 ms pe poziție), tot calcul pe procesor.
- **Brațul 2 (8 din 1.024 de grupe):** găsește cam 60–80 % din cei 256 de vecini adevărați, dar pe cei mai apropiați aproape pe toți → păstrează
  **85–95 %** din câștig; trece cu ~75 %. Timpul: **1–4 ms pe poziție** (de 15–50 de ori mai repede). Magazia: la fel ca acum (5,44 GB) + centrele (~0,5 MB).
- 2 grupe: ~70–85 % din câștig; 32 de grupe: ~95–100 %. Brațul 1 + 2: ~80–90 %, sub 1 ms pe poziție, 0,68 GB.
- k va ieși probabil iar 256 la căutarea exactă; la brațul 2, poate mai mic.

## Ce nu va spune proba
Nimic despre viteza pe placă, despre Kronos mare (~1,24 biți pe octet) sau despre magazii de mărimea Kronos. Milisecundele sunt pe 2 nuclee din
cloud, cu un program Python simplu: arată raportul dintre felurile de căutare, nu timpul adevărat al unei căutări bine scrise.
