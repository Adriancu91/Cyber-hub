# Rețeta `eltec-rom` v0 — romanele românești 1840–1920 — CIORNĂ (nu se rulează înainte de Î72)
Fișa: `rafturi/eltec-rom.md`. Sursa: `git clone https://github.com/COST-ELTeC/ELTeC-rom` la commitul
`418e9a9e92ade7656e191e71ccd99abf44e4763d`, dosarul `level1/` (40 MB, 100 de fișiere TEI). Sub 1 GB, licența citită.
Pașii de azi (martorul Python, EL0–EL3) sunt în `martor/eltec_martor.py`; EL4 (lipirea cuvintelor rupte) și EL5 (alegerea
după curățenia citirii) se scriu după Î72, apoi unealta Rust și proba 2.

## v1 — regulile EL0b, EL4, EL5 (scrise 28 dec 2026, ~19:45, după Î72 = (a), ÎNAINTE de orice rulare a lor)
Temeiul: centrul, `COADA.md` 28 dec 19:26 p. 3. Numerele vin după, în fișă; regulile de mai jos nu se schimbă după ce le văd
(dacă proba 2 pică, regula nouă se scrie ca v2, cu motivul, și proba se repetă).
- **EL0b — operele anonime.** Un roman fără anul morții autorului intră dacă **(1)** autorul e scris de sursă ca necunoscut
  (`Anonymous`) sau ca pseudonim fără nume adevărat (`[pseudo]` în antet), **(2)** ediția din care e luat textul (prima
  `<bibl>` din `<sourceDesc>`) e apărută până în 1955 inclusiv (70 de ani de la apariție), și **(3)** nici ediția folosită nu
  e una modernă (dacă textul e luat dintr-o ediție de după 1955, romanul **stă deoparte** și întreb centrul: o ediție nouă
  poate avea transcriere sau îndreptări ale editorului). **Pe varianta mai strictă:** romanele cu autor scris pe nume, dar fără
  anul morții (`Caliga (1878-?)`, `Iorgulescu (1880-?)`, „()”), **nu** sunt anonime → rămân afară; numele cu „(psedo?)” (pseudonim
  nesigur) e tratat ca nume → afară. Ambele → întrebare la centru (răspunsul de la 19:26 vorbea de „12 anonime”, dar 6 din cele
  12 ale `e25-surse-ro` au nume de autor).
- **EL4 — cuvintele rupte la capăt de rând.** Un cuvânt `A-B` (litere, o singură cratimă, fără semne) se lipește în `AB` dacă
  **toate**: (i) `A` are cel puțin 2 litere și nu e o formă scurtă (`s n m l c i v ți mi te se ne vă le îl îi o un a nu de ce ca
  să și dar într dintr printr pân după`), (ii) `B` nu e o formă scurtă (`i l o a s ți mi ne vă le au am ai aș ați și un ul lea
  ului lor ne te se să`), (iii) forma lipită `ab` (litere mici) apare în toată colecția de **cel puțin 2 ori**, și (iv) de cel
  puțin **2 ori mai des** decât forma cu cratimă `a-b`. Altfel cuvântul rămâne cum e. Se numără lipirile pe roman.
- **EL5 — alegerea după curățenia citirii.** Pe fiecare roman, după EL0–EL4: cuvintele (doar litere, litere mici, cel puțin 3
  litere) care apar **o singură dată în toată colecția** (cele 100 de romane) sunt „necunoscute”. Rata = necunoscute / cuvintele
  romanului (aceleași reguli). **Intră romanele cu rata ≤ 1,5 %.** De ce așa: o greșeală de citire a literelor dă de cele mai
  multe ori o formă care nu mai apare nicăieri; un cuvânt rar adevărat apare și el o dată, deci pragul lasă loc pentru ele.
  Dacă ies peste jumătate din cuvinte → întreb centrul (punctul 6), nu merg mai departe.
- **Proba 2:** 30 de ferestre a câte 3 rânduri, sămânța 2026122819, pe romanele care intră, după EL0–EL5; trebuie ≥ 27 / 30.
- **Dublurile:** două romane cu peste 50 % din șindrilele de 8 cuvinte comune → rămâne primul după număr (ROM013 / ROM014 au
  același titlu: de văzut); dublurile cu Wikisource RO se scot pe TUF.
