# SIM-8 · Rezerva de fapte, mai departe — REZULTAT (2026-12-25 04:55, ora României)

**Pe scurt (media celor 4 semințe; pragurile scrise de mine înaintea cifrelor, în `PREDICTIE.md`, commit 493be1442):**
1. **Mărimea:** rezerva **ține** până la 16× — cu de 16 ori mai mulți oameni în memorie (35.200 de oameni, 2,9 milioane de chei),
   răspunsurile exacte despre oamenii nevăzuți (c) scad doar de la **25,9 %** la **22,5 %** (0,87 ×; 4×: 24,4 %; martorul cu nume vechi,
   ~2,9×: 25,7 %). Nu cade sub jumătate la nicio mărime încercată. Scăderea e mai mică decât întinderea dintre semințe (11,5 puncte),
   deci după regula mea e „nedovedită”, deși scade la fiecare sămânță (cu 2,4–4,2 puncte la 16×).
2. **Formulat altfel:** faptele scrise în memorie altfel decât la antrenare **țin** la amândouă: (b) 27,4 % (chiar peste 24,0 %),
   (c) 25,3 %. Întrebările formulate altfel **nu țin**: (b) 9,4 %, (c) 9,7 % — memoria ajută de 6, respectiv de 17 ori față de
   modelul singur (1,6 %, 0,6 %), dar rămâne sub jumătate din nota cu întrebările învățate.
3. **Vecini față de numărare:** memoria numărată (tabelul `MEMNUMv1` al lui `e25-memoria`, context de 4 simboluri) **nu regăsește
   niciun fapt**: (b) 6,2 % cu tabel, 6,2 % fără; (c) 1,7 % cu tabel, 1,8 % fără. Vecinii câștigă limpede, dar costă ~62 de ori mai mult (15,7 KB pe fapt în
   32 de biți, ~1 KB cu cheile mici din SIM-6c, față de 253 de octeți la tabel).
4. **Data nașterii nu iese din cauza locului, nu a datei:** în biografiile de învățare data e **mereu prima propoziție**, iar cheile din
   primele ~8 simboluri ale unui text nu se potrivesc cu starea de la „Răspuns:”. Cu aceleași șabloane, doar cu ordinea propozițiilor
   amestecată, data iese la **29,8 %** (de la 0,3 %; la (b) 0,9 → 38,1 %); cu alte șabloane, dar ordinea fixă, tot 0,2 %. Orice
   atribut ajuns primul pică la fel. Pentru o rezervă: niciun fapt nu trebuie pus chiar la începutul unei bucăți de text.

Totul e **SIMULARE pe procesor** (2 fire), model mic 4 × 256 (~3,6 mil. de parametri), lumea inventată a cercetașului + 200 de
oameni de reglaj. Nu spune nimic despre Kronos, despre placă sau despre fapte reale.

## Refacerea modelelor (paza)
Modelele lui SIM-7 nu stau în hub, așa că le-am refăcut cu aceleași programe și semințe (`cod/lant8.sh`). Au ieșit **la fel la
cifră**: nota fără memorie, întrebările văzute și memoria biografiilor sunt identice cu SIM-7 la toate cele 8 modele, iar memoria 1×
dă aceleași note ca SIM-7 (c) 24,47 / 30,27 / 30,08 / 18,80 % și (b) 27,63 / 19,97 / 24,48 / 23,95 %. Paza λ = 0 trece la toate (aceleași răspunsuri,
întrebare cu întrebare, pe drumul cu memoria și fără ea). Parametrii (k, τ, λ; la tabel α, λ) aleși doar pe cei 200 de reglaj.

