# DISCUTII — conversație scrisă de oameni din paginile de discuții ale Wikipediei (runda a unsprezecea, 24 dec 2026)

Cerut de centru (nota din 24 dec 09:34, partea 2). Codul: `pachet_kronos::discutii` (`no_std + alloc`, fără dependențe;
pe aceleași biblioteci `bz2`, `xml_wiki`, `wikitext`) și programul `cargo run --release --bin discutii`. Regulile de mai
jos sunt scrise de noi, după ce am citit paginile cu ochii; nu e copia niciunei unelte. Totul e SIMULARE pe procesor.
**Intrarea în antrenare o hotărăște Adrian** (amestecul `conversatie-2`); aici e doar unealta.

## 1. Ce pagini
Din arhiva `rowiki-…-pages-articles….xml.bz2`: paginile din spațiul 4 („Wikipedia:”), fără redirecționări, al căror titlu
începe cu `Wikipedia:Oracol` sau `Wikipedia:Cafenea` (pagina curentă și arhivele pe ani / luni; `--prefix` schimbă lista).
În indexul arhivei din 1 dec 2026 sunt 304 astfel de titluri (23 Oracol, 281 Cafenea).

## 2. Regulile, în ordine
1. Comentariile `<!-- … -->` dispar (ca în WIKITEXT.md, regula 1).
2. **Un fir = o secțiune `== … ==`** (nivelul 1–2). Textul dinaintea primei secțiuni (șabloanele de antet) nu intră.
   Un titlu mai mic (`=== … ===`) închide replica curentă, dar nu începe alt fir. Titlul firului e desfăcut din wikitext
   (`[[:en:X|X]]` → `X`).
3. **Replicile.** Rând cu rând (rândurile goale se sar): o replică se termină **la o semnătură** (rândul care are o dată
   de semnătură, regula 4) sau la un șablon `{{nesemnat…}}` / `{{unsigned…}}`; o replică nouă începe și unde se schimbă
   **adâncimea** = numărul de `:` de la începutul rândului — **afară de**: rândurile din interiorul unui bloc deschis (un
   `{{` neînchis, `<source>`, `<syntaxhighlight>`, `<pre>`, `<blockquote>`, `<poem>`), un rând fără `:` care deschide un
   astfel de bloc, și rândurile de listă fără `:` (`* …`, `# …`), care țin de replica nesemnată începută.
4. **Data semnăturii:** `Z luna AAAA HH:MM (ZONA)` — luna în română sau engleză, zona 2–5 litere mari sau scrisă de un
   șablon (`({{#ifeq:…}})`), cu ziua săptămânii dinainte, dacă e scrisă („joi, 15 ianuarie 2015 …”). Anul ei e `an`.
5. **Semnătura** = de la cea mai timpurie legătură spre un utilizator (`[[Utilizator:…]]`, `[[User:…]]`,
   `[[Discuție utilizator:…]]`, `[[Special:Contribuții/…]]`, `[[Special:Contributions/…]]`, cu `_` sau spații, orice
   litere mari) de la care până la dată nu mai e text (după scoaterea legăturilor, a legăturilor externe `[http… …]`, a
   etichetelor, a entităților), până la sfârșitul datei; apoi, înapoi, marcajul lipit: spații, `--`, `—`, `//`, `~`,
   apostrofuri, etichete (`<small>`, `<span style=…>`), entități (`&nbsp;`), o imagine mică (`[[Fișier:…]]`, un steag),
   și numele scris simplu înaintea legăturii („Nume ([[Discuție utilizator:Nume|discuție]])”). Fără nicio legătură: doar
   data. Numele semnatarului se ține doar cât trebuie pentru `de_la_intrebator` și nu iese nicăieri.
6. **Completările**: o bucată nesemnată care vine imediat după o replică semnată de aceeași adâncime („PS: …”, „EDIT: …”
   scrise sub semnătură) se lipește de replica dinainte.
7. **Notele de mutare** („Discuție mutată de la …”, „Mutat de la …”, „Discuție copiată de la …”) se scot.
8. **Textul replicii:** prefixele `: * # ;` dispar; **orice legătură spre un utilizator și orice șablon de mențiune**
   (`{{ping|X}}`, `{{ut|X}}`, `{{u|X}}`, `{{re|X}}`, `{{reply to|X}}` …) devin `[utilizator]`; apoi desfacerea din
   `WIKITEXT.md` (șabloanele și tabelele dispar, legăturile → textul lor, etichetele `ref`/`source`/… cu tot conținutul);
   rândurile goale: câte unul; capetele fără spații.
