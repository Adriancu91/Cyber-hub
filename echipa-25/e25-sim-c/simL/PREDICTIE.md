# SIM-L · Lanțul de nopți — PREDICȚIA (scrisă 24 dec 2026, 08:50, înaintea oricărei cifre)

**SIMULARE pe procesor**, model mic 4 × 256 (aceeași mașină ca e25-sim-a: `cod/model.py`, `cod/bpe.py`, copiate neschimbate),
Wikipedia în română (CC BY-SA 4.0), 24 MB de antrenare (`cod/aduceR.py`, aceeași sumă SHA-256, aceeași probă de 640 de ferestre,
același vocabular de 4.096 ca SIM-R). Fișa: `echipa-25/e25-cercetas/fise/R-lant-nopti.md`. Codul: `cod/simL.py`, `cod/lantL.sh`.

## Ce rulez (fixat acum)
- O noapte = **T = 1.500 de pași**, lot 16 × 129, lr de vârf 1e-3 (ca la SIM-R). Mașina asta face ~0,5 s pe pas (de 2 ori mai încet
  decât a lui e25-sim-a), deci ~13 min pe braț. 2 semințe (1, 2). Ferestrele: o singură amestecare pe sămânță a celor 60.811.
- **n1** (noaptea 1, comună): încălzire 5 % (75 p.), vârf până la 75 % (1.125), răcire liniară 25 % până la 0. Ferestrele 0 … 24.000.
  Păstrează P (pasul 1.125, cu m, v, contorul AdamW) și modelul răcit R1.
- **A** (ca azi): din R1, doar greutățile (m = v = 0, contor 0), aceeași rețetă, **aceleași ferestre în aceeași ordine** (ca F1).
- **A′** (cerut de centru): = A, dar pe ferestrele 24.000 … 48.000 (nevăzute).
- **B** (lanț): din P cu m, v, contorul; fără încălzire; vârf 90 % (1.350 p.), răcire liniară pe ramura de 10 % (150 p.) până la 0.
  Ferestrele continuă de unde a rămas P: 18.000 … 42.000 (trunchiul nu le-a văzut; răcirea nopții 1 a văzut 18.000 … 24.000).
- **C** = B, cu răcirea ramurii 1-√: lr = vârf · (1 − √f).
- Nota: biți pe octet pe proba nevăzută, la capătul nopții a doua. Ordinea rulărilor: n1-s1, n1-s2, A-s1, A-s2, B-s1, B-s2, A′-s1,
  A′-s2, C-s1, C-s2.

## Pragurile (copiate neschimbate din fișă, plus cererea centrului)
- **Zgomotul** = |A-s1 − A-s2| (linia de bază de 2 ori). Comparațiile pe mediile celor 2 semințe; scriu lângă și diferențele pe sămânță.
- **B trece** dacă B ≤ A − 2 × zgomotul. **C contează** doar dacă C ≤ B − 2 × zgomotul. O diferență sub 2 × zgomotul = „nedovedit”.
- **A′ − A** se raportează cu zgomotul lângă (fără prag în fișă). În plus, doar ca lămurire (nu intră în prag): B − A′, ca să se vadă
  cât din B vine din lanț și cât din ferestrele noi.
- **Paza liniei de bază:** pierderea nopții 1 scade lin (fără salturi), răcirea ajută (R1 mai bun decât P), iar A la capăt e mai bun
  decât n1 la capăt. Dacă nu: mă opresc și caut greșeala înaintea oricărei comparații.

## Ce cred că iese
- Zgomotul: ~0,003–0,005 (SIM-R a avut 0,0034 la 3.800 de pași; aici nopțile sunt mai scurte).
- n1 la capăt ~2,02–2,08; P ~0,06–0,10 mai slab decât R1 (răcirea aduce mult la un model mic).
- **A′ − A ≈ −0,010** (A′ mai bun): A vede a doua oară aceleași ferestre în aceeași ordine; la SIM-R 2 treceri au costat +0,007 la
  simboluri egale, aici repetarea e chiar în aceeași ordine. Probabil peste 2 × zgomotul (~60 %).
- **B − A ≈ −0,012**; cred că **B trece** pragul (~60 %), dar mai ales din ferestrele noi. **B − A′ ≈ −0,002** (în zgomot): trunchiul
  lui B are mai puțini pași (1.125 + 1.500) decât A′ (1.500 + 1.500), dar nu pierde nimic cu reîncălzirea; cred că se anulează.
- **C − B ≈ −0,002**: C **nu** trece pragul lui (~80 %); fișa spune că forma 1-√ e mică.
- Ce ar arăta că mă înșel: A′ ≈ A (repetarea unei singure treceri nu costă la acest model) sau B mult mai bun decât A′ (lanțul ajută
  singur, nu doar prin date).
