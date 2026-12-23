# SIM-2b · Regimul saturat — REZULTAT (24 dec 2026, ~01:55)

**SIMULARE pe procesor** (2 nuclee, mașină cu viteză zgomotoasă), model mic 4 × 256, Wikipedia în română 8 MB. Regulile și pragurile: `PREDICTIE.md` (scris și pus în hub înaintea oricărei cifre). Paza liniei de bază: `PAZA.md`. Cifrele: `rezultate/sim2b/*.json`; tabelul: `python3 cod/analiza2b.py`.

## 0. Paza (pe scurt, detalii în `PAZA.md`)
Reproducerea lui B0-s1 e identică până la a 6-a zecimală la pașii 750–3.000; nota scade lin până la palier. Modelul de 6 straturi e mai slab decât cel de 4 la aceiași pași în primii ~1.500 de pași (citit strict, paza nu trece acolo), apoi egal în zgomot; am căutat greșeala în cod și n-am găsit-o. Nu e tiparul unui câștig umflat.

## 1. Aplatizarea
Regula scrisă dinainte s-a îndeplinit la **P\* = 12.500 de pași** (~9,9 treceri prin text), nota **1,8468**. Câștigul pe ultimele 20 %: 0,004997 — **sub prag la limită** (la 12.000 era 0,013). Pierderea pe loturile de antrenare (~3,2 nați/simbol) e mult sub cea pe proba nevăzută (~3,95 nați/simbol): modelul **învață deja pe de rost**, deci palierul vine din repetarea textului și din zgomotul lr-ului constant, nu din lipsa de capacitate.

## 2. Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine). Timp egal: r = 0,7231 ⇒ brațele mărite fac 2.169 / 4.338 pași
| braț | la P\* | la T | la 2T |
|---|---|---|---|
| S-s1 (lăsat mic) | 1,8468 | 1,8358 | 1,8377 |
| S-s2 (lăsat mic, altă ordine a ferestrelor) | 1,8468 | 1,8349 | 1,8444 |
| **G-a** (Spread, m/v noi la zero, contor păstrat) | 1,8468 | 1,8305 | **1,8309** |
| **G-b** (Spread, optimizator gol + încălzire nouă) | 1,8468 | 1,8340 | **1,8299** |

Media S: 1,8353 la T, 1,8411 la 2T. Zgomotul |S-s1 − S-s2|: **0,0008 la T, 0,0068 la 2T** (de două ori: 0,0017 / 0,0135).
Mărirea în sine: nota imediat după = nota dinainte (diferență 0,000000 la ambele), deci straturile noi n-au schimbat nimic la început.

## 3. Verdictul după pragurile scrise
- **„Mărirea ajută”? — NEDOVEDIT.** La 2T, G-a bate media lui S cu **0,0101**, G-b cu **0,0111**: amândouă trec de pragul de 0,01, dar **nu** de 2 × zgomotul (0,0135). După regula scrisă: nedovedit.
- **„Felul pornirii contează”? — NU.** |G-a − G-b| la 2T = **0,0010** (prag 0,005). Salt în primii 100 de pași: G-a cel mult +0,0028 peste nota de la P\* (prag 0,01); G-b **nu urcă, ci coboară** (−0,048 la +50 de pași, vezi mai jos). Niciunul nu are salt.
- Note la T (de raportat): G-a mai bun decât S cu 0,0049, G-b cu 0,0014 — ambele sub pragul de 0,01.

## 4. Citire în cifre (în afara pragurilor; ce explică verdictul)
- **Pas cu pas, G e egal cu S.** G-a și S-s1 au văzut aceleași ferestre; diferența G-a − S-s1 la pașii 500…4.000 stă între −0,003 și +0,001 (G-b la fel, după primii 100 de pași). Cele 2 straturi noi n-au adus aproape nimic pe pas.
- Avantajul lui G „la timp egal” vine mai ales din faptul că S face mai mulți pași pe palier, iar acolo pașii în plus nu mai ajută: S-s2 a urcat de la 1,8349 (T) la 1,8444 (2T). Media ultimelor 4 note (mai puțin zgomotoasă, doar ca informație): S-s1 1,8382, S-s2 1,8447, G-a 1,8306, G-b 1,8314.
- **Observația cea mai mare (nu era întrebarea probei):** în încălzirea nouă a lui G-b, cu lr mic, nota a coborât în 50 de pași de la 1,8468 la **1,7990** (−0,048), apoi a urcat înapoi când lr-ul a revenit la 1e-3. Pe acest palier, **scăderea lr-ului a dat de ~4–5 ori mai mult decât mărirea**. Palierul e în mare parte zgomotul lr-ului constant, nu un plafon al modelului.

## 5. Ce n-a mers / limite
- Aplatizarea s-a declanșat la limită (0,004997 < 0,005); pe palier o notă tremură cu ±0,005 de la o măsurare la alta, adică cât pragul de aplatizare.
- Zgomotul vine dintr-o singură pereche (S-s1, S-s2) și a ieșit foarte diferit la T și la 2T (0,0008 față de 0,0068); G-a și G-b au câte o singură rulare.
- Lr constant, fără scădere la final: palierul de aici nu e cel al unei antrenări cu lr care scade.
- Timpul egal vine din raportul vitezelor (media a 3 măsurări pe o mașină zgomotoasă: 0,654 / 0,798 / 0,717), nu din ceasul fiecărei rulări.

## 6. Ce nu spune proba
Nimic despre Kronos sau despre placă. Spune doar că, la un model de ~4 mil. parametri aplatizat pe 8 MB de text repetat de ~10 ori, cu lr constant, mărirea la 6 straturi (Spread) dă la timp egal un câștig de ~0,01, la granița zgomotului, și că felul pornirii optimizatorului nu schimbă rezultatul final. Nu spune ce s-ar întâmpla cu text nou (nerepetat), cu lr care scade, sau cu un model mare.

## 7. Predicția față de rezultat
P\* între 8.000 și 14.000 — corect (12.500). Nota 1,90–1,95 — greșit (1,847, mai bine). „S nu mai câștigă în 2T” — pe jumătate (de la P\* la T a mai câștigat ~0,011, de la T la 2T nimic sau a pierdut). „G bate S cu 0,005–0,015, la limită” — corect (0,010–0,011, nedovedit). „G-b are un salt” — **greșit**: n-a urcat, a coborât (lr mic). |G-a − G-b| < 0,005 — corect (0,001).
