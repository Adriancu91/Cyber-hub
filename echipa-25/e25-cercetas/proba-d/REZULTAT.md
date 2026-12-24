# Proba D — formulările (SIMULARE pe procesor, model 4 × 256) — REZULTAT

**Pe scurt (2026-12-24 05:50): la prag NU TRECE, în ambele runde.** În runda a doua (bugetul lung, paza trecută: toate
brațele țin minte ~100 % din biografii) cele 5 formulări dau în medie **46,7 %** față de **8,5 %** cu o formulare (de 5,5 ori,
iar fiecare sămânță (b) bate fiecare sămânță (a) de cel puțin 3 ori), dar cele două semințe (b) diferă cu **29 de puncte**
(32,2 % și 61,2 %), deci a doua jumătate a pragului ((b) − (a) > 3 × zgomotul) cade. După regula comună: **nedovedit**.
Direcția e cea din lucrare; mărimea câștigului e nesigură. Runda întâi (bugetul scurt) n-a judecat ideea: (b) n-apucase să țină minte.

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
| (b) 5 formulări + amestecat | 2 | 29,2 % | **3,65 %** | 48,8 % | 24,6 min* (peste limita de 20) |

Media (a) 4,28 %, (b) 4,06 %; zgomotul 0,82 puncte. **La prag: NU TRECE** ((b) e chiar puțin sub (a)).
**Dar paza spune că runda nu judecă ideea:** (b) n-a ținut minte faptele (memoria 22–29 %, față de 86 % la (a)), iar la (a2)
nici întrebările văzute nu s-au prins destul (65 % < 80 %, paza mea). Ambele brațe stau aproape de ghicitul orb (~2× peste el).
Ce arată totuși: **cu aceleași simboluri, 5 formulări se țin minte mult mai greu decât una** (pierderea la capăt 0,83 la (b),
~0,35 la (a)) — un cost real, de pus în socoteală la Kronos. *(b2) a mers mai încet pentru că am rulat alături, din greșeală,
o verificare mică a reluării; cifrele nu se schimbă de la asta (bugetul e în pași), doar ora.

## Runda a doua — 7.200 de pași de pregătire + 1.200 de întrebări (hotărâtă înaintea cifrelor ei, `PREDICTIE.md`, adaosurile)
| braț | sămânța | memoria | nota nevăzută | nota văzută | cât a durat (4 bucăți) |
|---|---|---|---|---|---|
| (a) o formulare | 1 | 100,0 % | **10,38 %** | 99,5 % | 43,0 min |
| (a) o formulare | 2 | 100,0 % | **6,67 %** | 99,2 % | 46,1 min |
| (b) 5 formulări + amestecat | 1 | 99,9 % | **32,15 %** | 99,4 % | 45,2 min |
| (b) 5 formulări + amestecat | 2 | 99,9 % | **61,20 %** | 99,6 % | 48,2 min |

- **Paza trece:** pierderea scade lin la toate; memoria biografiilor ~100 % la toate brațele; întrebările văzute ~99 %.
  Memoria pe drum (la 1.800 / 3.600 / 5.400 de pași): (a) 62 / 98 / 100 %, (b) 6–9 / 74–92 / 99–100 % — (b) se ține minte mai
  încet, dar ajunge. Cu ea prinsă, diferența la nevăzuți e doar extragerea: exact ce măsoară ideea.
- **Pragul:** (a) 8,53 %, (b) 46,67 %; (b) ≥ 2 × (a): **da** (de 5,5 ori). Zgomotul = cea mai mare diferență între semințe
  = **29,05 puncte** (la (b); la (a) 3,71); (b) − (a) = 38,15 < 3 × 29,05 = 87,15: **nu**. → **NU TRECE**; diferența e și sub
  2 × zgomotul, deci după `SIMULARI-COMUN.md` se scrie **„nedovedit”**.
- **Pe atribute (nevăzuți):** (a) aproape doar universitatea (18–19 %) și, la o sămânță, firma (24 %); data ~0 %.
  (b) urcă la toate, și la dată (15–23 %); cel mai sus specializarea și firma (48–83 %). Orașul firmei nu iese mai ușor decât
  firma, deși ține de ea: modelul nu leagă cele două fapte.
- **Ce n-a mers:** zgomotul la (b) e foarte mare — o sămânță a „găsit” extragerea mult mai bine decât cealaltă, la aceeași
  memorie. Cu 2 semințe nu se poate spune cât de mare e câștigul, doar că (b) n-a ieșit niciodată sub de 3 ori (a).
  N-am rulat (c) (nu mai încăpea) și n-am adăugat semințe după ce am văzut cifrele (ar fi fost potrivirea probei după rezultat).
- **Cât a durat:** runda a doua ~3 ore (4 brațe × ~45 min, pe rând, 2 fire); toată proba ~4 h 30 min (01:14–05:46).

## Față de lucrare și ce urmează
- Lucrarea (124 M, 100.000 de oameni): 9,7 % → 96,6 %. Noi (3,6 M, 2.000 de oameni): 8,5 % → 46,7 % în medie (32–61 %).
  (a) iese aproape la fel ca în lucrare, deși la noi numele întreg stă în fiecare propoziție.
- **Propunere pentru centru** (nu fac nimic din ea fără nota centrului): aceeași rundă a doua cu încă 4 semințe, pragul scris
  dinainte, ca să se vadă cât de mare e de fapt zgomotul la (b); apoi brațul (c). Abia după asta, o probă pe placă la Kronos.
- Cost de ținut minte: la aceleași simboluri, 5 formulări se învață mai încet (la bugetul scurt, memoria 22–29 % față de 86 %).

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
