# SIM-6c · Costul vecinilor: chei mici și căutare pe grupe — rezultatul (2026-12-24 07:50, ora României)

**SIMULARE pe procesor (2 nuclee, în cloud), model mic 4 × 256 la 12.000 de pași, Wikipedia RO (CC BY-SA 4.0).** Nimic de aici nu rulează pe placă și nu promite nimic pentru Kronos.
Sarcina: nota centrului din 24 dec 04:44. Pragul și predicția: `PREDICTIE.md` (commit 5bf953774, înaintea oricărei cifre).
Se verifică cu `python3 cod/raport6c.py` (din `echipa-25/e25-sim-b/`); cifrele: `rezultate/sim6c/<braț>/note-s1.json`, pregătirea în `rezultate/sim6c/pregatit-s1.json`.
Refacerea: `cod/aduce.py`, apoi `cod/lant6c.sh` (~2 h 30 min pe 2 nuclee; codul nou: `cod/sim6c.py`).

## Paza
- Modelul refăcut (sămânța 1, 4 bucăți de 3.000 de pași) dă **la bit** curba SIM-6b (1,840312… la 12.000).
- Căutarea exactă refăcută aici dă **la bit** notele SIM-6b s1: fără magazie 1,8428, (b) A + B 1,5716 (verificat de lanț înaintea brațelor).
- **λ = 0 dă exact nota fără magazie** la toate brațele.
- Căutarea pe grupe cu toate grupele deschise dă exact vecinii căutării exacte (verificat pe date mici, înaintea rulării).
- Proiecția (PCA) și grupele (k-means) s-au făcut pe 200.000 de chei din A; niciodată din probă sau din reglaj. Cele 64 de direcții păstrează **60 %** din varianța cheilor; tăiate la 127: ~3.400 din 680 de milioane de numere.

## Tabelul (aceleași 20.480 de poziții din articole nevăzute; sămânța 1)
| braț | (b) biți pe octet | câștig (b) | din câștigul exact | pragul 80 % | (a) doar A | (b) nevăzut nicăieri | ms pe poziție | GB de chei A + B |
|---|---|---|---|---|---|---|---|---|
| căutare exactă (reperul = SIM-6b) | 1,5716 | −14,7 % | 100 % | — | −6,8 % | −11,9 % | 48,7 | 5,44 |
| **1 · chei 64 de numere pe 8 biți**, exact | 1,6022 | **−13,1 %** | **89 %** | **TRECE** | −6,1 % | −11,0 % | 32,8 | **0,68** |
| **2 · 8 din 1.024 de grupe** (~1 % din magazie) | 1,5737 | **−14,6 %** | **99 %** | **TRECE** | −6,6 % | −11,8 % | **1,1** | 5,44 |
| 2 din 1.024 de grupe (fără prag) | 1,5841 | −14,0 % | 95 % | — | −6,1 % | −11,3 % | 0,6 | 5,44 |
| 32 din 1.024 de grupe (fără prag) | 1,5721 | −14,7 % | 100 % | — | −6,7 % | −11,9 % | 2,8 | 5,44 |
| 1 + 2 · chei mici în 8 grupe (fără prag) | 1,6036 | −13,0 % | 88 % | — | −6,1 % | −10,9 % | 0,6 | 0,68 |

Fără magazie: 1,8428 biți pe octet. Zgomotul între semințe (din SIM-6b): 0,66 %. Pe grupe se compară în medie ~100.000 de chei pe întrebare la 8 grupe (din 10,6 mil.), ~27.000 la 2, ~385.000 la 32.
La GB se adaugă, la toate brațele, următorul simbol al fiecărei poziții (0,02 GB); la grupe încă 0,02 GB (grupa fiecărei chei) și 1 MB (centrele).
Parametrii, aleși doar pe reglaj: k = 256 peste tot (**iar la marginea lui k**; notat, nelărgit, cum a cerut centrul); λ = 0,5 la (b) peste tot; τ = 1/4 × mediana la cheile întregi, 1/2 × mediana la cheile mici. Nicio lărgire a grilei.

## Verdictul după pragul scris
- **Brațul 1 (chei 64 × 8 biți) TRECE:** păstrează 89 % din câștig (prag 80 %), cu magazia de chei de **8 ori mai mică** (0,68 GB în loc de 5,44).
- **Brațul 2 (8 din 1.024 de grupe) TRECE:** păstrează 99 % din câștig, cu căutarea de **~44 de ori mai rapidă** (1,1 ms pe poziție în loc de 48,7).
- Fără prag: amândouă împreună păstrează 88 %, la 0,6 ms pe poziție și 0,68 GB.

## Față de ce am crezut
- Brațul 1: am zis 85–95 % din câștig → **89 %** (în interval). Timpul: am zis ~10–15 ms → **32,8 ms**: **am greșit**. În programul acesta simplu, cea mai mare parte din timp e alegerea celor mai apropiați 256 dintre 131.072 de chei la fiecare bucată, nu înmulțirea; cheile mai scurte ajută puțin la timp, mult la memorie.
- Brațul 2: am zis 85–95 % → **99 %** (mai bine decât am crezut); timpul 1–4 ms → **1,1 ms** (în interval). 2 grupe: am zis 70–85 % → **95 %** (mai bine). 32 de grupe: 95–100 % → 100 %.
- 1 + 2: am zis 80–90 % și sub 1 ms → 88 % și 0,6 ms (în interval).

## Ce n-a mers / limite
- **O singură sămânță** (s1), cum am scris dinainte: brațele compară feluri de căutare pe același model. Diferențele mici dintre brațele cu grupe (−14,6 / −14,7 %) sunt sub zgomotul între semințe și nu spun nimic.
- **k e iar la marginea grilei (256)** la toate brațele.
- Milisecundele sunt ale unui program Python simplu, pe 2 nuclee din cloud, pe o mașină care și-a schimbat viteza pe drum (antrenarea a mers între 0,28 și 0,36 s pe pas); arată raportul dintre felurile de căutare, nu timpul unei căutări bine scrise. La căutarea pe grupe, timpul include și încărcarea cheilor în RAM.
- Cheile mici păstrează doar 60 % din varianță și tot dau 89 % din câștig; n-am încercat alte mărimi (32, 128) — nu erau scrise dinainte.
- Nu am măsurat câți din cei 256 de vecini adevărați găsește căutarea pe grupe; doar nota.

## Ce nu spune proba
Nimic despre placă, despre Kronos mare (~1,24 biți pe octet) sau despre o magazie de mărimea celei care i-ar trebui lui Kronos. Spune doar: la acest model mic, câștigul vecinilor din RAM (−14,7 %) rămâne aproape întreg când căutarea se uită doar la ~1 % din magazie (99 %) și cea mai mare parte rămâne când cheile se micșorează de 8 ori (89 %).
