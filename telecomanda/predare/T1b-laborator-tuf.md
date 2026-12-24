# PREDARE → laborator-tuf: pagina care ține legătura și cu fila ascunsă (T1-b, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte; ce scrie acolo rămâne valabil. Suma: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum**; înlocuirea paginii și repornirea releului rămân cum scrie în nota T0-d.

## Un cuvânt în plus în antetul paginii
În `Content-Security-Policy` al paginii noi se adaugă `worker-src blob:;` (forma întreagă: `simulator/releu_proba.py`, funcția `headers`). E ceasul paginii pentru o filă ascunsă: navigatorul trezește o filă din fundal o dată pe minut, iar OS-ul închide după 30 s de tăcere. Fără cuvântul acesta pagina merge ca înainte, dar pierde legătura după ~80 s în altă filă.

## De probat în QEMU
| Ce | Bine înseamnă |
|---|---|
| pagina nouă, legată cu control, 5 minute în spatele altei file | aceeași sesiune, controlul a rămas. **Cu OS-ul de azi** (formatul vechi) semnul de viață nu se trimite, deci aici nu se schimbă nimic: scrieți doar cât a ținut |
| la fel, 11 minute, cu OS-ul care știe `CEC3` | la 10 minute pagina închide ea; la întoarcere se leagă singură și spune cât a stat ascunsă și că s-a încheiat controlul |
| un text de ~1 000 de semne trimis din „Comenzi” într-un program care nu ia taste (OS cu `text` în `SAL`) | intră doar începutul; pagina scrie „textul s-a oprit… au intrat primele … din …” |

Predicția mea: toate trei din prima, încredere 75 %.
