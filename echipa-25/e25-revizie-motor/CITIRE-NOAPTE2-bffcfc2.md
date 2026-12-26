# Citirea nopții 2 (A2 reluată din 88.000, `cand-857a` = `bffcfc2`) față de predicția mea
**Scrisă:** 2026-12-26 17:28 (ora României), sesiunea 41, în cloud, fără placă: doar citire de rapoarte.
**Predicția:** `PREDICTIE-NOAPTE2-bffcfc2.md` (commit `796c315e5`, 14:32, înaintea oricărei liste pe `bffcfc2`), neschimbată.
**Ce am citit:** `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-1704.txt` (rândul nopții), `…-1704-randuri-513-semne.txt`, `rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md` (centrul). Pentru comparație: `…-20261226-1339.txt` (P626b) și `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt` (reluarea din 24 dec).
**Ce NU e în hub:** raportul listei `raport-20261226-1439.txt` (pe D:, doar la centru). Rândurile `antrenare punct-513` și `antrenare punct-deoparte` le am deci doar din `REZULTAT.md`, nu cuvânt cu cuvânt.

## Predicțiile, una câte una
| # | Ce am prezis | Ce a ieșit (rândul) | DA / NU |
|---|---|---|---|
| PN2-1 | primul `punct-513`: 88.000, `e01eb2b4…94fde9a`; acordul: niciunul | REZULTAT §1: pasul 88000, `e01eb2b4…94fde9a`, „cheile pazei: niciuna”. Rândul `acordul:` nu e în hub. | **DA** (partea de acord nu se poate citi aici) |
| PN2-2 | `punct-deoparte: GATA`, 1122 MiB, aceeași sha la amândouă, 30–90 s | REZULTAT §2: 1.122 MiB, 20,5 s + 13,7 s recitirea = 34,2 s, aceeași sha256 | **DA** |
| PN2-3 | `PRIMIT … copia intreaga …`, `REIAU … dupa pasul 88000 din 170000, pierderea 2.319762`, paza `16384 / 0 / 0`, niciun `REFUZAT` | r. 337 (PRIMIT, sha `e01eb2b4…`), r. 338 (REIAU, 2.319762, la literă), r. 339 („fara cheile pazei: 16384 / 0 / 0”); `REFUZAT`: 0 rânduri | **DA** |
| PN2-4 | pașii reluați la bit ca la `-1624` și P626b; la 90.290 paza reface pasul (cel puțin o dată) | Toate cele 22 de rânduri `pas-lung` 88.100 … 90.200 sunt identice cu `-1624` și cu `-1339`, la toate cifrele. Pasul 88.001 însuși nu e tipărit: raportul dă un rând la fiecare al 100-lea pas. r. 455–460: refăcut la 8.192, 4.096, apoi 2.048 (bun), cu pierderea 2.7153902 la fiecare încercare stricată. Rândul `pe parcurs` nu e în raport (merge doar prin punte). | **DA** (88.001 și `pe parcurs` nu se pot citi aici) |
| PN2-5 | puncte la 92.000, 96.000 … cu `cheile pazei`, primul „intr-un fisier”, 1122 MiB | r. 774–782: 92.000 … 116.000 și 117.064, toate „1122 MiB intr-un fisier … recitit”, cu cheile pazei | **DA** |
| PN2-6 | oprire la buget; ultimul pas 116.300 ± 1.000 | r. 1968: oprită la buget după **117.064** (18.240,6 s din 18.240 s). E în banda 115.300–117.300 (+764 față de mijloc) și în 111.116–122.812. | **DA** (aproape de margine) |
| PN2-7 | pasul mediu 272–290 ms | r. 2034: **271,855 ms** pe pas (placa: 269,743 ms) | **NU**: cu 0,15 ms sub marginea de jos (pasul a fost mai rapid decât am prezis) |
| PN2-8 | ultimul `punct-513`: altă sha, pasul final, oprit la buget, cu cheile pazei; lista 2 h 15 – 2 h 45 | REZULTAT §7: 117.064, „capatul rularii: DA (oprita: buget)”, sha `20a67755…31c8c`, cheile `16384 / 20775 / 3`. Lista: 8.820 s = 2 h 27 min. | **DA** |
| PN2-9 | niciun rând nu recitește copia din `deoparte/` la capăt | Ultimul rând al listei e `antrenare punct-513`, care citește doar `punct.ck`. REZULTAT dă pentru copie suma de la pasul 2, nu o recitire. | **DA** (probabil: raportul listei nu e în hub) |

