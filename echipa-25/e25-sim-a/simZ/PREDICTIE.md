# SIM-Z · Capătul răcirii — PREDICȚIA și regulile, scrise înainte de orice cifră (24 dec 2026, 11:55)

**SIMULARE pe procesor** (2 nuclee). Sarcina: nota centrului din 24 dec 08:53, punctul (2), reluată la 11:42 ca pasul următor.
Codul nou: `cod/simZ.py`, `cod/lantZ.sh`, `cod/analizaZ.py` (scrise de noi). Nicio sursă din afară; ideea vine din SIM-N
(A, răcit liniar până aproape de 0, a ieșit cu 0,05 mai bun decât SIM-R a, răcit cosinus până la 10 %).

## 0. Datele și modelul (aceleași ca la SIM-R / SIM-N)
Wikipedia în română (CC BY-SA 4.0), 24 MB de antrenare, aceeași probă nevăzută (640 de ferestre), același vocabular, aceeași sumă
SHA-256 (`date/MANIFEST.json`, refăcute cu `cod/aduceR.py`). Model 4 × 256, lot 16, AdamW (β 0,9 / 0,95, wd 0,1), tăiere la 1,0,
rata de vârf 1e-3. Fluxul de date ca la SIM-N: fereastra a k-a vine din trecerea k ÷ W, amestecarea (sămânța, trecerea).

## 1. Brațele (o noapte = 3.800 de pași; semințele 1 și 2 la toate)
Același program până la răcire (ca brațul A din SIM-N): încălzire 190 de pași, vârf constant până la 2.850, apoi **răcire liniară
de 950 de pași** (25 %). Singurul lucru schimbat e **capătul răcirii, c** (din vârf):
rata la pasul i al răcirii (i = 0 … 949) = vârf · (1 − (1 − c) · i / 950). Deci ultimul pas are vârf · (c + (1 − c) / 950).
| braț | c | ultimul pas (din vârf) |
|---|---|---|
| **Z10** (linia de bază) | 10 % | 0,1009 |
| **Z3** | 3 % | 0,0310 |
| **Z1** | 1 % | 0,0110 |
| **Z0** | 0 | 0,00105 (= brațul A din SIM-N, noaptea 1) |
Rulat economic, fără să schimbe brațele: trunchiul 0 → 2.850 e comun celor patru (o singură rulare pe sămânță, punct salvat: model
+ m, v + contor); fiecare răcire pornește din el.

**Noaptea a doua (cât din câștig rămâne):** din modelul răcit Z0 și din Z10, aceeași noapte 2 „ca azi” (ca A din SIM-N): m, v și
contorul păstrate, încălzire nouă de 190 de pași de la 0, vârf până la 6.650, răcire liniară 950 până la vârf / 950 (ultimul pas).
Brațe: **Z0→N2** și **Z10→N2**, ambele semințe (al doilea nucleu e liber oricum).
**Scurtătura (doar dacă paza o permite):** Z0→N2 e exact brațul A din SIM-N. Dacă Z0 reface A la 3.800 **la ultima cifră** (1,8248 /
1,8351, din `rezultate/simN/s*-A.json`), iau Z0→N2 din SIM-N (1,6990 / 1,7004) și nu-l mai rulez. Dacă nu se potrivește la ultima
cifră (altă mașină → alte rotunjiri), rulez Z0→N2 aici și folosesc doar cifrele mele.

## 2. Notele
Biți pe octet pe proba nevăzută; în trunchi la fiecare 250 de pași și la 2.850; în răciri din 95 în 95; în noaptea 2 la 250 și din 25
în 25 în primii 500 de pași. **Nota unui braț = nota la capătul lui** (3.800, respectiv 7.600).

## 3. Paza liniei de bază (înainte de comparații)
- Trunchiul: nota scade la fiecare notare (fără urcări mai mari de 0,005 între două note la rând), de la ~3,9.
- Trunchiul la 2.850 față de SIM-N (1,9908 / 1,9933): trebuie în ±0,005; altfel mă opresc și caut.
- Z10 la 3.800: cele două semințe cel mult 0,02 una de alta.
- O singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## 4. Pragul (din nota centrului, neschimbat) și cum îl citesc
> **„Contează” dacă diferența față de 10 % trece de 2 × zgomotul.**

Nota fiecărui braț = **media celor 2 semințe** la 3.800. **Zgomotul = |Z10-s1 − Z10-s2|** (linia de bază e Z10). Pentru Z3, Z1, Z0:
„contează” dacă |braț − Z10| > 2 × zgomotul; altfel „nedovedit”. Raportez și diferențele pe aceeași sămânță (braț − Z10, s1 și s2)
și |s1 − s2| la fiecare braț, și spun dacă unul e mai mare decât zgomotul liniei de bază.
**Noaptea 2** (nu are prag de la centru; îl scriu eu acum, înainte de cifre): câștigul nopții 1 = Z10 − Z0 (la 3.800); câștigul rămas
= Z10→N2 − Z0→N2 (la 7.600); **partea rămasă** = rămas / câștig. „Câștigul rămâne” dacă rămasul trece de 2 × zgomotul nopții 2
(|Z10→N2-s1 − Z10→N2-s2|); altfel „se pierde la reîncălzire”.

## 5. Ce cred că iese (predicția)
- Z0 la 3.800: **1,830** (= A din SIM-N, dacă mașina rotunjește la fel). Z10: **1,860–1,875**. Z3: **1,840–1,850**. Z1: **1,833–1,840**.
- Deci Z0 − Z10 ≈ **−0,03 … −0,045** (mai puțin decât cele −0,05 din SIM-N, unde se schimba și forma: cosinus față de liniar).
  Zgomotul Z10: **0,001–0,006**. Verdict prezis: **Z3, Z1, Z0 „contează”**; câștigul vine mai ales din ultimii pași (1 % ≈ 0).
- Noaptea 2: Z10→N2 − Z0→N2 = **0 … +0,006**: reîncălzirea șterge cea mai mare parte; partea rămasă **sub 20 %**, verdict prezis
  „se pierde la reîncălzire” (încredere mică: poate un model mai adânc răcit pornește noaptea 2 dintr-un loc mai bun).

## 6. Ce nu va spune proba
Nimic despre Kronos sau despre placă: model de 4 mil. parametri, lot mic, nopți de 3.800 de pași, o singură formă (liniară) și o
singură lungime a răcirii (25 %). La un model mic cu lot mic zgomotul ratei de vârf e mare, deci răcirea cântărește mai mult decât la
un model mare cu lot mare. Proba spune doar dacă, la noi, capătul răcirii sub 10 % mai aduce ceva și dacă acel câștig trece de o
noapte cu reîncălzire.
