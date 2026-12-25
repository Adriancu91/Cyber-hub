# Controlul cât lucrează placa, cu avertizare — propunere

**Scris de:** sesiunea `telecomanda`, 24 dec 2026, la nota centrului de la 19:46 (hotărârea lui Adrian de la 19:45: controlul merge și când placa nu e liberă, cu o avertizare, doar la nevoie).
**Starea:** „da” de la centru la 1, 2 și 3 din §F (24 dec, 22:39); „nu” de la Adrian la 4 (25 dec, 09:47). Probat în simulator; **în pagină e aprins** (T2-d), dar nu se vede nimic până când OS-ul are partea lui și comutatorul pornit. În OS intră doar prin sesiunea OS, cu probă în QEMU. Legarea rămâne cea de azi, cu cheia de azi.

## Pe scurt
1. Ceri controlul → pagina îți arată **ce rulează, de când și ce se poate strica**. Primești tastatura doar dacă **ții apăsat 1,5 secunde** pe „știu, vreau controlul”.
2. **Esc, Ctrl + C și comenzile de oprire** mai cer o dată același gest. Până atunci nu ajung la programe.
3. După **5 minute fără nicio tastă** controlul se încheie singur. Fiecare folosire rămâne scrisă în raportul listei.
4. **Ce nu se rezolvă de aici:** parola de control apare tot numai pe monitor. Fără cineva lângă calculator, controlul nu pornește nici cu avertizarea (partea D).

## A. Ce vede omul
```
  Placa video lucrează acum
  rândul 3 din 6 al listei: antrenare model-513 …
   • lucrează de 1 h 24 min; ceasul listei mai are 37 min 20 s
   • Esc, Ctrl + C și comenzile de oprire o pot opri: la ele te mai întreb o dată
   • ultimul punct salvat e de acum 5 min 40 s: dacă se oprește, ce a lucrat de atunci se pierde
     și s-ar putea să nu pornească singură din nou
   • controlul se încheie singur după 5 minute fără nicio tastă și rămâne scris în raportul listei
  [ Renunț ]      [ Ține apăsat: știu, vreau controlul ]
```
- La o măsurătoare scrie în schimb că cifra ei poate ieși greșită dacă faci ceva acum.
- O atingere din greșeală nu ajunge: butonul se umple cât îl ții și contează doar plin. Enter din reflex înseamnă „Renunț”.
- „Știu” e bun **doar pentru rândul acela**. Dacă lista trece la alt rând, tastatura se oprește și avertizarea apare din nou; fără răspuns, controlul se încheie în 60 s.
- Cât ai controlul și placa lucrează, antetul e **roșu**: „ai controlul, placa lucrează”.
- Dacă fereastra te așteaptă când te întorci dintr-o altă aplicație, scrie în ea și cât a stat pagina ascunsă (T2-e).

## B. Piedicile
| Piedica | Cum e făcută |
|---|---|
| Esc, Ctrl + C | OS-ul le ține pe loc și întreabă; după „da” le face o singură dată; 30 s fără răspuns = nu |
| comenzile de oprire și repornire | la fel, și când sunt scrise în Terminal: întrebarea vine înainte să ruleze comanda, nu din taste (o comandă poate fi și lipită) |
| „Repornește”, cât lucrează placa | **rămâne refuzată, ca azi.** Drumul e în doi pași: oprești întâi rularea, apoi repornești |
| ce cere azi „DA” de la tastatura adevărată | rămâne așa |
| fișiere trimise sau luate | așteaptă placa liberă: ar scrie pe același disc cu punctele de control. Textul copiat merge |
| 5 minute | se numără tastele, textul, clicurile, rotița; o simplă mișcare de mouse nu; anunțat cu 30 s înainte |
| raportul listei | un rând la început, scris pe loc, și unul la sfârșit: rândul listei, cât a ținut, câte taste și clicuri, ce s-a confirmat, de ce s-a încheiat; la o măsurătoare atinsă scrie `MASURATOARE ATINSA`. **Niciodată ce s-a scris** |

Lista **nu** așteaptă după telecomandă: merge mai departe cum era.

## C. Ce pățesc ceasul listei, rularea și reluarea dacă tastează cineva
Codul OS-ului nu e în drepturile acestei sesiuni, deci **n-am citit eu codul**: tabelul strânge ce au citit alții din el sau ce s-a măsurat, cu locul din hub. „Sigur / probabil” e al celui care a citit; unde deducția e a mea, scrie „dedus”.

