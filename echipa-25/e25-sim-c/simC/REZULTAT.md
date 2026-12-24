# SIM-C „ordinea treptelor” — REZULTATUL (nota centrului din 24 dec 2026, 20:40)

**SIMULARE pe procesor**, model mic 4 × 256, fereastra 128, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0, `cod/aduce.py`, 8 MB).
O noapte de 1.200 de pași, lot 16, rețeta de azi (încălzire 5 %, vârf 1e-3 până la 75 %, răcire liniară). Toate brațele văd
**aceleași 19.200 de ferestre, câte o dată**; diferă doar ordinea. Montajul, măsura greutății și pragul: `PREDICTIE.md`
(scrisă și pusă în hub înaintea rulărilor). Tabelele le reface `python3 cod/analizaC.py` doar din `rezultate/simC/*.json`;
cifrele, `cd cod; python3 aduce.py /home/claude/sim-date; bash lantC.sh A:1 A:2 B:1 B:2 C:1 C:2` (~55 min).

**Greutatea** unei ferestre = media lui −log₂ p(simbol), p = frecvența simbolului în tot textul de antrenare (multe simboluri rare = greu).
(A) amestecat; (B) ușor → mediu → greu, 400 de pași pe treaptă; (C) = B cu 20 % din locurile fiecărei trepte noi schimbate cu
ferestre din treptele trecute.

## Nota la sfârșitul nopții (biți pe octet pe proba nevăzută; mai mic = mai bine)
| braț | s1 | s2 | media | față de A | greutatea pe treimile nopții |
|---|---|---|---|---|---|
| A | 2,2084 | 2,2040 | 2,2062 | — | 10,16 / 10,16 / 10,16 |
| B | 2,2023 | 2,1869 | 2,1946 | **−0,0116** | 9,87 / 10,16 / 10,45 |
| C | 2,2005 | 2,1879 | 2,1942 | **−0,0120** | 9,97 / 10,14 / 10,37 |

Zgomotul z = |A(s1) − A(s2)| = 0,0045; pragul: media ≤ 2,2062 − 2 × 0,0045 = 2,1973.
Pe aceeași sămânță față de A: B −0,0062 / −0,0171; C −0,0079 / −0,0161 (toate patru de partea bună).

## Verdictul după pragul scris înainte
**B bate A** (−0,0116 față de 2z = 0,0089) și **C bate A** (−0,0120). Predicția mea (B pierde, C nu bate A) a fost **greșită**.

## Dar câștigul nu vine de unde spune numele „ușor întâi”
Pe parcurs (media semințelor):

| pas | 100 | 300 | 500 | 700 | 900 | 1.000 | 1.100 | 1.200 |
|---|---|---|---|---|---|---|---|---|
| A | 3,086 | 2,693 | 2,525 | 2,414 | 2,338 | 2,290 | 2,237 | 2,206 |
| B | 3,074 | 2,737 | 2,543 | 2,426 | 2,329 | 2,276 | 2,225 | 2,195 |
| C | 3,083 | 2,709 | 2,535 | 2,423 | 2,332 | 2,272 | 2,225 | 2,194 |

(Toți pașii, din 100 în 100: `analizaC.py`.) Cât timp B învață textul ușor (pașii 100–800)
e **mai slab** decât A pe probă (până la +0,044 la pasul 300). B trece înaintea lui A abia între pașii 800 și 900, adică în treapta grea
(pașii 800–1.200), care la noi cuprinde toată răcirea (pașii 900–1.200). Deci ce ajută aici e, probabil, **ce text vede modelul în răcire**
(textul cu simboluri mai rare), nu ordinea „ușor → greu” în sine. C (amestecul de 20 %) nu schimbă nimic față de B (−0,0004).

## Verificare cu sămânța 3 (adăugată DUPĂ ce am văzut cifrele de mai sus; verdictul după prag rămâne cel de sus)
| | A | B | C |
|---|---|---|---|
| s3 | 2,1931 | 2,1842 | 2,1910 |
| media pe 3 semințe (abaterea) | 2,2018 (0,0079) | 2,1911 (0,0098) | 2,1931 (0,0066) |
| față de A pe aceeași sămânță (s1, s2, s3) | — | −0,0062, −0,0171, −0,0089 | −0,0079, −0,0161, −0,0022 |

- **Zgomotul era mai mare decât arătau două semințe:** A(s3) a ieșit cu 0,011 sub A(s1) și A(s2); între semințe, A se împrăștie
  cu ~0,008, nu cu 0,0045. Socotit cu împrăștierea pe 3 semințe, media lui B (−0,0107) ar fi „nedovedit” după regula 2 × zgomotul.
- Ce rămâne tare: **pe fiecare sămânță, B e mai bun decât A** (3 din 3, −0,011 în medie). C: 3 din 3 de partea bună, dar la s3
  doar −0,002. Deci: B probabil ajută puțin (~0,01), C nu adaugă nimic peste B.

## Ce n-a mers
- Predicția (B pierde) a fost greșită. Zgomotul din 2 semințe (0,0045) a fost prea mic față de cel adevărat (~0,008).
- Paza liniei de bază: pierderea lui A scade de la ~7,93 la ~4,70 (pe câte 25 de pași), cu o singură urcare mică (>0,05) la fiecare
  sămânță, la început; nicio greșeală găsită. Un singur model, deci fără încrucișare de mărimi.

## Ce nu spune proba
- Nu desparte „ușor întâi” de „greu în răcire”: la noi treapta grea a căzut exact peste răcire. **Propun SIM-C2** (un braț, 3 semințe):
  totul amestecat ca A, dar ferestrele celei mai grele treimi puse în ultimii 400 de pași. Dacă iese cât B, câștigul e al răcirii.
- Greutatea e o singură măsură (simbolurile rare), cu trepte apropiate (9,87 / 10,16 / 10,45); lungimea frazei n-am încercat-o.
- O noapte de 1.200 de pași, 8 MB de text, un model de 4 × 256, toate ferestrele văzute o dată. Nu spune nimic despre nopțile
  lungi ale lui Kronos, despre ferestrele repetate sau despre cele 12 trepte ale hărții bibliotecii. E SIMULARE: nu promite nimic.
