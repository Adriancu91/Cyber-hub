# SIM-Z · Capătul răcirii — REZULTATUL (24 dec 2026, 14:29)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), Wikipedia în română 24 MB, aceeași probă nevăzută și același
vocabular ca la SIM-R / SIM-N. Predicția și pragul: `simZ/PREDICTIE.md`, în hub la 11:47, înaintea oricărei cifre. Cifrele:
`rezultate/simZ/*.json`; tabelele le scrie `python3 cod/analizaZ.py` (citește doar json-urile; pentru pază și pentru Z0→N2, și
`rezultate/simN/`).

## Pe scurt
**Capătul răcirii nu contează la noi.** Răcirea liniară de 950 de pași, oprită la 10 %, 3 %, 1 % sau 0 din vârf, dă aceeași notă
la 3.800 de pași: toate în ±0,0011 de 10 %, pe ambele semințe. Pragul (2 × zgomotul = 0,021) e departe; și pe aceeași sămânță
diferențele sunt sub 0,0014. **Câștigul de −0,05 văzut pe lângă la SIM-N nu vine din capătul răcirii**, ci, probabil, din forma
programului (vârf lung + răcire liniară de 25 %, față de cosinusul lui SIM-R). După o noapte cu reîncălzire, cele două (10 % și 0)
rămân la fel (−0,0007, în zgomot): nu e niciun câștig de păstrat.

## Tabelul — noaptea 1 (biți pe octet pe proba nevăzută la pasul 3.800; mai mic = mai bine)
| braț | capătul (ultimul pas, din vârf) | s1 | s2 | **media** | − Z10 | pe aceeași sămânță (s1 / s2) |
|---|---|---|---|---|---|---|
| **Z10** (linia de bază) | 10 % (0,101) | 1,8247 | 1,8353 | **1,8300** | — | — |
| **Z3** | 3 % (0,031) | 1,8240 | 1,8340 | **1,8290** | −0,0011 | −0,0008 / −0,0013 |
| **Z1** | 1 % (0,011) | 1,8244 | 1,8346 | **1,8295** | −0,0005 | −0,0003 / −0,0008 |
| **Z0** | 0 (0,001) | 1,8248 | 1,8351 | **1,8300** | −0,0000 | +0,0001 / −0,0002 |

**Zgomotul** = |Z10-s1 − Z10-s2| = **0,0106**; 2 × zgomotul = **0,0212**. La celelalte brațe |s1 − s2| = 0,0100 … 0,0103 (la fel).
Semințele sunt departe una de alta după o singură noapte (cum s-a văzut și la SIM-N), dar fiecare sămânță merge la fel în toate brațele.

## Verdictul, după pragul scris dinainte
- **Z3:** |−0,0011| < 0,0212 → **nedovedit**. **Z1:** |−0,0005| → **nedovedit**. **Z0:** |0,0000| → **nedovedit**.
- Nici cu un prag mult mai strâns (diferențele pe aceeași sămânță) nu iese ceva: cel mult −0,0013, iar Z0 e chiar egal cu Z10.
  Pe ambele semințe ordinea e aceeași: Z3 ≤ Z1 ≤ Z0 ≈ Z10, dar cu mai puțin de 0,0015 între ele.

## Noaptea 2 (cât din câștig rămâne)
| braț | s1 | s2 | **media** |
|---|---|---|---|
| **Z10→N2** (rulat aici) | 1,6985 | 1,6995 | **1,6990** |
| **Z0→N2** (= brațul A din SIM-N; paza la bit a trecut, vezi mai jos) | 1,6990 | 1,7004 | **1,6997** |
Câștigul nopții 1 (Z10 − Z0) = **+0,0000**; după noaptea 2: Z10→N2 − Z0→N2 = **−0,0007** (s1 −0,0005, s2 −0,0009). Zgomotul nopții 2
= |Z10→N2-s1 − s2| = 0,0010, deci 2 × = 0,0020 → **„se pierde la reîncălzire”**, după regula mea. Dar aici n-a fost nimic de pierdut:
partea rămasă nu are sens când câștigul e 0. Pe drum, Z10→N2 e cu 0,002–0,004 înaintea lui Z0→N2 (saltul reîncălzirii: vârful
1,9266 / 1,9335 față de 1,9305 / 1,9371, la aceiași pași, 4.150 / 4.075), iar la capăt diferența se strânge la −0,0007.

