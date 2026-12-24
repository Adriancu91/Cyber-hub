# SIM-L · Lanțul de nopți — REZULTATUL (24 dec 2026, 11:05)

**SIMULARE pe procesor**, model mic 4 × 256, Wikipedia în română (CC BY-SA 4.0), 24 MB de antrenare (60.811 ferestre de 129),
aceeași probă nevăzută (640 de ferestre) și același vocabular ca SIM-R. Fișa: `echipa-25/e25-cercetas/fise/R-lant-nopti.md`.
Predicția: `simL/PREDICTIE.md`, în hub înaintea oricărei cifre (commit `122095675`). **Abatere de notat:** în predicție scrie
„08:50”; ora adevărată a scrierii a fost ~08:35 (am citit greșit ceasul); commit-ul e dovada că a fost înaintea cifrelor.
Altă schimbare după predicție (commit `09ec558e3`, înainte să ruleze B): B păstrează 5 puncte de palier în loc de 3, pentru pasul 3;
antrenarea nu se schimbă (C, rulat după, dă la bit aceleași note ca B până la ramură).
O noapte = **1.500 de pași** × 16 ferestre; noaptea 1 (n1) e comună tuturor brațelor, ca pe placă (noaptea 1 a avut deja loc).
Tabelul îl reface `python3 cod/analizaL.py`, doar din `rezultate/simL/*.json`.

## Pe scurt
**Lanțul (B) iese mai slab decât „ca azi” (A) cu +0,027 biți pe octet**, de ~25 de ori zgomotul, la ambele semințe → **B nu trece**.
Forma 1-√ pe ramură (C) ajută puțin peste lanț (−0,003, abia peste prag), dar C rămâne mult în urma lui A.
**A′ (a doua noapte pe ferestre noi) e mai bun decât A cu −0,007** (de 6 ori zgomotul): pe acest model, reluarea acelorași
ferestre în aceeași ordine (DRUMUL-NOPTII F1) costă, iar costul e mai mare decât zgomotul.

## Tabelul (biți pe octet pe proba nevăzută la capătul nopții a doua; mai mic = mai bine)
| braț | ce e | s1 | s2 | media | − A |
|---|---|---|---|---|---|
| n1 | noaptea 1 (comună), WSD 5 / 70 / 25 % | 2,1085 | 2,1079 | 2,1082 | |
| **A** | ca azi: din R1 (doar greutățile), reîncălzire, aceleași ferestre | 1,9183 | 1,9172 | **1,9177** | — |
| **A′** | = A, ferestre noi | 1,9098 | 1,9120 | **1,9109** | **−0,0069** |
| **B** | lanț: din P (+ m, v), fără încălzire, ramură liniară 10 % | 1,9437 | 1,9466 | **1,9451** | **+0,0274** |
| **C** | = B, ramura 1-√ | 1,9403 | 1,9438 | **1,9421** | +0,0244 |

**Zgomotul** = |A-s1 − A-s2| = **0,0011**; 2 × zgomotul = **0,0022**. Între semințe: A′ 0,0022, B 0,0029, C 0,0035 (ceva mai mari
decât al lui A; nu schimbă niciun verdict: diferențele de mai jos merg la fel pe fiecare sămânță).

## Verdictul, după pragul scris dinainte
- **„B ≤ A − 2 × zgomotul”:** B − A = **+0,0274** (s1 +0,0254, s2 +0,0294) → **NU TRECE**; e chiar mai slab peste 2 × zgomotul.
- **„C contează doar dacă C ≤ B − 2 × zgomotul”:** C − B = **−0,0031** (s1 −0,0034, s2 −0,0027) ≤ −0,0022 → **contează** (la limită,
  peste lanț). Dar C − A = +0,024: lanțul cu 1-√ tot pierde mult față de „ca azi”.
