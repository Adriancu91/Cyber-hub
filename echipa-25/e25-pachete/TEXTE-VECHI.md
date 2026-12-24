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

## 5. Regula celor 70 de ani (runda a șaisprezecea; nota centrului 24 dec 18:01, punctul 3)
Regula centrului (`biblioteca/COADA.md`): **intră doar textele la care și autorul, și traducătorul au murit de peste 70 de
ani** (moartea + 70 < anul dat cu `--an`, implicit 2026: morți până în 1955 inclusiv), **sau publicate fără nume acum peste
70 de ani**; traducerea fără traducător scris și Biblia din 1982 — afară; **„neclar” = nu intră**. Codul:
`pachet_kronos::drepturi`, legat în `texte_vechi` (`--categorylinks … --linktarget …`).

**De unde vin anii.** Arhiva XML nu-i are: 865 din 983 de pagini `Autor:` au doar un format care ia datele din altă bază.
Situl publică însă, în aceeași zi, tabelul categoriilor (`rowikisource-20261201-categorylinks.sql.gz` +
`…-linktarget.sql.gz`, 1,4 MB împreună), în care sunt și categoriile puse de formate: „Decese în 1889”, „Decese în anii
1880”, „Decese în secolul al 19-lea”, „Lucrări din 1865”, „Autori români”, „Autori ale căror opere nu sunt în domeniul
public”. Le citim cu cititorul nostru de SQL (`drepturi::randuri_sql`).

**Câmpurile noi** din fiecare rând al lui `texte.jsonl`: `autor_deces` (lista anilor morții pentru `autor` și `autor2`, fiecare
`[cel mai devreme, cel mai târziu]` sau `null`), `traducator_deces`, `publicare` (din „Lucrări din …” și din câmpul `an=` al
antetului), `anonim` (`niciunautor`, autor „Anonim” / „Necunoscut” / „Popular”, categoriile „Lucrări anonime”, „Autor
Neidentificat”), `traducere` (un traducător scris sau o categorie „Traduceri …”), `regula_70` (`intra` / `nu_intra` /
`neclar`), `motiv_70`. Plus `regula_70.tsv` (id, titlu, verdict, motiv) și tabelul din `manifest.json`.

**Ordinea regulilor** (`drepturi::judeca`): Biblia (titlul „Biblia” / „Biblia/…”, ediția 1982) → nu; autor sau traducător
cu categoria „… nu sunt în domeniul public” → nu; traducere fără traducător → nu; fără nume: publicat acum peste 70 de ani
→ da, de curând → nu, fără an → neclar; cu autor: oricare autor mort de mai puțin de 70 de ani → nu, fără an al morții (sau
un deceniu care trece peste 1955) → neclar; autor de altă naționalitate (subcategoriile lui „Autori după naționalitate”,
fără „Autori români / moldoveni / aromâni …”) și fără traducător → neclar (probabil o traducere nesemnată); traducătorul:
mort de mai puțin de 70 de ani → nu, fără an → neclar; altfel → **intră**.

**Pe arhiva întreagă din 1 dec 2026** (MĂSURAT, 24 s, aceleași 12.689 de texte luate ca în §3; cele 848 ale autorilor cu
`{{Copyvio|an}}` erau deja scoase):

| verdict | texte | MB de text |
|---|---|---|
| **intră** | **9.112 (71,8 %)** | 101,7 |
| nu intră | 1.369 (10,8 %) — Biblia 1982: 1.203; traducere fără traducător: 148; autor sub drepturi: 7; fără nume, publicat de curând: 9; autor / traducător mort de mai puțin de 70 de ani: 1 + 1 | 5,6 |
| neclar (= nu intră) | 2.208 (17,4 %) — fără nume și fără an de publicare: 1.265 (cele mai multe: folclor, colinde, poveștile populare; și 87 de capitole din **Biblia de la București**); autor străin fără traducător: 782; autor fără an al morții: 136; traducător fără an: 25 | 31,6 |

Autorii scriși au pagină `Autor:` la 10.138 de texte; anul morții se știe la **10.081 (79 % din toate textele)**. 858 din
898 de pagini `Autor:` au anul morții în tabel.

**Proba citită** (24 de verdicte luate la întâmplare, sămânța 1624, câte 8 din fiecare): cele 8 „intră” au autori morți
între 1887 și 1939 (verdict bun); cele 8 „neclar” sunt texte fără nume și fără an (folclor și un capitol din Biblia de la
București); cele 8 „nu intră” (fără Biblia 1982) sunt 7 traduceri fără traducător scris (poezii ale unui poet maghiar mort în
1849, traduse de cineva nenumit) și o rugăciune a unui autor cu opera sub drepturi — toate după regulă.

**De știut pentru `biblioteca`** (hotărârile nu sunt ale mele): (1) **Biblia de la București** (1688) e în arhivă (87 de
pagini, titlurile „Biblia(Biblia de la București)/…”): iese „neclar” doar fiindcă paginile ei nu au anul publicării; e
ediția veche pe care centrul a cerut-o pentru religie — dacă `biblioteca` o confirmă, un rând în potrivire (sau `an=1688`)
o trece. (2) Folclorul (1.265 de texte fără nume și fără an) e o hotărâre de fișă: culegerile sunt vechi, dar anul nu e scris
în pagină. (3) Cei 782 de „autor străin fără traducător” sunt probabil traduceri nesemnate; câțiva pot fi autori care au
scris în română (de exemplu din Imperiul Austro-Ungar), dar fără categoria „Autori români” nu se poate ști din tabel.

**Predicția** (`PREDICTIE.md`): anul morții pentru 75–90 % ✓ (79 %); intră 60–75 % ✓ (71,8 %); nu intră 3–10 % ✗ (10,8 %,
peste prag din cauza Bibliei 1982, pe care o socotisem separat); neclar 20–35 % ✗ (17,4 %); traduceri fără traducător
300–900 ✗ la margine (148 scrise ca traduceri + 782 de autori străini = 930); Biblia „nu intră” ✓ (cele 1.203 luate).
**Teste:** `cargo test --release --test drepturi` (3: cititorul SQL, anii din categorii, regula pe 20 de cazuri); la prima
rulare a picat unul, din vina testului (am scris în șir `\\xc3` în loc de octetul lui).