## (1) Cât ține rezerva când crește — brațul (c), răspunsuri exacte pe cele 6.000 de întrebări de probă
| memoria | oameni | chei | semințele 1 / 2 / 3 / 4 | media | față de 1× | prag (≥ ½ × 1×) |
|---|---|---|---|---|---|---|
| 1× (ca SIM-7) | 2.200 | 202.581 | 24,47 / 30,27 / 30,08 / 18,80 | **25,91** | 1,00 × | — |
| ~2,9×, martorul (numai nume vechi) | 6.480 | 456.236 | 24,43 / 30,05 / 30,00 / 18,48 | **25,74** | 0,99 × | ține |
| 4× | 8.800 | 743.566 | 22,82 / 28,05 / 29,02 / 17,75 | **24,41** | 0,94 × | ține |
| 16× | 35.200 | 2.905.331 | 20,62 / 26,10 / 26,95 / 16,40 | **22,52** | 0,87 × | ține |
Fără memorie: 1,62 / 1,57 / 1,87 / 1,98 % (media 1,76 %). Parametrii aleși pe reglaj aproape aceiași la toate mărimile (k 1–16,
τ 0,25–0,5 × mediana, λ 0,5–0,8). La 16×, cheile ocupă 2,98 GB în 32 de biți; o evaluare (reglaj + probă) ~20 min pe 2 fire.
- **Răspunsul la întrebarea centrului:** nu cade sub jumătate **până la 16×** (cea mai mare mărime încercată). Scade încet: ~6 % la
  fiecare 4× (0,94 la 4×, 0,87 la 16×). Unde ar ajunge la jumătate nu știu: n-am măsurat mai departe și nu întind linia.
- **Martorul:** cei 4.280 de oameni în plus cu nume din listele vechi (cei mai grei vecini greșiți pe care îi pot face fără să repet un
  nume) nu strică aproape nimic (0,99 ×). Oamenii de la 4× și 16× au cel puțin o bucată de nume nouă, iar biografiile lor sunt mai
  lungi (~83 de simboluri față de ~60: numele noi se taie în mai multe bucăți; 9 din 33.000 au trecut de 128 și au fost tăiate la 128).
  Deci scăderea de la 4×/16× vine din numărul cheilor, nu din nume „mai grele”. **Probabil** (am un singur martor).
- Pe atribute (media, 1× → 4× → 16×): universitatea 41,3 → 40,2 → 38,0; firma 36,4 → 33,7 → 30,9; specializarea 35,9 → 31,8 → 27,3;
  orașul nașterii 23,2 → 22,7 → 21,9; orașul firmei 18,3 → 17,9 → 16,9; data 0,3 → 0,1 → 0,1. Pierde mai mult unde valorile se
  aseamănă între ele (specializarea, firma).

## (2) Formulat altfel — (b) și (c)
| braț | forma | semințele 1 / 2 / 3 / 4 | media | fără memorie | ≥ 2 × fără? | ≥ ½ × 1×? | verdict |
|---|---|---|---|---|---|---|---|
| (b) | veche (1×, referința) | 27,63 / 19,97 / 24,48 / 23,95 | 24,01 | 6,23 | — | — | — |
| (b) | **(2i) faptele în altă formulare** | 32,43 / 22,08 / 27,00 / 27,97 | **27,37** | 6,23 | da | da | **ține** |
| (b) | **(2ii) întrebări noi** | 12,98 / 6,62 / 5,72 / 12,10 | **9,36** | 1,57 | da | nu | **nu ține** |
| (c) | veche (1×, referința) | 24,47 / 30,27 / 30,08 / 18,80 | 25,91 | 1,76 | — | — | — |
| (c) | **(2i) faptele în altă formulare** | 26,25 / 24,27 / 27,10 / 23,55 | **25,29** | 1,76 | da | da | **ține** |
| (c) | **(2ii) întrebări noi** | 10,08 / 13,28 / 7,37 / 8,10 | **9,71** | 0,57 | da | nu | **nu ține** |
- **(2i) faptele în altă formulare:** fiecare propoziție a celor 1.200 de oameni de probă și de reglaj scrisă în memorie cu **alt șablon**
  decât în biografia de învățare și ordinea amestecată (`bio_alt`, din cele 5 șabloane ale lui D2). La (c) iese aproape la fel
  (25,3 % față de 25,9 %), dar **altfel pe atribute**: data urcă de la 0,3 % la 29,4 %, iar specializarea, orașul firmei și orașul
  nașterii scad (vezi (4): ordinea amestecată pune uneori alt atribut primul). La (b) iese chiar **mai bine** (27,4 % față de 24,0 %):
  data urcă de la 0,9 % la 37,1 %, restul scade puțin. Deci memoria nu cere aceleași cuvinte ca la învățare; cere ca faptul să nu fie
  la începutul textului.
