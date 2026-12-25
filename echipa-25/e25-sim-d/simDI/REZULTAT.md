# SIM-DI „Dicționarul la ieșire” — REZULTAT (2026-12-25 23:05, ora României)

Fișa: `idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §5. Regula verdictului: nota centrului din 25 dec 20:41 (copiată în `PREDICTIE.md`, scrisă înaintea cifrelor, cu abaterile notate tot acolo).
**Totul e SIMULARE pe procesor, pe un model mic (6 × 384, 12,3 M parametri).** Nu promite nimic pentru Kronos.

## Verdictul
- **NU TRECE.** Cu arborele pornit, câștigul pe proba nevăzută (1 MB de Wikipedia ro) e **+2,07 %** biți pe octet (sămânța 1: +2,05 %, sămânța 2: +2,09 %). Pragul era ≥ 3 %. Câștigul e real (zgomotul între semințe: 0,04 %), dar sub prag.
- **Numerele și codul ies mai rău** cu arborele pornit, peste limita de 0,2 %: felia cu cifre **−0,74 %**, felia de cod **−0,45 %**. Chiar dacă prima condiție ar fi trecut, verdictul ar fi fost „trece doar pe proză”.
- **A doua condiție** (măsurată, dar nu hotărăște): peste tabelul numărat, arborele mai dă **+0,99 % / +1,01 %** (media 0,999 %, exact la pragul de 1 %).
- Predicția mea (scrisă înainte): „nu trece”, câștig între 0,3 % și 2 %. A ieșit puțin peste interval (2,07 %). Numerele și codul mai rele, cum am prezis. Pe conversație am greșit: acolo câștigul e cel mai mare.

## Tabelul (biți pe octet, mai mic = mai bine; ε = 0,1, ales pe felia `reglaj` la ambele semințe)
| felia | s1: model → cu arbore | s2: model → cu arbore | media câștigului |
|---|---|---|---|
| **proba** (Wikipedia, 1 MB) | 1,7760 → 1,7396 (+2,05 %) | 1,7752 → 1,7381 (+2,09 %) | **+2,07 %** |
| reglaj (Wikipedia, 0,35 MB; aici s-a ales ε) | 1,8364 → 1,7960 (+2,20 %) | 1,8325 → 1,7915 (+2,24 %) | +2,22 % |
| cifre (paragrafe cu ≥ 15 % cifre) | 1,3900 → 1,4011 (−0,80 %) | 1,3603 → 1,3695 (−0,68 %) | **−0,74 %** |
| cod (Python, biblioteca standard) | 3,8070 → 3,8237 (−0,44 %) | 3,7500 → 3,7673 (−0,46 %) | **−0,45 %** |
| conv (Tatoeba, doar raportat) | 2,3466 → 2,2441 (+4,37 %) | 2,3556 → 2,2525 (+4,37 %) | +4,37 % |

Linia de bază pe probă: 1,7760 / 1,7752, deci zgomotul e 0,05 %. Alegerea lui ε pe `reglaj` (sămânța 1): 1 → 1,8364; 0,3 → 1,8045; **0,1 → 1,7960**; 0,05 → 1,7973; 0,01 → 1,8122; 0,001 → 1,8497. Un ε prea mic strică: numele și cuvintele lipsă din listă plătesc prea mult.

**Peste tabelul numărat** (5-grame Witten-Bell pe cele 16,3 M simboluri de antrenare, amestec cu ponderea α = 0,4, apoi ε = 0,2, ambele alese pe `reglaj`):
| felia | câștigul tabelului (s1 / s2) | câștigul arborelui peste tabel (s1 / s2) |
|---|---|---|
| proba | +11,32 % / +11,31 % | +0,99 % / +1,01 % |
| reglaj | +11,56 % / +11,45 % | +1,11 % / +1,14 % |
| cifre | +6,87 % / +6,71 % | −0,55 % / −0,49 % |
| cod | +2,79 % / +2,27 % | −0,54 % / −0,54 % |
| conv | +5,80 % / +6,00 % | +2,82 % / +2,82 % |

Tabelul singur dă de peste 5 ori mai mult decât arborele. Pus deasupra tabelului, arborele mai adaugă cam jumătate din ce dădea singur (2,07 % → 1,00 %). Deci aproximativ jumătate din ce aduce arborele e deja cuprins în numărare, cum bănuia fișa (§5, „Risc mare”).

## Ce mai arată cifrele
- **Câștigul scade când modelul învață mai mult.** Am măsurat același lucru pe sămânța 1 la pasul 1.000, din punctul salvat la jumătatea drumului (doar evaluare, fără antrenare în plus): proba 1,9923 → **+3,37 %** (cu ε = 0,05), cifre −1,17 %, cod −0,95 %. La pasul 2.000 câștigul coboară la +2,05 %. La 4.000 de pași, sau la un model mai mare, e probabil și mai mic (PRESUPUS: n-am măsurat). Numerele: `rezultate/simDI/nota-s1-pas1000.json`.
- **Unde lucrează arborele:** pe probă, la pozițiile încă în arbore, modelul pune în medie ~13 % din probabilitate pe simboluri care ar ieși din arbore. Cuvântul adevărat iese din arbore în 4,25 % din poziții (nume, cuvinte străine, forme lipsă din listă). Alte 6,15 % sunt poziții în mijlocul unui cuvânt ieșit deja, unde arborele nu mai schimbă nimic. La cod, cuvântul adevărat iese în 18,8 % din poziții, de aici pierderea.
- **Conversația câștigă cel mai mult (+4,37 %):** propozițiile Tatoeba sunt scurte, corecte, cu diacritice, aproape fără nume (doar 0,34 % din poziții ies). Asta nu e conversația adevărată (fără diacritice, cu greșeli), pe care n-am avut-o aici cu licență bună.
- **Mărimea arborelui:** 1.561.615 forme scrise, 2.535.657 de noduri. Pe o așezare simplă, cu 11 octeți pe nod, ies **~26,6 MiB** (socoteală, nemăsurată într-un motor). E de ~37 de ori mai mic decât tabelul numărat de aici (982 MiB în RAM, măsurat în Python), dar nu „câțiva MB”, cum scria fișa.
- **Timpul pe simbol** (MĂSURAT în Python, pe un nucleu împărțit cu alte lucrări): masca arborelui costă 0,32 ms pe simbol fără memorare (felia `reglaj`, prima) și 0,15 ms cu măștile stărilor deja văzute păstrate (proba: 50.528 de stări distincte la 321.863 de poziții). Modelul costă 0,54–0,63 ms pe simbol la evaluare. Într-un motor scris cum trebuie, arborele ar fi o coborâre pe noduri plus o sumă peste vocabular. Asta n-am măsurat.

## Ce n-a mers și abaterile (notate în `PREDICTIE.md` înaintea cifrelor)
1. **2.000 de pași în loc de 4.000.** Pe mașina asta un pas a durat 3,1–4,4 s, nu 1,2–1,4 s cum socotise `COST.md`: socoteala pornise de la lotul 16, nu 32. Modelul e deci mai slab decât B0 6 × 384 din „Memoria numărată” (1,776 față de 1,585, pe alt text și altă împărțire). Cum arată punctul de la pasul 1.000, un model mai slab lasă mai mult loc arborelui. Așa că 2,07 % e mai degrabă o margine de sus: verdictul „nu trece” nu se schimbă prin antrenare mai lungă.
2. Rularea a fost oprită la pasul 250 și reluată din punctul salvat, cu cosinusul pe 2.000. La pasul 250, rata diferă cu sub 0,2 %. Ferestrele de antrenare de după reluare vin din altă sămânță a generatorului (1000·s + 250).
3. Felia de conversație a ieșit goală la prima aducere (oglinda Tatoeba are două coloane, nu trei). Am refăcut-o înaintea oricărei evaluări, iar `aduceDI.py` e îndreptat.
4. Paza liniei de bază: pierderea scade lin la ambele semințe (biți pe octet pe o bucată din `reglaj`: 2,61 → 2,31 → 2,14 → 2,01 → 1,94 → 1,87 → 1,83 → 1,79). N-am avut a doua mărime de model ca să verific încrucișarea, iar regula comună o cere doar „dacă ai două mărimi”.

## Ce nu spune proba
- Nu spune nimic despre Kronos: vocabularul are 4.096 de simboluri (Kronos are 16.384), fereastra 128 (Kronos are 512), modelul 12 M parametri (Kronos are 98 M), iar antrenarea e scurtă. Un vocabular mai mare face mai multe cuvinte dintr-un singur simbol, deci probabil lasă și mai puțin loc arborelui (PRESUPUS).
- Nu spune ce face arborele la scris liber (generare). Acolo poate opri cuvinte inventate, chiar dacă nota pe text abia se mișcă. Asta n-am măsurat.
- Arborele e doar atât cât au rospell și UniMorph. Un dicționar mai bogat (de exemplu cu nume proprii) ar schimba pierderea de pe nume. N-am avut unul cu licență citită (RoLEX fără licență, dexonline 403; vezi `simRSF0/MANIFEST.json`).

## Cum se verifică
- Tabelul și verdictul, doar din fișierele mici: `python3 -I raportDI.py` (din `simDI/`), care citește `../rezultate/simDI/nota.json`. Ieșirea e în `raportDI-rezultat.txt`.
- Refacerea întreagă (~2,5 h pe 2 nuclee): `python3 aduceDI.py /home/claude/di-date`, apoi dicționarele cu `sh ../simRSF0/aduce_rsf0.sh` (sau doar `ro_RO.*` și `ron/` în `/home/claude/di-dict`), apoi `antreneazaDI.py --samanta 1|2 --pasi 2000`, apoi `evalDI.py masti`, `evalDI.py tabel`, `evalDI.py model --samanta 1|2`, `evalDI.py analiza`.
- Manifestul datelor (adrese, licențe, SHA-256, mărimi) e în `manifestDI.json`.
