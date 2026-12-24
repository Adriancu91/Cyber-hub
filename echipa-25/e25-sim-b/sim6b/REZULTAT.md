# SIM-6b · „Vecinii din RAM” pe un model antrenat de 4 ori mai mult — rezultatul (2026-12-24 04:35, ora României)

**SIMULARE pe procesor (2 nuclee, în cloud), model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0).** Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Sarcina: nota centrului din 24 dec 00:47 (punctul 1). Pragul și predicția: `PREDICTIE.md` (commit 15544fde4, înaintea oricărei cifre).
Se verifică cu `python3 cod/raport6b.py` (din `echipa-25/e25-sim-b/`); cifrele: `rezultate/sim6b/` (`B0-s*-*.json`, `note-s*.json`).
Refacerea: `cod/aduce.py`, `cod/aduce6.py`, `cod/lant6b-antr.sh` (~2 h 40 min), apoi `cod/lant6b.sh 1` și `2` (~35 min fiecare).

## Paza liniei de bază
- Pierderea scade lin până la 12.000 de pași (cel mai mare salt în sus: +0,004 la 11.000, la s1). Nu se vede supraînvățare: nota tot scade la capăt.
- Antrenarea tăiată în 4 bucăți reluate din starea completă: **la pasul 3.000 ambele semințe refac la bit modelele din SIM-6** (s1 2,006211…, s2 1,999768…).
- **λ = 0 dă exact nota fără magazie** (egalitate la bit, ambele semințe, ambele magazii). Căutarea e exactă, cu același program ca la SIM-6.
- O singură mărime de model, deci comparația „mare față de mic” nu se aplică.

## Modelul mai bun
| pași | 1.500 | 3.000 | 4.500 | 6.000 | 7.500 | 9.000 | 10.500 | 12.000 |
|---|---|---|---|---|---|---|---|---|
| s1 (biți pe octet, proba întreagă, 640 de ferestre) | 2,1684 | 2,0062 | 1,9333 | 1,9000 | 1,8757 | 1,8652 | 1,8486 | **1,8403** |
| s2 | 2,1652 | 1,9998 | 1,9403 | 1,9108 | 1,8711 | 1,8627 | 1,8590 | **1,8445** |

## Tabelul (proba: aceleași 20.480 de poziții ca la SIM-6, din articole nevăzute nici de model, nici de magazie)
| braț | s1 | s2 | media | câștig | câștig / zgomot | SIM-6 (3.000 de pași) |
|---|---|---|---|---|---|---|
| fără magazie | 1,8428 | 1,8550 | 1,8489 | — | — | 2,0305 |
| (a) magazia doar A (2,59 mil. de poziții) | 1,7182 | 1,7277 | 1,7230 | **−6,8 %** | 10 × | −7,8 % |
| (b) magazia A + B (10,62 mil.) | 1,5716 | 1,5830 | 1,5773 | **−14,7 %** | 22 × | −14,2 % |

Zgomotul (cele două semințe, fără magazie, aceleași poziții): 0,0122 biți pe octet (0,66 %; la SIM-6 era 0,22 %).
Aleși pe reglaj (aceleași 77 de articole), la ambele semințe la fel: (a) k = 256, τ = 1/4 × mediana, λ = 0,4; (b) k = 256, τ = 1/4 × mediana, λ = 0,5.
Grila lărgită dinainte (`PREDICTIE.md`): λ și τ au ieșit **înăuntrul** grilei (nicio lărgire automată); **k a ieșit iar la margine (256, cât se păstrează)**.

## Verdictul după pragul scris de centru
**(b) RĂMÂNE:** −14,7 % la modelul antrenat de 4 ori mai mult (prag: ≥ 3 % și peste 2 × zgomotul), de 22 de ori zgomotul, λ = 0 identic. Pe fiecare sămânță: −14,7 % și −14,7 %.
Fără prag: **(a) −6,8 %** (de la −7,8 %); partea din câștig adusă de B: ~54 % (de la ~45 %).
În biți, câștigul (b) e 0,272 biți pe octet (la SIM-6: 0,288): în procente rămâne, în biți scade puțin.

## Împărțirea (context de 12 simboluri; doar lămurire)
| grupa | poziții | (a) s1 / s2 | (b) s1 / s2 | (b) la SIM-6 |
|---|---|---|---|---|
| context văzut în A | 5,0 % | −42,9 % / −43,5 % | −54,5 % / −55,6 % | −55 … −62 % |
| restul | 95,0 % | −5,8 % / −5,9 % | **−13,7 % / −13,6 %** | −12,6 % |
| văzut în A sau în B | 8,3 % | −25,5 % / −25,7 % | −59,6 % / −60,6 % | — |
| nevăzut nicăieri | 91,7 % | −5,6 % / −5,7 % | **−11,9 % / −11,9 %** | −11,0 % |

## Costul (un rând)
Căutarea exactă în A + B: **42–60 ms pe poziție** pe 2 nuclee (k = 256; mașina din cloud și-a schimbat viteza pe drum), față de sub 1 ms pentru modelul însuși; magazia **5,44 GB** pe 16 biți (A singur: 1,33 GB).

## Față de ce am crezut
Am prezis (b) −8 … −11 % și (a) −3 … −5 %: **am greșit — câștigul nu a scăzut deloc** la (b) și a scăzut puțin la (a). Modelul fără magazie a ieșit puțin mai bun decât am prezis (1,84 față de 1,85–1,92). Partea din B (peste jumătate) și grupele s-au potrivit în mare. Parametrii: λ și τ în ce am prezis; k mai mare.

## Ce n-a mers / limite
- **k a ieșit iar la marginea lui** (256): câștigul adevărat poate fi puțin mai mare; n-am mai lărgit (ar cere altă căutare).
- **Modelul e tot mic și tot departe de Kronos:** 1,85 biți pe octet aici, ~1,24 la Kronos. De la 2,03 la 1,85 câștigul a rămas, dar asta e o singură treaptă; nu se poate trage o linie sigură până la 1,24.
- Modelul mai mare (6 × 384 la 12.000 de pași) **nu s-a rulat** (~3 h pe sămânță; scris dinainte în `PREDICTIE.md` că nu încape înaintea SIM-5).
- Bucățile de antrenare au durat 18–22,5 minute (mașina a încetinit pe drum), puțin peste limita de 20.
- Zgomotul a crescut (0,66 %); câștigul e totuși de 22 de ori peste el.
- Proba e tot un sfert din nota obișnuită (160 din 640 de ferestre), din cauza timpului de căutare.

## Ce nu spune proba
Nu spune nimic despre Kronos mare, despre conversație, despre viteza pe placă sau despre cheile comprimate. Spune doar: la un model mic pe Wikipedia RO, când modelul învață de 4 ori mai mult (2,03 → 1,85 biți pe octet), câștigul vecinilor din RAM rămâne ~14–15 % pe text nevăzut, iar cu λ = 0 modelul e exact cel de dinainte.
