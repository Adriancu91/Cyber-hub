# PREDARE → laborator-tuf: pagina cu text copiat, fișiere și cadre după legătură (T4, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele T0-d, T2 și T3; ce scrie acolo despre releu, antet și probe rămâne valabil. Sumele: în `stare/telecomanda.md`.
**Pe TUF nu se schimbă nimic acum:** pagina și repornirea releului vin doar după nota centrului și „da”-ul lui Adrian, direct la voi.

## Canalul
Neschimbat, dar trece mai mult de la pagină spre OS: un fișier vine în rânduri de cel mult 4 KB. Pagina ține pe drum cel mult 1 MiB (pe o legătură lentă mult mai puțin) și se oprește dacă OS-ul nu confirmă. Releul trimite pe loc, ca azi, în ambele sensuri.

## Ce se poate proba de pe acum, în QEMU, cu OS-ul de azi
Butoanele „Ia din OS”, „Trimite fișiere” și celelalte noi **nu** apar; Ctrl + C și Ctrl + V ajung la OS ca înainte.

## Când sesiunea OS leagă T4 pe ramură
| Nr. | Ce | Bine înseamnă |
|---|---|---|
| 1 | Ctrl + C într-un program din OS, apoi lipit pe calculatorul din față | același text, cu ă â î ș ț și cu rândurile lui |
| 2 | copiat pe calculatorul din față, Ctrl + V în OS, cu câteva litere tastate imediat | textul, apoi literele |
| 3 | un fișier de 1 MB și unul de 20 MB, trimise și luate înapoi | aceeași sumă SHA-256 |
| 4 | același fișier trimis de două ori | al doilea se cheamă `… (2)`; primul e neatins |
| 5 | „Doar vedere” sau „Oprește” la jumătatea unui fișier | pagina spune de ce s-a oprit; în dosar nu rămâne nimic |
| 6 | QEMU oprit la jumătatea unui fișier, apoi pornit | în dosar nu rămâne fișierul început |
| 7 | un fișier mare pe drum și o fereastră trasă | imaginea merge mai departe, cifrele din antet se scriu |
| 8 | 1–4 **în Firefox** | la Ctrl + C, Firefox poate cere „Copiază aici”; restul la fel |

Predicția mea, în QEMU pe TUF, la 1280 × 800: 1 MB trimis în ≤ 6 s pe Wi-Fi; încredere 55 %.
