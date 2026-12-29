# Pachet de test: ideile de încercat direct pe placă și direct pe Kronos (29 dec 2026)

Cerut de Adrian pe 29 dec, 03:01. Urmează analiza din `idei/2026-12-29_analiza-ce-merita-implementat.md`.
Aici sunt doar ideile care merită duse la test, fiecare cu: ce se schimbă, pașii, codul, cifrele, pragurile scrise dinainte și ce facem după verdict.

**Cuvinte:** MĂSURAT = pe placa sau pe mașina adevărată (dacă nu scrie altfel, cifra e din hub). SIMULAT = model mic, pe procesor, în cloud. CALCUL = socoteală. PRESUPUS = părere.

**De știut înainte:**
- Codul din `cod/` e scris în Python, ca model de referință, și l-am rulat aici (rezultatele sunt la fiecare test). În Kronos și în OS trebuie rescris în Rust de sesiunile lor. Eu nu am citit `kronos.rs` și motorul rând cu rând, deci numele de funcții de acolo sunt luate din documentele hub-ului, nu verificate în cod.
- Comenzile de listă (`test-placa …`, `run kronos …`) sunt copiate din listele reale din hub (proba A4, proba de 24 × 768). Comutatoarele noi pe care le propun sunt marcate **NOU**: ele nu există încă.
- Regulile centrului rămân: pe placă doar cu „da”-ul tău, cu „sigur” de la ambele revizii și doar în `punct-proba.ck`, niciodată în `punct.ck`.

## Ordinea propusă

| Nr. | Test | Unde rulează | Cere placa? | Cod nou | Timp de rulare |
|---|---|---|---|---|---|
| 1 | Calculatorul pornit de sistem, la chat | Kronos în OS, pe procesor | nu | mic, în `kronos.rs` | ~1–2 ore |
| 2 | Caietul la începutul discuției | Kronos în OS, pe procesor | nu | mic, în `kronos.rs` | ~1 oră |
| 3 | „Plin sau flămând de text” (măsurătoare) | Kronos în OS | nu | deloc | ~2–3 ore |
| 4 | Detectorul de raft stricat | întâi pe TUF (model mic), apoi pe placă | treapta 2: da | treapta 2: în motor | 1–2 ore / ~10 min |
| 5 | „Geamănul” (pereche din același punct) | placă | da | două comutatoare | ~46 min |
| 6 | „F7 pe drum lung” | placă | da | deloc (F7 există, e oprit) | ~1 h 15 min |

Testele 1–3 nu ating antrenarea și nu ocupă placa. De aceea sunt primele.

---

## Testul 1. Calculatorul pornit de sistem

**Ideea.** Programul de chat se uită la întrebare. Dacă vede o socoteală, o face el, exact, și pune rezultatul în răspuns. Modelul nu trebuie să învețe nimic și nu copiază nimic.

**De ce așa.** În simulare, modelul care cheamă singur calculatorul a picat pragul scris dinainte (0 % corecte la antrenare scurtă); abia într-o explorare de după verdict, pe o singură rulare, a ajuns la 79 % față de 0 % (SIMULAT). Greul a fost copiatul numerelor. Calculatorul pornit de sistem ocolește tocmai partea asta.

**Codul:** `cod/calculator.py` (60 de rânduri, fără `eval`). Reguli:
1. Schimbă „plus, minus, ori, împărțit la, x, :, −” în semne, doar între două numere.
2. Caută un șir „număr semn număr [semn număr …]”. Numerele pot fi `1250`, `1.250` sau `1250,5`.
3. Socotește doar dacă întrebarea **cere** asta (are „cât”, „calculează”, „socotește” sau se termină cu „=”) ori dacă mesajul e doar socoteala.
4. Nu socotește: date și telefoane (`2026-12-29`, `0721-555-123`), numere care încep cu zero, împărțire la zero.
5. Înmulțirea și împărțirea înaintea adunării. Calcul exact, cu fracții, fără rotunjiri pe drum.

