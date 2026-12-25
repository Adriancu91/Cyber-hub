# PREDARE → laborator-tuf: pagina cu avertizarea aprinsă (T2-d, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele dinainte. Suma: în `stare/telecomanda.md`.
**Ce e nou:** fereastra de avertizare (T2-c) e aprinsă, cu „da”-ul centrului din 24 dec, 22:39. Cu un OS care nu o știe nu se vede nimic. *(Înlocuit de nota T2-f: codul de control a ieșit din pagină.)*
**Releul și antetul rămân.** Pe releul adevărat pagina se pune tot numai la nota centrului și cu „da”-ul lui Adrian la voi.

**De probat în QEMU, pe copia releului:**
| Cu ce OS | Ce | Bine înseamnă | Predicția mea |
|---|---|---|---|
| cel de azi | „Cere control” cât lucrează placa | `CONTROL REFUZAT` cu motivul, nicio fereastră nouă | 95 % |
| cel de azi | „Cere control” cu placa liberă, parola, o tastă | ca înainte | 95 % |
| cel cu `avertizare/` legată (când îl dă sesiunea OS) | tabelul din `T2c-cyber-universe.md` | ce scrie acolo | 60 % |

Pe workstation, numai cu „da”-ul centrului.
