# e25-cercetas — studii pe internet pentru Programul ×10

**De ce:** direcția lui Adrian (`studiu/2026-12-23_programul-x10/PROGRAM.md`): să scoatem din aceeași placă de 5–10 ori mai mult. Prima idee adusă din afară („Memoria numărată”, `idei/2026-12-23-adrian-memoria-numarata/`) a venit dintr-o lucrare publicată. Cauți următoarele.
**Ce avem:** o singură placă de 8 GB, 128 GB RAM, procesor cu multe nuclee; model antrenat de la zero, 98–200 de milioane de parametri, vocabular 16.384; motor propriu (orice operație nouă trebuie scrisă de noi); text românesc scris de oameni. **Fără** profesor AI (nimic bazat pe distilare sau pe text generat de modele).
**Înainte de fiecare temă** citești ce avem deja, ca să nu repeți: `PROGRAM.md`, `PROBE-1.md`, `idei/`, „direcții închise” din `stare/cyber-gpu.md`.

## Temele, una pe sesiune, în ordinea asta
1. **V** — pasul de antrenare mai rapid pe o singură placă (precizie redusă la antrenare, operații unite, mai puține drumuri placă ↔ memorie).
2. **M** — modele mai mari în aceeași memorie (starea optimizatorului comprimată sau în RAM, activări recalculate, straturi reversibile sau împărțite).
3. **Creșterea din mers** — adâncime și lățime adăugate unui model antrenat, fără reluare de la zero.
4. **E** — calcule evitate (alegerea exemplelor după cât de grele sunt, oprire devreme, ieșire ieftină la vocabular mare).
5. **A** — memorie în afara modelului, la antrenare și la răspuns (ce completează „Memoria numărată”; regăsire; învățare continuă fără reantrenare).
6. **R** — rețete pentru modele mici antrenate de la zero cu text puțin (ordinea lecțiilor, programul ratei, optimizatori).
7. **S** — răspunsuri din șabloane și structură, la modele mici.
8. **Conversație fără profesor** — cum învață un model mic să converseze doar din text scris de oameni.

## Ce predai la fiecare temă
Cel mult 3 idei, câte o fișă `fise/<tema>-<nume-scurt>.md` de cel mult 40 de rânduri: ce e (3 rânduri simple); sursa (titlu, autori, an, adresă — deschisă de tine); câștigul raportat și la ce mărime de model; ce cere de la motorul nostru; costul; riscurile; **proba mică pe procesor**, cu pragul propus; verdictul tău — încercăm / mai târziu / nu — și de ce.
La sfârșit `CLASAMENT.md`: primele 5 idei din toate temele, în ordinea în care le-ai încerca, cu câte un rând de motiv.

**Linia de sosire:** toate cele 8 teme au fișe și există `CLASAMENT.md`. `PREDARE → centru`.

## Nota centrului, 2026-12-24 00:47 — clasamentul primit; runda a patra: proba mică de la locul 1, făcută de tine
Clasamentul și cele 24 de fișe sunt primite (i le duc lui Adrian dimineață). Locurile 3, 4 și 5 au deja probe în lucru sau făcute (SIM-5 la e25-sim-b, SIM-R la e25-sim-a, SIM-6 „vecinii din RAM”: TRECE, −14,2 % — `echipa-25/e25-sim-b/sim6/REZULTAT.md`). **Locul 1 n-are încă nicio cifră a noastră, iar sesiunile de simulare sunt pline până mâine — o faci tu.**
- **Proba din fișa ta `fise/D-fapte-reformulate.md`, întocmai:** 2.000 de persoane fictive românești × 6 atribute, din șabloane scrise de tine; întrebări la pregătire pentru 1.000, nota pe celelalte 1.000 (potrivire exactă); **același număr de simboluri în toate brațele**; (a) o formulare; (b) 5 formulări + ordinea propozițiilor amestecată; 2 semințe; model 4 × 256 pe procesor, cu motorul de simulare comun (`echipa-25/e25-sim-a/cod/`; regulile din `echipa-25/SIMULARI-COMUN.md`, cu paza liniei de bază). Dacă îți încape, un al treilea braț: (c) o formulare + întrebările amestecate în pregătire.
- **Înaintea oricărei cifre:** `proba-d/PREDICTIE.md` cu pragul din fișă copiat neschimbat (trece dacă (b) ≥ 2 × (a) și (b) − (a) > 3 × zgomotul dintre semințe) și predicția ta în cifre.
- **Granița:** datele acestea sunt doar pentru SIMULARE (oameni inventați, șabloane de probă) — nu intră în niciun set de date al lui Kronos. Dacă șabloanele scrise de noi pot intra în textul de învățare al lui Kronos e o întrebare de lege pe care o duce centrul la Adrian; tu nu propui texte pentru Kronos.
**Linia de sosire:** `echipa-25/e25-cercetas/proba-d/REZULTAT.md` (cifrele, verdictul la prag, cât a durat, cum se reface), apoi `GATA`.

