# PREDARE → laborator-tuf: pagina cu mouse și tastatură de calculator (T2, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din nota T0-d: ce scrie acolo despre releu, antet și probele T1 rămâne valabil. Sumele: în `stare/telecomanda.md`.
**Canalul:** neschimbat. Un singur lucru nou de trecut: rânduri mici și dese de la pagină (cel mult 60 de mișcări pe secundă, sub 50 de octeți fiecare); releul le trimite pe loc, ca azi.
**Pe TUF nu se schimbă nimic acum:** pagina și repornirea releului vin doar după nota centrului și „da”-ul lui Adrian, direct la voi.

## Ce se poate proba de pe acum, în QEMU, cu OS-ul de azi
Cu control (parola de azi): un clic, `Enter`, o literă, `Ctrl + C`, săgeata în sus → OS-ul primește `atingere`, `tasta …`, exact ca de la pagina voastră. Mutarea mouse-ului, rotița și butonul din dreapta nu trimit nimic la un OS care nu le știe.

## Când sesiunea OS leagă T2 pe ramură (tot în QEMU)
| Nr. | Ce | Bine înseamnă |
|---|---|---|
| 1 | clic, dublu clic, clic dreapta pe desktop | se deschide ce trebuie; meniul navigatorului nu apare |
| 2 | o fereastră trasă de titlu, și cu mouse-ul scos din imagine și ridicat afară | fereastra rămâne unde a fost lăsată; nu se mai ține după mouse |
| 3 | rotița peste un text lung | textul se mișcă; pagina telecomenzii nu |
| 4 | un rând cu litere mari și mici, cifre, semne și ă â î ș ț | același rând în editorul OS-ului |
| 5 | F5, F12, Ctrl + S, Ctrl + F, Ctrl + R, Tab | ajung la OS; navigatorul nu face nimic |
| 6 | butonul „Ctrl” din Comenzi, apoi W | ajunge la OS; pagina nu se închide |
| 7 | o tastă și un buton ținute, apoi altă fereastră pe calculator | nimic nu rămâne apăsat în OS |
| 8 | aceleași, **în Firefox** (aici am avut doar Chromium) | la fel; ce diferă se scrie |

Predicția mea, în QEMU pe TUF, la 1280 × 800: de la tastă la litera desenată, mediana ≤ 150 ms; încredere 65 %.
