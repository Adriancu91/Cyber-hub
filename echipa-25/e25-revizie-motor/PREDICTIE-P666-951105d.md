# PREDICTIE-P666-951105d — proba-24 reluată cu zona de comenzi de 1 MiB, scrisă înaintea oricărei cifre

`e25-revizie-motor`, sesiunea 64, 29 dec 2026, 08:33 (ora României). Când am scris, proba nu rulase (nicio cerere de rulare în `DECIZII.md`, niciun raport nou în `rezultate/`). Pragurile nu se schimbă după cifre.
Candidatul: OS `951105d` (= `fc01039` P6-666 + P6-668, Cyber-GPU `e9c4ba4`). Lista: `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt`, neschimbată (670 o., sha256 `5d1531d6…7f96`, verificat azi).
Socotelile: `sim-zona-comenzi/zona-1mib.py` → `IESIRE-1MIB.txt` (CALCUL).

## A. Zona de comenzi (nou azi)
| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| Z-1 | rândul 1, „comenzile unui pas (paza pe doua locuri, P6-624)” | `367376 octeti (7633 lansari: 30 parti pana la taietura + 1 dupa) din zona de comenzi de 1024 KiB; cu prima bucata a pasului urmator: cel mult 734752 octeti`, fără „asteapta locul” | DA, 95 % |
| Z-2 | rândul bibliotecii, imediat după | `comenzile unui pas: 367376 octeti (7633 lansari in 31 parti) din zona de comenzi de 1024 KiB -> INCAPE (rezerva 681200 octeti) (biblioteca StepCut, Cyber-GPU 545)`, fără `NEPOTRIVIRE` | DA, 95 % |
| Z-3 | nicio oprire P6-307 și niciun „bufferul de comenzi nu are loc” la niciun rând | ambele rânduri | DA, 90 % |
| Z-4 | rândul 2 (pe simboluri, după trecere) | lansări 7.633–7.650, octeți 367.376–368.200, tot `INCAPE` în 1024 KiB | DA, 75 % (banda e PROBABIL: la 16 × 768 simbolurile au avut +4 lansări față de bucăți) |
| Z-5 | pașii pornesc | `pasi rulati` > 0 la rândul 1 | DA, 85 % |

## B. Ce rămâne din predicția mea veche (`PREDICTIE-P662-76e9279.md` B, nejudecată la 0 pași; pragurile neschimbate)
Candidatul are reparația T57 (P6-665, în `01e3b0b`, deci și în `951105d`).
| # | Ce | DA dacă | Predicția |
|---|---|---|---|
| H-1 | rândul 1, heap după pași | N între 4.900 și 6.400 MiB | DA, 70 % |
| H-2 | rândul 2, heap după pași | N ≤ 7.300 MiB și niciun PANIC / `INTRERUPT` | DA, 85 % |
| H-3 | punctele | fiecare `punct de control dupa pasul … recitit`, nicio `EROARE`; începutul punctului < 0,5 s | DA, 80 % |
| H-4 | recitirea unui punct de 2.095 MiB | 15–60 s | DA, 65 % |
| H-5 | sumele | `punct.ck` 117.064 la fel la ambele capete **și** `proba: …/punct-proba.ck: pasul 4000` | DA, 80 % (scăzut de la 90 %: prima probă reală a lotului 3 × 8 la 24 de straturi; orice oprire după pasul 1 face a doua parte NU) |

## C. Cele trei lucruri din nota 04:11, dacă pașii rulează (informativ)
| # | Ce | Predicția |
|---|---|---|
| C-1 | la capătul rândurilor: `starea de performanta la final: P0` (ca la PF-4), nu `necitita: eroare hardware 0xffffffff` | DA, 75 % |
| C-2 | în `gpu-jurnal-*` niciun `bar0 w 0x001700: 0xffffffff` și nicio notă `fereastra BAR0: registrul de control citit 0xffffffff` | DA, 75 % |
| C-3 | raportul agentului: cele 11 scrieri blocate de la `i8e-golden` rămân; cea de la `i14-simbol` nu mai apare | DA, 65 % |
| C-4 | dacă totuși un rând se oprește înaintea pasului 1: rezumatul are `NU A RULAT` / `oprita`, iar lista e `ESUAT`, nu `GATA` | DA, 90 % |

Regula mea: proba trece pentru zona de comenzi doar cu Z-1, Z-2, Z-3 și Z-5 DA. Restul se judecă separat, rând cu rând.
