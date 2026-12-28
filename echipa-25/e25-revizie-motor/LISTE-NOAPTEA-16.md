# Listele primei nopți la 16 × 768 (`e25-noaptea-1/LISTE/`) — citirea reviziei motorului (sesiunea 60)
**Scris:** 2026-12-28 21:05–21:25 (ora României), `e25-revizie-motor`, cloud, fără placă. Predarea `e25-noaptea-1` → `e25-revizie-motor` (`stare/e25-noaptea-1.md`): întâi `LISTE/A-economii.txt` și `LISTE/B-economii.txt`.
Am citit: listele, `LISTE/CITESTE.md`, `LISTE/DOVADA.txt`, `CE-LIPSESTE.md`, `DIMINEATA-DE-6.md`; codul OS la `b5bc6f0` (candidatul listelor) și `main` `e34476c`; rapoartele PF-4 și ale nopții 2 (`rezultate/2026-12-26-workstation-noaptea2/REZULTAT.md`). Nimic nu pornește de aici.

## 1. Pe scurt
- **A-economii** (693 o., sha256 `4a4d534a…1a16`) și **B-economii** (668 o., `ee16d191…465b`): sumele din `DOVADA.txt` se potrivesc cu fișierele (am refăcut `sha256sum`). Rândurile de antrenare sunt cele ale probelor A3 / A4 / PF-4, fără `--mareste-16` și fără `--trecere-proba` (deci trecerea la 7.296 s, a rețetei). **Bune ca formă.**
- **L60-1 (sigur la mecanism, CALCUL la ore): `ore-max 10` ajunge; noaptea NU ține 12,4 ore.** Rularea se oprește la bugetul rețetei (18.240 s de ceas), nu la `--pasi-513 170000`. Cu vitezele măsurate la 16 × 768 asta e **~95.000 de pași, ~5,8 ore de listă**. `CE-LIPSESTE.md` nr. 3 și `DIMINEATA-DE-6.md` r. 38 („noaptea nu ajunge la buget într-o singură pornire”) trebuie îndreptate.
- **L60-2 (probabil):** heap-ul procesorului pe o noapte de 16 × 768 în două rânduri în aceeași pornire: ~6 GiB din 8 (PF-4 MĂSURAT: 5.951). Merge. La 24 × 768 nu (vezi `PF4-RAPORT.md` R60-1).
- **L60-3 (sigur):** scrierea unui punct cere pe disc loc liber pentru încă un punct întreg (`.nou`, 1.446 MiB) și nu verifică locul dinainte. `antrenare punct-deoparte` îl verifică (copia de la A).
- **L60-4 (probabil):** un pachet care are deja 16 straturi (listele fără `-mareste16`) n-a fost văzut niciodată pe placă: toate probele de 16 × 768 au pornit dintr-un pachet de 12, crescut cu `--mareste-16`.

## 2. L60-1 — cât ține noaptea
- **Oprirea:** rata fiecărui pas e `ClockLr::at(secundele de la pasul 1, bugetul)`, din `pachet/reteta.json` (`-1909` r. 220: vârf 6e-4, încălzire 912 s, răcire 4.560 s, **buget 18.240 s**). La buget rularea se oprește, oricâți pași ar mai cere rândul. Văzut pe placă: noaptea 2 s-a oprit „la buget” după pasul 117.064, ceasul 18.240,6 s (`noaptea2/REZULTAT.md` r. 13), cu `--pasi-513 170000`. **Sigur.**
- **Pașii la 16 × 768 (CALCUL din MĂSURAT la PF-4):** pe bucăți 7.296 s / 0,1147 s ≈ **63.600**; pe simboluri (18.240 − 7.296) s / 0,3491 s ≈ **31.350**. Total **~95.000** (±2 %, cât variază pasul).
- **Ceasul de perete:** 18.240 s de pași + ~25 de puncte × ~62 s (1.550 s) + partea fixă a celor două porniri (~860 s, A4 / PF-4) + capetele listei (copia, sumele, modelul pe stick: câteva minute) ≈ **20.900 s ≈ 5,8 ore**. Cu `ore-max 10` rămân ~4 ore rezervă. 
- **Ce schimbă socoteala:** doar alt buget în `reteta.json` al pachetului nou de 16 straturi (Kronos, ciorna linia nouă). La alt buget B: pașii ≈ 63.600 + (B − 7.296) / 0,349 (dacă faza pe bucăți rămâne 40 % din buget, se mută și ea). `--pasi-513 170000` e doar un plafon care nu se atinge.
- **Unde se citește dimineața:** la rândul 2, `capatul rularii: DA (oprita: buget)` la `antrenare punct-513` de la capăt și ceasul ~18.240 s.