- **(2ii) întrebări noi** (șabloane scrise de mine, neînvățate niciodată: „Care este data nașterii pentru X?”, „Din ce oraș provine X?”,
  „Unde și-a terminat studiile X?”, „Ce specializare are X?”, „Care este angajatorul pentru X?”, „În ce localitate lucrează X?”):
  modelul singur nu mai răspunde aproape deloc (1,6 % la (b), 0,6 % la (c)); cu memoria 9,4 %, respectiv 9,7 %. Memoria ajută de 6 și de 17 ori, dar ține doar
  vreo 40 % din nota cu întrebările învățate. Pe atribute (c), cu memoria (fără): firma 18,2 (0,1), specializarea 10,6 (0,8), orașul nașterii 10,3 (2,1),
  orașul firmei 10,1 (0,1), universitatea 8,9 (0,3), data 0,0 (0,0).

## (3) Memoria de vecini față de memoria numărată (aceleași texte, 1×)
| braț | memoria | semințele 1 / 2 / 3 / 4 | media | octeți pe fapt (13.200 de fapte) |
|---|---|---|---|---|
| (b) | vecini | 27,63 / 19,97 / 24,48 / 23,95 | **24,01** | ~15.700 (32 de biți); ~1.000 cu cheile de 64 × 8 biți |
| (b) | numărată (`MEMNUMv1`) | 5,08 / 6,18 / 4,75 / 8,92 | **6,23** (fără memorie: 6,23) | 253 |
| (c) | vecini | 24,47 / 30,27 / 30,08 / 18,80 | **25,91** | ~15.700; ~1.000 |
| (c) | numărată (`MEMNUMv1`) | 1,62 / 1,57 / 1,87 / 1,92 | **1,74** (fără memorie: 1,76) | 253 |
- **Tabelul:** numărările din oracolul Python al lui `e25-memoria` (`oracol/numarari_ref.py`, folosit neschimbat: numărarea, fișierul
  `MEMNUMv1` cu suma SHA-256 și citirea); prezicerea pe tot vocabularul am scris-o vectorizat, cu aceeași formulă — diferența față de
  `Tabel.prob` pe pozițiile verificate: **0,0** (la bit). 210.781 de simboluri numărate, fișierul 3,34 MB.
- **Verdictul (pragul meu):** vecinii regăsesc mai bine la (c) (cea mai slabă sămânță cu vecini, 18,8 %, peste cea mai bună cu tabel,
  1,9 %; la (b) 20,0 % față de 8,9 %). Pe reglaj, tabelul n-a ajutat aproape deloc: λ ales 0 la 6 din 8 rulări; la b2 λ = 0,3
  (pe probă 6,18 % față de 6,17 % fără) și la c4 λ = 0,6 (1,92 % față de 1,98 %: a stricat puțin).
- **De ce:** la „… X? Răspuns:” ultimele 4 simboluri sunt mereu aceleași (sfârșitul întrebării și „Răspuns:”), fără nume; tabelul
  știe doar ce răspuns e des după tiparul întrebării. Ca rezervă de fapte despre oameni, un tabel cu context de 4 simboluri nu poate
  merge; ca ajutor la text obișnuit (pentru ce l-a făcut `e25-memoria`) proba asta nu spune nimic.
- **Costul:** vecinii, 202.581 de chei × 1.026 de octeți (cheia în 32 de biți + valoarea) ≈ **15,7 KB pe fapt**; cu cheile micșorate
  din SIM-6c (64 de numere pe 8 biți) ar fi ~1 KB pe fapt (doar socotit, nu rulat aici). Tabelul: **253 de octeți pe fapt**.

