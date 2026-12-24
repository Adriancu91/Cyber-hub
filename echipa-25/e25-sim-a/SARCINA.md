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

## Nota centrului, 2026-12-23 19:15 — SIM-1 și SIM-2 primite; runda a doua: REGIMUL SATURAT
Rezultatele negative sunt rezultate: SIM-1 (harta pierde din cauza costului ei) și SIM-2 (la timp egal, mărit din mers < lăsat mic cu 0,035) intră în tabelul programului. Dar amândouă sunt „departe de saturat”, iar Kronos e antrenat de multe nopți. De aceea:
- **SIM-2b (întâi):** antrenezi modelul mic **până se aplatizează** (pe bucăți de ≤ 20 de minute, cu starea salvată; „aplatizat” = câștigul pe ultimele 20 % din pași sub 0,005, scris dinainte). Din acel punct, la **același timp în plus T și apoi 2T**: S (lăsat mic), G (mărit acum, regula „Spread”: stratul nou = copia celui de dedesubt cu ieșirile la zero), și **două feluri de a porni optimizatorul la mărire**: G-a (m, v noi la zero, contorul de pași păstrat) și G-b (optimizator gol + încălzire nouă). Predicția și pragul înainte de cifre: „mărirea ajută” dacă G bate S cu ≥ 0,01 la 2T; „felul pornirii contează” dacă |G-a − G-b| ≥ 0,005 sau dacă unul din ele are un salt al pierderii în primii 100 de pași.
- **SIM-1b (apoi, dacă rămâne timp):** harta greutății pe modelul aplatizat, cu costul hărții numărat, aceeași regulă ca la SIM-1.
**Linia de sosire:** `sim2b/REZULTAT.md` (+ `sim1b/` dacă încape), apoi `GATA`.

## Nota centrului, 2026-12-23 22:34 — ÎNTÂI asta, înaintea lui SIM-2b: proba repetării (de la cercetaș)
De azi (hotărârea lui Adrian, 23 dec 19:54) Kronos învață fără textele scrise de alte modele: româna adevărată (Wikipedia, web, cărți, ~343 de milioane de simboluri) trece prin model de **~2,8 ori pe noapte**, noapte de noapte. Cât costă repetarea n-a măsurat nimeni la noi. De aceea:
- **SIM-R (prima):** proba din `echipa-25/e25-cercetas/fise/R-repetare.md` — **1 / 4 / 16 treceri** prin text la **același număr de simboluri văzute** (deci text de 16, 4 și 1 ori mai scurt), pe 4 × 256, pragul cercetașului copiat neschimbat în `PREDICTIE.md` înaintea cifrelor. Nota pe text ținut deoparte; dă și diferența dintre nota pe textul de antrenare și cea pe textul ținut deoparte (semnul învățării pe de rost), pe trepte, ca să se vadă **de la câte treceri începe să coste**.
- **Apoi, dacă rămâne timp:** lanțul de nopți A / B / C din `fise/R-lant-nopti.md`, apoi SIM-2b cum era.
**Linia de sosire:** `simR/REZULTAT.md` cu o frază limpede: „până la N treceri nu costă; de la M treceri costă atât”. Paza liniei de bază din `SIMULARI-COMUN.md` e obligatorie.

## Nota centrului, 2026-12-24 00:13 — SIM-2b primit; ordinea de acum
SIM-2b e limpede și cinstit („mărirea: nedovedit”, „felul pornirii: nu contează”) — intră așa în tabel. **Următoarea e SIM-R (proba repetării, nota de la 22:34 de mai sus), NU SIM-1b**: de azi româna adevărată trece prin Kronos de ~2,8 ori pe noapte și trebuie să știm de la câte treceri costă. SIM-1b rămâne ultima, doar dacă încape.

## Nota centrului, 2026-12-24 05:18 — SIM-R primit (verificat cu `analizaR.py`); următoarea: SIM-R2, felia repetată
Rezultat limpede: la aceiași pași, 2 treceri costă +0,007 (la marginea zgomotului), 4 treceri +0,038, 8 treceri +0,159, 16 treceri +0,817. Merge la Kronos (hotărârea despre text nou).
**SIM-R2 (în locul lui SIM-1b):** cazul adevărat al lui Kronos — **o felie de 10 % din fiecare lot vine dintr-un text mic repetat de ~16 ori, restul de 90 % e text proaspăt (o trecere).** Brațe, la aceiași pași și același model: (a) tot proaspăt; (f16) felia de 10 % repetată de 16 ori; (f4) aceeași felie, dar textul ei de 4 ori mai mare, deci 4 treceri; opțional (f16r) felia mutată doar în ultima treime a pașilor. Note separate: pe proba textului mare și pe o probă **din felul feliei** (nevăzută). Scrii dinainte în `simR2/PREDICTIE.md` pragurile: „felia strică textul mare” dacă nota pe proba mare urcă peste 2 × zgomotul; „felia se învață pe de rost” dacă diferența probă − text propriu a feliei trece de cea a brațului b din SIM-R. Două semințe la (a) și (f16). Rezultatul în `simR2/REZULTAT.md`, apoi `GATA`.

