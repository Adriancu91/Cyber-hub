# SIM-1b · Harta greutății pe modelul aplatizat — PREDICȚIA și regulile (24 dec 2026, ~18:00, înaintea cifrelor brațelor)

**SIMULARE pe procesor** (2 nuclee), model mic 4 × 256, Wikipedia în română 8 MB (`date/MANIFEST.json`, refăcute azi: aceeași
sumă SHA-256 și aceleași numere de simboluri). Cererea centrului (nota din 23 dec 19:15): harta greutății pe modelul aplatizat,
cu costul hărții numărat, **aceeași regulă ca la SIM-1**. Cod nou: `cod/sim1b.py`, `cod/lant1b-F.sh`, `cod/lant1b-brate.sh`.

## 0. Punctul de plecare și paza
- **Punctul aplatizat** = cel din SIM-2b (P\* = 12.500 de pași, nota 1,8468), **refăcut acum** cu același cod (`sim2b.py aplatizeaza`,
  sămânța 1), în `rezultate/sim1b/F-refacut.json`. Paza: fiecare notă trebuie să fie egală cu cea din `rezultate/sim2b/F.json`
  (diferență ≤ 1e-6). Altfel mă opresc. (Prima notă, la pasul 250, e deja identică: 2,711424557707754.)
- **B0-s1 = brațul S-s1 din SIM-2b refăcut** (aceeași stare a alegerii ferestrelor, lr constant 1e-3). Paza: notele lui la
  k = 250, 500, …, 3.000 trebuie să fie egale cu cele din `rezultate/sim2b/S-s1.json` (≤ 1e-6). La fel B0-s2 față de S-s2.
- Paza liniei de bază (învățare lină, mărimea mare peste cea mică) a fost arătată în SIM-2b (`sim2b/PAZA.md`); aici e aceeași
  linie de bază, refăcută la bit. **Cinstit:** notele lui B0 până la 6.000 de pași le știu deja din SIM-2b (S-s1, S-s2);
  pe ele am ales bugetul. Brațele cu hartă (H1, H2) și B0-s3 sunt cifre noi.

## 1. Bugetul (scris acum, nu se schimbă)
**3.000 de pași-echivalenți de la P\*.** De ce: B0 (S-s1/S-s2) a mai câștigat ~0,011 de la P\* la 3.000 și nimic de la 3.000 la 6.000
(media 1,8353 → 1,8411), deci 3.000 e locul unde B0 se aplatizează din nou; e și bugetul lui SIM-1 și T din SIM-2b. Toate brațele: lot 16,
AdamW, lr constant 1e-3 fără încălzire nouă (ca S din SIM-2b), tăiere a gradientului 1,0. Nota: biți pe octet pe aceleași 640 de ferestre
nevăzute, la fiecare 150 de pași-echivalenți (grila) și la capăt.

## 2. Brațele
- **B0-s1, B0-s2, B0-s3:** ferestre la întâmplare; s1 = continuarea alegerii lui F; s2 și s3 = alegerea repornită cu sămânța 2, 3.
  (s3 e în plus față de SIM-1, ca zgomotul să nu vină dintr-o singură pereche; în SIM-2b perechea a dat 0,0008 la T și 0,0068 la 2T.)
- **H1:** harta de la pasul 0 al brațului (pe modelul deja învățat), refăcută la fiecare 500 de pași de antrenare: 2.000 de bucăți,
  o fereastră la întâmplare din fiecare, probabilitatea bucății = 0,8 × pierderea ei / suma + 0,2 / 2.000. **Costul:** o hartă =
  2.000 / (3 × 16) = 41,67 pași, scăzuți din buget ⇒ 6 hărți (k = 0, 500, …, 2.500) = 250 de pași; H1 face 2.750 de pași de antrenare.
- **H2:** B0-s1 până la 1.500 (aceeași stare), apoi harta la k = 1.500, 2.000, 2.500 ⇒ 125 de pași; 2.875 de pași de antrenare.

