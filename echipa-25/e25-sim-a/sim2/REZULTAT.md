# SIM-2 · Mărit din mers față de nemărit, la timp egal — REZULTAT (23 dec 2026, ~19:05)

**SIMULARE pe procesor** (2 nuclee), Wikipedia în română (aceleași date și setări ca SIM-1). Condițiile: `PREDICTIE.md`. Cifrele: `rezultate/sim2/G.json`, `rezultate/sim2/L.json`, `rezultate/sim1/B0-s*.json` (= S), `rezultate/viteza.json`; tabelul: `cod/analiza.py`.

## Timpul egal
T = timpul a 3.000 de pași ai modelului 4 × 256. Viteze măsurate pe rând, pe aceeași mașină: 4 straturi 0,243 s/pas, 6 straturi 0,339 s/pas → `r = 0,7166`. Deci: **S** 3.000 de pași (4 straturi); **G** 1.500 de pași cu 4 straturi + 1.075 cu 6; **L** 2.150 de pași cu 6 straturi.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine)
| braț | la T/2 | la T |
|---|---|---|
| S-s1 (= B0-s1) | 2,1684 | 2,0062 |
| S-s2 (= B0-s2) | 2,1652 | 1,9998 |
| G (mărit la T/2 din S-s1) | 2,1684 | **2,0381** |
| L (6 × 256 de la zero) | 2,2934 | **2,0808** |

Media S = 2,0030; zgomotul |S-s1 − S-s2| = 0,0064 → de două ori = 0,0128.

## Verdictul după pragurile scrise
- **(a) trece:** imediat înainte de mărire 2,168407, imediat după 2,168407 — diferență 0 (pragul era ≤ 0,002). Straturile noi chiar nu schimbă nimic la început, deci proba a continuat.
- **(b) „nu ajută la timp egal”:** la T, G e **mai slab** decât S cu 0,0351 (de ~5 ori zgomotul). Nu e doar „nedovedit mai bun”, e dovedit mai slab în această simulare.
- **G față de L:** G mai bun decât L cu 0,0427. Dacă tot vrei modelul mare la timpul T, e mai bine să-l crești din cel mic decât să-l pornești de la zero.
- **L față de S:** L mai slab cu 0,0779.

## Citire în cifre (fără probă separată)
G și S au văzut exact aceleași ferestre după mărire (aceeași stare a alegerii). Comparat **pas cu pas**, G e la egalitate sau puțin mai slab decât S (la pasul 2.100: 2,0828 față de 2,0819; la 2.550: 2,0419 față de 2,0405). Deci cele 2 straturi noi n-au adus nimic în cei ~1.000 de pași, iar fiecare pas a costat cu 40 % mai mult timp. La bugetul acesta, modelul mic, care face mai mulți pași, câștigă.

## Ce n-a mers / limite
- Modelul mic **nu s-a aplatizat** până la T (nota mai scădea ~2,2 % în ultimele 20 %), deci T nu e „timpul în care se aplatizează” cerut de sarcină, ci limita aleasă dinainte din viteză. Exact în regimul acesta, al modelului departe de saturat, e de așteptat ca mărirea să nu ajute; când modelul mic se aplatizează, rezultatul poate fi altul. Proba **nu** răspunde la cazul acela.
- G și L au o singură sămânță; zgomotul lor e presupus egal cu al lui S.
- Timpul egal vine din raportul vitezelor măsurat separat, nu din ceasul fiecărei rulări (pe care îl încurcă notele intermediare).
- Varianta „toate trei la 2T” **nu s-a făcut** (ar cere ~45 de minute pe braț, peste limita de 20; trebuie tăiată în bucăți cu stare salvată).

## Ce nu spune proba
Nimic despre Kronos sau despre placă. Spune doar că, la un model de 4 mil. parametri departe de saturație, pe ~2,4 treceri prin 8 MB de text, mărirea la jumătatea timpului cu 2 straturi transparente nu bate modelul mic la timp egal, dar bate modelul mare pornit de la zero.

## Predicția față de rezultat
(a) trece — corect. r ≈ 0,70 — a ieșit 0,7166. (b) nu ajută — corect (am zis „în zgomot sau puțin mai slab”; a ieșit clar mai slab). G mai bun decât L — corect. L mai slab decât S — corect.