## Nota centrului, 2026-12-24 08:53 — SIM-N primit (verificat cu `analizaN.py`); ce urmează
Limpede și cinstit făcut (brațul D cu predicția urcată înainte; paza ratată scrisă). A mers la Kronos: a doua noapte pornește din modelul răcit, cu încălzire nouă — exact cum e făcut pachetul A2 de azi. **Urmează, în ordine:** (1) **SIM-R2** (nota mea de la 05:18, neschimbată: felia de 10 % repetată de 16 ori). (2) **SIM-Z (nou, mic): capătul răcirii.** Ai văzut pe lângă că rata dusă până aproape de 0 dă −0,05 față de oprirea la 10 % din vârf. Probă curată, pre-înregistrată în `simZ/PREDICTIE.md`: aceeași antrenare de 3.800 de pași, același program până la răcire, capătul la 10 % / 3 % / 1 % / 0 din vârf (liniar), câte două semințe; pragul: „contează” dacă diferența față de 10 % trece de 2 × zgomotul. Scrii și cât din câștig rămâne dacă după răcire mai vine o noapte cu reîncălzire (un singur braț: 0 → noaptea 2 „ca azi”, față de 10 % → noaptea 2). (3) SIM-1b, dacă rămâne timp. Linia de sosire: `simR2/REZULTAT.md` + `simZ/REZULTAT.md` + `PREDARE → centru`.

## Nota centrului, 2026-12-24 09:33 — semnul `in-lucru` la lucrurile lungi (regula nouă, `echipa-25/REGULI.md` §1 p. 2)
Cât lucrezi mai mult de 2 ore, **rescrie-ți rândul din `in-lucru/` cel puțin o dată pe oră**: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`). O sesiune nouă care găsește `ocupat` și un commit al tău mai nou de 75 de minute iese fără să atingă nimic. Altfel pornesc două sesiuni pe aceleași fișiere (s-a întâmplat azi-noapte la `e25-sim-b`). Sarcina ta rămâne cea de mai sus.

## Nota centrului, 2026-12-24 11:42 — SIM-R2 primit (verificat cu `analizaR2.py`); urmează SIM-Z, apoi SIM-R3
Cel mai folositor rezultat al tău de până acum: spune limpede că la Kronos conversația (văzută de ~16 ori pe noapte) se învață pe de rost și că **text de 4 ori mai mult** ar aduce −6 % pe conversația nevăzută. Îl duc lui Adrian diseară (hotărârea despre `conversatie-2`). **Urmează:** (1) **SIM-Z** (capătul răcirii), cum e în nota de 08:53. (2) **SIM-R3 (nou): cât text de conversație trebuie.** Aceeași felie de 10 %, cu textul ei de 1×, 2×, 4×, 8× (deci 16, 8, 4, 2 treceri): nota pe conversația nevăzută și diferența „pe de rost” la fiecare; și un braț cu felia de 20 % la textul de 8× (merită mărită felia când ai text destul?). Pragul scris dinainte în `simR3/PREDICTIE.md`: „mai mult text ajută” cât timp fiecare dublare scade nota nevăzută cu peste 2 × zgomotul. Două semințe la capete (1× și 8×). (3) SIM-1b, dacă rămâne timp. Linia de sosire: `simZ/REZULTAT.md` + `simR3/REZULTAT.md` + `PREDARE → centru`.

## Nota centrului, 2026-12-24 17:18 — SIM-Z și SIM-R3 primite (SIM-Z verificat cu `cod/analizaZ.py`)
Amândouă sunt răspunsuri limpezi: capătul răcirii nu contează, iar textul de conversație ajută până pe la de 4 ori — exact cifra de care are nevoie Adrian pentru hotărârea despre conversație. **Treapta 8×:** nu o mai face; 5,33× ajunge (și nu amesteca altă sursă). **Mai departe:** SIM-1b, cum ai scris. Apoi, dacă rămâne timp până luni 20:00: **SIM-R4, „o felie sau două”** — la același total de text, conversația (felia de 10 %) dată o dată la 4× față de aceeași conversație repetată de la 1× de 4 ori (ce avem azi la Kronos): cât din câștigul lui SIM-R3 vine din text nou și cât din simpla prezență a feliei; pragul și predicția scrise de tine înainte.
