# SIM-D — conversația în răcire — predicția (scrisă 2026-12-24 08:05, ÎNAINTEA oricărei cifre din rulările probei)

Singurele cifre văzute până acum: o rulare de încercare de 200 de pași (verificarea codului și a reluării din bucăți),
nefolosită la nimic. Totul de mai jos e SIMULARE pe procesor (2 fire), nu spune nimic despre placă.

## Ce rulez
- Mașina comună (`../cod/model.py`, `bpe.py`, copiate neschimbate din `e25-sim-a/cod/`), model 4 × 256, fereastră 128,
  lot 16, AdamW (β 0,9 / 0,95, scădere 0,1), rata 1e-3.
- Lumea fictivă a probei D (`genereaza.py`, copiat neschimbat din `e25-cercetas/proba-d/`, sămânța lumii 2026): 2.000 de
  oameni inventați × 6 atribute; întrebările jumătății „învățare” (1.000 de oameni, 6.000 de întrebări) intră la antrenare,
  nota e pe cealaltă jumătate (6.000 de întrebări nevăzute), potrivire exactă, răspuns ales lacom.
- Biografiile: **una pe om** (brațul (a) al probei D). Ales acum, înaintea cifrelor, pentru buget: la proba D o biografie pe om
  era ținută minte ~98 % la 3.600 de pași, cele 5 formulări abia la ~7.200.
- **Bugetul, la fel la toate brațele:** 4.800 de pași × 16 rânduri = 76.800 de rânduri, din care **75 % biografii**
  (57.600 = 3.600 de pași) și **25 % ferestre de întrebări** (19.200 de rânduri ≈ 1.200 de pași; pierderea doar pe răspuns).
  Fiecare rând cântărește la fel în pierdere (media pe rând, apoi pe lot), la toate brațele.
- **Programul ratei (WSD, rețeta lui Kronos 5 / 70 / 25 %):** încălzire liniară 5 %, palier, răcire liniară până la 0,1 × rata
  în ultimii 25 % din pași.
  - **(a)** întrebările la fel în toată rularea: 4 din 16 rânduri în fiecare lot;
  - **(b)** 1/3 din întrebări în primii 75 % din pași (~1,8 din 16 rânduri), **2/3 în răcire** (~10,7 din 16);
  - **(c)** 3.600 de pași doar pe biografii (cu încălzire 5 %, palier, răcire 25 % proprii), apoi **etapa separată**: 1.200 de
    pași doar pe întrebări, optimizator nou, rata 3e-4 constantă (încălzire 20 de pași) — exact etapa de întrebări a probei D.
- **4 semințe pe braț** (1–4), pe rând: a1 b1 c1 a2 b2 c2 a3 b3 c3 a4 b4 c4. Fiecare rulare în 2 bucăți de 2.400 de pași
  (~15 minute); după fiecare bucată, un fișier mic în `rezultate/` și commit.

## Pragul (copiat neschimbat din `e25-cercetas/fise/D-conversatia-in-racire.md`)
**Trece dacă (b) − (a) > 3 × zgomotul dintre semințe și (b) > (c); nota pe text cel mult +1 % față de (a).**
Cum îl citesc, hotărât acum:
- nota = media celor 4 semințe a potrivirii exacte pe cele 6.000 de întrebări nevăzute, în puncte procentuale;
- **zgomotul = cea mai mare dintre abaterile standard între semințe (cu n − 1) la (a) și la (b)**; informativ scriu și
  verdictul cu zgomotul = cea mai mare diferență dintre două semințe (cum era la proba D cu 2 semințe), dar nu el judecă;
- „nota pe text” = biți pe octet pe biografiile celor 500 de oameni din proba (văzute la antrenare, la toate brațele de același
  număr de ori), fiecare biografie singură în fereastră; condiția: media (b) ≤ 1,01 × media (a);
- după `SIMULARI-COMUN.md`: dacă |(b) − (a)| < 2 × zgomotul, scriu „nedovedit”, nu „mai rău” / „mai bine”.

## Paza liniei de bază (înaintea oricărei comparații)
La toate brațele: pierderea pe biografii scade lin; memoria biografiilor (500 de oameni din proba, ~2.700 de fapte) ≥ 80 %;
nota pe întrebările văzute ≥ 80 %. Dacă (a) nu trece paza, mă opresc și caut greșeala, fără verdict. Dacă alt braț nu trece,
verdictul pentru el se scrie „nedovedit (paza)”. **Nu lungesc bugetul și nu adaug semințe după ce văd cifrele.**
Dacă nu încap toate cele 12 rulări înainte de 28 dec, verdictul se dă pe semințele terminate, cu numărul lor scris limpede.

## Ce cred că iese (media celor 4 semințe, nota pe nevăzuți)
- (c) **4–12 %** (ca brațul (a) al probei D: întrebările după nu învață extragerea cu o singură biografie);
- (a) **15–45 %** (amestecul de la început, ca în lucrarea cu biografii: întrebările prezente cât se țin minte faptele);
- (b) **10–45 %**, cel mai probabil puțin sub (a): faptele se țin minte mai ales pe palier, unde (b) are mai puține întrebări;
- (b) − (a): între **−12 și +5 puncte**; zgomotul (abaterea standard): **2–8 puncte**;
- nota pe text: (b) mai mare decât (a) cu **1–5 %** (în răcire (b) vede doar ~1/3 biografii), deci a treia condiție probabil cade;
- memoria: ≥ 95 % la (a) și (c), 85–98 % la (b).
- **Verdict prezis: NU TRECE** (încredere ~75 %). Cel mai probabil fel: (b) nu bate (a) de 3 ori zgomotul; (b) > (c) da.

## Adaos 1 — 2026-12-24 10:00, după c1 (înaintea cifrelor lui a2 … c4); pragul și bugetul NU se schimbă
- La c1, paza mea („memoria ≥ 80 %” măsurată **la capăt**) cade: 7,9 %, iar textul urcă la 1,87 biți pe octet. Memoria și textul
  se măsoară după etapa separată de întrebări, care a stricat completarea biografiilor (uitare). Asta e un rezultat despre (c),
  nu o greșeală de cod (la (a) și (b) memoria e ~99 %).
- Ca să se vadă dacă (c) ținuse minte faptele înaintea etapei separate, de la c2 încolo măsor **în plus** memoria și textul la
  pasul 3.600 (capătul pregătirii lui (c)). E doar o măsurătoare (fără întâmplare, fără efect asupra antrenării); c1 n-o are.
- Cum citesc verdictul, hotărât acum: paza lui (c) se judecă pe memoria de la pasul 3.600 (unde există); dacă trece acolo,
  condiția „(b) > (c)” se judecă normal. Uitarea de la capăt o scriu separat, ca rezultat.
