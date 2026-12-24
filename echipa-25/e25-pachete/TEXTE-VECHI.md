# TEXTE-VECHI — cititorul bibliotecii libere de texte vechi în română (runda a cincisprezecea; e25-pachete, 24 dec 2026)

Pentru `biblioteca` (B3; nota centrului 24 dec 16:22, Î1): din arhiva `rowikisource-…-pages-articles….xml.bz2`, textele
din spațiul principal, cu poeziile, fără antete, cu bucățile aduse din paginile scanate. Codul: `pachet_kronos::texte_vechi`
(`no_std + alloc`, fără dependențe), programul `texte_vechi`; desfacerea wikitext-ului e cea din `WIKITEXT.md`. Regulile
sunt ale noastre, după forma publică a paginilor (eticheta `<pages>` și calitatea paginilor scanate sunt descrise public
în documentația extensiei de corectură a sitului). Totul e SIMULARE pe procesor.

## 1. Regulile, în ordine
1. **Ce pagini:** spațiul principal (0), fără redirecționări. Paginile scanate (spațiul 104, `Pagină:<carte>/<n>`) și
   formatele (spațiul 10: redirecționări, formatele de licență) și paginile `Autor:` (102) se citesc doar ca ajutor.
2. **Afară, cu motivul numărat în `manifest.json`:**
   - pagina de **dezambiguizare** (`{{Dezambig}}` / `{{Dezambiguizare}}`);
   - **autorul sau traducătorul încă sub drepturi**: pagina lui `Autor:` are `{{Copyvio|an}}` cu anul de după `--an`
     (implicit 2026) sau fără an — situl însuși spune că opera „va putea fi publicată începând cu” acel an;
   - textul care cere **pagini scanate necorectate** (calitatea 1 = textul recunoașterii automate, necitit de om; 2 = cu
     probleme; sau fără calitate) — tot textul afară, nu doar pagina; sau pagini scanate **lipsă** din arhivă;
   - **cuprinsul**: fără `<pages>`, iar jumătate sau mai mult din literele paginii (fără formate) stau în legături `[[…]]`;
   - **prea scurt**: sub 100 de litere (fără spații) după desfacere.
3. **Paginile scanate:** `<pages index="X" from=a to=b include=… exclude=… fromsection= tosection= onlysection=/>` →
   corpurile paginilor `Pagină:X/a…b` (fără `<noinclude>`: antetul și subsolul paginii de carte), cu secțiunile cerute
   (`<section begin=…/>` … `<section end=…/>`). Se iau doar paginile cu calitatea 3 (corectată) sau 4 (validată), și 0
   (pagină fără text în carte).
4. **Lipirea paginilor:** spațiile de la capătul paginii se taie; după un rând nou pagina următoare începe direct; un
   cuvânt rupt la capăt de pagină (literă + `-`, iar pagina următoare începe cu literă mică) se lipește fără cratimă
   (`do-` + `vedește`); altfel între pagini intră un spațiu.
5. **Formatele de formă** (centrat, mărimi de literă, majuscule mici, cifre vechi, slavonă, „SIC”, poezia pe pagini
   `ppoem`, inițiala mare, `lang` … — lista `PASTRATE` din cod, după redirecționări): înlocuite cu textul parametrului lor.
   Celelalte formate (antetul `{{titlu|…}}`, navigarea, licențele, notele) dispar la desfacere.
6. **Semnele de scanare:** cratima moale U+00AD dispare; `¬` între două litere (semnul despărțirii din carte) dispare.
7. **Categoriile** nu rămân în text: merg în câmpul `categorii` (regula 1 din `CATEGORII.md`).
8. Apoi desfacerea din `WIKITEXT.md` (`<poem>` își păstrează rândurile; listele își pierd semnele).
9. **Nu se schimbă:** ortografia veche (`ĭ ŭ ĕ`, „î” din mijlocul cuvântului) rămâne cum e scrisă (Î1, punctul 5 al
   centrului); câmpul `ortografie_veche` spune doar dacă textul are `ĭ ŭ ĕ`.