## 3. Pragul (al centrului, din SARCINA, neschimbat) și cum îl citesc
**H1 sau H2 trece** dacă ajunge la nota finală a lui B0 în **cel mult 85 %** din buget (≤ 2.550) **și** la buget întreg nu e mai slab decât B0.
- **Măsura întâi (exact ca SIM-1):** nota finală B0 = media lui B0-s1, B0-s2, B0-s3 la 3.000; „ajunge” = primul punct (interpolat liniar
  pe grilă) unde nota coboară la ea; **zgomotul = cea mai mare diferență între două semințe B0 la 3.000**; „mai slab” = final H − final B0
  > 2 × zgomotul (sub asta: „nedovedit”, nu „mai slab”).
- **Măsura a doua (scrisă acum, pentru că pe palier o notă tremură cu ±0,005 de la o măsurare la alta):** finala = media ultimelor 3 note
  de pe grilă (2.700, 2.850, 3.000); „ajunge” = primul punct c al grilei unde media notelor (c − 150, c, c + 150) coboară la finala B0 de
  aici; zgomotul = cea mai mare diferență între semințe la această finală.
- **Verdictul:** „trece” doar dacă trece la ambele măsuri; dacă trece numai la una: „nedovedit (tremurul palierului)”.
- **Etalon (scris acum):** spun și la ce punct ajunge fiecare B0 la nota finală a mediei B0. Dacă un B0 însuși ajunge acolo sub 85 %,
  scriu că prima jumătate a pragului nu deosebește brațele pe acest palier și judec mai ales a doua jumătate.
- **De raportat:** notele la 25 %, 50 %, 100 % pentru toate brațele; nota la aceiași **pași de antrenare** (fără costul hărții);
  hărțile: p_max / p_min, pierderea pe bucăți (min / medie / max), cât de mult seamănă hărțile la rând (corelația), și
  **ce fel de text e „greu”**: cât din bucățile cele mai grele 10 % față de cele mai ușoare 10 % sunt cifre și semne din afara
  alfabetului românesc (bănuiala din SIM-1: tabele, liste, text străin), măsurat pe octeții bucăților, fără citate.

## 4. Ce cred că iese
- Refacerile (F, B0-s1, B0-s2) ies identice la bit (același cod, aceleași fire, aceeași bibliotecă pe aceeași arhitectură).
- Pe modelul aplatizat pierderea pe bucăți e mai împrăștiată decât în SIM-1 (unele bucăți sunt deja știute pe de rost): cred
  **p_max / p_min între 4 și 8** (în SIM-1: 2,9–3,7).
- Pe palier, pașii în plus aproape nu mai ajută B0, deci costul hărții (250 / 125 de pași) **contează puțin**; întrebarea devine
  doar dacă alegerea după pierdere ajută. Harta trimite modelul spre bucățile grele, care cred că sunt mai ales cifre, tabele, liste
  și text străin — puțin folositoare pentru proba obișnuită — și mai rar spre cele știute.
- **H1: nu trece** (încredere ~70 %): final la ±0,006 de B0, „nedovedit” la a doua jumătate; poate trece formal prima jumătate prin
  tremurul palierului. Șansă mică (~25 %) ca H1 să fie mai bun cu 0,005–0,01, pentru că repetă mai rar textul învățat pe de rost.
- **H2: nu trece**, final în zgomot față de B0.
- Bucățile cele mai grele 10 % au **mai multe cifre și semne străine** decât cele mai ușoare 10 % (încredere ~80 %).
- Zgomotul între cele 3 semințe B0 la 3.000: 0,002–0,008.

## 5. Ce nu va spune proba
Nimic despre Kronos sau despre placă. Palierul e al unui model de 4 mil. parametri pe 8 MB de text repetat de ~10 ori, cu lr constant.
Nu spune nimic despre o hartă scrisă gratis de motor în timpul antrenării, nici despre text repetat de 16 ori (conversațiile).
