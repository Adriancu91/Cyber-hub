# PROVERBE-DICTIONAR — cititorul de proverbe și cititorul dicționarului liber (runda a cincisprezecea; e25-pachete, 24 dec 2026)

Pentru `biblioteca` (Î3, Î4 din nota centrului de la 16:22). Codul: `pachet_kronos::proverbe`, `pachet_kronos::dictionar`
(`no_std + alloc`, fără dependențe), programele `proverbe` și `dictionar`, peste desfacerea din `WIKITEXT.md`. Reguli
scrise de noi, după forma publică a paginilor. Totul e SIMULARE pe procesor.

## 1. Proverbele (`proverbe --arhiva rowikiquote-…xml.bz2 --iesire <dosar> [--categorie Proverbe]`)
1. **Ce pagini:** articolele (spațiul 0, fără redirecționări) care au categoria scrisă „Proverbe” (regula 1 din
   `CATEGORII.md`). În arhiva din 1 dec 2026: 24 de pagini („Proverbe românești”, „… latine”, „… aromâne” …).
2. **Pe pagină:** `== X ==` = secțiunea curentă; un rând `* …` = un proverb (desfăcut, pe un singur rând); un rând
   `** Traducere: …` = traducerea proverbului de deasupra; alt rând `** …` = o notă a lui (de unde vine). Introducerea,
   cuprinsul, formatele și rândurile fără litere nu se iau.
3. **Explicația:** paranteza de la sfârșitul proverbului (cu ghilimelele din jurul ei) trece în câmpul `explicatie`
   („A da ortul popii. (A muri)” → „A da ortul popii.” + „A muri”); o paranteză care e tot rândul rămâne text.
4. Ieșirea: `proverbe.jsonl` — `{"id", "pagina", "sectiune", "text", "explicatie", "traducere", "note": [...]}`;
   `manifest.json` cu suma arhivei și numărătorile pe pagină. Raftul („proverbe românești” / „proverbe ale altor popoare”,
   Î3) îl pune `biblioteca` după câmpul `pagina`; la paginile străine textul românesc e `traducere` (când există) sau `text`.
- **Proba:** `tests/proverbe_dictionar.rs` (cazuri scrise de mână + arhiva mică `tests/aur/proverbe_dictionar/`), toate din
  prima. Pe arhiva adevărată (1.295.907 octeți, SHA-1 31cff1b9… ca în lista publică), MĂSURAT: **1.894 de proverbe** pe 24
  de pagini; **„Proverbe românești”: 1.145, dintre care 501 cu explicație**; 293 cu traducere (paginile cu original
  străin). Proba citită cu ochii, 30 de proverbe românești la întâmplare (sămânța 7): **30 / 30 curate**, explicația
  despărțită bine la toate.
- Pentru Î3 (proba de 30 a „română firească” la proverbele altor popoare) cifrele pe pagină sunt în `manifest.json`;
  citirea o face `biblioteca`.

## 2. Dicționarul (`dictionar --arhiva rowiktionary-…xml.bz2 --iesire <dosar>`)
1. **Ce pagini:** articolele care au secțiunea română `=={{limba|ron}}==` (până la următorul titlu de nivel 2).
2. **Zona de definiții:** după un format de parte de vorbire `{{-substantiv-}}`, `{{-verb-}}`, `{{-adjectiv-}}` … (lista
   `PARTI`); un titlu de nivel 3 sau un alt format de secțiune (`{{-etimologie-}}`, `{{-trans-}}`, `{{-expr-}}` …) o închide.
3. **Definiția** = un rând `#` din zonă (desfăcut); **exemplul** = un rând `#:` / `#*` de după o definiție luată.
4. **Afară, definițiile de formă:** după etichetele din paranteză, definiția începe (cu litere mici) cu „forma de”,
   „formă de”, „forma …”, „formă alternativă”, „formă flexionată”, „pluralul”, „singularul”, „genitivul”, „dativul”,
   „vocativul”, „participiul”, „gerunziul”, „persoana ” (lista `DE_FORMA`). Nu sunt afară „persoană care …”, „acțiunea de
   a …”, „diminutiv al lui …” (sunt scrise, chiar dacă scurte). O intrare care rămâne fără nicio definiție nu se scrie.
5. **Referințele** (rândurile de la „Referințe”) se păstrează în câmpul `referinte`, ca să se vadă de unde spun autorii
   paginii că au luat definiția.
6. Ieșirea: `dictionar.jsonl` — `{"id", "cuvant", "sensuri": [{"parte", "definitie", "exemple": [...]}], "referinte"}`;
   `manifest.json`.
- **Proba:** `tests/proverbe_dictionar.rs`, toate din prima. Pe arhiva adevărată (33.075.231 octeți, SHA-1 e0e7f093… ca în
  lista publică), MĂSURAT, 5 s: **98.215** de pagini cu secțiune română; **luate 72.879** (110.773 de sensuri, 5.918
  exemple, 7,9 M litere); **34.079 de definiții de formă scoase**; 24.880 de pagini doar cu definiții de formă; 456 fără
  nicio definiție. Proba citită cu ochii, 30 de intrări luate la întâmplare (sămânța 11): **30 / 30 cu definiții scrise**,
  niciuna de formă; 1 cu un rest de marcaj (`[copac]`).

## 3. De știut pentru `biblioteca` (Î4) — important
- **59.252 din cele 72.879 de intrări luate (81 %) au la „Referințe” rândul „DEX '98 via dexonline”** (63.484 de pagini
  din toată secțiunea română). Definițiile citite la proba de mai sus au forma tipică a unui dicționar explicativ
  („acțiunea de a monta și rezultatul ei”). Asta nu dovedește copierea, dar face proba de 30 din Î4 (fiecare definiție
  căutată într-un dicționar cu drepturi) foarte probabil să dea „3 sau mai multe întocmai” → toată sursa în
  `NU-SE-POATE.md`. Din sesiunea mea nu pot face căutarea (situl dicționarului nu e deschis din terminal); câmpul
  `referinte` permite și varianta „doar intrările fără DEX” (13.627 de intrări), dacă centrul o vrea — **de întrebat la
  centru, nu de hotărât de mine.**