## (4) Data nașterii: de ce nu iese (o pagină, cu cifre; fără reglaj pe probă)
**Ce se vede la memoria obișnuită (1×), media semințelor (c):** data iese la 0,3 % (celelalte atribute 18–41 %). Pe bucăți, cu
alegerea lacomă: ziua bună 0,9 %, luna 1,7 %, anul 0,5 %. **Când ziua e dată** (cu prefixul bun), vecinii aduc luna bună în 36 % și
anul în 58 % din cazuri — deci memoria are faptul; **pică doar primul simbol, ziua**.
**Nu e formularea:** pe cele 5 șabloane ale propoziției cu data, nota e 0–1 % la toate (și la „Pe {X} s-a născut {N}”, unde data stă
înaintea numelui, și la celelalte patru).
**E locul.** În `bio1` ordinea propozițiilor e fixă, iar data e **mereu prima**. La primul simbol al răspunsului:
| memoria / atribut (c) | cheia bună e vecinul 1 | în primii 4 | rangul median | locul ei în text (al câtelea simbol) | distanța ei / a vecinului 1 |
|---|---|---|---|---|---|
| bio1 / data | 0,3 % | 2,2 % | ~167 (din 256) | 6 | 2,27 |
| bio1 / universitatea | 21,6 % | 55,3 % | 2 | 25 | 1,10 |
| bio1 / specializarea | 21,5 % | 66,1 % | 2 | 37 | 1,08 |
| bio1 / orașul nașterii | 13,4 % | 34,5 % | 11 | 16 | 1,31 |
(„cheia bună” = cheia din biografia aceluiași om după care urmează primul simbol al răspunsului, de ex. cea de la „pe” → „ 17”.)
Cheia datei stă la simbolul ~6 al biografiei și e de ~2,3 ori mai departe decât cel mai apropiat vecin. Interesant: **omul e găsit**
(cel mai apropiat vecin e din biografia lui în 85 % din cazuri), dar la o cheie de mai târziu, după care urmează altceva decât ziua.
**Proba:** am făcut două memorii noi (scrise în `PREDICTIE.md` înaintea rulării): **o2** = aceleași șabloane ca la învățare, doar
ordinea propozițiilor amestecată; **s2** = alte șabloane, ordinea fixă.
| memoria (c) | toate | data | oraș naștere | universitate | specializare | firmă | oraș firmă |
|---|---|---|---|---|---|---|---|
| bio1 (data mereu prima) | 25,9 | **0,3** | 23,2 | 41,3 | 35,9 | 36,4 | 18,3 |
| o2: aceleași șabloane, ordinea amestecată | 25,7 | **29,8** | 19,2 | 35,0 | 23,6 | 32,9 | 13,6 |
| s2: alte șabloane, ordinea fixă | 26,5 | **0,2** | 22,3 | 44,7 | 36,0 | 38,5 | 17,3 |
| f2: alte șabloane + ordinea amestecată | 25,3 | **29,4** | 18,4 | 36,1 | 23,8 | 30,8 | 13,2 |
Și, în o2, aceleași întrebări despre data nașterii, despărțite după locul la care a căzut propoziția: cheia bună e vecinul 1 în
**0,3 %** din cazuri când propoziția e prima (cheia la simbolul < 8) și în **25,5 %** când e mai încolo. La fel la celelalte atribute:
universitatea 0,1 % / 21,2 %, orașul 0,0 % / 13,6 %, specializarea 3,3 % / 16,1 %. Predicția mea pentru o2/s2 a ieșit (o2 ≈ 35–45 %
→ 29,8 %, puțin sub; s2 ≈ 0–2 % → 0,2 %); predicția dinainte, „ziua pică pentru că seamănă la toți”, a fost **greșită**.
**De ce cheile de la început nu se potrivesc — probabil:** la simbolul ~6 starea modelului a văzut doar numele și „s-a născut pe”;
starea de la „Răspuns:” a văzut o întrebare întreagă (~12 simboluri) și e la alt loc în fereastră (pozițiile sunt învățate). N-am
despărțit aici „puțin context” de „alt loc în fereastră” (ar cere aceeași propoziție mutată fără nimic înainte, la locuri diferite).
**Ce înseamnă pentru o rezervă:** **măsurat aici** (două memorii, 8 modele, aceeași direcție la toate atributele): faptele
din primele ~8 simboluri ale unui text pus în memorie se pierd. O rezervă ar trebui să pună fiecare fapt cu ceva înaintea lui (de ex.
titlul sau propoziția de dinainte), nu la începutul unei bucăți.
**La (b) e la fel** (media semințelor): data 0,9 % cu `bio1`, 38,1 % cu o2, 0,6 % cu s2; cheia bună e vecinul 1 în 0,7 % din cazuri când
propoziția e prima și în 28,5 % când e mai încolo. Ceva în plus la (b): modelul (a), care a învățat biografiile celor de probă, nimerește
singur ziua în 12,8 % din cazuri, iar **memoria o strică** (2,9 %): vecinii vin din biografia bună (80 %), dar de la o cheie după care
urmează altceva, iar amestecul (λ ales pe celelalte atribute, 0,6–0,8) acoperă ce știa modelul. **Probabil** (n-am urmărit de două ori).

