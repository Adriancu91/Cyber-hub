# SIM-6 · „Vecinii din RAM” la 4 × 256 — rezultatul (2026-12-24 00:40, ora României)

**SIMULARE pe procesor (2 nuclee, în cloud), model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0).** Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Sarcina: nota centrului din 23 dec 21:39 (pasul 3). Fișa și pragul: `echipa-25/e25-cercetas/fise/A-vecini.md`, copiat în `PREDICTIE.md` (scris înaintea cifrelor, commit 3774a9b4e).
Se verifică cu `python3 cod/raport6.py` (din `echipa-25/e25-sim-b/`); cifrele: `rezultate/sim6/` (`B0-s*.json`, `note-s*.json`, `extra-s*.json`).

## Paza liniei de bază
- Pierderea scade lin (3,89 → 2,50 → 2,29 → 2,17 → 2,09 → 2,04 → 2,01 la pașii 0…3.000). Sămânța 1 reface **la bit** S4-s1 din SIM-5 (2,006211…).
- Nota fără magazie, refăcută de programul magaziei pe toate cele 640 de ferestre: 2,0062 (s1), aceeași ca la antrenare.
- **λ = 0 dă exact nota fără magazie** (verificat în program, egalitate la bit, ambele semințe, ambele magazii).
- Căutarea e exactă: verificată pe o probă mică față de calculul direct (aceiași vecini, distanțe la 3 × 10⁻⁴ din ~200).
- O singură mărime de model, deci comparația „mare față de mic” nu se aplică aici.

## Tabelul (proba: 20.480 de poziții din articole nevăzute nici de model, nici de magazie)
| braț | s1 | s2 | media | câștig | câștig / zgomot |
|---|---|---|---|---|---|
| fără magazie | 2,0283 | 2,0327 | 2,0305 | — | — |
| (a) magazia doar A (2,59 mil. de poziții) | 1,8710 | 1,8734 | 1,8722 | **−7,8 %** | 36 × |
| (b) magazia A + B (10,62 mil.; B = 3,05 × A) | 1,7440 | 1,7402 | 1,7421 | **−14,2 %** | 65 × |

Zgomotul (cele două semințe, fără magazie, aceleași poziții): 0,0044 biți pe octet (0,22 %).
Aleși pe reglaj (77 de alte articole, 6.144 de poziții): (a) k = 64, λ = 0,3 / 0,4; (b) k = 64, λ = 0,4 / 0,5 (s1 / s2); τ = 0,25 × mediana (o dată 0,5).

## Verdictul după pragul scris
**(b) TRECE:** −14,2 % (prag: cel puțin 3 %), de 65 de ori zgomotul (prag: de 2 ori), λ = 0 identic. Pe fiecare sămânță: −14,0 % și −14,4 %.
Fără prag: **(a) −7,8 %**; **partea din câștig adusă de B: ~45 %** (−14,2 față de −7,8).

## Împărțirea cerută de centru (context de 12 simboluri văzut în A; doar lămurire)
| grupa | poziții | (a) s1 / s2 | (b) s1 / s2 |
|---|---|---|---|
| context văzut în A | 5,0 % | −41,8 % / −42,1 % | −55,4 % / −61,6 % |
| restul | 95,0 % | **−6,6 % / −6,6 %** | **−12,6 % / −12,7 %** |

Lămurire în plus, adăugată **după** ce am văzut cifrele lui s1 (nu era în predicție): cu grupele după „contextul apare în A **sau în B**” (8,3 % din poziții), pe cele 91,7 % nevăzute nicăieri câștigul lui (b) e tot **−11,0 %** (ambele semințe) — deci nu vine doar din șabloane repetate la 12 simboluri (`extra-s*.json`, `cod/extra6.py`).

## Față de ce am crezut
Am prezis (b) −3 … −6 % și (a) −1 … −3 %: **a ieșit de peste două ori mai bine.** Pe grupe am prezis rest −1 … −3 %; a ieșit −12,6 %. Partea din B (~jumătate) s-a potrivit. E un rezultat neașteptat, deci de judecat cu grijă (vezi mai jos).

## Ce n-a mers / limite
- **Toți parametrii aleși sunt la marginea grilei** scrise dinainte (k = 64 cel mai mare, τ cel mai mic, la s2 și λ = 0,5 cel mai mare): câștigul adevărat poate fi și mai mare; n-am lărgit grila după cifre.
- **Modelul e mic și puțin antrenat** (3.000 de pași × 2.048 de simboluri ≈ 2,4 treceri prin A): magazia ține minte ce greutățile n-au apucat. La un model antrenat mult, câștigul e de așteptat mai mic (fișa citează −5 % la un model de 247 M); aici nu am măsurat asta.
- Proba e un sfert din nota obișnuită (160 din 640 de ferestre), din cauza timpului de căutare.
- **Costul:** magazia (b) = 5,4 GB pe 16 biți la 10,6 mil. de poziții; scoaterea cheilor ~6 min; căutarea exactă ~54 ms pe poziție pe 2 nuclee (față de sub o milisecundă pentru modelul însuși) — fără comprimare nu e folosibilă la răspuns.
- Wikipedia are multe articole după același tipar; împărțirea pe 12 simboluri nu prinde tiparele mai scurte (de ex. aceeași frază cu alt nume de sat).

## Ce nu spune proba
Nu spune nimic despre Kronos mare, despre conversație sau despre viteza pe placă; nici dacă merge cu cheile comprimate. Spune doar: la un model mic, pe Wikipedia RO, amestecul cu vecinii din RAM scade biții pe octet cu ~14 % pe text nevăzut, iar cu λ = 0 modelul rămâne exact cel de dinainte (merge și fără).
