# PREDICTIE — proba vectorilor (scrisă 23 dec 2026, ~17:20, înainte de prima rulare; ora corectată la 17:24, prima mea notă greșise ora)

**Proba:** `vectori/fa_vectori.py` (Python 3.12.10, funcțiile uneltei Kronos importate neschimbate) scrie răspunsuri de probă și
verdictele Python; `cargo test` le compară cu crate-ul `note_ec1`.
**Pragul (din SARCINA, nu se schimbă):** același verdict la **toate** (100 %), cel puțin 200 de răspunsuri.

**Ce cred că iese la prima rulare:** 97–99,5 % potrivire; 1–6 nepotriviri, cel mai probabil la (1) numerele cu punct de mii
și virgulă (backtracking-ul expresiei regulate), (2) cifrele / spațiile Unicode la pasul 3 din `norm`, (3) adunarea N1
(compensarea din `sum()`). După reparare (doar în crate, nu în prag), 100 %. Șansa să iasă 100 % din prima: ~30 %.

## Ce a ieșit (23 dec 2026, 17:24; textul de mai sus neschimbat)
**100 % din prima rulare**, fără nicio reparare: 420 de răspunsuri de probă; norm + contine 2.940/2.940; numere_din + corect
2.100/2.100; taie + gata_randul + strip + intrebarea 2.100/2.100; N2 294/294 (6 examene de probă); N4 294/294; adunarea N1
54/54 (identic la bit); fereastra N1 90/90. Predicția mea (97–99,5 %) a fost prea pesimistă.
**Testele chiar prind greșeli** (probă de mutație, apoi codul pus la loc): fără compensarea din `sum()` → 52/54; fără „capăt de
cuvânt” la pasul 3 din `norm` → 2.863/2.940; fără revenirea la grupa `.ddd` anterioară → 2.075/2.100; fără `\x1c`–`\x1f` ca
spații → 2.066/2.100.
Toate sunt SIMULARE pe procesor, în cloud; nimic pe placă.
