# „Memoria numărată”, pasul 2: tabelul la IEȘIRE (raportul pentru centru)

Proiectul de studii, 24 dec 2026 (completat la 07:30 cu rularea cu două treceri). Este SIMULARE pe procesorul containerului, fără placa workstation-ului, fără Kronos și fără alt AI.
Cifrele sunt **MĂSURATE** pe probă, în biți pe octet (mai mic = mai bine), dacă nu scrie altfel. Setările au fost scrise înainte de orice cifră, în `SETARI-DINAINTE.md`. Codul e în `cod/`, iar cifrele brute în `rez/`.

## Verdictul
- **Q1 (ajută): TRECE.** La 6×384 cu T2′, B0 are 1,5848 (media celor două semințe), iar amestecul la ieșire are 1,3536. Asta înseamnă **−14,6 %**. Pragul cerea −3 %, iar de două ori zgomotul e 0,50 %. Pe textul nevăzut (85 %), câștigul e **−12,1 %**, iar de două ori zgomotul grupei e 0,44 %.
- **Q2 (merge și fără): TRECE.** Cu λ = 0, nota e 1,582844 și 1,586827, exact cât B0. Cea mai mare diferență pe o poziție este 2,2·10⁻¹⁶ nat, adică doar rotunjirea calculatorului. Modelul nu se antrenează cu tabelul, deci fără tabel este exact B0.
- **Q3 (cât vine din textul B), fără prag:** cu T1, numărat doar pe A, câștigul e **−8,2 %** (pe nevăzut −6,7 %). Aproximativ 56 % din câștig vine din numărarea textului pe care modelul îl citește deja. Restul de 44 % vine din textul B în plus.
- **După regula din PASUL-2, ideea merge la centru pentru proba pe forma lui Kronos.** Hotărăsc Adrian și centrul.

## Lucrul neașteptat
Tabelul pus **la ieșire**, fără nicio antrenare, dă **același câștig ca la intrare** (−14,6 % față de −14,4 % la pasul 1) și nu creează nicio dependență. Modelul care „învăța să folosească tabelul” la pasul 1 nu câștiga nimic în plus. Plătea doar cu dependența (+12,5 % fără tabel).

## Tabelul pe mărimi (media celor două semințe B0; λ și α alese doar pe reglaj)
| Mărime | B0 | Zgomot B0 | T1: amestec (nevăzut) | T2′: amestec (nevăzut) | T2′ cu λ după context | α / λ ales (T1; T2′) |
|---|---|---|---|---|---|---|
| 2×128 | 1,8269 | 0,20 % | 1,5753 −13,8 % (−11,6 %) | 1,4442 −21,0 % (−17,9 %) | 1,4399 −21,2 % | 2 / 0,45; 2 / 0,55 |
| 4×256 | 1,6334 | 0,31 % | 1,4808 −9,3 % (−7,6 %) | 1,3727 −16,0 % (−13,4 %) | 1,3668 −16,3 % | 1 / 0,35; 1 / 0,45 |
| 6×384 | 1,5848 | 0,25 % | 1,4551 −8,2 % (−6,7 %) | 1,3536 −14,6 % (−12,1 %) | 1,3471 −15,0 % | 0,5 / 0,3; 1 / 0,45 |

- Nicio alegere n-a căzut la marginea grilei, deci n-a trebuit lărgită.
- Ambele semințe au ales aceleași α și λ la fiecare mărime.
- **Tabelul singur** (fără model) are 1,850 cu T2′ și 2,135 cu T1. E mai slab decât modelul, dar nu cu mult.
- **Brațul 2 (λ după context)** mai aduce doar 0,3–0,4 %, cu 17 celule alese pe reglaj. Nu merită complicația.

## Văzut (15 %) / nevăzut (85 %), aceleași poziții ca la pasul 1
| Mărime | T2′ văzut | T2′ nevăzut | T1 văzut | T1 nevăzut | Zgomot B0: văzut / nevăzut |
|---|---|---|---|---|---|
| 2×128 | −46,3 % | −17,9 % | −32,3 % | −11,6 % | 0,42 % / 0,17 % |
| 4×256 | −39,1 % | −13,4 % | −24,8 % | −7,6 % | 1,01 % / 0,23 % |
| 6×384 | −37,3 % | −12,1 % | −22,2 % | −6,7 % | 0,53 % / 0,22 % |

## Unde ajută (6×384, T2′, sămânța 2)
| Ținta | Din poziții | Câștig | Parte din câștigul total |
|---|---|---|---|
| Continuare de cuvânt (simbolul nu începe cu spațiu) | 55,8 % | −25,7 % | 73 % |
| Început de cuvânt (fără nume și cifre) | 31,3 % | −6,6 % | 18 % |
| Nume (spațiu + majusculă) | 8,8 % | −8,2 % | 8 % |
| Cifre | 4,1 % | −4,7 % | 1 % |

**Atenție:** cea mai mare parte a câștigului e la **terminarea cuvintelor**. Asta vine din vocabularul mic (4.096 de simboluri), unde un cuvânt e tăiat în multe bucăți. Kronos are 16.384, deci mai puține bucăți de cuvânt, iar câștigul acolo va fi probabil mai mic (PRESUPUS).

