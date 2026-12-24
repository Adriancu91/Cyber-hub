# SIM-R4 · „O felie sau două” — REZULTATUL (25 dec 2026, 00:24)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), brațele pe rând, pe 2 fire, ca la SIM-R2/R3. Predicția și pragurile:
`simR4/PREDICTIE.md` (în hub la 22:49, înaintea cifrelor oricărui braț nou). Toate brațele: 3.800 de pași × 16 ferestre; felia =
conversație românească din Tatoeba (CC BY 2.0 FR), restul Wikipedia (CC BY-SA 4.0). Cifrele: `rezultate/simR4/*.json` (noi: p-s1,
p-s2, f4-s2, paza) și `rezultate/simR2/*.json` (a, f16, f4-s1). Tabelele și verdictele le scrie `python3 cod/analizaR4.py`.

## Pe scurt
**Cea mai mare parte a câștigului vine din faptul că modelul vede conversație deloc; textul nou aduce restul, de 3 ori mai mult decât
repetarea.** Din câștigul brațului u (o felie de 4×) față de lipsa feliei (−0,626 pe conversația nevăzută), **74 %** îl aduce deja
felia mică de 1×, văzută doar de 4 ori pe 2,5 % din poziții (brațul p), iar **26 %** textul nou. Pe aceiași 7,5 % de poziții în plus,
încă 12 treceri prin **același** text mic (ce face Kronos azi, brațul r) aduc **−0,050**; text **nou** în locul lor aduce **−0,162**.
Ambele trec pragul (0,022).

## Tabelul (biți pe octet la pasul 3.800; mai mic = mai bine; medii pe 2 semințe)
| braț | felia | text felie | treceri | proba Wikipedia | **conversația nevăzută C** (s1 / s2) | pe de rost |
|---|---|---|---|---|---|---|
| a (fără felie) | — | — | — | 1,8812 | 2,3420 / 2,3538 → **2,3479** | −0,014 |
| **p** prezența (NOU) | 2,5 % | 380 (1×) | 4 | **1,8843** | 1,8889 / 1,8777 → **1,8833** | **+0,135** |
| **r** = f16 (Kronos azi) | 10 % | 380 (1×) | 16 | 1,9059 | 1,8313 / 1,8353 → **1,8333** | **+0,668** |
| **u** = f4 (o felie de 4×) | 10 % | 1.520 (4×) | 4 | 1,8970 | 1,7219 / 1,7216 (s2 NOU) → **1,7217** | **+0,121** |

**Zgomotul** (regula din `PREDICTIE.md` §5: cel mai mare |s1 − s2| pe C la r, p, u) = 0,0111 (la p); **prag 2z = 0,0223**.
(Zgomotul lui a, 0,0118, nu intră în regulă; cu el pragul ar fi 0,0236 și verdictele ar fi aceleași.)

## Despărțirea și verdictele, după pragurile scrise dinainte
| parte | cum | cât | |
|---|---|---|---|
| prezența | C(a) − C(p) | **−0,465** (74 % din total) | |
| repetarea în plus (12 treceri prin același text) | C(p) − C(r) | **−0,050** | **(V1) „repetarea în plus ajută”** (> 0,022) |
| textul nou (aceleași poziții, text de 4×) | C(p) − C(u) | **−0,162** (26 % din total) | **(V2) „textul nou ajută peste prezență”** |
| câștigul lui SIM-R3, 1× → 4× | C(r) − C(u) | −0,112 | = textul nou − repetarea |
| totalul lui u | C(a) − C(u) | −0,626 | |
- **Prețul pe Wikipedia** (doar ca preț, fără verdict): p e mai bun decât r cu −0,022 și decât u cu −0,013 (prag Wikipedia 0,0067):
  cei 7,5 % de poziții date conversației costă ceva pe textul mare, mai puțin când conversația e variată (u) decât repetată (r).