## 2. Ieșirea (`texte_vechi --arhiva … --iesire <dosar> [--an 2026]`)
`texte.jsonl`, un rând pe text: `{"id", "title", "autor", "traducator", "licente": [formatele de licență din pagină],
"categorii": [...], "ortografie_veche", "text"}`; `manifest.json`: suma arhivei, paginile pe spații, paginile scanate pe
calitate, ce s-a luat (texte, litere, octeți, câte cu poezie / autor / traducător), **ce s-a scos și de ce** (texte și
octeți de wikitext pe fiecare motiv) și ce s-a pierdut din cele luate (tabele, semne de scanare, cuvinte lipite).

## 3. Proba
- **Mică** (`tests/texte_vechi.rs`, `tests/aur/texte_vechi/mica.xml.bz2`, texte inventate de noi): `<pages>` cu
  `include` / `exclude` / secțiuni, lipirea paginilor (cu cratimă, literă mare, rând nou), semnele de scanare, categoriile,
  cuprinsul, apoi programul cap-coadă cu toate motivele de scoatere (4 luate, 7 scoase, câte unul sau două pe motiv).
  4 teste; la prima rulare toate funcțiile au trecut, iar proba programului a picat de două ori din vina **datelor mele**
  (textele de probă erau sub pragul de 100 de litere; scriptul care le-a făcut citea titlul din câmpul greșit) și o dată
  din ordinea regulilor (drepturile verificate după lungime; le-am mutat înainte, fără să schimb pragurile).
- **Arhiva întreagă** `rowikisource-20261201-pages-articles-multistream.xml.bz2` (53.322.417 octeți, SHA-1 0c985df9… ca
  în lista publică; SHA-256 485baae8…), MĂSURAT, 11 s:

| ce | cât |
|---|---|
| pagini principale (fără 4.353 redirecționări) | 14.863 |
| **luate** | **12.689 texte, 128,8 M litere, 138,9 MB** (din ele: 7.452 cu poezie, 10.385 cu autor, 347 cu traducător, 147 cu `ĭ ŭ ĕ`) |
| scoase: autor / traducător sub drepturi | 848 (16,9 MB de wikitext) — 69 de pagini `Autor:` au `{{Copyvio|an}}` |
| scoase: cuprinsuri · pagini scanate necorectate · prea scurte · lipsă · dezambiguizări | 520 · 430 · 317 · 30 · 29 |
| pagini scanate: calitatea 0 / 1 / 2 / 3 / 4 | 308 / **5.499** / 56 / 3.437 / 764 |
| texte luate făcute din pagini scanate | 255 (9.314 pagini aduse, 377 de cuvinte lipite între pagini) |
| pierdut din cele luate | 69 de tabele; 7.627 de semne de scanare scoase |
| cu format de licență în pagină | doar 263 (`DP-vechi` 135, `DP-expirat` 102 …); restul — regimul se vede pe pagina autorului |

- **Proba citită cu ochii** (30 de texte luate la întâmplare, sămânța 1524; `PREDICTIE.md`): **26 curate**, 3 cu rânduri
  rupte în mijlocul frazei (textul copiat rând cu rând din carte), 1 în altă limbă (franceză). Socotit pe tot: 570 de
  texte au cel puțin 5 rânduri rupte (rând ≥ 40 de litere fără semn de sfârșit, urmat de un rând cu literă mică). Lipirea
  rândurilor și ghicirea limbii sunt la uneltele de curățare ale lui `e25-note` (`curatare/`), nu aici.

## 4. Ce trebuie să știe `biblioteca` (pentru fișa sursei; hotărârile nu sunt ale mele)
- **Biblia** (1.370 de capitole, 15,6 MB): pagina ei spune „Biblia ortodoxă … 1982” — o ediție din 1982; regimul ei de
  drepturi nu reiese din arhivă (punctul 1 și 3 din regulile bibliotecii).
- **Traduceri fără traducător scris** (de exemplu „Prefață (Florile răului)”): autorul e în domeniul public, dar
  traducătorul nu se știe din pagină — regimul traducerii nu se poate verifica din arhivă.
- **Texte politice delicate** sunt în sursă (de exemplu scrieri legionare și articole despre etnii); le pomenesc doar,
  cum cer regulile (punctul 3).
- **Legi și acte oficiale** (tratate, coduri) sunt și ele în spațiul principal: categoriile lor (câmpul `categorii`) le
  pot trimite pe raftul „legi”.
- Ce se pierde, pe scurt: tabelele (desfacerea le scoate), textele din formate necunoscute (navigare, note), cele 430 de
  texte cu pagini necorectate, notele de subsol (`<ref>`).