## Costuri (MĂSURATE, procesorul containerului)
- **Memorie:** T2′ ocupă 900 MB în RAM (construit în 335 s), iar T1 170 MB. Prezicerea modelului nu se schimbă.
- **Timp:** căutarea în tabel ia ~0,001 ms pe poziție (0,0009–0,0015), calculată pe tot textul deodată. Amestecul înseamnă câteva înmulțiri pe poziție. Pentru comparație, modelul 6×384 ia ~0,33 ms pe poziție pe un nucleu.
- **Antrenare: zero.** Se aleg doar două numere (α, λ) pe 1,28 M simboluri de reglaj, în câteva secunde.

## Predicția centrului față de ce a ieșit
| | Centrul credea | A ieșit |
|---|---|---|
| T2 la 6×384 | −5 … −10 % | **−14,6 %** |
| T2 pe nevăzut | −3 … −7 % | **−12,1 %** |
| T1 la 6×384 | −2 … −5 % | **−8,2 %** |
Toate trei au ieșit peste interval.

## Limita 2 de la pasul 1: date puține, citite de mai multe ori
Am rulat B0 4×256 cu **două treceri prin A** (16.160 de pași, sămânța 1, 4 nuclee). Nota pe probă a ieșit **1,4422**, față de 1,6309 cu 4.000 de pași. În ultimii 1.000 de pași a mai scăzut doar 0,47 %, deci **aproape de plafon** (regula de la pasul 1 cerea sub 0,5 %).

| 4×256, o singură sămânță | B0 | T1: amestec (nevăzut) | T2′: amestec (nevăzut) | T2′ văzut |
|---|---|---|---|---|
| 4.000 de pași (½ trecere) | 1,6309 | −9,3 % (−7,6 %) | −15,9 % (−13,4 %) | −39,0 % |
| 16.160 de pași (2 treceri) | 1,4422 | **−4,8 % (−3,8 %)** | **−10,4 % (−8,6 %)** | −29,3 % |

- **Da, câștigul lui T1 scade la jumătate** când modelul citește de două ori tot textul pe care s-a numărat tabelul. Asta e cazul lui Kronos. Câștigul nu dispare: rămâne −4,8 %, peste pragul de 3 %, chiar și fără text în plus.
- Câștigul lui T2′ (cu text în plus) scade de la −16 % la −10,4 %.
- Și aici λ = 0 dă exact B0 (diferența cea mai mare pe o poziție: 2,2·10⁻¹⁶ nat). λ ales pe reglaj a scăzut de la 0,45 la 0,35 (T2′) și de la 0,35 la 0,2 (T1).
- Unde ajută: tot terminarea cuvintelor duce câștigul (69 %), cu −18,5 % pe acele poziții.
- **Notă cinstită:** la T1, α ales a căzut la marginea grilei (0,25). Am lărgit grila (0,03125 … 2) doar pe reglaj, iar 0,25 a rămas cel mai bun, deci cifra nu se schimbă. Greșeala mea: scriptul a afișat cifra pe probă în aceeași rulare, înainte de lărgire, nu după.

## Limite (de citit înainte de cifre)
1. **Modelele B0 sunt slabe și neplafonate** (pasul 1: au mai scăzut cu 3–4 % în ultimii 1.000 de pași). Un model mai bun lasă mai puțin de câștigat. Câștigul scade cu mărimea (−21 % → −16 % → −14,6 %), dar scăderea încetinește.
2. **Departe de Kronos:** vocabular 4.096 (Kronos 16.384), context de 128 (Kronos 512), cel mult 12 M parametri (Kronos 98 M). Vezi și „Unde ajută”.
3. **Reglajul a fost luat din B**, pentru că nu mai rămăsese niciun articol liber. De aceea T2′ e T2 fără acele 2.000 de articole (0,7 % din B).
4. **6×384 B0 sămânța 1 a fost reantrenată** cu aceleași setări, pentru că nu fusese salvată. A ieșit 1,58284 față de 1,58243 la pasul 1 (diferență 0,03 %), pe 3 nuclee în loc de 4.
5. 15 % din probă se repetă identic în A sau B. Asta e acoperit de împărțirea văzut / nevăzut.
6. Pentru Kronos, la folosire, tabelul trebuie căutat pe procesor la fiecare simbol generat. Aici a fost măsurat doar pe tot textul deodată, nu simbol cu simbol.

## Ce propun centrului pentru proba pe forma lui Kronos (de hotărât de Adrian și centru)
- Doar brațul 1: un singur λ și un singur α, aleși pe o bucată de reglaj. Brațul 2 aduce prea puțin.
- Tabelul numărat din textul lui Kronos, eventual și din text în plus (cum e FineWeb-2 ro, care cere „da” pentru descărcare). Cu vocabularul de 16.384 și modelul de 98 M parametri, prima întrebare e cât rămâne din câștig.
- Kronos nu se schimbă deloc: amestecul se face după ieșirea lui și se poate opri oricând (λ = 0).