## Ce s-a mai văzut (în afara pragului)
- **Repetarea în plus ajută tot mai puțin pe drum.** C(p) − C(r) pe sămânța 1: −0,165 la pasul 1.000, −0,142 la 2.000, −0,088 la
  3.000, −0,058 la 3.800. Brațul r se aplatizează pe conversație (1,846 → 1,831 în ultimii 800 de pași), p încă coboară (1,934 → 1,889).
  Textul nou nu se aplatizează așa: u coboară 1,768 → 1,722 în aceiași pași. **Probabil**, la o rulare mai lungă repetarea ar aduce și
  mai puțin, iar textul nou ar rămâne înainte; proba nu a lungit bugetul, deci e doar o tendință.
- **Pe de rost:** p (+0,135) e aproape cât u (+0,121), ambele cu 4 treceri; r (+0,668) e de 5 ori mai mult. Cele 12 treceri în plus
  ale lui r se duc mai ales în învățarea pe de rost (textul propriu: 1,165 la r față de 1,748 la p), puțin în conversația nevăzută.
- u-s2 refăcut cu altă sămânță dă aproape aceeași notă ca u-s1 (diferență 0,0003); zgomotul mai mare vine de la p (felia mică).

## Paza liniei de bază
- **Mașina și datele refăcute azi dau aceleași cifre la bit:** f16-s1 pornit din nou dă la pașii 0, 250 și 500 exact notele din
  `rezultate/simR2/f16-s1.json` (abatere 0; `rezultate/simR4/paza-f16-s1.json`) ✔.
- Brațele noi: proba Wikipedia scade la fiecare notă (cea mai mare „urcare” −0,0003 … −0,0013; prag +0,005) ✔.
- O singură mărime de model. Nicio greșeală găsită.

## Predicția față de ce a ieșit
| ce | prezis | ieșit | |
|---|---|---|---|
| p: C / pe de rost / Wikipedia | 1,88 … 1,96 / +0,08 … +0,18 / 1,883 … 1,892 | 1,883 / +0,135 / 1,884 | ✔ / ✔ / ✔ |
| V1: C(p) − C(r) | +0,05 … +0,12, „ajută” | +0,050, „ajută” | ✔ (la marginea de jos) |
| V2: C(p) − C(u) | +0,16 … +0,24, „ajută” | +0,162, „ajută” | ✔ (la marginea de jos) |
| V3: prezența / textul nou | 65 … 80 % / 20 … 35 % | 74 % / 26 % | ✔ |
| u-s2 / zgomotul z | 1,722 ± 0,008 / 0,004 … 0,010 | 1,7216 / 0,0111 | ✔ / ✘ (puțin mai mare) |
| textul nou față de repetare | de 2–3 ori mai mult | de 3,2 ori | ✘ (puțin peste) |

## Ce n-a mers / abateri
- Nicio abatere de la `PREDICTIE.md`. Datele s-au refăcut în cloud (mașină nouă); paza arată că dau aceleași cifre.
- Zgomotul vine dintr-un singur braț (p); a, r, u au câte 2 semințe, deci toate mediile sunt pe 2 semințe.
- În prima variantă a scriptului de raport, zgomotul lui a intra în prag (0,0236 în loc de 0,0223); îndreptat după regula scrisă
  înainte, înaintea acestui raport. Verdictele nu se schimbă.

## Ce NU spune proba
Nimic despre Kronos mare sau despre placă. Model de 4 mil. parametri, o rulare scurtă (nu nopți la rând), felia e Tatoeba (propoziții
scurte). Prezența e măsurată la o singură doză (2,5 %, 4 treceri); nu spune cum arată drumul între 2,5 % și 10 %, nici dacă o felie
de 1× la 10 % cu 4 treceri ar fi la fel (n-are cum: textul ar trebui de 4 ori mai mare). Brațul p are 7,5 % mai multă Wikipedia,
deci pe proba Wikipedia nu e comparat curat. Se mută doar sensul, **în simulare**: a avea conversație deloc aduce cel mai mult;
peste asta, aceleași poziții date textului nou aduc de ~3 ori mai mult decât date repetării, iar câștigul repetării scade pe drum.

## Refacerea
`python3 cod/aduceR.py /home/claude/sim-date`, `python3 cod/aduceT.py /home/claude/sim-date` (aceleași sume SHA-256),
`bash cod/lantR4.sh` (paza + 3 brațe, ~1,5 h pe 2 nuclee), `python3 cod/analizaR4.py`. Determinist.
