# Proba D — formulările (SIMULARE pe procesor, model 4 × 256) — REZULTAT

**Pe scurt:** (în lucru) runda întâi NU TRECE, dar paza arată că (b) n-a apucat să țină minte faptele; runda a doua, cu bugetul lung, rulează.

Totul e SIMULARE pe un procesor cu 2 fire, pe un model mic (4 × 256, ~3,6 mil. de parametri, vocabular 1.776 făcut din textul
lumii) și pe o lume inventată (`genereaza.py`, sămânța 2026): nu promite nimic pentru Kronos și nu spune nimic despre placă.
Predicția și cele două adaosuri (scrise înaintea cifrelor lor): `PREDICTIE.md`. Pragul, din fișă, neschimbat: **trece dacă
(b) ≥ 2 × (a) și (b) − (a) > 3 × zgomotul dintre semințe**. Nota = potrivire exactă pe întrebările celor 1.000 de oameni
nevăzuți la întrebări (6.000 de întrebări). „Memoria” = paza: pe biografia văzută, textul până la valoare → valoarea (500 de
oameni nevăzuți la întrebări, ~2.700 de fapte). Nota pe jumătatea văzută = întrebările pe care le-a învățat (6.000).
**Ghicitul orb** (mereu răspunsul cel mai des din jumătatea văzută): **2,1 %** în medie (data 0 %, orașul firmei 5,6 %).

## Runda întâi — 2.400 de pași de pregătire + 400 de întrebări (lot 16 × 128), (c) neîncercat
| braț | sămânța | memoria | nota nevăzută | nota văzută | cât a durat |
|---|---|---|---|---|---|
| (a) o formulare | 1 | 86,2 % | **4,08 %** | 81,4 % | 14,7 min |
| (a) o formulare | 2 | 85,9 % | **4,47 %** | 65,2 % | 17,2 min |
| (b) 5 formulări + amestecat | 1 | 21,8 % | **4,47 %** | 33,9 % | 17,0 min |
| (b) 5 formulări + amestecat | 2 | 29,2 % | **3,65 %** | 48,8 % | 24,6 min* |

Media (a) 4,28 %, (b) 4,06 %; zgomotul 0,82 puncte. **La prag: NU TRECE** ((b) e chiar puțin sub (a)).
**Dar paza spune că runda nu judecă ideea:** (b) n-a ținut minte faptele (memoria 22–29 %, față de 86 % la (a)), iar la (a2)
nici întrebările văzute nu s-au prins destul (65 % < 80 %, paza mea). Ambele brațe stau aproape de ghicitul orb (~2× peste el).
Ce arată totuși: **cu aceleași simboluri, 5 formulări se țin minte mult mai greu decât una** (pierderea la capăt 0,83 la (b),
~0,35 la (a)) — un cost real, de pus în socoteală la Kronos. *(b2) a mers mai încet pentru că am rulat alături, din greșeală,
o verificare mică a reluării; cifrele nu se schimbă de la asta (bugetul e în pași), doar ora.

## Runda a doua — în lucru (bucățile în `rezultate/runda2/`)

## Ce nu spune proba
- Nimic despre Kronos sau despre placă: model de ~35 de ori mai mic decât cel din lucrare, 2.000 de oameni (nu 100.000),
  5 formulări pe atribut (nu ~50), numele întreg în fiecare propoziție la toate brațele (în lucrare asta singur urca (a) mult).
- Nimic despre faptele din Wikipedia (mai murdare, fără 6 atribute fixe) și nimic despre textul românesc legat.
- O singură lume, 2 semințe: zgomotul e măsurat pe 2 puncte, deci e o margine de jos.

## Cum se reface
Din `echipa-25/e25-cercetas/proba-d/`, cu Python 3 și PyTorch pentru procesor:
`python3 genereaza.py` (lumea, în `/home/claude/proba-d-date`, ~5 MB, nu stă în hub), apoi `bash lant.sh` (runda întâi,
~15 min pe braț) și `bash lant2.sh` (runda a doua, ~45 min pe braț, în bucăți de 1.800 de pași, starea între bucăți local).
Rezultatele: `rezultate/*.json` (runda întâi), `rezultate/runda2/` (bucățile și brațele întregi). Nu rula altceva alături:
două procese pe 2 fire se încetinesc mult (cifrele rămân aceleași, doar durata crește).
