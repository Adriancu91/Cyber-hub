# PREDICTIE-P674-032deed — cererea OS `032deed` (proba-24 lămuritoare), scrisă înaintea citirii codului

`e25-revizie-motor`, sesiunea 67, 29 dec 2026, ~17:28 (ora României). Când am scris, nu citisem încă diff-ul `579ea678..032deedc` și nici biblioteca `e9c4ba4..76a804e`; proba nu rulase (în `DECIZII.md` doar R-4 pornită la 17:23). Pragurile nu se schimbă după ce citesc.
Lista: `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt`, neschimbată (670 o., sha256 `5d1531d6…7f96`, verificat azi).

## A. Ce scrie pe disc (întrebarea pentru „sigur”)
| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| D-1 | în `/disk/antrenare/` scrie doar `punct-proba.ck` (ca la `951105d`), nimic mutat sau șters | niciun drum nou de scriere în diff | DA, 90 % |
| D-2 | rândurile noi (a) lansările părții, (b) harta zonelor, (c) „după oprire, din jurnal” scriu doar în raport | nicio scriere pe disc în codul nou | DA, 90 % |

## B. Ce trimite placii (întrebarea „nimic nou pentru placă”)
| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| P-1 | codul OS nou nu scrie niciun registru, nicio comandă, nicio trimitere nouă | doar citiri din memorie deja mapată / din jurnal | DA, 85 % |
| P-2 | biblioteca `76a804e` doar citește câmpuri din mesajul RM deja primit (`RC_TRIGGERED`) | diff-ul bibliotecii fără drum nou spre placă | DA, 85 % |
| P-3 | căutarea adresei „în tabelele de pagini ale OS” e o citire a tabelelor OS (din memoria procesorului), nu o scriere | doar citire | DA, 80 % |
| P-4 | harta zonelor (b) se scrie o dată, la pasul 1, fără să schimbe ordinea sau conținutul trimiterilor | doar text | DA, 85 % |

## C. Mărunțișuri (informativ, nu țin de „sigur”)
| # | Ce | Predicția |
|---|---|---|
| M-1 | o citire dintr-un loc nemapat de către OS (după oprire) nu poate opri rândul cu PANIC | probabil DA, 70 % |
| M-2 | diff-ul conține doar P6-671…P6-675 (P6-675 doar `js/` și `pagina/`) | DA, 90 % |
