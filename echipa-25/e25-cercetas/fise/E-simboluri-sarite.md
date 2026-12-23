# E · Simboluri sărite în straturile din mijloc (la întâmplare, tot mai puține spre final)
**Ce e:** în fiecare strat din mijloc (nu în primul și nu în ultimul), doar o parte din simbolurile ferestrei se calculează; restul
trec pe lângă strat neschimbate și se pun la loc, ca stratul următor să vadă iar fereastra întreagă. Fiecare strat trage alt set.
La început se păstrează puține simboluri, apoi tot mai multe, iar spre final se antrenează din nou pe fereastra întreagă.

**Sursa (deschisă):** Zhewei Yao, Xiaoxia Wu, Conglong Li, Connor Holmes, Minjia Zhang, Cheng Li, Yuxiong He — „Random-LTD:
Random and Layerwise Token Dropping Brings Efficient Training for Large-scale Transformers” (arXiv 2022;
https://arxiv.org/abs/2211.11586v1, https://export.arxiv.org/pdf/2211.11586v1.pdf). Licența: neafișată → doar ideea.
**Raportat (generatoare de tip GPT, 300 mld. simboluri din The Pile):** −33,3 % simbol-straturi pe hârtie; pe ceas **−14,3 %
la 350 M** și **−25,6 % la 1,3 mld.**; notele fără profesor la egalitate (38,6 → 38,9; 42,7 → 42,5). Programul: de la 128 din 2.048
păstrate, crescut liniar, plin după 210 din 300 mld. Rata de învățare socotită după simbol-straturi, nu după pași (formula e
într-o anexă pe care n-am citit-o). Probe mici: păstrarea plină a primului **și** a ultimului strat iese cel mai bine; numărul
constant de simboluri sărite e mult mai slab decât cel crescător (PTB 18,27 / 20,76 față de 15,92). Spun singuri că în straturile
din mijloc generatorul nu mai e strict „de la stânga la dreapta” la antrenare; cum tratează masca n-am găsit în textul citit.

**La noi (`probe/evitate-rezultat.txt`, SOCOTEALĂ):** pasul **−24,5 %** la 12 × 768, −28,7 % la 24 × 768 (pe hârtie). Pe ceas,
la lucrare, câștigul a scăzut mult la modelul mai mic (14,3 din 33,3) — la 98 M probabil și mai puțin.
**Ce cere de la motor:** program nou de **adunare / împrăștiere** a rândurilor (alegerea simbolurilor, punerea la loc) înainte și
înapoi; atenția pe un subset, cu masca după **pozițiile vechi** (altfel un simbol vede viitorul); lungimea variabilă pe pas →
rezerva de memorie și programele pe forme fixe se schimbă; rata de învățare pe simbol-straturi.
**Costul:** mare: programe noi pe placă, o atenție nouă, probe de corectitudine (la bit cu păstrare 100 %).
**Riscuri:** masca greșită = scurgere de viitor, care arată ca un câștig fals; câștig mic pe ceas la model mic; la conversații
scurte (ferestre deja pe jumătate goale) se poate să nu fie ce tăia.

**Proba mică pe procesor (doar după fișa „straturi sărite”):** 8 × 256, timp egal ca acolo; brațul cu straturile 2–7 care păstrează
de la 1/16 la tot în 70 % din buget, masca după pozițiile vechi. Paza întâi: cu păstrare 100 %, aceleași ieșiri la bit.
**Prag:** ajunge la nota finală a lui B0 în ≤ 85 % din T pe **ceas**, nu pe hârtie.
**Verdict: MAI TÂRZIU.** Aceeași tăietură ca straturile sărite, dar cu programe noi și o capcană de corectitudine; e din aceeași
familie cu „straturi sărite pentru simbolurile ușoare” (`idei/2026-11-24-centru-idei-din-chatul-simulatorului.md` rândul 2,
lăsat pentru Kronos v2). Are rost doar dacă straturile sărite trec și vrem mai mult.
