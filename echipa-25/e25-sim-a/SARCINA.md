# e25-sim-a — două simulări: harta greutății și mărirea din mers

Regulile simulărilor: `echipa-25/SIMULARI-COMUN.md`. Pragurile de mai jos sunt scrise de centru înaintea oricărei rulări și nu se schimbă.

## SIM-1 · Harta greutății (pârghia E; ideea E-1 din `studiu/2026-12-23_programul-x10/PROBE-1.md`)
**Întrebarea:** ajunge modelul la aceeași notă cu mai puțin calcul, dacă vede mai rar textul pe care îl știe deja?
**Brațele** (buget = pașii în care B0 se aplatizează; limita o scrii dinainte): **B0** ferestre alese la întâmplare (2 semințe); **H1** textul împărțit în ~2.000 de bucăți, la fiecare 500 de pași se măsoară pierderea pe un eșantion din fiecare bucată și bucățile se aleg proporțional cu pierderea, cu 20 % din alegeri lăsate la întâmplare; **H2** ca H1, dar harta pornește abia din a doua jumătate a bugetului (pe un model deja învățat).
**Costul hărții se numără:** fiecare trecere de măsurare costă o treime de pas pe fereastră și se scade din bugetul brațului.
**Pragul:** H1 sau H2 ajunge la nota finală a lui B0 în **cel mult 85 %** din buget, iar la buget întreg nu e mai slab decât B0.
**De raportat și:** nota la 25 %, 50 % și 100 % din buget, pentru toate brațele.

## SIM-2 · Mărit din mers față de nemărit, la timp egal (pârghia M; hotărârea lui Adrian din 23 dec 10:40)
**Întrebarea:** la același timp de calcul, e mai bine să mărești un model deja învățat decât să-l ții mic sau să pornești mare de la zero?
**Brațele**, toate cu același timp T de procesor (T = timpul în care modelul mic se aplatizează): **S** 4 × 256 antrenat T; **G** 4 × 256 antrenat T/2, apoi mărit la 6 × 256 cu straturile noi „transparente” (ieșirea lor pornește de la zero, deci modelul dă exact aceleași rezultate) și antrenat încă T/2; **L** 6 × 256 de la zero, T. S se rulează de 2 ori (zgomotul).
**Pragurile:** **(a)** imediat după mărire nota lui G diferă cu cel mult 0,002 de cea dinaintea măririi — altfel e greșeală și proba se oprește; **(b)** la timpul T, G e mai bun decât S cu cel puțin de două ori zgomotul → „mărirea devreme ajută”; altfel „nu ajută la timp egal”.
**De raportat și:** G față de L la T; dacă mai e timp, toate trei la 2T.

**Linia de sosire:** ambele probe cu `REZULTAT.md`. `PREDARE → centru`.