- **A′ − A (cerut de centru):** **−0,0069** (s1 −0,0085, s2 −0,0052), zgomotul 0,0011 → **ferestrele noi ajută, dovedit** (peste 2 × zgomotul).
- În plus (nu intră în prag): B − A′ = +0,034 → ce pierde lanțul nu vine din date (B a văzut ferestre noi pentru trunchiul lui).

## Ce am prezis și ce a ieșit
- Zgomotul ~0,003–0,005 → a ieșit 0,0011 (mai mic). P mai slab decât R1 cu 0,06–0,10 → a ieșit **0,150** (răcirea aduce mult mai mult).
- A′ − A ≈ −0,010 → −0,007 ✔ (direcția și ordinul). **B − A ≈ −0,012, „B trece” → GREȘIT: +0,027, nu trece.** B − A′ ≈ 0 → greșit (+0,034).
- C − B ≈ −0,002, „C nu contează” → greșit la limită (−0,003, contează).

## Ce s-a mai văzut (în afara pragului)
- **Saltul reîncălzirii la A:** după 150 de pași nota urcă de la 2,108 la 2,170 / 2,168 (**+0,061 / +0,060**); până la pasul 600 e
  înapoi sub nota de pornire.
- **Lanțul e în urmă chiar la vârf:** la pasul 1.050 al nopții a doua, ambele brațe la rata de vârf, A are 2,0496 / 2,0504, B are
  2,0558 / 2,0530. Explicația **probabilă** (nu sigură): A pornește din R1, care are în el cei 375 de pași de răcire ai nopții 1;
  B pornește din P, fără ei — răcirea nopții 1 e pentru B o ramură moartă. La acest model, mic și departe de capăt, pașii aceia
  valorează mai mult decât costă saltul reîncălzirii. Ramura de 10 % (150 de pași) aduce apoi −0,077 / −0,076, mai puțin decât
  răcirea de 375 a lui A (−0,131 / −0,132 de la 1.050 la 1.500).
- Aceeași direcție ca SIM-N al lui e25-sim-a (alt montaj: nopți de 3.800, noaptea 1 diferită pe brațe, fără A′): acolo B − A = +0,016,
  C − B = −0,004. Două montaje diferite, același semn.

## Paza liniei de bază
- n1: nota pe probă scade la fiecare notare (3,887 → 2,109, 11 notări), răcirea ajută (R1 − P = −0,150 / −0,150) ✔.
  Pierderea pe loturi de 25 de pași urcă cel mult +0,05 de la o bucată la alta: zgomotul loturilor, nu salturi (nota pe probă nu urcă).
- A la capăt e mai bun decât n1 cu −0,19 ✔. B și C pornesc din P cu exact nota lui P (2,2581 / 2,2583) ✔; C dă la bit notele lui B
  până la pasul 1.350 (aceeași mașină, același șir) ✔.
- O singură mărime de model: regula „cel mare îl ajunge pe cel mic” nu se aplică.

## Ce nu spune proba
- E un model de 4 × 256, cu nopți de 1.500 de pași, departe de capăt (nota încă scade repede); la Kronos, cu nopți lungi și un model
  aproape de palier, pașii de răcire pierduți de lanț pot valora mai puțin, iar saltul reîncălzirii poate costa mai mult. Fișa
  (Hägele 2024) vorbește de modele de 124–210 M; aici nu se vede câștigul lor.
- Nu am încercat un lanț cu ramura de 25 % (ca răcirea lui A): e25-sim-a a arătat (brațul D) că și așa lanțul pierde, la montajul lui.
- A′ vs A măsoară reluarea **unei** nopți, în aceeași ordine; nu spune cât costă o a treia sau a patra reluare (probabil mai mult; SIM-R).
- Totul e SIMULARE pe procesor; nimic de aici nu e măsurat pe placă.

## Ce înseamnă pentru a doua noapte pe placă (citire, nu ordin)
Pe acest model, varianta mai bună e **„ca azi” (din modelul răcit, cu încălzire), dar pe ferestre noi** (A′), nu lanțul din fișă.
