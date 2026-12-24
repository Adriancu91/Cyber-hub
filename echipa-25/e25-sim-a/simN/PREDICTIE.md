# SIM-N · Lanțul de nopți A / B / C — PREDICȚIA și regulile, scrise înainte de orice cifră (24 dec 2026, ~05:05)

**SIMULARE pe procesor** (2 nuclee). Sarcina: nota centrului din 23 dec 22:34 („apoi, dacă rămâne timp: lanțul de nopți A / B / C din
`fise/R-lant-nopti.md`”). Fișa e a cercetașului; lucrarea pe care se sprijină (Hägele și alții, arXiv 2405.18392) a citit-o el, nu
această sesiune. Codul nou: `cod/simN.py`, `cod/lantN.sh` (scrise de noi).

## 0. Datele și modelul (aceleași ca la SIM-R)
Wikipedia în română (CC BY-SA 4.0), 24 MB de antrenare (7.844.690 de simboluri, 60.811 ferestre de 129), aceeași probă nevăzută
(640 de ferestre), același vocabular; aceeași sumă SHA-256 (`date/MANIFEST.json`, `cod/aduceR.py`). Model 4 × 256, lot 16, AdamW
(β 0,9 / 0,95, wd 0,1), tăiere la 1,0, rata de vârf 1e-3.
**O noapte = T = 3.800 de pași × 16 ferestre = o trecere prin tot textul.** Două nopți = 2 treceri (la SIM-R, 2 treceri n-au costat).
Fluxul de date e același pentru toate brațele unei semințe: fereastra a k-a văzută de „linia” modelului vine din trecerea k ÷ W,
cu amestecarea (sămânța, trecerea).

## 1. Brațele (2 semințe fiecare: 1 și 2; sămânța schimbă pornirea modelului și ordinea ferestrelor)
| braț | noaptea 1 | noaptea 2 | pași de calcul |
|---|---|---|---|
| **A** (ca azi) | 5 % încălzire (190), vârf până la 2.850, răcire liniară 25 % (950) până la ~0 | din modelul **răcit**, cu m, v și contorul păstrate: încălzire nouă 190 de la 0, vârf, răcire liniară 25 % | 7.600 |
| **B** (lanț) | 5 % încălzire, vârf până la 3.420; **ramura** = răcire liniară 10 % (380) până la ~0 → nota nopții 1 | **din punctul de dinaintea ramurii** (3.420, la vârf, m, v păstrate), fără încălzire, vârf până la 6.840; ramura liniară 380 → nota nopții 2 | 7.600 |
| **C** | = B, dar ramurile cu răcirea 1-√: v · (1 − √(i / 380)) | = B, cu 1-√ | 7.600 |

Calculul e egal: 2 T pe braț. La B și C, „linia” modelului notat la capăt a văzut 7.220 de pași (380 s-au dus pe ramura moartă a
nopții 1) — asta e prețul ramurii și intră în comparație, cum cere fișa.
Rulat economic, fără să schimbe nimic din brațe: lanțul (încălzire + vârf constant până la 6.840) e comun lui B și C și, până la 2.850,
și lui A; din el se salvează punctele 2.850, 3.420 și 6.840 (model + m, v + contor). Reluarea după tăierea în bucăți dă aceleași
greutăți și aceiași m, v, la bit (verificat înainte pe 120 de pași: 60 + 60 față de 120 dintr-o bucată).
**Ce am ales eu (fișa nu spune):** la A, noaptea 2 păstrează m, v și contorul (punctul de control le ține); ramurile coboară până
aproape de 0 (ultimul pas: 1/380 din vârf la liniar), A până la 1/950. Un fir pe proces, câte o sămânță pe nucleu.

## 2. Notele
Biți pe octet pe proba nevăzută: în lanț și la A la fiecare 250 de pași (la A și din 25 în 25 în primii 500 de pași ai nopții 2, ca să
se vadă saltul de la reîncălzire), în ramuri din 38 în 38. **Nota unui braț = nota la capătul nopții a doua** (A: pasul 7.600; B, C:
capătul ramurii din 6.840). Raportez și nota nopții 1 (A la 3.800; B, C la capătul ramurii din 3.420).

