# SIM-N · Lanțul de nopți A / B / C — REZULTATUL (24 dec 2026)

**SIMULARE pe procesor**, model mic 4 × 256 (4,24 mil. parametri), Wikipedia în română, 24 MB de antrenare (7,84 mil. simboluri),
aceeași probă nevăzută și același vocabular ca la SIM-1/2/2b/R. Regulile și predicția: `simN/PREDICTIE.md`, trimisă în hub la
04:54, înaintea oricărei cifre (§7, brațul D, adăugat la 07:44, după cifrele A / B / C și înaintea cifrelor lui D).
O noapte = 3.800 de pași × 16 ferestre = o trecere prin tot textul; două nopți; fiecare braț = 7.600 de pași de calcul.

## Pe scurt
**La calcul egal, lanțul (B) a ieșit mai slab decât „ca azi” (A): +0,016 biți pe octet.** Răcirea 1-√ (C) e mai bună decât cea liniară
pe ramură (−0,004, peste pragul ei), dar nu ajunge din urmă ce pierde lanțul: C rămâne cu +0,012 în urma lui A.
Brațul D (diagnostic: lanțul cu ramura de 25 %, la fel de lungă ca răcirea lui A) arată că **răcirea scurtă explică doar o parte**
(D e cu 0,006 mai bun decât B), dar **lanțul tot pierde +0,010 față de A chiar la răcire egală**. La acest model, calculul dus pe
ramura moartă a nopții 1 costă mai mult decât costă reîncălzirea lui A. Am prezis că D ≈ A: n-a ieșit.

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine)
| braț | noaptea 1: s1 | s2 | media | noaptea 2: s1 | s2 | **media** | − A |
|---|---|---|---|---|---|---|---|
| **A** ca azi (răcire 25 %, reîncălzire) | 1,8248 | 1,8351 | 1,8300 | 1,6990 | 1,7004 | **1,6997** | — |
| **B** lanț, ramura liniară 10 % | 1,8335 | 1,8435 | 1,8385 | 1,7163 | 1,7156 | **1,7159** | **+0,0163** |
| **C** lanț, ramura 1-√ 10 % | 1,8305 | 1,8420 | 1,8362 | 1,7116 | 1,7115 | **1,7115** | **+0,0118** |

**Zgomotul** = |A-s1 − A-s2| la capăt = **0,0014**; 2 × zgomotul = **0,0028**. Între semințe la capăt: B 0,0007, C 0,0001 (mai mici).
După noaptea 1 semințele sunt mai departe una de alta (~0,010 la toate trei), dar diferențele pe aceeași sămânță merg la fel:
B − A = +0,0173 (s1) și +0,0152 (s2); C − B = −0,0047 (s1) și −0,0041 (s2).

## Verdictul, după pragul scris dinainte
- **„B ≤ A − 2 × zgomotul”?** B − A = **+0,0163**, peste +0,0028 → nu trece; mai mult, B ≥ A + 2 × zgomotul → **„lanțul e mai rău”**
  (în forma din fișă: ramura de 10 %, la acest model și la aceste nopți).
- **„C contează doar dacă C ≤ B − 2 × zgomotul”:** C − B = **−0,0044** ≤ −0,0028 → **1-√ contează peste lanț** (pe ramura de 10 %).
  Dar C − A = +0,0118: lanțul cu 1-√ tot pierde față de „ca azi”.

## Ce s-a mai văzut (în afara pragului)
- **Saltul reîncălzirii la A:** în noaptea 2 nota urcă de la 1,825 / 1,835 până la 1,931 / 1,936 (**+0,106 / +0,102**), cel mai sus
  pe la 275–350 de pași după pornire; la 5.750 (tot la vârf) e încă la 1,858 / 1,860, peste nota de la capătul nopții 1. Am prezis +0,02 … +0,06: a ieșit mai mare.
- **Lanțul e înainte, la vârf:** la 6.840 lanțul are 1,809 / 1,814; A la 6.500 (aproape de capătul vârfului nopții 2, 6.650) are
  1,837 / 1,839. Deci lanțul câștigă ce promite fișa (fără reîncălzire, vârf mai lung), dar răcirea lui de 380 de pași aduce
  −0,093 / −0,098, iar A, de la 6.500 la 7.600 (cu răcirea de 950), coboară −0,138 / −0,139.
- **Noaptea 1** (A cu 25 %, B și C cu 10 %, dar cu 570 de pași de vârf în plus): B − A = +0,0085, C − A = +0,0062 — deja aici
  răcirea scurtă pierde.
- Pe ramurile de 10 %, 1-√ e înainte pe tot drumul (după 76 de pași: 1,770 față de 1,792 la s1) și câștigă −0,003 … −0,005 la capăt.

## Paza liniei de bază
- A, noaptea 1: nota scade la fiecare notare (cea mai mare „urcare” −0,002, prag 0,005) ✔. Semințele lui A la capăt: 0,0014
  (prag 0,02) ✔. Reluarea după tăierea în bucăți: aceleași greutăți și aceiași m, v, la bit (verificat înainte, 60 + 60 = 120 de pași) ✔.