## Ce s-a mai văzut (în afara pragului)
- **Pe drum, răcirea mai adâncă e înainte, la capăt nu.** La pasul 3.420 (la 60 % din răcire): Z0 1,8733, Z1 1,8739, Z3 1,8750,
  Z10 1,8789 (sămânța 1). Rata lui Z0 coboară mai repede, deci câștigă mai devreme; în ultimele sute de pași Z10 îl ajunge.
- **Pierderea pe loturile de antrenare** (media ultimilor 95 de pași) e puțin mai mică la capetele joase: 3,8725 la Z0 față de
  3,8778 la Z10 (s1), dar nota pe proba nevăzută nu se mișcă. Probabil rata foarte mică doar potrivește loturile din urmă, fără folos.
- **De unde vine −0,05 de la SIM-N:** A (aici Z0) și Z10 au același program până la răcire și ies la fel; SIM-R a avea cosinus până
  la 10 % și încălzire de 100 de pași. Deci diferența e, **probabil**, forma (vârf constant cu răcire de 25 %, față de cosinus), nu
  capătul. Nu am probă curată pentru asta (n-am rulat „cosinus până la 0” sau „WSD până la 10 %” față de cosinus până la 10 %).

## Paza liniei de bază
- Trunchiul (0 → 2.850): nota scade la fiecare notare (cea mai mare „urcare”: −0,006 / −0,009; prag 0,005) ✔; e **identic la bit**
  cu lanțul din SIM-N la toate cele 12 note comune, la ambele semințe ✔ (prag ±0,005).
- Z10, semințele la capăt: 0,0106 (prag 0,02) ✔.
- **Scurtătura:** Z0 la 3.800 = 1,8248341763821316 / 1,8351317673299434, **la bit** ca A din SIM-N → Z0→N2 luat din SIM-N, nerulat din nou ✔.
- O singură mărime de model. Nicio greșeală găsită.

## Predicția față de ce a ieșit
| ce | prezis | ieșit | |
|---|---|---|---|
| Z0 | 1,830 (= A) | 1,8300, la bit | ✔ |
| Z10 | 1,860–1,875 | 1,8300 | ✘ (credeam că −0,05 vine din capăt) |
| Z3 / Z1 | 1,840–1,850 / 1,833–1,840 | 1,8290 / 1,8295 | ✘ |
| Z0 − Z10 | −0,03 … −0,045, „contează” | −0,0000, „nedovedit” | ✘ |
| zgomotul Z10 | 0,001–0,006 | 0,0106 | ✘ (mai mare) |
| noaptea 2: Z10→N2 − Z0→N2 | 0 … +0,006, „se pierde” | −0,0007, „se pierde” (nimic de pierdut) | verdict ✔, din alt motiv |

## Ce n-a mers / abateri
- Predicția mea pornea de la o explicație greșită a lui −0,05 (capătul răcirii); proba a arătat că nu e asta.
- Partea rămasă după noaptea 2 („rămas / câștig”) nu se poate calcula: câștigul e 0. Raportez doar diferența de la capăt.
- Zgomotul liniei de bază (0,0106, între semințe după o noapte) e mare; diferențele pe aceeași sămânță (sub 0,0014) arată același lucru.

## Ce nu spune proba
Nimic despre Kronos sau despre placă: model de 4 mil. parametri, lot mic (16 ferestre), nopți de 3.800 de pași, o singură formă a
răcirii (liniară) și o singură lungime (25 %). Spune doar că **la noi**, cu răcire liniară de 25 %, nu contează dacă răcirea se oprește
la 10 % sau la 0, nici după o noapte, nici după două. Nu spune nimic despre alte forme sau lungimi ale răcirii și nici despre de unde
vine exact câștigul față de cosinus.

## Refacerea
`python3 cod/aduceR.py /home/claude/sim-date` (datele, aceeași sumă SHA-256), `bash cod/lantZ.sh 1` și `bash cod/lantZ.sh 2`
(deodată, câte un fir; ~2,7 h pe 2 nuclee), `python3 cod/analizaZ.py`. Determinist (Z0 reface SIM-N A la bit).
