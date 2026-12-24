# SIM-R2 · Felia repetată — REZULTATUL (24 dec 2026, 11:35)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), brațele pe rând, pe aceeași mașină. Predicția și pragurile:
`simR2/PREDICTIE.md` (în hub la 08:50, înaintea cifrelor; §6, brațul diagnostic m, la 09:47, înaintea cifrelor lui m).
Toate brațele: 3.800 de pași × 16 ferestre = 60.800 de ferestre (7,84 mil. simboluri). Felia = 10 % din poziții (6.080 de
ferestre), conversație românească din Tatoeba (CC BY 2.0 FR); restul = Wikipedia proaspătă, o trecere. Cifrele:
`rezultate/simR2/*.json`; tabelele de mai jos le scrie `python3 cod/analizaR2.py` (citește doar json-urile).

## Pe scurt
- **„Felia strică textul mare”: DA, după prag** — f16 − a = **+0,025** pe proba Wikipedia (prag 0,0067). Dar diagnosticul m arată
  că **costul vine din Wikipedia pe care o înlocuiește felia, nu din repetare**: fără felie deloc, cu aceeași Wikipedia, e la fel de rău
  (m − a = +0,027). Felia de 4 treceri chiar ajută textul mare față de lipsa ei (f4 − m = −0,015); cea de 16 treceri aproape deloc (−0,004).
- **„Felia se învață pe de rost”: DA** — diferența probă − text propriu a feliei la f16 = **+0,668**, de trei ori peste pragul +0,213
  (brațul b din SIM-R). La f4 (aceeași felie, text de 4 ori mai mare): +0,122, **sub prag**.
- **Felia mutată la final (f16r) e cel mai rău:** +0,051 pe Wikipedia și +0,97 învățare pe de rost; nota pe proba feliei atinge
  fundul la pasul 3.000 (1,836) și apoi urcă (1,916 la final).

## Tabelul (biți pe octet la pasul 3.800; mai mic = mai bine)
| braț | ce e | proba Wikipedia | − a | proba feliei (nevăzută) | textul feliei | diferența feliei |
|---|---|---|---|---|---|---|
| a-s1 / a-s2 | tot Wikipedia proaspătă | 1,8829 / 1,8795 → **1,8812** | — | 2,342 / 2,354 | 2,351 / 2,371 | −0,009 / −0,018 → **−0,014** |
| f16-s1 / f16-s2 | felie 10 %, 16 treceri, în tot fluxul | 1,9062 / 1,9057 → **1,9059** | **+0,0247** | 1,831 / 1,835 | 1,182 / 1,148 | +0,649 / +0,687 → **+0,668** |
| f4-s1 | felie 10 %, 4 treceri (text de 4 ori mai mare) | 1,8956 | +0,0144 | **1,722** | 1,600 | +0,122 |
| f16r-s1 | felia de 16 treceri doar în ultima treime | 1,9320 | +0,0507 | 1,916 (fundul 1,836 la pasul 3.000) | 0,948 | +0,968 |
| m-s1 *(diagnostic)* | pozițiile lui f16, felia scoasă din pierdere | 1,9101 | +0,0272 | 2,374 | 2,388 | −0,015 |

**Zgomotul** = |a-s1 − a-s2| pe Wikipedia = **0,0034**; 2 × zgomotul = **0,0067**. Între semințe: f16 pe Wikipedia 0,0005; pe proba
feliei a 0,012, f16 0,004; diferența feliei f16 0,038 (mică față de +0,668). f4, f16r, m: o sămânță.

## Verdictele, după pragurile scrise dinainte
- **„Felia strică textul mare”:** media f16 − media a = +0,0247 > 0,0067 → **DA**. (f4 − a = +0,014, f16r − a = +0,051: tot peste, o sămânță.)
- **„Felia se învață pe de rost”:** media f16 = +0,668 > +0,213 → **DA**. f16r +0,968 → peste; f4 +0,122 → sub prag.

