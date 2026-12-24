# PREDARE → laborator-tuf: fișierele rămase la rând pornesc doar la un semn al omului (T1-e, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte. Suma: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum.** Releul, antetul și protocolul rămân; nici OS-ul nu are nimic de schimbat.
**Din nota T1-d nu mai e valabilă** a doua jumătate a punctului 3 (fișierele de la rând pornesc singure la întoarcere).

## Ce e nou, după nota centrului din 24 dec, 16:45
1. Cât fila e ascunsă se termină doar fișierul care era deja în drum. La întoarcere, jos peste imagine, stă rândul „2 fișiere au rămas la rând”, cu „Pornește” și „Renunță”, până când omul alege.
2. Un fișier ales după întoarcere pornește imediat; cele ținute rămân pe loc.
3. Îndreptat pe drum, o greșeală mai veche: pe telefonul culcat, cu control, „Tot ecranul” acoperea imaginea cu tastele.

## De probat în QEMU (doar cu OS-ul care are `schimb/` legat)
| Ce | Bine înseamnă |
|---|---|
| trei fișiere de ~20 MB alese deodată, altă filă un minut, înapoi, 10 s fără nicio apăsare | în dosarul OS-ului apar doar cele începute înainte; pagina spune câte au rămas |
| „Pornește” | ajung și celelalte, întregi (aceeași SHA-256) |
| la fel, dar „Renunță” | nu mai ajunge nimic; în „Comenzi” au „Din nou” |

Predicția mea: toate din prima, încredere 85 %.
**Fără OS-ul nou se poate proba punctul 3:** telefon culcat, cu control, „Tot ecranul” → se vede doar imaginea.