- **A la 3.800 față de brațul a din SIM-R: NU în ±0,03, cum am scris** — A e **mai bun** cu 0,05 (1,830 față de 1,881). M-am
  oprit și am căutat: la pasul 0 nota e aceeași (3,887 la amândouă), la 500 și 1.000 de pași, unde ratele sunt aproape egale,
  diferă cu cel mult 0,005 (2,502 / 2,507; 2,290 / 2,290), deci datele, modelul și notarea sunt aceleași. Diferența apare când rata
  coboară: cosinusul lui SIM-R se oprește la 10 % din vârf (1e-4), WSD-ul de aici coboară până aproape de 0, iar la acest model mic
  coborârea ratei aduce mult (la SIM-2b, o rată mică a dat −0,048 în 50 de pași). Nicio greșeală găsită; explicația e **probabilă**,
  nu sigură. Cifrele SIM-R nu se schimbă (acolo toate brațele au avut același program).
- O singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## Brațul D (diagnostic, adăugat după cifrele A / B / C; nu intră în prag)
Predicția lui D a intrat în hub la 07:44, înaintea cifrelor lui; D nu schimbă verdictul de mai sus.
| | s1 | s2 | media | − A | − B |
|---|---|---|---|---|---|
| **D** lanț, ramura liniară 25 % (noaptea 1 = A; noaptea 2: lanțul 2.850 → 5.700, ramura 950 → nota la 6.650) | 1,7077 | 1,7120 | **1,7098** | **+0,0101** | −0,0061 |

Pe aceeași sămânță: D − A = +0,0087 (s1) și +0,0116 (s2). Paza lui D: lanțul reluat din punctul 2.850 dă **aceleași note, la bit**,
ca lanțul inițial la toți cei 11 pași comuni (3.000 … 5.500), la ambele semințe ✔.
**Citirea:** din cele +0,016 pierdute de B, ~0,006 sunt răcirea mai scurtă (10 % față de 25 %), iar ~0,010 rămân și la răcire egală.
La capătul vârfului, lanțul din D (5.700: 1,844 / 1,846) e cam unde e A la 6.500 (1,837 / 1,839), iar răcirile de 950 aduc la fel
de mult la amândouă (−0,136 / −0,134 la D). Diferența e că „linia” lui D a văzut 6.650 de pași de date, a lui A 7.600: la A, pașii de
răcire din noaptea 1 au antrenat modelul care merge mai departe; la lanț s-au dus pe o ramură moartă. **Probabil** asta e tot
costul, iar reîncălzirea (saltul de +0,10) se recuperează la A în noaptea 2. Prezis D − A în −0,006 … +0,006 → +0,010: **greșit**.

## Predicția față de ce a ieșit
A la 3.800: prezis 1,875–1,890 → **1,830** (mai bine; vezi paza). Zgomot: prezis 0,002–0,006 → 0,0014 (mai mic). A la 7.600: prezis
1,80–1,84 → **1,700** (mult mai bine). Saltul: prezis +0,02…+0,06 → +0,10. B − A: prezis −0,006…+0,006, „nedovedit” → **+0,016,
„mai rău”**. C − B: prezis −0,001…−0,005, „nedovedit” → −0,0044, **„contează”** (în bandă, dar zgomotul a ieșit mai mic decât credeam).
Noaptea 1: prezis B, C cu +0,005…+0,015 față de A → +0,0085 / +0,0062 ✔.

## Ce n-a mers / abateri
- Paza „±0,03 față de SIM-R” n-a trecut (mai sus); am mers mai departe după căutare, cu abaterea scrisă aici.
- Ce am ales eu, fișa nu spune: la A, noaptea 2 păstrează m, v și contorul; răcirile coboară până aproape de 0.
- Fișa schimbă la B două lucruri deodată (de unde pornește noaptea și lungimea răcirii); de aceea brațul D, adăugat după cifre, cu
  predicția trimisă în hub înaintea cifrelor lui; nu intră în prag.
- Ora din antetul lui `PREDICTIE.md` („~05:05”) e pusă cu mâna; commit-ul din hub e de la 04:54, înaintea primei cifre.

## Ce nu spune proba
Nimic despre Kronos mare sau despre placă: model de 4 mil. parametri, lot mic (16 ferestre), nopți de 3.800 de pași, două nopți, fără
faza „pe bucăți”, fără text nou de la o noapte la alta. La acest model zgomotul ratei de vârf e mare, deci răcirea cântărește mult mai
mult decât la un model mare cu lot mare; lucrarea din fișă (după fișă, model de 210 M; n-am citit-o eu) a văzut altceva. Rezultatul spune doar că, la mic, **o
răcire de 10 % pe ramură nu ajunge** ca să bată „răcire 25 % + reîncălzire”, iar **ramura moartă costă** (D) mai mult decât
reîncălzirea. La Kronos (model mare, nopți lungi) socoteala poate ieși altfel; proba de aici nu o arată.

## Refacerea
`python3 cod/aduceR.py /home/claude/sim-date` (datele), `bash cod/lantN.sh 1` și `bash cod/lantN.sh 2` (deodată, câte un fir; ~3 h
pe 2 nuclee), `bash cod/lantD.sh 1|2` (~45 min), `python3 cod/analizaN.py` (citește doar json-urile din `rezultate/simN/`). Determinist.