## Ce arată diagnosticul m (nu intră în prag, o sămânță, scris dinainte în §6)
Pe proba Wikipedia, la sămânța 1: **m − a = +0,027** (10 % mai puțin Wikipedia și loturi de 14–15 ferestre), **f16 − m = −0,004**
(felia de 16 ori, față de nimic în locul ei: la marginea zgomotului), **f4 − m = −0,015** (felia de 4 ori ajută). Pe tot drumul,
m e mai rău decât f16 (la fiecare notă de la 250 încolo, +0,003 … +0,017). Deci, probabil: în cazul acesta felia **nu otrăvește**
textul mare; doar ia locul unui text care ar fi învățat mai mult. Cu cât felia e mai variată (mai puține treceri), cu atât dă mai
mult înapoi textului mare.

## Drumul în timp (din `analizaR2.py`)
- La f16 nota pe proba feliei scade până la capăt, dar tot mai încet (1,846 la 3.000 → 1,831 la 3.800): e aproape de fund;
  diferența feliei crește aproape liniar (+0,17 la 1.000, +0,35 la 2.000, +0,54 la 3.000, +0,65 la 3.800; sămânța 1).
- La f16r, când intră felia (pasul ~2.533), nota pe Wikipedia sare: față de a, de la −0,003 la 2.500 la +0,023 la 2.750 și
  +0,049 la 3.800 — felia strânsă (30 % din fiecare lot, lr mic) împinge modelul spre ea.
- La a, proba feliei (conversație nevăzută) scade și ea, de la 4,48 la 2,35, doar din Wikipedia.

## Paza liniei de bază
- **a reface SIM-R a la ultima cifră:** 1,882887238733548 și 1,8795261245728305, identic cu `rezultate/simR/a-s*.json` (prag ±0,002) ✔.
- a scade la fiecare notă (cea mai mare „urcare”: −0,001 / −0,0003; prag 0,005) ✔. O singură mărime de model. Nicio greșeală găsită.

## Predicția față de ce a ieșit
| ce | prezis | ieșit | |
|---|---|---|---|
| a | identic cu SIM-R | identic | ✔ |
| f16 − a pe Wikipedia | +0,010 … +0,025, „strică: da” | +0,0247 | ✔ (la marginea de sus) |
| f4 − f16 pe Wikipedia | în ±0,005 | −0,0103 | ✘ (repetarea contează și pe textul mare) |
| diferența feliei f16 | +0,30 … +0,60, „pe de rost: da” | +0,668 | verdict ✔, cifra mai mare |
| diferența feliei f4 / a | +0,08 … +0,20 / ±0,03 | +0,122 / −0,014 | ✔ |
| proba feliei: a cea mai slabă, f4 cea mai bună, f16 mai aproape de f4 | | 2,348 / 1,722 / 1,833 | ✔ |
| f16r față de f16 pe Wikipedia | ±0,005 | +0,026 | ✘ (mult mai rău) |
| m − a / f16 − m | +0,008 … +0,018 / +0,005 … +0,015 | +0,027 / −0,004 | ✘ / ✘ (felia nu costă ca atare) |

## Ce n-a mers / abateri
- Brațul m a fost adăugat după ce văzusem a-s1 și f16-s1 (scris în §6 înaintea cifrelor lui m). Nu intră în prag.
- f4, f16r și m au câte o sămânță. f4 − f16 (−0,010) e peste 2 × zgomotul, dar cu o singură sămânță la f4.
- m are loturi mai mici (14–15 ferestre în loc de 16), deci „mai puțin text” vine și cu „pas mai zgomotos”; cât din +0,027 e fiecare, nu știu.
- Brațul a nu vede deloc conversație, deci a − f16 amestecă „mai puțin Wikipedia” cu „felia repetată” (de aceea m).

## Ce NU spune proba
Nimic despre Kronos mare sau despre placă. Model de 4 mil. parametri, o rulare scurtă (nu nopți la rând, fără reîncălzire), felia
de aici are 49 de mii de simboluri (0,012 simboluri pe parametru) și e Tatoeba (propoziții scurte), nu toată felia de conversație
propusă. La Kronos raportul text/parametri e altul, deci mărimea cifrelor nu se mută; se mută doar sensul: **în simulare** felia
repetată de 16 ori se învață pe de rost, dar textul mare pierde mai ales locul ei, nu din cauza ei; aceeași felie cu text de 4 ori
mai mare (4 treceri) e mai bună pe ambele probe; strânsă la final e cea mai rea.