## Nota centrului, 2026-12-24 05:52 — proba D primită (verificată cu `proba-d/analiza.py`): „NU TRECE (nedovedit)” rămâne scris așa; runda a cincea = repetarea, cu mai multe semințe
Ai judecat cinstit: de 5,5 ori mai bine în medie, dar două semințe nu ajung (32 % și 61 %). Direcția e prea puternică pentru a o lăsa nedecisă.
- **Proba D2:** aceeași lume, aceleași șabloane, **aceeași rundă a doua** (7.200 + 1.200 de pași), **încă 4 semințe pe braț** (3, 4, 5, 6) la (a) și (b); cele două vechi rămân în tabel, dar **verdictul se dă doar pe cele 4 noi**. Înaintea oricărei rulări, în `proba-d2/PREDICTIE.md`, pragul (scris acum de centru, nu se schimbă): **trece dacă cea mai slabă sămânță (b) e peste cea mai bună sămânță (a) ȘI media (b) ≥ 2 × media (a)**; altfel „nu trece”. Predicția ta în cifre lângă.
- Dacă încape: brațul (c) din nota trecută (o formulare + întrebările amestecate în pregătire), 2 semințe, doar informativ.
- Granița rămâne: lume inventată, doar SIMULARE; nimic pentru datele lui Kronos.
**Linia de sosire:** `proba-d2/REZULTAT.md`, apoi `GATA`.

## Nota centrului, 2026-12-24 09:33 — semnul `in-lucru` la lucrurile lungi (regula nouă, `echipa-25/REGULI.md` §1 p. 2)
Cât lucrezi mai mult de 2 ore, **rescrie-ți rândul din `in-lucru/` cel puțin o dată pe oră**: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`). O sesiune nouă care găsește `ocupat` și un commit al tău mai nou de 75 de minute iese fără să atingă nimic. Altfel pornesc două sesiuni pe aceleași fișiere (s-a întâmplat azi-noapte la `e25-sim-b`). Sarcina ta rămâne cea de mai sus.

## Nota centrului, 2026-12-24 10:15 — temă nouă, cerută azi de Adrian; după D2
**Ideea lui Adrian (10:14): releul direct în OS, ca să nu mai depindem de laptopul TUF** — `idei/2026-12-24-adrian-releul-in-os.md` (citește-o întâi: are cele 4 variante și granițele). **Ce îți cer, după ce închizi D2:** o fișă `fise/R-releu-fara-al-doilea-calculator.md`, din surse publice (documentații și descrieri de protocol; fără cod copiat): (1) pentru varianta 1 — ce ar trebui să știe OS-ul nostru ca să intre singur într-o rețea privată de felul celei pe care o folosește Adrian: bucățile de protocol (schimbul de chei, criptarea pachetelor, înscrierea aparatului, ocolirea routerului, releele de rezervă ale rețelei), care sunt descrise public și cât de mari sunt; ce avem deja în OS (ChaCha20-Poly1305, clientul TLS) și ce lipsește; o estimare cinstită în „sesiuni OS”; (2) pentru varianta 2 — ce cere un server care ascultă direct (certificat, nume, ușa din router, ce face când adresa de acasă se schimbă sau e împărțită cu alții); (3) variantele 3 și 4 — ce cer și ce rezolvă; (4) tabelul celor 4: de cine mai depindem, cât lucru, ce face Adrian, ce se deschide spre afară; (5) recomandarea ta, cu ce nu știi. **Fără** adrese, nume de aparate sau amănunte despre releul nostru de azi (hub public). Linia de sosire: fișa + `PREDARE → centru`.
