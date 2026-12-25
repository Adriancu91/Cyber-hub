# PREDARE → laborator-tuf: avertizarea și fila ascunsă, împreună (T2-e, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte. Suma: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum.** Releul, antetul și protocolul rămân; nici OS-ul nu are nimic de schimbat. Tabelul din `T2d-laborator-tuf.md` rămâne valabil, pe pagina aceasta. Cu OS-ul de azi pagina se poartă ca înainte.

**Ce e nou:** dacă la întoarcerea în pagină e deschisă o întrebare (alt rând al listei, sau Esc), „pagina a stat ascunsă …” scrie chiar în fereastra ei; înainte rămânea în spate. O tastă rămasă fără răspuns cât pagina era ascunsă e spusă la întoarcere.

**De probat în QEMU, doar cu OS-ul care are `avertizare/` legată, pe copia releului:**
| Ce | Bine înseamnă |
|---|---|
| control cu placa ocupată, altă filă; între timp pornește alt rând al listei; înapoi în mai puțin de un minut | fereastra arată ce rulează acum **și** cât a stat pagina ascunsă; tastele merg abia după „știu, vreau controlul” |
| Esc, apoi altă filă 40 s, înapoi | rularea merge mai departe; pagina spune „n-a plecat Esc” |
| control cu placa ocupată, altă filă 6 minute, înapoi | controlul s-a încheiat la 5 minute, imaginea e vie, pagina o spune |

Predicția mea: toate din prima, încredere 60 % (legarea nu e făcută încă).
