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

### v1 rulat (28 dec ~19:50, pe copia mea de probă `418e9a9e`, `martor/eltec_martor_v1.py`) → EL5 v1 **nu merge**; v2 scrisă înainte de a doua rulare
- MĂSURAT: EL5 cu pragul 1,5 % lasă **7 romane din 90** (346.861 de cuvinte); mediana ratei e 28,1 la mie. Peste jumătate ar ieși
  → după regula mea, nu merg mai departe cu v1. Citind ferestre din romanele cu rata cea mai mare, am văzut de ce: rata măsoară
  **ortografia veche** (ĭ, ŭ, ′, é — fiecare ediție își are formele ei), nu greșelile de citire: romanul cu rata cea mai mare
  (66 la mie) e curat, doar scris cu ortografia de atunci.
- **EL5 v2 (scrisă acum, înainte de rulare):** doar **pentru numărat** (textul rămâne neatins, Î1), fiecare cuvânt se aduce la o
  formă de comparat: litere mici; `′ ’ '` scoase; `ĭ→i`; `ŭ` la sfârșit de cuvânt, după consoană, scos, altfel `ŭ→u`; `é è ê ë→e`,
  `á à→a`, `í ì ï→i`, `ó ò ô ö→o`, `ú ù û ü→u`; `â→î`. Rata = forme de comparat (cel puțin 3 litere) care apar o singură dată în
  toată colecția / cuvintele romanului. **Intră romanele cu rata ≤ 40 la mie**; pragul e pus să scoată doar coada vădit stricată —
  **hotărăște proba 2** (≥ 27 / 30), nu pragul. Dacă proba 2 pică, nu cobor pragul după cifre: întreb centrul.

### v1 cu EL5 v2 rulat (28 dec, aceeași copie) → **proba 2 = 16 / 30: pică** — mă opresc și întreb centrul (Î74)
MĂSURAT (`martor/eltec_martor_v1.py`; `numaratori.json` `04cbe0ec…65b3`, `romane.tsv` `7973f23c…ccd4`, `texte.jsonl` `ca95e9f0…5ef3e`, copia
mea, ștearsă la sfârșit): EL0 + EL0b lasă 90 de romane (87 cu autor mort până în 1955 + 3 anonime: ROM001 1894, ROM033 1920,
ROM039 1882 „D.D.P”); 2 anonime din ediția Dacia 1986 (ROM013, ROM014) **deoparte**; 6 cu nume fără an (ROM007 „(psedo?)”,
ROM058, ROM064, ROM085, ROM086, ROM088) **afară**. EL4: 22.825 de lipiri. EL5 v2 (≤ 40 la mie): **77 de romane, 4.456.581 de
cuvinte** intră (din care anonime 3 / 51.099); 13 ies (801.286). Proba 2 (sămânța 2026122819): **16 curate / 14 cu greșeli de
literă** (11) sau resturi (3: cuvinte rupte cu cratimă rămase, virgulă lipită); altă limbă 0, text generat 0, dubluri 0.
Greșelile sunt răspândite în aproape toate romanele (și în cele cu rata mică), deci **niciun prag nu le scoate**: EL5 nu ajută.