## 3. L60-2 — heap-ul pe noapte
- Cele două rânduri de antrenare rulează în aceeași pornire a OS-ului (ca la PF-4: `testul pe placa nr. 1 / nr. 2 in aceasta pornire`). Heap-ul mapat nu scade între ele.
- La PF-4 (aceeași formă, 9 puncte): capătul **5.951 MiB** din `HEAP_MAX` = 8.192 MiB. Fiecare punct ține 3 copii ale lui în heap (R60-1), dar după primele puncte locul se refolosește: la rândul 2, 3 puncte au adus o singură creștere (+482 MiB).
- Noaptea are ~25 de puncte. **Probabil** rămâne sub ~6,5 GiB. Se citește în `…-procesorul-513.txt` r. 1 al fiecărui rând: `dupa pasi … din N MiB mapati`; peste ~7.500 la rândul 1 ar fi un semn rău.
- `antrenare punct-deoparte` copiază în bucăți (`antrenare_model513.rs` r. 1020–1034 pe `b5bc6f0`, `BLOCK`), deci nu ridică heap-ul înaintea nopții. **Sigur.**

## 4. L60-3 — locul pe disc
- **Scrierea punctului** (`punct_control.rs` r. 331–362): scrie întâi `punct.ck.nou` cu tot punctul, îl recitește, abia apoi înlocuiește `punct.ck`. Pe drum **nu se verifică locul liber**. Deci pe disc trebuie să fie, tot timpul nopții, loc pentru `punct.ck` (1.446 MiB la 16 straturi; azi stă acolo cel de 12, de 1.121 MiB) **plus încă 1.446 MiB** pentru `.nou`. **Sigur.**
- Dacă nu e loc: scrierea pică, `punct.ck` vechi rămâne întreg (Z4-1 / P6-594, `Z42-d21e348.md`). Ce face rularea după aceea e Z4-2 / R56-2, deja la OS.
- **La A**, `antrenare punct-deoparte` verifică singur locul (r. 1006–1010: mărimea + 64 MiB) și spune `NU` fără să scrie nimic; atunci `antrenare punct-nou` e REFUZAT (T54-1, r. 635) și noaptea nu scrie peste punct. **Sigur.** Copia e a punctului de 12 straturi: **1.121 MiB**, nu ~1,4 GB cum scrie `CE-LIPSESTE.md` nr. 14.
- **Socoteala pentru centru (CALCUL, fără să știu mărimea discului):** la A, după copie, noaptea mai cere ~1.446 + ~325 (punctul crește de la 12 la 16 straturi) ≈ 1,8 GiB liberi. Pe disc mai stau deja `punct-proba.ck` (1.446 MiB după PF-4; **2.095 MiB** dacă rulează proba de 24 × 768), copia 88.000 (1.121), modelele. Un rând care arată locul liber înaintea nopții ar închide întrebarea (`antrenare punct-deoparte` îl scrie doar când refuză).

## 5. L60-4 — pachetul de 16 straturi n-a fost văzut pe placă
- A3, A4, PF-4, I16, GC: toate cu `--start-pachet --mareste-16` din pachetul S230 (12 straturi). N-am găsit niciun raport cu un pachet care are deja 16 straturi. **Probabil** merge (poarta, arena și pașii sunt aceiași; diferă doar de unde vin greutățile de start), dar **verificările 1–2 din `B-PORNIRE.md`** (suma startului, forma) se mută pe pachetul nou și trebuie citite în raport: rândul cu suma `start_f32` și forma `16 straturi`, **fără** rândul `marit`.
- Pentru listele `-mareste16` (pachet de 12 crescut) nu e nimic nou față de PF-4.

## 6. Ce e bine și nu trebuie schimbat
- Ordinea la A: `antrenare punct-513` · `punct-deoparte` · `punct-nou 117064` · rândul de două ori · `antrenare punct-513` · `model-pe-stick`. Un `NU` la copie oprește scrierea peste punct (T54-1). **Sigur.**
- Rândul 2 identic cu rândul 1: cel care trece pe simboluri din punctul de la capătul fazei pe bucăți (văzut la PF-4, la bit cu mecanismul). **Sigur.**
- `--garda-creste 250`, paza și economiile: aceleași cuvinte ca la PF-4 / A4, care au trecut pe placă.
- `reia 2` acoperă o cădere de pornire; rândul 2 reia din ultimul punct (văzut la nopțile de 12 straturi).

## 7. Celelalte 10 liste
Le citesc după ce hotărăște Adrian, cum cere predarea. Pe scurt, din aceeași citire: listele „fără economii” nu au nicio probă pe placă la 16 × 768 (de acord cu `CITESTE.md`); listele Z le las sesiunii OS (`CE-LIPSESTE.md` nr. 15).

Nu e o slăbiciune de siguranță.