| Întrebarea | Răspunsul | Cât de sigur | De unde |
|---|---|---|---|
| Tastele împing sau scurtează ceasul listei? | Nu. Îl împing doar testul pe placă, `live`, `lucrare`, unele comenzi de antrenare, instalarea și pașii antrenării | sigur (lista celor care îl împing); tastele: dedus | `e25-revizie-os/CONSTATARI.md` Z3-1 |
| Poate o tastă opri rularea? | Esc da: driverul întreabă la fiecare tură de așteptare și iese curat. „Oprește antrenarea” merge pe același drum | sigur | `integrare/cyber-gpu/C-198/analiza_C-198_2.4.md` §4; jurnalul OS, 14 dec (P6-458) |
| Dar Esc scris într-o altă fereastră, sau Ctrl + C? | **Nu știu.** Până răspunde sesiunea OS, le tratez pe amândouă ca periculoase, oriunde ar fi scrise | — | întrebarea 1 |
| Ce se pierde la Esc? | Ce s-a lucrat de la ultimul punct: cel mult ~7 minute în faza pe bucăți (MĂSURAT, 24 dec: un punct la 7 min 2 s – 7 min 6 s), ~19 minute în faza pe simboluri (CALCUL: 4 000 × 273,4 ms + ~50 s de scriere) | sigur, dacă Esc nu scrie el un punct | `ciclu-20261224-1527.txt`; `HARTA-PAS.md` |
| O reia lista singură după Esc? | Nu: `reia` e pentru o rulare **tăiată** (pană, repornire), iar Esc e o oprire curată | probabil (la fel ca oprirea K2) | `RUNDA-4.md` R4-6 |
| Ce face lista după Esc? | Trece la rândul următor, iar rularea iese „NU A TERMINAT”. Două eșecuri la rând opresc coada | probabil (așa a fost la NaN-ul din 24 dec); coada: măsurat | `placa/coada-os-stare.md`, Q-25, Q-26 |
| Dar la o repornire în mijlocul rulării? | Cu `reia N`: continuă de la ultimul punct la pornirea următoare. Fără `reia`: lista se încheie „tăiată” | sigur; a doua: măsurat (Q-23) | jurnalul OS, 14 dec (P6-459); `placa/coada-os-stare.md` |
| Repornirea golește întâi discurile? | Cea a ceasului listei, nu | probabil | Z3-4 |
| Încetinește antrenarea cât tastează cineva? | Ecranul privit, cel mai greu caz: 1 002 ‰ (în pragul de 1 %). Tastele în plus: nemăsurat, probabil mult mai puțin decât ecranul | ecranul: măsurat; tastele: dedus | proba din 17 dec (C-198 2.4) |
| O rulare pe procesor (notele lui Kronos)? | Da, aceasta poate suferi: ținea 102–104 minute dintr-un ceas de 120. Orice program greu pornit atunci o poate împinge peste ceas, iar notele se pierd | mecanismul: sigur; depășirea: probabil | Z3-1 |

**Concluzia mea:** cât rulează o antrenare, privitul și câteva comenzi ușoare nu strică nimic; Esc strică sigur. Cât rulează notele, orice program greu pornit de mână e un risc.

## D. Ce îi trebuie lui Adrian ca să aibă control
| | Azi | Cu propunerea aceasta |
|---|---|---|
| cheia în telefon | o are | la fel |
| lista automată pe stick | **nu are voie să fie**: altfel controlul e refuzat toată pornirea | poate fi |
| placa | liberă | poate lucra, cu avertizare |
| comutatorul „control cu avertizare” | — | îl pornește Adrian **o dată, la tastatura calculatorului** (propun `telecomanda avertizare da`; `nu` îl oprește). Implicit: nu |
| parola de control | apare pe monitor; o citește **cineva de lângă calculator** | **la fel** |

**Fără el lângă calculator se poate azi:** privitul, prin rețeaua privată, în orice pornire. **Nu se poate:** controlul, din cauza ultimului rând. Cu avertizarea făcută, rămâne singura piedică. Cum pornește controlul când nu e nimeni acolo e hotărârea rezervată lui Adrian și centrului, în chat (nota de la 03:01); n-am scris aici o cale.

**Idee parcată (Adrian, 25 dec, 09:47: nu, rămâne doar cheia de azi).** Piedica ieftină cerută de centru, fără să schimbe felul de legare: cheia de azi rămâne pentru legare și privit, iar controlul cere **în plus un cod al lui Adrian**, pus de el la tastatura calculatorului și păzit ca fișierul cheii. Telefonul nu-l ține minte. După câteva coduri greșite, controlul rămâne închis până îl deschide cineva de la calculator. Pentru legarea de azi nu se schimbă niciun octet. Nu se construiește: a fost scoasă din pagină și din protocol; ce s-a scris stă în `cod/`.

## E. Ce cere de la sesiunea OS
Pașii, unul câte unul: `avertizare/README.md`; forma pe fir: `PROTOCOL.md` §14; nota: `predare/T2c-cyber-universe.md`. Întrebările:
1. Unde ajunge Esc cât rulează un rând al listei: la rulare, oricare ar fi fereastra din față, sau numai din consolă? Dar Ctrl + C?
2. La Esc, antrenarea scrie un punct de control înainte să se oprească?
3. Ce comenzi din Terminal opresc, repornesc sau pornesc ceva pe placă? Lista lor o știe doar OS-ul.
4. Se poate opri o comandă din Terminal înainte să ruleze, ca să întrebe? Dacă nu: refuzată prima dată, făcută dacă e scrisă din nou după „da”.

## F. Hotărârile
| Nr. | Întrebarea | Propunerea mea | Răspunsul centrului, 24 dec, 22:39 |
|---|---|---|---|
| 1 | Avertizarea și piedicile, așa cum sunt? | da | **da** |
| 2 | „Repornește” rămâne refuzată cât lucrează placa? | da | **da** |
| 3 | Fișierele așteaptă placa liberă? | da | **da** |
| 4 | Codul de control, în plus față de cheie? | da | **nu** (Adrian, 25 dec, 09:47: „4 nu pt ca doar eu am cheia acum”) |

**Probele:** `predictii/T2c.md`, `predictii/T2d.md`, `predictii/T2e.md`, `predictii/T2f.md`, `simulator/README.md` („T2-c” – „T2-f”). Totul **SIMULARE în cloud**.
