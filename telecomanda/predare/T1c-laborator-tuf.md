# PREDARE → laborator-tuf: fila ascunsă nu trimite nicio intrare (T1-c, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte; ce scrie acolo rămâne valabil. Suma: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum.** Antetul e cel din nota T1-b; releul nu are nimic nou.

## Ce e nou, după nota centrului din 24 dec, 13:32
1. **Cât fila e ascunsă nu pleacă nicio intrare.** La ascundere pleacă un `sus`, iar textul sau lipirea în curs se aruncă. Mai departe trec doar rândurile care țin sesiunea și fișierele deja cerute.
2. **La întoarcere**, întâi vorba „pagina a stat ascunsă 4 min 12 s; …”, abia apoi poate pleca prima tastă sau primul clic.
3. *(Înlocuit de nota T1-d.)* **La 10 minute se închide mereu**, și dacă merge un fișier; el apare în listă ca oprit, cu „Din nou”.

## De probat în QEMU
| Ce | Bine înseamnă |
|---|---|
| cu control, un text de ~3 000 de semne din „Comenzi”, apoi repede altă filă, 1 minut | în programul din OS e doar începutul, fără găuri, și nu mai crește; la întoarcere pagina spune cât a stat ascunsă și cât text a intrat |
| cu control, o tastă ținută, apoi altă filă | tasta nu se mai repetă în OS |
| la întoarcere, un clic și două litere | merg ca înainte |

**Cu OS-ul de azi** (formatul vechi) textul pleacă dintr-odată, deci primul rând se poate proba abia cu OS-ul care știe `text`.
Predicția mea: toate din prima, încredere 80 %.