9. **Numele scrise simplu:** fiecare nume de utilizator spre care duce o legătură oriunde în pagină (de cel puțin 3 litere),
   găsit în text ca cuvânt întreg (cu `@` dinainte, dacă e), devine `[utilizator]`; după formulele de încheiere
   („Cu stimă, Ion Popescu”, „Cu respect, …”, „Cu drag, …”, „Toate cele bune, …”) numele de 1–4 cuvinte cu literă mare
   dispare („Cu stimă.”).
10. **Ce se lasă deoparte:** replicile goale după curățare (de ex. doar un șablon `{{rezolvat}}`), firele fără întrebare,
    firele **fără niciun răspuns** (prima replică e întrebarea; restul, răspunsurile, în ordinea din pagină).

## 3. Ce iese (`--iesire <dosar>`)
- `fire.jsonl` — un fir pe rând (`json.dumps(…, ensure_ascii=False)`): `id` („<id pagină>#<nr secțiune>”), `pagina`,
  `titlu`, `an` (din semnătura întrebării sau, dacă lipsește, din prima semnătură; `null` dacă nu e niciuna),
  `intrebare`, `raspunsuri` (fiecare: `text`, `adancime`, `de_la_intrebator`).
- `perechi.jsonl` — **în forma pe care o citește veriga de conversație a lui Kronos** (`unelte/s217_conversatie_pas.py`
  citește `prompt`, `raspuns`, `intrebare`, `text`, `fel`, `id`; textul antrenat = `prompt + " " + raspuns.strip() +
  "\n<|endoftext|>\n"`, cu `prompt = intrebarea(…)` = „Întrebare: …⏎Răspuns:” din `module/model_conversatie.py`), cu
  cheile perechilor C2 / C3: `fel` = `discutie`, `tip` = `oracol` / `cafenea`, `prompt`, `intrebare`, `raspuns` =
  **primul răspuns care nu e al celui care a întrebat**, `cheie` = `[]`, `subiect` = titlul firului, `id` =
  `disc_<id pagină>_<nr>`. Conversația pe mai multe replici rămâne doar în `fire.jsonl` (veriga lui Kronos de azi e pe o
  singură întrebare și un singur răspuns).
- `manifest.json` — regulile, arhivele (nume, octeți, SHA-256), paginile luate, numărătorile (`total` și `pana_in_2022`:
  fire, replici, replici de la cel care a întrebat, perechi; cu `--tokenizer`, simbolurile), ce s-a lăsat deoparte,
  sumele celor două fișiere.
- Veriga lui Kronos face după asta filtrele ei (examenele, setul EC-1, sursele excluse): ele rămân la Kronos, cu
  fișierele lui (ca la Î15 / Î16).

## 4. Proba (24 dec 2026, pe 5 fluxuri ale arhivei din 1 dec 2026; `proba/aduce_discutii.sh` le aduce, cu sumele)
Paginile: Oracol (pagina curentă: 0 fire, e doar antetul), Oracol/Arhivă/2015, 2022, 2024, Cafenea/Arhivă/2023/ianuarie.
- **Numărătorile** (tokenizerul W2 de 16.384): 107 secțiuni → **86 de fire, 470 de răspunsuri** (63 de la cel care a
  întrebat), **83 de perechi**; 52.458 de simboluri în fire, 14.868 în perechi. **Până în 2022 inclusiv: 65 de fire, 389
  de răspunsuri, 63 de perechi** (43.137 / 12.698 de simboluri). Lăsate deoparte: 21 de fire fără răspuns, 1 replică goală;
  568 de semnături scoase; 21 de nume scrise simplu înlocuite.
- **(a) Curățenia, căutată automat** (`proba/verifica_discutii.py`: toate cele 217 nume culese din legăturile spre
  utilizatori ale celor 17 pagini din fluxuri, căutate ca cuvânt întreg în cele 556 de texte ieșite): **0 date de
  semnătură, 0 legături spre utilizatori, 0 replici goale**; **1 text din 556 (0,2 %) mai are două nume** — oameni numiți
  într-o pagină în care nu au nicio legătură (regula 9 caută doar numele din aceeași pagină). Rămân și: 2 șabloane scrise
  ca text de om (`<nowiki>{{PD-RO-photo}}</nowiki>`, adică literă cu literă), o adresă de pagină cu un nume în ea
  (`…/Special:Contribuții/<nume>?…`), scrisă ca text. Prima variantă (înaintea reparațiilor din §5) lăsa nume în 25 de
  texte.
- **(b) 30 de fire citite cu ochii** față de wikitext: Oracol 2022 (#1, 4–12, 14, 16–18: 14 fire), Oracol 2024 (#1–4,
  6–12: 11 fire), Oracol 2015 (#1–3) și Cafenea 2023/01 (#1–2). La prima citire **27 / 30 corecte**; greșite: 2024#4
  (un „PS:” nesemnat al celui care a întrebat luat drept răspuns), 2024#1 („EDIT:” al aceluiași om, despărțit), 2015#1
  (ziua săptămânii „joi,” rămasă din semnătură). După reparații (regulile 4 și 6): 30 / 30. **Fiindcă reparațiile s-au
  făcut pe aceste fire, am mai citit 7 fire noi** (Oracol 2015 #4, 7–11): la prima citire 5 / 7 (greșite: 2015#4 — un bloc
  de cod pe rânduri fără `:` rupea replica, și o semnătură cu zona scrisă de un șablon nerecunoscută; 2015#9 — nota „Discuție
  mutată” luată drept întrebare și o listă de surse despărțită); după regulile 3, 4 și 7: 7 / 7.
- Ce nu e bine încă (știut): codul din `<source>` dispare (regula 3 din WIKITEXT.md), deci la întrebările de programare
  replica rămâne fără cod; citatele `{{citat|…}}` dispar și ele; replicile nesemnate de altă adâncime decât cea dinainte
  nu au autor (`de_la_intrebator` = fals).
- `cargo test --release --test discutii` (6 cazuri scrise de mână, numele inventate) + `DISCUTII_FLUXURI=<dosar> cargo
  test --release --test discutii -- --ignored` (cele 5 fluxuri: numărătorile de mai sus, nicio dată și nicio legătură).

## 5. Ce s-a reparat după ce am văzut datele (cinstit: pragul (a)/(b) era scris înainte, regulile s-au schimbat după)
Regula 5: numele scris simplu, imaginea din semnătură, legătura externă, eticheta cu stil lung; regula 4: ziua săptămânii
și zona din șablon; regula 6 (PS / EDIT); regula 3: blocurile și listele; regula 7; regula 8: șabloanele de mențiune;
regula 9: numele simple și formulele de încheiere.

## 6. Pe arhiva întreagă (de făcut pe TUF, ca `wiki_nou`)
`cargo run --release --bin discutii -- --arhiva rowiki-20261201-pages-articles-multistream.xml.bz2 --iesire discutii_ro
--tokenizer bpe_16384.json --sha256-sursa <suma>`. Socoteala (nu măsurat): cele 304 pagini, la ~17 fire pe pagină cât am
văzut, ar da câteva mii de fire și câteva milioane de simboluri; cifra adevărată o dă rularea.

## 7. Câtă conversație adevărată e (runda a douăsprezecea; `--bin masura_fire`)
`masura_fire fire.jsonl [--tokenizer …] [--prag-cuvinte 20]` scrie doar numere: firele cu cel puțin un răspuns de **peste 20
de cuvinte** al altcuiva decât cel care a întrebat, răspunsurile, lungimile (mediana, p90, media, în cuvinte), cuvintele și
simbolurile firelor „bune”, pe toate / până în 2022 / fără an / Oracol / Cafenea. Pe proba de 5 fluxuri
(`discutii_masura_5fluxuri.json`): **60 din 86 de fire** (70 %) au un răspuns lung (47 din 65 până în 2022); 407 răspunsuri ale
altora, 266 lungi; mediana unui răspuns 30 de cuvinte (p90 124), a unei întrebări 30 (p90 95); firele bune au 26.822 de
cuvinte = **48.931 de simboluri** W2 (40.385 până în 2022). Pe arhiva întreagă: `RULARE-TUF.md` pasul 3. Proba programului:
`tests/masura_fire.rs` (4 fire scrise de noi, numerele socotite de mână).

## 8. Discuțiile articolelor (spațiul 1; runda a șaisprezecea, pentru `biblioteca`)
`discutii --spatiu 1 --arhiva rowiki-20270101-pages-meta-current.xml.bz2 --vii rafturi.tsv --iesire <dosar gol>`
(sau `--vii-categorii categorii.jsonl`; fără una din ele programul refuză). Regulile sunt cele din
`biblioteca/retete/discutii-articole/RETETA.md` §3, aplicate cum sunt scrise acolo, peste regulile 1–9 de mai sus:
1. doar paginile din spațiul 1, fără redirecționări; 2. un fir = o secțiune, textul dinaintea primei secțiuni se aruncă;
3. pagina „Discuție:X” se aruncă dacă articolul X are `SEMN-in-viata` (coloana a patra din `rafturi.tsv`, scrisă de
`raft`) sau, cu `--vii-categorii`, o categorie care se termină în „în viață”; 4. firul întreg afară pentru o adresă de
e-mail, un telefon (9+ cifre cu spații / puncte / cratime, `+40…`, `07…`) sau o adresă poștală (`str.` / `strada` /
`bd.` / `bulevardul` și, în cel mult 40 de caractere, `nr.` + cifră) — căutate în textul fără semnături și fără
legăturile spre utilizatori; 5. afară replicile semnate de un cont care se termină în `bot` / `Bot`, cele care sunt doar un
șablon (sau scriu „mesaj automat”), cele sub 3 cuvinte; 6. rămân doar firele cu **cel puțin doi vorbitori** (după
semnături) și **un răspuns de peste 20 de cuvinte** al altcuiva decât cel care a întrebat. `an` = anul primei semnături.
Numele ies cu `anonim` (`ANONIM.md`; `--fara-anonim` îl oprește). Ieșirea: `fire.jsonl` (`id` = id-ul paginii + `#` +
numărul secțiunii) și `numaratori.json` (doar numere: pagini citite / luate / aruncate pentru oameni în viață, firele
aruncate pe fiecare regulă, replicile scoase, semnăturile, numele scoase pe reguli, simbolurile cu `--tokenizer`).
**Proba:** `cargo test --release --test discutii_articole` (3 teste, pe o arhivă inventată făcută de
`proba/fa_discutii_articole.py`, câte un fir pe fiecare regulă; toate au trecut din prima). Nimic măsurat pe discuții
adevărate: arhiva se ia abia în 1–6 ianuarie 2027 (`RETETA.md` §1).

## 9. `--desfacere plin` (25 dec 2026, cererea bibliotecii prin nota centrului 22:01; `biblioteca/retete/conversatie-ro/RETETA.md` §v0.1)
`discutii --desfacere plin [--formule gol|latex] [--cod pastrat|scos]` (și `anonimizeaza`, același cod): textul titlurilor
și al replicilor se desface cu `pachet_kronos::plin` (`TABELE-SABLOANE.md`, `FORMULE.md`, `COD.md`), în loc de
`wikitext v1`. **Ce fir și ce replică intră se hotărăște tot pe desfacerea veche** (replica goală, sub 3 cuvinte, „răspuns de
peste 20 de cuvinte”), ca id-urile firelor și numărul replicilor să rămână aceleași ca fără opțiune; dacă o replică ar fi
goală doar pe desfacerea plină, rămâne cu textul vechi și e numărată (`replici_goale_doar_pe_plin_lasate_cu_textul_vechi`).
Fără opțiune, ieșirea e la octet cea de azi (`fire.jsonl` `0255dbad…`, aceeași sumă ca în manifestul Laboratorului de pe 24 dec).
MĂSURAT pe arhiva 20261201 (multistream, `5294ee26…`), cu `--formule latex --cod pastrat`: 9.230 / 9.230 de fire, id-uri
identice, același număr de replici în fiecare fir; **2.131 de fire** (23,1 %) au alt text (3.265 din 62.367 de texte);
`[…]` 9 → **4.070**, în 1.888 de fire (șabloanele care dispăreau fără urmă sunt acum vizibile); 52 de formule LaTeX, 125 de
blocuri de cod; cuvinte 3.339.708 → 3.347.066; 1 replică goală doar pe plin. Test: `tests/discutii.rs` `desfacerea_plina_pastreaza_firele`.
**v10 (26 dec, Î50 i de la bibliotecă, `SEMNE.md` §11):** `[adresă]` fără etichetă → adresa; spre pagina / contribuțiile unui
utilizator → `[NUME]` (66, în 40 de fire); `mw` / `wmf` / `voy` nu mai sunt limbi; `{{f|X}}` / `{{tl|X}}` → `{{X}}`. MĂSURAT
față de v9: **1.576 / 9.230 fire cu alt text**, aceleași id-uri și replici; `[…]` 4.078 → **1.966**; `fire.jsonl` `ee57c102…`.
Fără opțiune: la octet ca înainte. **Rămas:** 80 de adrese spre utilizatori scrise ca text simplu (68 de fire), și în
desfacerea veche — nevăzute de `anonimizeaza` (numele e în adresă, adesea cu `%XX`).
