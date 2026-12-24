# SIM-R · Proba repetării — REZULTATUL (24 dec 2026, 04:50)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), Wikipedia în română, 24 MB de antrenare (7,84 mil. simboluri),
aceeași probă nevăzută ca la SIM-1/2/2b. Regulile și predicția: `simR/PREDICTIE.md` (scrisă și trimisă în hub înaintea cifrelor).
Toate brațele: 3.800 de pași × 16 ferestre de 129 = **7,84 mil. simboluri văzute**; d: 0,63 din pași și din text.

## Fraza cerută
**Până la 2 treceri nu costă** (+0,007, chiar la marginea zgomotului, o singură sămânță); **de la 4 treceri costă +0,038 biți pe octet**
(~2 % din notă), la 8 treceri +0,16, la 16 treceri +0,82. Aici, „costă” începe între 0,9 și 0,5 simboluri de text unic pe parametru.

## Tabelul (nota finală pe proba nevăzută, biți pe octet; mai mic = mai bine)
| braț | treceri | text unic | text unic / parametri | s1 | s2 | media | − a |
|---|---|---|---|---|---|---|---|
| a | 1 | 7,84 mil. | 1,85 | 1,8829 | 1,8795 | **1,8812** | — |
| e2 *(în plus, o sămânță)* | 2 | 3,92 mil. | 0,92 | 1,8879 | — | 1,8879 | +0,0067 |
| b | 4 | 1,96 mil. | 0,46 | 1,9181 | 1,9195 | **1,9188** | **+0,0376** |
| e8 *(în plus, o sămânță)* | 8 | 0,98 mil. | 0,23 | 2,0404 | — | 2,0404 | +0,159 |
| c | 16 | 0,49 mil. | 0,12 | 2,6929 | 2,7034 | **2,6982** | **+0,817** |
| d (pentru formulă) | 1 | 4,94 mil. (0,63 S), 0,63 din pași | 1,17 | 2,0232 | — | 2,0232 | +0,142 |

**Zgomotul** = |a-s1 − a-s2| = **0,0034**; 2 × zgomotul = **0,0067**. Între semințe: b 0,0014, c 0,0104 (la c mai mare decât
zgomotul lui a; nu schimbă nimic, c − a e de 80 de ori mai mare).

## Verdictul, după pragul scris dinainte
- **„Repetarea ține”?** b − a = +0,0376 > 0,0067 → **NU ține**: la 4 treceri, pe modelul mic, repetarea costă.
- **„Formula se potrivește”?** prezis d − a = +0,142, banda ±50 % = [0,071; 0,213]; măsurat c − a = +0,817 → **NU se potrivește**:
  16 treceri costă de ~5,8 ori mai mult decât prezice formula.

## Trepte: semnul învățării pe de rost
Diferența proba − textul propriu al brațului (sămânța 1), după câte treceri s-au făcut:
| braț | 1 trecere | 2 | 4 | 8 | 16 |
|---|---|---|---|---|---|
| a | +0,040 | | | | |
| e2 | +0,05 | +0,097 | | | |
| b | +0,045 | +0,126 | +0,215 | | |
| e8 | +0,095 | +0,186 | +0,358 | +0,599 | |
| c | +0,078 | +0,177 | +0,361 | +0,911 | +1,963 |

Măsurare în plus, adăugată în timpul rulării lui a-s1 (nu schimbă antrenarea, nu intră în prag; `cod/comunR.py`,
`rezultate/simR/comune.json`): toate modelele notate pe **aceleași** 640 de ferestre (din textul lui c, văzute de fiecare braț):
proba − comune = a +0,006 · e2 +0,066 · b +0,198 · e8 +0,561 · c +1,963. Pe text de antrenare, la c, nota ajunge 0,73 (modelul
recită textul), iar pe proba nevăzută urcă.
- **c are un fund:** nota pe probă scade până pe la **6,3 treceri** (2,287 / 2,293), apoi urcă până la 2,69–2,70. La e8 nota
  stă pe loc după ~6,8 treceri (2,039 → 2,040). Deci pe text atât de scurt, după ~6 treceri modelul doar învață pe de rost.
- d (text nou, dar mai puțini pași) e **mai slab** decât b (4 treceri, pași întregi): 2,023 față de 1,919 — la buget întreg,
  4 treceri bat „mai puțin text nou și mai puțin calcul”. Nu e o comparație din prag.

## Paza liniei de bază
- a scade la fiecare notă (cea mai mare „urcare”: −0,001 la s1, −0,0003 la s2; prag 0,005) ✔. Semințele lui a: 0,0034 una de alta
  (prag 0,02) ✔.
- La 3.000 de pași a are 1,928 / 1,924, față de 2,006 / 2,000 la B0 din SIM-1 (8 MB, lr constant): mai bine, cum trebuia ✔.
- Reluarea după tăierea în bucăți dă exact aceleași cifre (verificat înainte, pe un braț de probă) ✔. O singură mărime de model,
  deci regula „cel mare îl ajunge pe cel mic” nu se aplică. Nicio greșeală găsită.

## Predicția față de ce a ieșit
a: prezis 1,92–1,96 → 1,881 (mai bine). Zgomot: prezis 0,003–0,008 → 0,0034 ✔. b − a: prezis +0,005…+0,02 → **+0,038** (mai rău;
verdictul „nu ține” l-am prezis la limită, a ieșit limpede). c − a: prezis +0,20…+0,35 → **+0,82** (mult mai rău). d − a: prezis
+0,05…+0,08 → +0,14. „Formula nu se potrivește”: prezis ✔. Fraza: prezisă „până la 2 nu costă; 4 costă ~0,01” → 2 la margine, 4 costă 0,038.

## Ce n-a mers / abateri
- Brațele e2 și e8 au o singură sămânță (scris dinainte). e2 − a = +0,0067 e **chiar** 2 × zgomotul: „nu costă” la 2 treceri e la margine.
- Măsurarea pe ferestre comune a fost adăugată după ce a-s1 pornise (doar notare a modelelor finale; antrenarea neatinsă).
- Viteza mașinii a variat (0,33–0,47 s pe pas; vecini pe procesor): nu contează, comparația e la pași egali.

## Ce NU spune proba
- Nimic despre Kronos mare sau despre placă. E un model de 4 mil. parametri în care **textul unic e mai mic decât numărul de
  parametri** la b, e8 și c (0,46 / 0,23 / 0,12 simboluri pe parametru). Lucrarea din fișă a măsurat cu mult mai mult text pe
  parametru; la noi regula „4 treceri aproape gratis” **nu** ține în acest regim. Pentru Kronos contează raportul lui real
  (text unic / parametri): cu cât e mai mare decât aici, cu atât costul ar trebui să fie mai mic — asta proba n-o arată, doar o sugerează.
- Un singur program de lr pe toată rularea, nu nopți la rând cu încălzire nouă (asta ar fi lanțul A / B / C din `fise/R-lant-nopti.md`).
- 640 de ferestre de notare; o singură mărime de model; un singur vocabular.

## Cum se verifică
`python3 cod/analizaR.py` (citește doar `rezultate/simR/*.json` și scrie tabelul și verdictul). Refacerea: `python3 cod/aduceR.py
/home/claude/sim-date` (~1 min), apoi `bash cod/lantR.sh a-s1:1:1 a-s2:1:2 c-s1:16:1 b-s1:4:1 d-s1:1:1:0.63:0.63 c-s2:16:2 b-s2:4:2
e8-s1:8:1 e2-s1:2:1` (~4 h pe 2 nuclee), apoi `python3 cod/comunR.py`. Determinist pe aceeași mașină și același număr de fire.
