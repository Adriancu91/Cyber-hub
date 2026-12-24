# PREDARE → laborator-tuf: fișierul pornit se termină și cu fila ascunsă (T1-d, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte. Suma: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum.** Releul și antetul rămân cele din nota T1-b.
**Din nota T1-c nu mai e valabil punctul 3** („la 10 minute se închide mereu”); restul rămâne.

## Ce e nou, după nota centrului din 24 dec, 14:40
1. Un fișier început cât fila era la vedere se termină, cel mult 60 de minute de la ascundere; apoi pagina închide sesiunea.
2. Controlul se încheie tot la 10 minute, cu rândul nou `vedere termina`. Pagina îl trimite doar unui OS care spune `termina` la salut. **Cu orice alt OS, la 10 minute se închide tot**, cu fișier cu tot.
3. Nimic nou nu pornește cât fila e ascunsă. *(Înlocuit de nota T1-e.)* Din mai multe fișiere alese deodată, cele care stau la rând pornesc la întoarcere.
4. La întoarcere pagina spune și ce s-a întâmplat cu fișierele.

## De probat în QEMU (doar cu OS-ul care are `schimb/` legat)
| Ce | Bine înseamnă |
|---|---|
| trei fișiere de ~20 MB alese deodată, apoi altă filă, un minut | în dosarul OS-ului apar doar cele începute înainte; la întoarcere pornesc celelalte, doar după „Pornește” (nota T1-e) |
| OS fără `termina`: un fișier care ține peste 10 minute (legătură încetinită), fila ascunsă | la 10 minute sesiunea închisă, nimic rămas în dosar, pagina spune de ce |
| OS cu `termina`: la fel | la 10 minute OS-ul nu mai are control, fișierul ajunge întreg (aceeași SHA-256), apoi sesiunea se închide singură |

Predicția mea: toate din prima, încredere 80 %.