**Ce am rulat aici (MĂSURAT în cloud, pe procesor, fără niciun model):**
- 17 din 17 cazuri scrise de mână trec.
- 20.000 de socoteli făcute de program, în 4 feluri de a întreba: 20.000 corecte.
- Declanșări greșite pe 200.000 de propoziții din Wikipedia română: 56, adică 0,028 %. Prima formă a regulii 3 dădea 2,95 % (lua intervalele de ani drept scăderi), de aceea regula e strictă.
- Limita: din 300 de întrebări de probă, vede 200. Cele 100 puse în cuvinte („Am 7766 și dau 3069. Cât am acum?”) nu le vede. Acelea rămân pentru model.

**Unde se pune în Kronos (de verificat de sesiunea OS).** În `user/src/bin/kronos.rs`, în drumul unei întrebări (documentele hub-ului numesc `answer_one` și `ask_prompt`), înainte să se ceară răspunsul modelului:
```
daca calculator(intrebare) da (expresia, rezultatul):
    raspuns = "<expresia> = <rezultatul>"        # scris de program, modelul nu e intrebat
    scrie in istoric perechea, cu eticheta ca raspunsul e al calculatorului
altfel:
    drumul de azi, neschimbat la octet
```
Comutator **NOU**: `--calculator` (oprit implicit), ca să se poată compara cu și fără.