## Ce n-a mers / abateri
- **Două opriri ale programului de memorie la c1** (îndreptate, nicio cifră pierdută sau schimbată): biografiile cu nume noi trec uneori
  de fereastra de 128 de simboluri (tăiate la 128); calculul normelor la 16× cerea încă o dată toată memoria (făcut pe bucăți).
- **Bucata de 20 de minute:** evaluarea la 16× a durat ~20–24 min (reglaj + probă), puțin peste. Bugetul antrenărilor e în pași, nu
  s-a schimbat nimic din cifre; antrenarea a stat pe loc cât a rulat memoria.
- **τ ales de cele mai multe ori la marginea de jos a grilei** (0,25 × mediana în 37 din 52 de alegeri); regula mea (ca la SIM-7)
  lărgește grila doar la marginea de sus, deci acolo n-am lărgit. Un τ mai mic ar putea da puțin mai mult; n-am încercat. Grila de
  sus (k până la 256, τ până la 16 ×) s-a lărgit, pe reglaj, înaintea probei, la 5 rulări: f2-c1, o2-b1, o2-b3, o2-c4, q2-b4 (k ales 64–256).
- Predicții: (1) 4× ≈ 21 %, 16× ≈ 14 % — **prea pesimist** (24,4 / 22,5 %); martorul ≈ 19 % — greșit (25,7 %). (2ii) (c) ≈ 9 %,
  „nu ține” — da. (2i) (c) ≈ 22 %, „ține” — da. (3) tabelul ≈ fără memorie — da, la ambele.
  La (b): (2i) ≈ 16 %, „ține” — verdictul da, mărimea greșită (27,4 %); (2ii) ≈ 10 %, 50/50 — 9,4 %, „nu ține”.
- La trecerea a2 → a3 (și poate la alte treceri), antrenarea următoare a pornit o vreme **deodată** cu memoria (oprirea n-a prins-o:
  semnul după care aștepta se potrivea și altui proces); am oprit-o de mână. Doar ora s-a schimbat, nu cifrele (bugetul e în pași,
  iar antrenările au ieșit identice cu SIM-7).
- Oamenii noi (4×, 16×) au nume din liste scrise de mine (49 + 50 de prenume, 200 de nume), deci simboluri pe care modelul nu le-a
  învățat; martorul cu nume vechi arată că asta nu ușurează proba, dar e un singur martor.

## Ce nu spune proba
- Nimic despre Kronos, despre placă sau despre fapte reale: lumea e inventată, cu 6 atribute fixe și numele întreg în fiecare
  propoziție; modelul are ~3,6 mil. de parametri; vecinii greșiți sunt făcuți de noi după aceleași șabloane.
- „Ține până la 16×” înseamnă până la ~35.000 de oameni și ~3 milioane de chei; o rezervă reală ar avea de mii de ori mai multe.
- (2ii) are un singur șablon nou pe atribut; alte formulări pot ieși mai bine sau mai rău.
- Despre timp pe placă nu spune nimic (căutarea exactă de aici, pe procesor, ~20 min pentru o evaluare la 16×).

## Cum se reface
Din `echipa-25/e25-sim-b/cod/`, cu Python 3 și PyTorch pe procesor: `python3 genereaza7.py --iesire /home/claude/sim8-date`,
`python3 sim8_lume.py`, apoi `bash lant8.sh` (cele 8 antrenări, ~55 min fiecare) și, alături, `bash lant8m.sh` (memoriile, ~55 min
după fiecare (c), ~20 min după fiecare (a)); diagnosticul datei: `python3 sim8_data.py --brat c|a --samanta N --model …`.
Tabelele și verdictele: `python3 -I raport8.py` (doar din `rezultate/sim8/*.json`). Modelele nu stau în hub.