## 3. Paza liniei de bază (înainte de comparații)
- A, noaptea 1: nota scade la fiecare notare (fără urcări mai mari de 0,005 între două note la rând), de la ~3,9.
- Cele două semințe ale lui A la capăt: cel mult 0,02 una de alta.
- A la 3.800 (o noapte WSD 25 %) trebuie să fie în ±0,03 de brațul a din SIM-R (aceiași pași, aceleași date, cosinus până la 10 %):
  1,8829 / 1,8795. Altfel mă opresc și caut.
- O singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## 4. Pragul (copiat neschimbat din fișă) și cum îl citesc
> **B ≤ A − 2 × zgomotul; C contează doar dacă C ≤ B − 2 × zgomotul.**

A, B, C = **media celor 2 semințe** a notei de la capătul nopții a doua. **Zgomotul = |A-s1 − A-s2|** (linia de bază = „ca azi”, ca în
`SIMULARI-COMUN.md`); raportez și |s1 − s2| la B și C și spun dacă unul e mai mare. Dacă B trece: „lanțul ajută”; altfel „lanțul:
nedovedit” (sau „mai rău”, dacă B ≥ A + 2 × zgomotul). La C la fel, față de B. Din fișă: forma 1-√ contează doar împreună cu lanțul.
Pe lângă prag (nu-l schimbă): cât urcă nota lui A în primii 500 de pași ai nopții 2 față de capătul nopții 1 (saltul reîncălzirii) și
aceeași comparație după noaptea 1 (A 25 % față de B, C 10 %).

## 5. Ce cred că iese (predicția)
- A la 3.800: **1,875–1,890** (cam ca SIM-R a); zgomotul la capăt **0,002–0,006**.
- A la 7.600: **1,80–1,84**. Saltul reîncălzirii la A: nota urcă **+0,02…+0,06** în primii ~200 de pași ai nopții 2, apoi coboară.
- B − A la capăt: **−0,006 … +0,006**. B câștigă vârful mai lung și lipsa reîncălzirii, dar pierde 380 de pași de linie și are
  răcirea de 10 % în loc de 25 % (la noi rulările sunt scurte, deci răcirea lungă cântărește mai mult decât în lucrare). Cred
  **„lanțul: nedovedit”**. Încredere mică.
- C − B: **−0,001 … −0,005** (1-√ puțin mai bună), deci sub 2 × zgomotul: **„1-√: nedovedit”**.
- Noaptea 1: B și C (răcire 10 %) puțin mai slabe decât A (25 %), cu **+0,005…+0,015**.

## 6. Ce nu va spune proba
Nimic despre Kronos mare sau despre placă: model de 4 mil. parametri, 24 MB, nopți de 3.800 de pași (nu ore), două nopți (nu zeci),
fără faza „pe bucăți” și fără schimbarea textului de la o noapte la alta. Spune doar dacă, la mic, continuarea din punctul de dinaintea
răcirii bate „răcit + reîncălzit” la calcul egal, și dacă forma 1-√ adaugă ceva peste lanț.

## 7. Adăugat la 24 dec ~07:50, DUPĂ cifrele A / B / C: brațul D, doar diagnostic (nu intră în prag, pragul de mai sus rămâne)
La A / B / C, B schimbă două lucruri deodată față de A: (1) noaptea 2 pornește din punctul de dinaintea răcirii, (2) răcirea are
10 % în loc de 25 %. Ca să se vadă care din ele a cântărit, **D = lanțul cu ramura de 25 %**: noaptea 1 = exact noaptea 1 a lui A
(vârf până la 2.850, răcire liniară 950); noaptea 2 = lanțul continuă din punctul 2.850 (vârf, m, v păstrate, fără încălzire) până la
5.700, apoi ramura liniară de 950 → nota la 6.650. Calcul: 2 T, ca la celelalte. 2 semințe. Codul: `cod/simN.py --lucrare lant2` și
ramura `--din 5700 --lung 950`; `cod/lantD.sh`.
Pază: lanțul reluat din punctul 2.850 trebuie să dea **aceleași note** ca lanțul inițial la pașii comuni (3.000 … 5.500).
**Predicția (scrisă înainte de cifrele lui D):** D − A în **−0,006 … +0,006** (la răcire egală, lanțul ≈ reîncălzirea), deci
aproape toată pierderea lui B vine din răcirea mai scurtă, nu din lanț.
