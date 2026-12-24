# PREDARE → laborator-tuf: pagina pentru telefon (T3, C-211)

**Ce:** aceeași pagină, `telecomanda/pagina/telecomanda.html`, mai nouă. **Înlocuiește** pagina din notele T0-d și T2; ce scrie acolo despre releu, antet și probe rămâne valabil. Sumele: în `stare/telecomanda.md`.
**Canalul și protocolul:** neschimbate. Nimic nou de legat în OS față de T2.
**Pe TUF nu se schimbă nimic acum:** pagina și repornirea releului vin doar după nota centrului și „da”-ul lui Adrian, direct la voi.

## Gesturile
O atingere = clic · două = dublu clic · ținut apăsat și ridicat = clic dreapta · ținut și mișcat = tras · două degete împreună = rotița · depărtate = mărire · un deget pe imaginea mărită = plimbare. Fără mărire, un deget mișcat trage direct.

## De probat în QEMU, din navigatorul de probă pus pe „telefon”
| Nr. | Ce | Bine înseamnă |
|---|---|---|
| 1 | cu OS-ul de azi: o atingere, „Tastatură” + un cuvânt, ⌫, Enter, Esc | ajung `atingere`, `text …`, `tasta …`, ca de la pagina voastră |
| 2 | cu T2 legat: atingere, dublă atingere, ținut apăsat pe desktop | se deschide ce trebuie; clicul dreapta dă meniul OS-ului, nu al navigatorului |
| 3 | o fereastră trasă de titlu; imaginea mărită, apoi din nou | rămâne unde a fost lăsată |
| 4 | două degete peste un text lung | textul merge după degete, pagina nu se mărește |
| 5 | un rând cu ă â î ș ț, un cuvânt șters și scris din nou | același rând în editorul OS-ului |

Predicția mea, în QEMU pe TUF, la 1280 × 800: atingere → imagine, mediana ≤ 150 ms; încredere 60 %.

## Pentru centru: lista de pe un telefon adevărat (când hotărăște el)
Aici telefonul a fost doar imitat. De văzut pe unul adevărat, în ordinea asta: (1) tastatura se deschide din „Tastatură” și imaginea rămâne la vedere; (2) un rând scris cu propuneri și corecturi iese la fel în OS; (3) mărirea cu două degete nu mărește pagina; (4) telefonul culcat; (5) telefonul blocat un minut, apoi deblocat.
