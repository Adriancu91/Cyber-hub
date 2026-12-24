# Proba D — predicția (scrisă 2026-12-24 01:20, ÎNAINTE de orice cifră de notă)

**Ce rulez:** SIMULARE pe procesor (2 fire), modelul comun 4 × 256 (`e25-sim-a/cod/model.py`, fereastră 128, vocabular
din textul lumii, cel mult 4.096), lumea fictivă din `genereaza.py`: 2.000 de oameni inventați × 6 atribute (data nașterii,
orașul nașterii, universitatea, specializarea, firma, orașul firmei — orașul ține de firmă, ca în lucrare).
Întrebări la pregătire pentru 1.000 (jumătatea „învățare”), nota pe ceilalți 1.000: potrivire exactă, răspuns ales lacom.
- **(a)** o biografie pe om (formulările alese o dată, ordinea fixă) → apoi întrebările jumătății „învățare”;
- **(b)** 5 biografii pe om, formulări alese din nou și ordinea propozițiilor amestecată → apoi aceleași întrebări;
- **(c)** o biografie pe om + întrebările jumătății „învățare” amestecate în pregătire, fără pas separat.
Toate brațele: aceiași pași totali, același lot 16 × 128 (același număr de poziții de simbol); 2 semințe (1, 2).

**Pragul (copiat neschimbat din `fise/D-fapte-reformulate.md`):** trece dacă (b) ≥ 2 × (a) și (b) − (a) > 3 × zgomotul dintre
semințe. Zgomotul = cea mai mare dintre diferențele |sămânța 1 − sămânța 2| la (a) și la (b), în puncte de notă.
Brațul (c) e doar informativ (pragul nu-l privește).

**Abateri de la lucrare, hotărâte acum (înaintea cifrelor):**
- numele întreg stă în **fiecare** propoziție, la toate brațele (în română pronumele s-ar strica la ordinea amestecată).
  În lucrare numele întreg singur urca (a) de la 9,7 % la ~49 %: asta face proba **mai grea** pentru (b), nu mai ușoară.
- 5 formulări pe atribut (lucrarea: ~50), 2.000 de oameni (lucrarea: 100.000), model de ~35 de ori mai mic.
- învățarea întrebărilor: tot modelul, nu doar o parte; pierderea doar pe răspuns.

**Paza liniei de bază:** pierderea la pregătire trebuie să scadă lin la (a) și (b); nota pe jumătatea „învățare” (văzută) trebuie
să fie mare (≥ 80 %) la (a) — altfel modelul n-a ținut minte nici ce a văzut și proba nu spune nimic despre extragere: mă opresc
și caut greșeala, nu dau verdict.

**Ce cred că iese (nota pe jumătatea nevăzută, media celor 2 semințe):**
- (a) **15–35 %** (numele întreg ajută; dar o singură formulare, ca în lucrare, lasă faptele „lipite” de șablon);
- (b) **45–80 %**; (c) **35–70 %**;
- zgomotul dintre semințe: **1–4 puncte**;
- verdictul la prag: **TRECE**, cu încredere ~65 %. Cel mai probabil eșec: (a) iese deja mare (> 40 %) datorită numelui întreg
  și a celor 5 formulări împărțite între oameni, deci (b) nu mai poate face de 2 ori.
- pe atribute: orașul firmei cel mai ușor la toate brațele (ține de firmă); data nașterii cea mai grea (trei bucăți).

## Adaos 2026-12-24 01:55 — runda a doua, bugetul mai lung (scris ÎNAINTEA cifrelor ei; pragul NU se schimbă)
**De ce:** după (a1) și (b1) la bugetul întâi (2.400 + 400 de pași): paza trece la (a) (memoria biografiilor 86 %, nota pe
jumătatea văzută 81 %, pierderea scade lin), dar la (b) **memoria e doar 22 %**: cu aceleași simboluri, cele 5 formulări n-au
apucat să fie ținute minte, deci (b1) nu spune nimic despre extragere. Ca la regula centrului despre încrucișarea târzie,
lungesc bugetul dinainte și nu judec runda întâi drept verdict al ideii (o păstrez și o raportez separat, cu verdictul ei la prag).
**Runda a doua:** (a) și (b), semințele 1 și 2, **7.200 + 400 de pași** (de 3 ori pregătirea; programul ratei întins pe 7.200),
tăiați în bucăți de 2.400 de pași (~13–15 minute), cu starea păstrată local între bucăți și memoria măsurată la capătul fiecărei
bucăți (fișier mic în `rezultate/`). Paza: memoria la (b) ≥ 80 % la capăt; dacă nu, verdictul se scrie „nedovedit: (b) n-a
stocat faptele nici la bugetul lung”, nu „nu merge”. (c) rămâne doar în runda întâi (o sămânță), informativ.
**Ce cred că iese în runda a doua:** memoria (b) 60–85 %; nota nevăzută (a) 3–8 % (mai mult antrenament nu ajută extragerea),
(b) 10–40 %; verdict TRECE cu încredere ~50 %.

## Adaos 2 — 2026-12-24 02:12 (tot înaintea oricărei cifre din runda a doua; pragul NU se schimbă)
- La (a2) paza scrisă de mine („nota pe jumătatea văzută ≥ 80 %”) **nu trece**: 65 % (la (a1) 81 %), deși memoria biografiilor
  e 86 %. Deci pasul de întrebări (400 de pași) e prea scurt. În runda a doua: **7.200 + 1.200 de pași** (întrebările de 3 ori
  mai lungi, aceleași la (a) și (b)); bucăți de 1.800 de pași de pregătire, ultima cu întrebările (~17 minute).
- Ordinea: (a1, b1, a2, b2) ai rundei a doua înaintea lui (c); (c) rămâne doar dacă mai e timp (informativ).
- Predicția rămâne cea din adaosul întâi; în plus: nota pe jumătatea văzută la (a) ≥ 85 % cu întrebările mai lungi.

## Ce a ieșit (2026-12-24 05:50; cifrele în `REZULTAT.md`, `rezultate/`)
- Runda întâi: (a) 4,3 % (prezis 15–35 % — **greșit**), (b) 4,1 % (prezis 45–80 % — **greșit**: (b) n-a ținut minte faptele,
  memoria 22–29 %), zgomotul 0,8 p. (prezis 1–4 — aproape). Verdict NU TRECE (prezis TRECE — **greșit**).
- Runda a doua: memoria (b) 99,9 % (prezis 60–85 % — greșit, mai bine); (a) 8,5 % (prezis 3–8 % — puțin peste);
  (b) 46,7 % (prezis 10–40 % — peste); nota văzută la (a) 99 % (prezis ≥ 85 % — da). Zgomotul la (b) **29 p.** — nu l-am
  prevăzut deloc. Verdict NU TRECE / nedovedit (prezis TRECE ~50 %).
- Pe atribute: data cea mai grea — **da**; orașul firmei cel mai ușor — **nu** (nici măcar mai ușor decât firma).