**Socoteala: 8 DA, 1 NU (PN2-7, la limită).** Varianta B (PB2-1…3) nu s-a rulat, deci nu se judecă.

## Ce am învățat din greșeală (PN2-6 și PN2-7 au aceeași cauză)
- Pentru capăt am luat ~279 ms pe pas din faza a doua a lui A2 (77.140 → 88.000 în 3.035 s). Cifra aceea e timp de perete și include scrierea punctelor.
- **Ceasul rețetei nu pare să numere scrierea punctelor (probabil, doar din cifre; n-am urmărit codul).** De la reluare până la capăt, ceasul a numărat 18.240,6 − 10.331,8 = **7.908,8 s**. Cei 29.064 de pași × 271,855 ms dau 7.901,3 s, iar cele 3 refaceri încă 0,85 s. Dacă ar intra și cele 8 scrieri de puncte (46–58 s fiecare, ~391 s în total), ceasul ar fi trebuit să ajungă la ~8.300 s. Rândul de minut al raportului (minutul 240: 221 de pași, adică ~271 ms pe pas) spune la fel.
- Pe ceasul rețetei, un pas a costat deci ~272,1 ms. Cu cifra aceasta, capătul ar fi ieșit ~117.070, nu 116.300.
- **Pentru o noapte viitoare** (brațul B, sau o altă reluare): capătul se socotește din `ms pe pas` al unei rulări de aceeași formă, nu din timpul de perete dintre două puncte.

## Ce mai spun cifrele (doar citire, fără judecată de rețetă)
- **Economiile împreună, pentru prima dată pe o noapte întreagă:** 271,855 ms pe pas. A2 pe 24 dec (fără economii, fără pază) mergea cu ~273 ms (REZULTAT). Cu paza, care la P624 costa +0,67 %, și cu cele patru economii, pasul a ieșit cu ~0,4 % mai rapid (probabil: cifra de 24 dec e a centrului, fără rând `banc` în `-1526` sau `-1624`, fiindcă rulările acelea s-au oprit la NaN). Memoria: „liber dupa arena 2631 MiB”.
- **Paza:** o singură întâmplare (90.290), cu trei trepte în jos. Înapoi la 16.384 s-a urcat după 6.000 de pași buni (92.289 / 94.289 / 96.289). Cuvântul 1/(S·n) a fost scris și citit înapoi de 7 ori la fiecare loc (r. 467), iar pierderea la 90.300 e finită (2,371339). Regula lui Kronos dă „informativă” fiindcă M = 6.000 > N / 10. **Verdictul e al lui Kronos.** Eu notez doar că M vine aproape tot din urcarea de 2.000 de pași pe treaptă, nu din pași stricați.
- **Punctele:** fiecare scriere a durat 46–58 s (cea mai mare parte e scrierea datelor, ~27 s, plus recitirea, ~15 s). Ultimul punct (117.064) a durat 58,2 s, fiindcă „inceputul” a fost mai lung. Nimic nu arată o problemă.

## Ce rămâne nevăzut
- Rândul `acordul:` din primul `antrenare punct-513` și rândurile `pe parcurs` ale pazei: doar în raportul listei și pe punte, nu în hub.
- Copia `deoparte/punct-513-pas88000.ck` n-a fost recitită după noapte. Dacă va fi nevoie de ea, întâi un `antrenare punct-deoparte` sau o citire a sumei ei.
