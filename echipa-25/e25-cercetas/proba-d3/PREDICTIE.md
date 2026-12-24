# Proba D3 — „câte formulări ajung” — predicția (scrisă 2026-12-24, commit 14:16, ÎNAINTE de orice rulare; ora din titlu corectată după `git log`, textul neschimbat)

**Ce rulez:** SIMULARE pe procesor (2 fire), lumea inventată a probei D (2.000 de oameni × 6 atribute, sămânța lumii 2026),
programul `proba-d/antreneaza_d.py` **neschimbat**, brațul (b) („formulări + ordinea propozițiilor amestecată”), model comun
4 × 256, runda a doua: **7.200 de pași de pregătire + 1.200 de pași de întrebări**, lot 16 × 128 — **același buget în toate brațele**
(același număr de pași, deci de simboluri; la mai puține formulări textul doar se repetă de mai multe ori).
Singura schimbare e în date: `proba-d/genereaza.py --formulari k` (opțiunea există deja) pentru k = 1, 2, 3, fiecare în dosarul lui;
oamenii, biografia (a) și întrebările rămân aceleași (verific), iar vocabularul e copiat din lumea cu 5 formulări (același codor).
- Brațele noi: **k = 2, 3, 1**, semințele **1, 2, 3** (9 rulări, ~40–45 min fiecare). Ordinea (cerută de centru): întâi 2 și 3
  (f2s1, f3s1, f2s2, f3s2, f2s3, f3s3), apoi 1 (f1s1, f1s2, f1s3).
- **k = 5 nu se rulează din nou:** e brațul (b) al probelor D și D2, același program și aceeași rundă; folosesc toate cele 6 semințe
  ale lui (media 39,83 %; cea mai slabă 16,52 %), iar în tabel scriu și media pe semințele 1–3 (36,62 %).
- Reper, doar în tabel: (a) o formulare, ordinea fixă, 6 semințe, media 7,70 %.

**Pragul (al meu, scris acum, nu se schimbă):** nota = potrivire exactă pe cei 1.000 de oameni nevăzuți la întrebări.
- Câștigul G(k) = media(k) − media(1). „Cea mai mare parte a câștigului” = **G(k) ≥ 0,75 × G(5)**.
- **Răspunsul:** cel mai mic k din {2, 3} care trece; dacă niciunul: „câștigul nu se strânge devreme: e nevoie de 5 (sau mai multe)”.
- **Valabil** doar dacă cea mai slabă sămânță la 5 (16,52 %) e peste cea mai bună sămânță la 1; altfel „nedecis” (câștigul lui 5 față
  de 1 nu e mai mare decât zgomotul).
- **„Sigur” / „probabil”:** „sigur” doar dacă, în plus, cea mai slabă sămânță la k e peste cea mai bună la 1; altfel „probabil”.
- Dacă brațul 1 nu se termină: aceeași regulă cu (a) ca bază (media 7,70 %), spus limpede ca înlocuire.

**Paza (ca la D și D2):** pierderea scade lin; memoria biografiilor ≥ 80 % la capătul pregătirii; nota pe întrebările văzute ≥ 85 %.
O rulare care n-o trece se raportează și nu intră în verdict fără să spun.

**Verificare înainte de rulări (nu e o cifră de notă):** refac lumea cu 5 formulări și rulez 200 de pași din (a1): pierderea la pașii
100 / 200 trebuie să fie 4,0081 / 1,7235 (ca la D și D2). Dacă diferă mult, mă opresc.

**Ce cred că iese (media pe semințele 1–3, nevăzuți):**
- k = 1 (o formulare, ordinea amestecată): **10 %** (între 6 și 16 %) — puțin peste (a); amestecul ordinii singur ajută puțin.
- k = 2: **22 %** (între 12 și 35 %); k = 3: **29 %** (între 15 și 45 %); k = 5 e cunoscut (39,8 %).
- Zgomotul rămâne mare: 15–35 de puncte între semințe la k = 2 și 3.
- Verdictul la prag: **k = 3** cu ~45 %, „e nevoie de 5” cu ~35 %, **k = 2** cu ~20 %; „sigur” puțin probabil (~25 %): cu 3 semințe
  cea mai slabă sămânță la 2 sau 3 cade ușor sub cea mai bună la 1.

## Ce a ieșit
(se scrie după cifre, sub această linie; predicția de mai sus rămâne neschimbată)
- 2026-12-24 22:45. Verificarea reluării: 4,0081 / 1,7235, ca la D și D2. Paza trece la toate cele 9 rulări.
- k = 1: 4,21 % (prezis 10 %, 6–16 %) — greșit, sub (a). k = 2: 20,12 % (prezis 22 %) — da. k = 3: 41,74 % (prezis 29 %, 15–45 %) — în interval.
- Verdict: **ajung 3 formulări, „sigur”** (G(3) = 105 % din G(5); prezis k = 3 cu ~45 %, „sigur” cu ~25 %). Cifrele în `REZULTAT.md`.
