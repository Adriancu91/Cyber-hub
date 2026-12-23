# SIM-1 · Harta greutății — REZULTAT (23 dec 2026, ~19:00)

**SIMULARE pe procesor** (2 nuclee), model 4 × 256 (4,24 mil. parametri), Wikipedia în română (8 MB antrenare, 0,5 MB probă nevăzută, articole întregi). Condițiile: `PREDICTIE.md`. Cifrele: `rezultate/sim1/*.json`; tabelul îl face `cod/analiza.py`.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine; buget = 3.000 de pași-echivalenți)
| braț | 25 % | 50 % | 85 % | 100 % | ajunge la nota finală B0 (2,0030) la | pași de antrenare reali |
|---|---|---|---|---|---|---|
| B0-s1 | 2,3794 | 2,1684 | 2,0405 | 2,0062 | — | 3.000 |
| B0-s2 | 2,3723 | 2,1652 | 2,0361 | 1,9998 | 2.971 (99,0 %) | 3.000 |
| H1 | 2,3821 | 2,1828 | 2,0531 | 2,0177 | nu ajunge | 2.792 (+5 hărți = 208) |
| H2 | 2,3794* | 2,1684* | 2,0397 | 2,0115 | nu ajunge | 2.875 (+3 hărți = 125) |

\* H2 e B0-s1 până la 50 % (aceeași stare, reluată de la pasul 1.500); analiza afișează 2,1701 la 50 % din cauza interpolării între note, valoarea reală e a lui B0-s1.

- **Nota finală B0** = media celor două semințe = 2,0030. **Zgomotul** = |s1 − s2| = 0,0064 → de două ori zgomotul = 0,0128.
- **B0 nu s-a aplatizat:** în ultimele 20 % din buget nota a mai scăzut cu ~2,2 % (pragul meu de „aplatizat” era sub 1 %). Bugetul a rămas 3.000, cum era scris.
- Harta: raportul dintre cea mai probabilă și cea mai puțin probabilă bucată a fost 2,9–3,7; pierderea pe bucăți între ~0,9 și ~7 nați.

## Verdictul după pragul scris
- **H1: nu trece.** Nu ajunge la nota finală a lui B0 în buget (deci nici la ≤ 85 %). La buget întreg e mai slab cu 0,0147 — peste de două ori zgomotul, deci **dovedit mai slab**.
- **H2: nu trece.** Nu ajunge la nota lui B0 în buget. La buget întreg e mai slab cu 0,0085 — sub de două ori zgomotul, deci „nedovedit” (nici mai bun, nici sigur mai slab).
- **Răspunsul la întrebare, în această simulare: nu.** Harta nu aduce aceeași notă cu mai puțin calcul.

## De unde vine pierderea (citire în cifre, nu probă separată)
La același număr de **pași de antrenare** (fără costul hărții), brațele cu hartă sunt la egalitate cu B0: H1 2,0177 față de B0 2,0189 la 2.792 de pași; H2 2,0115 față de 2,0132 la 2.875 de pași (diferențe de ~0,0015, mult sub zgomot). Deci **alegerea după hartă nici n-a ajutat, nici n-a stricat**; ce pierde brațul e chiar costul măsurării (7 % și 4 % din buget).

## Ce n-a mers / limite
- Modelul vede textul de numai ~2,4 ori. „Textul deja știut” e puțin la atâtea treceri; ideea E-1 țintea cazul cu ~16 treceri prin aceleași conversații, pe care proba asta **nu-l acoperă**.
- B0 nu s-a aplatizat în bugetul ales (limita de 20 de minute pe braț).
- H1 și H2 au o singură sămânță fiecare; zgomotul lor e presupus egal cu al lui B0.
- Rata de învățare constantă (aleasă ca notele de pe drum să fie comparabile) dă note finale mai slabe decât o rată care scade; nu știu dacă rezultatul s-ar schimba cu ea.
- Nu am păstrat pierderea pe fiecare bucată, deci nu pot spune ce fel de text a ieșit „greu” (bănuiala din predicție, tabele și text străin, rămâne nedovedită).

## Ce nu spune proba
Nimic despre Kronos, despre placă sau despre conversații repetate de multe ori. Spune doar că, la un model de 4 mil. parametri care vede de ~2,4 ori 8 MB de Wikipedia, o hartă refăcută la 500 de pași, cu costul ei numărat, nu câștigă timp. Dacă motorul ar scrie pierderea pe fereastră gratis în timpul antrenării (întrebarea din PROBE-1), costul ar dispărea și brațele ar fi, după cifrele de aici, la egalitate — tot fără câștig dovedit.

## Predicția față de rezultat
Am prezis „nu trece” la ambele: corect. Am prezis note de 1,6–1,9: greșit, au ieșit ~2,0. Am prezis zgomot ~0,01: a ieșit 0,0064. Am prezis raport al hărții 2–4: a ieșit 2,9–3,7.