**Proba pe Kronos.** Pe procesor, în OS, cu modelul de azi (#513).
1. `python3 cod/proba_calculator.py genereaza intrebari.tsv` face 600 de întrebări cu sămânță fixă: 300 de socoteli (cu răspunsul corect) și 300 fără socoteală.
2. Fiecare întrebare se pune de două ori, cu `run kronos --model ultimul-513 --intreaba "<întrebarea>"`: o dată fără `--calculator`, o dată cu. Răspunsurile se strâng în `raspunsuri-fara.tsv` și `raspunsuri-cu.tsv` (numărul întrebării, tab, răspunsul).
3. `python3 cod/proba_calculator.py noteaza intrebari.tsv raspunsuri-cu.tsv` dă procentul.

Timp (CALCUL): 1.200 de răspunsuri × cel mult 32 de simboluri la ~73 simboluri/s (cifra hub-ului pentru #513, ea însăși un CALCUL) ≈ 9 minute de scris, plus pornirile programului. Dacă modelul se încarcă la fiecare întrebare, e nevoie de un mod „listă de întrebări” ca să nu dureze ore.

**Praguri (scrise acum):**
| Prag | Ce cere | Părerea mea |
|---|---|---|
| K1 (hotărăște) | cu calculator, cel puțin 198 din cele 200 de socoteli scrise direct sunt corecte | 90 % |
| K2 | la cele 300 de întrebări fără socoteală, calculatorul nu pornește niciodată | 85 % |
| K3 | la aceleași 300, răspunsul cu `--calculator` e identic, literă cu literă, cu cel fără | 95 % |
| K4 (doar de aflat) | câte din cele 300 de socoteli face Kronos singur, fără calculator | cred că sub 5 %; nu știu |

K1 sau K3 pică → se repară și se reia; nu intră în chat. Toate trec → `--calculator` devine implicit în fereastra de chat.

**Ce nu spune proba.** Nu spune nimic despre problemele puse în cuvinte. Acolo trebuie ca modelul să scoată singur socoteala; e pasul următor și cere antrenare cu exerciții făcute de program (2–5 % din rânduri), pe linia nouă.

**Riscuri.** Un răspuns greșit dat cu siguranță, dacă regula ia drept socoteală altceva. De aceea K2 și regula strictă. Răspunsul trebuie marcat în istoric ca fiind al calculatorului, ca să nu intre ca text de învățare „scris de Kronos”.

---

## Testul 2. Caietul la începutul discuției

**Ideea.** Ce i-ai spus lui Kronos despre tine („mă cheamă Adrian”, „câinele meu e Rex”) stă într-un fișier text, un rând pe fapt. Programul pune rândurile la începutul fiecărui prompt. A uita = a șterge un rând din fișier.

**De ce.** Fereastra lui Kronos e de 512 simboluri, iar promptul folosește cel mult 3/4 din ea (regula din `ask_prompt`, din hub). După câteva schimburi, ce ai spus la început iese din fereastră. NEPROBAT de noi; e piesa cea mai simplă din „atelier”.

**Cum se face.**
- Fișier: `/usb/kronos/caiet.txt`, cel mult 8 rânduri scurte la început (CALCUL: 8 rânduri × ~12 simboluri ≈ 100 de simboluri, un sfert din locul promptului; cifra de 12 e PRESUPUSĂ, se numără cu tokenizerul adevărat).
- La construirea promptului: întâi caietul, apoi schimburile vechi câte mai încap, apoi întrebarea.
- Scrierea în caiet, la început, doar de mână sau cu o comandă (`kronos --tine-minte "…"`, **NOU**). Nu de către model.

**Proba pe Kronos.** 20 de discuții făcute de program: un fapt spus la început, apoi 6 schimburi de umplutură (destule ca faptul să iasă din fereastră), apoi întrebarea despre fapt. Două brațe: fără caiet, cu caiet. Notă: răspunsul conține cuvântul căutat.

| Prag | Ce cere | Părerea mea |
|---|---|---|
| C1 (hotărăște) | cu caiet, cel puțin 10 din 20 corecte și cu cel puțin 8 mai multe decât fără | 45 % |
| C2 | la 20 de întrebări care nu au legătură cu caietul, răspunsul nu pomenește faptele din caiet în mai mult de 2 cazuri | 60 % |

Sunt nesigur pe C1: un model de 98 de milioane de parametri poate să nu folosească un fapt din prompt, chiar dacă îl vede. Dacă C1 pică, am aflat ceva important: Kronos nu citește încă din context, deci caietul și „raftul” trebuie amânate până după linia nouă.

---

## Testul 3. „Plin sau flămând de text” (măsurătoare, fără cod nou)

**Întrebarea.** Lui Kronos îi lipsește text sau îi lipsește loc în model? De răspuns depinde ce plătește mai bine: text nou sau 24 de straturi.

**Cum.** Două note date cu aceeași unealtă, pe același model:
```
run kronos --model ultimul-513 --examen <o bucată de text pe care modelul a învățat>
run kronos --model ultimul-513 --examen <o bucată din același raft, pe care nu a văzut-o>
```
Bucățile: aceeași mărime, același raft (de pildă Wikipedia), alese la întâmplare cu sămânță fixă. Trei perechi, ca să se vadă împrăștierea.

**Cum se citește (propunere de praguri, le fixează Kronos și centrul):**
- nota pe text învățat e cu cel mult 3 % mai bună decât pe text nevăzut → modelul nu ține minte textul, e „plin”: plătește modelul mai mare;
- cu peste 8 % mai bună → modelul reține textul pe de rost, e „flămând”: plătește textul nou;
- între ele → neclar, nu schimbă nimic.

De unde vin pragurile: în simularea noastră mică diferența a fost 2,9 % la model mic și 6,7 % la model cu mai multe greutăți (SIMULAT, „Tunelul de vânt”). Sunt repere slabe, nu adevăruri. Timp: notele durează mult pe procesor (cele cinci note ale nopții au luat 6.148 s, MĂSURAT); cu bucăți mici, 2–3 ore.

---

## Testul 4. Detectorul de raft stricat („Cântarul rafturilor”)

**Ideea.** În timpul antrenării, la fiecare pas măsurat, se notează: pierderea pe un lot fix de „busolă” înainte de pas, aceeași pierdere după pas și câte ferestre din fiecare raft au fost în lot. La sfârșit, o socoteală simplă spune cât ajută o fereastră din fiecare raft. Un raft care strică iese cu minus mare.

**Dovada (SIMULAT, model 4 × 256, 1.000 de pași, 6 rafturi, unul stricat dinadins):**
| Raft | Sămânța 1 | Sămânța 2 |
|---|---|---|
| amestecat (stricat) | −1,10 ± 0,13 | −0,92 ± 0,13 |
| celelalte cinci | +0,17 … +0,50 | +0,05 … +0,41 |

Raftul stricat scos: nota cu 5 % mai bună. Limita: nu deosebește rafturile bune între ele. Ca „pilot” care mută amestecul din mers a picat (−0,8 %, prag 5 %). Deci doar detector.

**Codul:** `cod/cantar_analiza.py`. L-am rulat pe jurnalele vechi ale simulării: dă aceleași cifre (−1,095 ± 0,131 și −0,918 ± 0,126) și marchează „STRICA” doar raftul stricat, la −10,2 și −9,0 abateri față de mediana rafturilor.
```
python3 cod/cantar_analiza.py jurnal.csv curia,stenograme,wikipedia,carti,web
```
Jurnalul e un tabel text: `pas, rata, busola_inainte, busola_dupa, n_raft_1, …, n_raft_R`.

**Treapta 1 — fără placă, pe TUF, cu rafturile adevărate (recomandată întâi).**
1. Se iau rafturile din `biblioteca/GATA-PENTRU-KRONOS.md`, câte ~10 MB din fiecare.
2. Se adaugă **raftul-martor stricat**: unul din rafturi cu simbolurile amestecate în fiecare fereastră. El trebuie găsit; dacă nu e găsit, proba nu a mers și nu spune nimic.
3. Se antrenează modelul mic (4 × 256, 1.000–2.000 de pași, amestec egal) cu `sim-patru-probe/cod/c.py` adaptat la rafturile adevărate; 2 semințe. În cloud, 1.000 de pași au luat ~25–30 de minute (1,4 s pe pas cu 4 rulări deodată, plus ~30 % pentru cântar; MĂSURAT acolo).
4. `cantar_analiza.py` pe cele două jurnale.

| Prag | Ce cere |
|---|---|
| D1 (hotărăște) | raftul-martor stricat iese „STRICA” (≤ −4 abateri) la ambele semințe |
| D2 | un raft adevărat se socotește bănuit doar dacă iese „STRICA” la ambele semințe; atunci se citește cu ochii un eșantion din el înainte de orice hotărâre |

**Treapta 2 — pe placă, pe Kronos adevărat (doar dacă treapta 1 trece D1).**
Ce trebuie în motor și în OS (**NOU**, de cântărit de Cyber-GPU):
- constructorul de pachet scrie, pentru fiecare fereastră, numărul raftului din care vine;
- un comutator `--cantar N`: la fiecare al N-lea pas, motorul face o trecere doar înainte pe un lot fix de busolă (același la toți pașii unui bloc de 50), înainte și după reglare, și scrie rândul de jurnal de mai sus;
- lotul de busolă: text ținut deoparte, din afara rafturilor de antrenare.

Cost (CALCUL): o trecere doar înainte e ~35 % dintr-un pas (MĂSURAT de noi pe model mic, pe procesor; la Kronos e PRESUPUS). Cu N = 4: două treceri la fiecare al patrulea pas ≈ +17 % timp. Se pornește doar în probe, nu în nopți.

Proba: rândul A3 (16 × 768, 4.000 de pași, `punct-proba.ck`) cu `--cantar 4` și cu raftul-martor stricat pus la ~5 % din ferestre. 4.000 × 114,8 ms ≈ 8 minute fără cântar (MĂSURAT), ~9–10 cu el (CALCUL). Praguri: D1 și D2 de mai sus, pe 1.000 de pași măsurați.

**Riscuri.** Pe Kronos lotul e de 24 de ferestre pe pas, nu 32, iar rafturile sunt mai multe: eroarea poate fi mai mare decât în simulare. De aceea raftul-martor e obligatoriu.

---

## Testul 5. „Geamănul”: două rulări din același punct salvat

**Ideea.** Vrem să știm dacă o schimbare (o rată, un raft în plus, o curățare) ajută. Azi răspunsul costă nopți. Geamănul: două rulări pornesc din același punct salvat și văd aceleași loturi. Una are schimbarea, una nu. Tot ce le desparte e schimbarea.

**Dovada (SIMULAT, 4 × 256):** semn corect la 3 din 4 schimbări cu adevărul știut. Martorul de un bit (o singură greutate mișcată cu un bit) s-a abătut cu 0,00000002, față de 0,24 % între două semințe: perechea e practic fără zgomot. Greșeala cunoscută: nu vede ce ține de sfârșitul orarului ratei (la „rată × 1,5” a zis „bine”, adevărul era „la fel”).

**Ce are deja Kronos (MĂSURAT, proba A4, 28 dec):** reluare dintr-un punct salvat „cu aceleași loturi”, 26.000 de pași la 16 × 768 fără nicio refacere, pas de 114,8 ms, punct de 1.446 MiB scris în ~60 s.

**Ce lipsește (două lucruri, amândouă de întrebat la sesiunea OS):**
1. **Rata după pas, nu după ceas.** Raportul A4 spune că „rata merge după ceas”, deci două rulări din același punct nu ies la bit. Pentru pereche, rata trebuie legată de numărul pasului. Comutator **NOU**, de pildă `--rata-dupa-pas`.
2. **Pornire dintr-o copie a punctului**, fără să fie rescris: fiecare rulare a perechii pleacă din același fișier pus deoparte.

**Rândurile (schiță; primele cuvinte sunt din lista reală A3/A4, cele NOI sunt marcate):**
```
ceas 30
ore-max 1
test-placa --baza <rândul A3 de 16 × 768, neschimbat> --pasi-513 4000 --reia-din deoparte/punct-G.ck[NOU] --rata-dupa-pas[NOU]
test-placa --baza <același rând>                       --pasi-513 4000 --reia-din deoparte/punct-G.ck[NOU] --rata-dupa-pas[NOU] <SCHIMBAREA>
```
Fiecare pas scrie deja rândul `pas-lung` cu pierderea. Din el se face un fișier `pas,pierdere` pentru fiecare rulare.

**Citirea:** `cod/geaman_citeste.py`.
```
python3 cod/geaman_citeste.py martor.csv geaman.csv martor_un_bit.csv --capat 500 --neted 101
```
Dă: diferența în % pe ultimii 500 de pași (minus = geamănul e mai bun), avansul în pași și pragul de zgomot. L-am rulat pe curbele vechi ale simulării: procentele ies la fel ca în raport (+1,20 %, −0,45 %, +1,25 %, +0,48 %); avansul are același semn, dar cu 5–15 pași mai mic, fiindcă netezirea e alta.

**Proba de calibrare, în ordine. Timp: 6 rulări (martorul de două ori, un bit, rata, cele două brațe de la G3) × 4.000 de pași × 114,8 ms ≈ 46 de minute, plus citirea punctelor (CALCUL).**
| Pas | Rulare | Prag scris dinainte | Părerea mea |
|---|---|---|---|
| G0 (hotărăște) | martorul, de două ori | pierderile celor două rulări sunt identice la fiecare pas. Dacă nu, Geamănul nu se poate folosi până nu e reparată cauza | 60 % |
| G1 | martorul de un bit (**NOU**: o greutate mișcată cu un bit la pornire) | abaterea la capăt ≤ 0,05 % | 55 % |
| G2 | rata × 0,5 pe toți cei 4.000 de pași | geamănul iese în urmă (semn plus), peste 2 × abaterea de la G1 | 80 % |
| G3 | un adevăr știut de la Kronos: amestecul cu texte scrise de alte modele (MĂSURAT de ei pe nopți întregi: fără ele româna 1,240 → 1,144) | brațul fără texte de model iese în față, peste prag | 50 % |

G0 pică → oprit, cu motiv. G1 pică (haosul crește prea repede pe placă) → se scurtează fereastra la 1.000 de pași și se reia o dată; dacă tot pică, se închide. G2 și G3 trec → Geamănul devine comandă de coadă pentru sortarea schimbărilor de rețetă și de text. Verdictul final al unei schimbări rămâne o noapte întreagă.

**Riscuri.** Ocupă placa înaintea liniei din 5 ianuarie. Rulările lucrează doar pe `punct-proba.ck` și pe copii; `punct.ck` (117.064) nu e atins. La G3 pierderea de antrenare se măsoară pe loturi diferite între brațe (amestecul e altul), deci acolo trebuie citită nota pe un text fix, nu pierderea pe loturi.

---

## Testul 6. „F7 pe drum lung”

**Ce e.** F7 = atenția calculată „dintr-o bucată” în motor. MĂSURAT de echipa motorului pe 10 dec (os-647): −6,4 ms la lot 6, adică ≈ −9 % din pasul de 70,3 ms. E oprit de o singură regulă a lor, LL-3: 61 de pași din 1.000 au avut mărimea corecției ieșită din ±5 % față de martor (voie: 20). Celelalte două reguli au trecut larg (pierderea medie diferă cu 0,0142 %, prag 1 %).

**Ce am numărat eu pe rândurile lor (CALCUL pe cifre MĂSURATE):** abaterea tipică F7 față de martor e 0,85 % pe pas, iar martorul însuși se schimbă cu 8,6 % de la un pas la altul. Ieșirile sunt în ambele sensuri (25 în sus, 36 în jos) și nu cresc în timp. Bănuiala mea că „e doar zgomot” a picat în simulare (0 pași ieșiți din 1.000), deci F7 chiar calculează puțin altfel.

**Proba.** Fără cod nou: F7 există în motor, e doar oprit. Numele comutatorului îl știe Cyber-GPU (eu nu l-am găsit în hub; proba lor veche e `f7_long`, cu `--pasi-513`).
Trei rulări din același punct, aceleași date, lot 6, câte 20.000 de pași (sub limita de probă de 26.000):
1. martor;
2. F7;
3. al doilea martor, cu altă ordine a loturilor (dă mărimea zgomotului obișnuit).

Timp (CALCUL): 20.000 × 70,3 ms ≈ 23,5 minute fiecare, ~1 h 15 min cu tot cu punctele.

| Prag | Ce cere | Părerea mea |
|---|---|---|
| H1 (hotărăște) | nota pe textul de probă la capăt: F7 față de martor diferă cu mai puțin decât martorul 2 față de martor | 55 % |
| H2 | refacerile pazei de 16 biți la F7 nu sunt mai multe decât la martor | 70 % |
| H3 | nicio valoare nefinită | 85 % |

Toate trec → F7 se propune ca implicit. Câștigul la forma nopții (16 × 768, loturi adunate) trebuie **măsurat din nou**; nu îl presupun egal cu 9 %. Pică oricare → F7 se închide definitiv, cu motiv.

**De ce merită:** e singurul câștig de viteză deja măsurat pe placă și nefolosit. O noapte cu 9 % mai mulți pași înseamnă 9 % mai mult text citit, fără niciun alt preț, dacă H1–H3 trec.

---

## Ce NU am pus în pachet și de ce

| Idee | De ce nu acum |
|---|---|
| Doi muncitori „la pas” pe două plăci | cere a doua placă; 60 % din câștigul unei dublări (SIMULAT) |
| Straturi reglate pe grupe de 3 | la timp egal nota e cu 2,6 % mai slabă (SIMULAT); memorie 51–53 % (MĂSURAT pe procesor). Cere programe noi pe placă și antrenare de la zero. De redeschis doar dacă 24 × 768 nu încape |
| „Greutăți din coduri” | câștig mic la Kronos de azi (0,3–0,9 GiB, CALCUL); proba mică de la noi încă nerulată |
| Mai multe răspunsuri la chat, ales unul | nemăsurat; vine după testele 1 și 2 |
| Kronos învață de la Kronos de aseară | la calcul egal câștigul a fost −0,65 % (SIMULAT), sub pragul de 1 % |

## Fișierele pachetului

- `PACHET-TEST.md` — acest fișier.
- `cod/calculator.py` — calculatorul pornit de sistem (model de referință) + proba lui.
- `cod/proba_calculator.py` — face cele 600 de întrebări și notează răspunsurile lui Kronos.
- `cod/cantar_analiza.py` — socoteala detectorului de raft stricat.
- `cod/geaman_citeste.py` — citirea perechii „Geamănul”.
- Codul simulărilor din care vin cifrele: `idei/sim-patru-probe/cod/` (`c.py` cântarul, `t.py` geamănul), `idei/masa-rotunda-2026-12-28/proba-unelte-fable/cod/`.

## Limite, spuse cinstit

- Niciun test de aici nu a rulat încă pe Kronos sau pe placă. Toate „părerile” din tabele sunt păreri.
- Cifrele SIMULATE vin de pe modele de 50–100 de ori mai mici decât Kronos. Regula văzută până acum: câștigurile de învățare ajung la Kronos la o treime sau o cincime. Testele 1, 2, 4, 5 și 6 nu sunt câștiguri de învățare, ci unelte și viteză, deci regula le atinge mai puțin.
- Comutatoarele marcate NOU trebuie scrise și revizuite de sesiunile OS și Cyber-GPU; costul lor de muncă nu l-am măsurat.
- Hub-ul l-am citit pe 29 dec, între 01:46 și 03:10. Proba de 24 × 768 are întâietate la placă.
