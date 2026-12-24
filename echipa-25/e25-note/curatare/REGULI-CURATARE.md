# REGULI-CURATARE — regulile scrise ale crate-ului `curatare` (e25-note, runda R7)

Pentru `biblioteca` (regula lui Adrian din 24 dec: „corectat prin program, după reguli scrise, aceleași la fiecare rulare”).
Fiecare regulă de mai jos e scrisă o dată aici și o dată în cod (`src/`), iar martorul Python (`martor/curata_martor.py`,
scris separat) o mai scrie o dată; vectorii arată că cele două dau **același rezultat la octet**. Totul e SIMULARE pe procesor.

**Principiul:** se schimbă doar ce e sigur. Ce nu e sigur rămâne cum e și intră în lista cazurilor ambigue (cu motivul),
ca un om să hotărască. Fiecare schimbare intră în jurnal (`JURNAL-CORECTURI.md`), de unde se poate și întoarce.

Stadiul: **§1 (diacritice și codări), §2 (forma textului), §3 (dubluri) și §4 (limba) gata**; jurnalul: `JURNAL-CORECTURI.md`.
Programul rulează §1 apoi §2; `--fara diacritice` sau `--fara forma` oprește o parte.

## §0. Litere și cuvinte
- **Literă** = un semn din intervalele fixe: `A–Z a–z`, `ª µ º`, U+00C0–U+00D6, U+00D8–U+00F6, U+00F8–U+024F (latin
  extins), U+0300–U+036F (semnele care se pun peste literă), U+0370–U+03FF (greacă), U+0400–U+052F (chirilică),
  U+1E00–U+1EFF (latin extins suplimentar, de ex. vietnameza). Scrise cu intervale, ca să nu depindă de tabelele Unicode ale
  nimănui. **Cuvânt** = o bucată cât mai lungă de litere.
- **Literă românească** = `A–Z a–z` și `ă â î ș ț ş ţ` (mari și mici). Un cuvânt cu altă literă e „cuvânt străin”.
- **Semnul că textul e românesc** = câte `ă ț ș ţ â î` (mari și mici) are textul; **semne turcești** = `ğ ı İ` (Ğ);
  **islandeze** = `ð æ` (Ð Æ); **portugheze sigure** = `õ` (Õ); **portugheze slabe** = `ç ê ô á ó ú í é à` (și mari).
- Pozițiile se numără în **semne Unicode** (nu în octeți), de la 0; rândul de la 1 (desparte doar `\n`), coloana de la 1.

## §1. Diacritice și codări — pașii, în ordinea în care rulează
| pas | regula | ce face | când NU schimbă (→ ambiguu, cu motivul) |
|---|---|---|---|
| 1 | `cod.bom` | scoate U+FEFF de la începutul textului (doar primul semn) | — |
| 2–4 | `cod.utf8_citit_cp1252` | text UTF-8 citit greșit ca cp1252 sau latin1 („È™” → „ș”, „Äƒ” → „ă”, „â€ž” → „„”): fiecare semn se întoarce în octetul din care a venit (U+0080–U+00FF → același octet; semnele cp1252 de la 0x80–0x9F → octetul lor), iar o secvență UTF-8 întreagă și validă (RFC 3629: fără forme prea lungi, fără surogate, cel mult U+10FFFF) se citește la loc. Se repetă de **cel mult 3 ori** (texte stricate de două-trei ori); ambiguele se scriu doar din ultima trecere. | secvența începută dar neterminată („secvență UTF-8 ruptă”, de ex. „â€” din „”” pierdut); octeți care nu fac UTF-8 valid („secvență UTF-8 nevalidă”); **textul n-are niciun semn sigur** — nicio secvență care dă o literă românească, un semn tipografic („ ” “ ’ ‘ – — … « » €) sau un semn de stricare dublă („fără semne sigure de UTF-8 citit greșit”: un „Ã©” singur poate fi chiar text); **textul pare mai degrabă cp1250 / latin2 citit ca latin1** — mai multe `º ª þ Þ` lipite de o literă ASCII decât semne sigure („textul pare cp1250 / latin2 citit ca latin1”) |
| 5 | `cod.c1_citit_latin1` | semnele de control U+0080–U+009F (rămase dintr-o citire latin1 a unui text cp1250 / cp1252) → semnul cp1252 al aceluiași octet („\x84” → „„”, „\x97” → „—”) | octeții 0x81 0x8D 0x8F 0x90 0x9D, care n-au semn în cp1252 („semn de control C1 fără pereche în cp1252”) |
| 6 | `cod.latin2_citit_latin1` | text cp1250 / ISO-8859-2 citit ca latin1: într-un cuvânt care are `º ª þ Þ`, `º`→`ș`, `ª`→`Ș`, `þ`→`ț`, `Þ`→`Ț` (`ã` / `Ã` din aceeași citire le face pasul 8) | textul are litere islandeze; cuvântul are alte litere străine; cuvântul e doar `º` / `ª` sau `nº` / `Nº` (prescurtări: „1º”, „nº 5”) |
| 7 | `diacritice.compunere` | litera + semnul despărțit → litera compusă: `s t S T` + virgulă dedesubt (U+0326) → `ș ț Ș Ț`; + sedilă (U+0327) → `ş ţ Ş Ţ` (merg mai departe la pasul 9); `a A` + căciulă întoarsă (U+0306) → `ă Ă`; `a A i I` + căciulă (U+0302) → `â Â î Î` | — (e compunerea canonică Unicode, mereu aceeași literă) |
| 8 | `diacritice.tilda` | `ã`→`ă`, `Ã`→`Ă` | cuvânt străin; textul are `õ` sau mai multe litere portugheze slabe decât semne românești; **textul are deja `ă`** (atunci `ã` e mai degrabă străin: „irmã”); textul n-are semne românești; `ã` urmat de `o` / `e` („mãe”, „não”) |
| 9 | `diacritice.sedila` | `ş Ş`→`ș Ș`, `ţ Ţ`→`ț Ț` | cuvânt străin (pentru toate); doar pentru `ş Ş` (`ţ` nu e în turcă): textul are litere turcești; **textul are deja `ș` cu virgulă** (atunci `ş` e mai degrabă străin: „şey”, „baş”); textul n-are niciun semn românesc |

**De ce ordinea asta:** UTF-8 citit greșit se repară întâi (altfel „Ã” din „Ã®” ar trece drept `Ă` la pasul 6); semnele C1
după UTF-8 (o citire latin1 a lui UTF-8 folosește tocmai semnele C1 ca octeți de continuare); `ã` înainte de sedilă (altfel
cuvântul „cãsuţă” ar fi „străin” pentru pasul 9).

**Citirea fișierului (§1.0):** programul `curata` cere UTF-8 valid; altfel se oprește (codul 2) și spune primul octet
greșit. Cu `--cod cp1250 | latin2 | latin1` citește în acea codare (tabelele în `src/tabele_cod.rs`, făcute de
`unelte/gen_tabele_cod.py` din codecurile Python, care urmează fișierele de potrivire publicate de Unicode). **Ce codare are
un fișier nu ghicește programul**: o spune cine îl aduce (rețeta), pentru că cp1250 și ISO-8859-2 diferă la câțiva octeți.

## Cazuri ambigue cunoscute (scrise înainte, ca să nu fie surprize)
- **„” pierdut”**: în cp1252 octetul 0x9D nu există, deci „”” (E2 80 9D) citit cp1252 devine „â€” + U+FFFD sau „â€” gol.
  Patru alte semne rare (U+2001, U+200D, U+200F, U+2010) se strică la fel; nu se poate ști care a fost → ambiguu.
- **Cuvinte de 1–2 litere** în text cp1250 citit latin1: „º” singur (`ș` singur) și „nº” rămân ambigue.
- **Texte foarte scurte** fără niciun semn românesc („aş”, „ŞTIRI”): sedila nu se schimbă (ar putea fi turcă).
- **Lipiri**: un „Â” sau „Î” lipit de un semn tipografic într-un text adevărat („Â„”) e citit ca UTF-8 stricat, dar doar
  dacă textul are și semne sigure; în text real e foarte rar.
- **Nu se schimbă niciodată**: ortografia veche (`sînt`, `â` / `î` după reguli vechi) — e regula 5 din „Ceri părerea
  centrului” a bibliotecii; dacă o vrea, se scrie ca regulă nouă, cu aprobare.

## §2. Forma textului — pașii 10–17, după §1
**Pagini** = bucățile dintre semnele `\f` (cum le scrie un cititor de PDF), inclusiv cea de după ultimul `\f`.
**Rând** = bucata dintre două `\n` dintr-o pagină. Spațiile = doar ` ` și tab (cele ciudate devin ` ` la pasul 11).

| pas | regula | ce face | când NU schimbă |
|---|---|---|---|
| 10 | `forma.capat_rand` | `\r\n`, `\r` singur, U+2028, U+2029 → `\n` | — |
| 11 | `forma.spatii_speciale` | spațiile ciudate (U+00A0, U+1680, U+2000–U+200A, U+202F, U+205F, U+3000) → ` `; se scot semnele nevăzute U+200B, U+2060, U+FEFF și cratima moale U+00AD din mijlocul rândului | cratima moale la capăt de rând rămâne (o folosește pasul 13); semnele de control C0 (în afară de tab, `\n`, `\f`) rămân și intră la ambigue („semn de control C0”) |
| 12 | `forma.antete` | antetele și subsolurile repetate: se ia primul și ultimul rând nevid al fiecărei pagini; cheia rândului = fără spațiile de la capete, cu fiecare șir de cifre făcut `#` (numărul paginii); un rând de cel mult 100 de semne a cărui cheie apare în aceeași poziție (sus / jos) pe **cel puțin 3 pagini și cel puțin 30 % din pagini** se scoate (doar textul rândului; rândul gol rămas îl strânge pasul 17). Se face de **două ori** (al doilea rând de sus / jos, de ex. numărul paginii deasupra antetului). | sub 3 pagini; rânduri peste 100 de semne |
| 13 | `forma.despartire*` | cuvânt rupt la capăt de rând: litere + cratimă (`-`, U+00AD sau U+2010) + (spații) + `\n` + (spații) + litere care încep cu **literă mică**. Trei feluri, scrise separat în jurnal: **`forma.despartire`** (lipit fără cratimă) când cuvântul întreg apare în același text, sau când cratima e cea moale (U+00AD); **`forma.despartire_cratima`** (lipit cu cratimă) când „stânga-dreapta” apare așa în text, sau dreapta e o formă scurtă (`un o a ai am au ați aș ar i l s n`), sau stânga e `într dintr printr s n c m l v` (și cu literă mare); **`forma.despartire_fara_dovada`** (lipit fără cratimă) altfel | partea a doua începe cu literă mare („Cluj-⏎Napoca”) → ambigue |
| 14 | `forma.lipite` | spațiu pus după `. ! ? , ; :` lipit de cuvântul următor: înainte două litere, ultima mică; după, o literă mare și una mică („sfârșit.Început” → „sfârșit. Început”) | cifre („3.5”), prescurtări cu literă mare înainte („U.S.A”) |
| 15 | `forma.spatii_capat` | spațiile și taburile de la capătul rândului (înainte de `\n`, `\f` sau sfârșit) se scot | — |
| 16 | `forma.spatii_multiple` | două sau mai multe spații în rând → unul | la începutul rândului (retragerea versurilor, a listelor) și după tab |
| 17 | `forma.linii_goale` | rândurile goale de la începutul textului și cele lipite de `\f` se scot; trei sau mai multe `\n` la rând → două (cel mult un rând gol); la sfârșit cel mult un `\n` | nu se adaugă `\n` la sfârșit dacă lipsește |

**Ce NU face §2 (scris înainte):** nu lipește rândurile unui paragraf rupt pe mai multe rânduri (la versuri, liste și
dialoguri ar strica forma; din runda R8 o face, doar la cerere, pasul 18 — §2b); nu
scoate `\f` (granița paginilor rămâne pentru cine o vrea); nu atinge taburile din interiorul rândului.
**Riscul știut (și numărat separat):** `forma.despartire_fara_dovada` lipește și cuvintele compuse rupte exact la cratimă
fără altă apariție în text („nord-⏎vest” → „nordvest”); în textele cu multe compuse, biblioteca le poate citi din jurnal.

## §2b. Lipirea rândurilor de proză — pasul 18 `forma.lipire_rand`, doar cu `curata … --lipeste` (runda R8)
Pentru textele vechi și pentru textul scos din PDF, unde un paragraf vine rupt pe rânduri. Rulează **după** §2 (cuvintele
rupte cu cratimă sunt deja lipite; capetele de rând sunt `\n`; spațiile de la capăt sunt scoase). Fiecare lipire e în jurnal
(`\n` → ` `), deci se întoarce cu `--intoarce`. Fără `--lipeste`, ieșirile sunt **exact ca înainte** (rezumatul nu are nici
măcar rândul regulii).
1. **Rândurile** = bucățile dintre `\n` și `\f`. **Lățimea** W = decila a 9-a a lungimilor (în semne, cu retragerea)
   rândurilor cu cel puțin 2 cuvinte (indicele ⌊9m/10⌋ din lungimile sortate, cel mult ultimul). Un rând e **plin** dacă
   lungimea × 100 ≥ **80** × W.
2. **Nu se lipește nimic** dacă sunt sub **5** rânduri cu ≥ 2 cuvinte, dacă W < **40** de semne, sau dacă rândurile pline sunt
   sub **40 %** din rândurile cu ≥ 2 cuvinte (textul nu e proză: versuri, liste, tabele).
3. **Blocuri** = rânduri pline la rând, despărțite de un rând gol (doar spații / taburi) sau de `\f` (nu se lipește peste
   pagină). În bloc, `\n` dintre rândul A și rândul B devine spațiu dacă: A e plin; B nu începe cu spațiu / tab (retras =
   paragraf nou); B nu începe cu `* - • – —` sau cu cifre urmate de `.` / `)` (listă, dialog); A nu se termină în cratimă
   (`-`, U+00AD, U+2010 → ambigue „cratimă la capăt de rând”); și **nu** e cazul „A se încheie cu `. ! ? …`, B începe cu
   literă mare, iar A are sub **85 %** din W” (= sfârșit de paragraf).
4. **Ambigue:** A nu e plin, dar B începe cu literă mică („rând scurt urmat de literă mică”) — nu se lipește.
**Pragurile alese pe proba (A)** (`unelte/alege_prag_lipire.py`, `vectori/prag_lipire.json`; 400 de texte din propozițiile
noastre, rupte la 45–95 de semne, cu paragrafe despărțite prin rând gol / retragere / nimic, plus versuri, liste, dialoguri și
titluri; 12.573 de `\n` cu adevărul știut): s-au încercat plinul 70–90 %, fraza 0 / 85 / 90 / 95 %, proza 40 / 50 / 60 %; s-a ales
varianta cu cele mai multe hotărâri bune **cu versurile lipite greșit sub 2 %** (condiție scrisă înainte de (B)): 80 / 85 / 40 →
12.357 / 12.573 (98,3 %). **Proba (B)** (altă sămânță, pragurile neschimbate): **12.462 / 12.655 (98,5 %)**: ruperi lipite 6.223 /
6.315 (98,5 %), replici de dialog rupte 602 / 613; greșit lipite: granițe de paragraf 68 / 1.194 (5,7 % — toate la paragrafele
„ca la PDF”, fără rând gol și fără retragere, al căror ultim rând e aproape plin), versuri 9 / 2.394 (0,4 %), liste 4 / 583,
replici 9 / 617, titluri 0 / 193, rânduri goale 0 / 746. **Prima formă** (proza judecată pe bloc, fără semnul frazei) dădea
11.919 / 12.573 pe (A): pierdea textele fără rânduri goale în care versurile trăgeau blocul sub prag.
**Ce nu face:** nu desparte paragrafele lipite greșit; nu se uită la fonturi sau la poziția pe pagină (cititorul de PDF dă
doar text); un paragraf care continuă pe pagina următoare rămâne rupt la `\f`.

## §3. Dubluri — `curata --dubluri TEXTE.jsonl PREFIX`
Intrarea: un text pe rând, `{"id": "…", "text": "…"}` (șiruri; alte chei se sar; rândurile goale se sar; obiectul trebuie
să fie „plat”: valori șiruri, numere naturale sau `null`). Ieșirea: `PREFIX.dubluri.jsonl` — câte un rând pentru fiecare
text **nepăstrat**, în ordinea intrării — și `PREFIX.dubluri-rezumat.json` (câte texte, păstrate, identice, aproape, goale,
pragul, câte comparații exacte s-au făcut). **Se păstrează primul text**; următoarele se compară doar cu cele păstrate.
1. **Cuvintele normalizate:** bucăți de litere (§0) și cifre ASCII; literele mari ASCII, latin1 (U+00C0–U+00DE fără ×) și
   românești devin mici; `ş ţ` devin `ș ț`. Punctuația, spațiile, rândurile nu contează.
2. **Gol** (`"fel":"gol"`): niciun cuvânt. Nu se păstrează.
3. **Identic** (`"fel":"identic","dublura_lui":…`): aceleași cuvinte normalizate, în aceeași ordine, ca un text păstrat.
4. **Aproape identic** (`"fel":"aproape"`, cu `comune`, `reunite`, `jaccard_mii`): bucățile = toate șirurile de câte
   **5 cuvinte** la rând (un text cu sub 5 cuvinte = o singură bucată), fiecare ca amprentă FNV-1a pe 64 de biți a
   cuvintelor unite cu spațiu; **asemănarea Jaccard** = bucăți comune / bucăți reunite. Dublură dacă
   `comune × 1000 ≥ 500 × reunite`, adică **Jaccard ≥ 0,500**; dacă sunt mai mulți, cel mai asemănător, la egalitate
   primul păstrat. Socoteala e în numere întregi (fără rotunjiri).
5. **Cine se compară** (doar viteza, nu hotărârea): 64 de amprente MinHash (`(a·h + b) mod (2⁶¹−1)`, `a`, `b` din
   SplitMix64 cu sămânța 0x2525), în 32 de benzi de câte 2; un text păstrat e candidat dacă are o bandă la fel. La Jaccard
   0,5 o pereche ajunge candidată cu 1 − (1 − 0,25)³² ≈ 99,99 %.

**Pragul 0,500 — ales pe proba (A)** (`unelte/alege_prag.py`, `vectori/prag_dubluri.json`, 200 de texte de 60–1.000 de
cuvinte; scris înainte de crate și neschimbat după): copii cu 1 % / 2 % / 5 % cuvinte schimbate au Jaccard (10 % cele mai
mici) ≥ 0,85 / 0,71 / 0,55 → prinse; cu 10 % mediana 0,44, cu 20 % 0,22 → în mare parte nu; un antet pus: ≥ 0,90 → prins;
**texte fără legătură: 0,000**; **un paragraf comun de 40 de cuvinte: cel mult 0,239** → nu; **tăiat la jumătate: 0,46–0,50 →
nu e prins** (limită știută: un text cuprins în altul nu e „aproape identic”; dacă biblioteca vrea și „cuprins în”, e altă
măsură, cu `comune / bucățile celui mic`). Pe scurt: „aproape identic” = până la ~5–7 % din cuvinte schimbate.
**Ce nu e:** ținerea minte a tuturor textelor păstrate se face în memorie (≈ 8 octeți pe bucată); pentru o sursă de sute de
mii de articole se rulează pe bucăți (de ex. pe litera titlului) sau se cere o variantă pe disc.

## §3b. Cuprins în (runda R8, 24 dec 2026) — tot `curata --dubluri`, formatul `curatare-dubluri` versiunea 2
Cerut de centru: perechile întrebare–răspuns tăiate din fire, un articol și bucata lui din alt raft, o știre preluată
într-o pagină mai mare. **Cuprinderea** = bucăți comune / bucățile **celui mai mic** (aceleași bucăți de 5 cuvinte ca la §3).
1. **Ordinea verificărilor** pentru fiecare text nou: gol → identic → aproape (§3) → cuprins → păstrat.
2. **Cuprins** (`"fel":"cuprins","mama":…,"comune","bucati","cuprindere_mii"`; `bucati` = ale celui cuprins): textul mic are
   **cel puțin 20 de cuvinte** (pus dinainte: sub atât e treaba sitei) și cuprinderea lui într-un text păstrat, viu, cel
   puțin la fel de mare, e **≥ 0,800** (`comune × 1000 ≥ 800 × bucăți`). Dacă sunt mai multe mame: cea cu cele mai multe
   bucăți comune, la egalitate prima păstrată.
3. **Mama vine după:** un text nou, păstrat, care cuprinde (≥ 0,800) texte păstrate mai mici (cu ≥ 20 de cuvinte) le
   scoate atunci: câte un rând `cuprins` pentru fiecare, cu `mama` = textul nou, în ordinea în care fuseseră păstrate.
   Un text scos așa nu mai e „viu”: nu mai poate fi mamă; rămâne însă în căutarea identicelor și a celor aproape (o copie
   a lui iese `identic` / `aproape` cu `dublura_lui` = el; lanțul se urmează până la un text păstrat).
4. **Aproape, dar îl cuprinde:** dacă textul nou e „aproape” (§3) de unul păstrat, viu, mai mic (cu ≥ 20 de cuvinte) și îl
   cuprinde (≥ 0,800), **se păstrează cel nou** (mama), iar cel vechi iese `cuprins` (altfel s-ar păstra bucata și s-ar
   pierde întregul: așa ieșea pagina care preia un articol mai lung decât jumătatea ei).
5. **Cine se compară** (doar viteza): liste de căutare bucată → textele păstrate care o au; o bucată aflată în **peste 64**
   de texte (subsoluri, formule) nu mai e căutată și se socotește „necunoscută”: un candidat se verifică exact dacă
   loviturile + necunoscutele ajung la prag. Un text mic ale cărui bucăți sunt **toate** în liste pline nu e găsit (limită
   știută; pe probă n-a schimbat nicio hotărâre). Rezumatul are `cuprinse`, `prag_cuprindere_mii`, `cuvinte_minime_cuprins`,
   `plafon_cautare`, `comparatii_cuprins`; `pastrate` = textele rămase vii.
**Pragul 0,800 — ales pe proba (A2)** (`unelte/alege_prag_cuprins.py`, `vectori/prag_cuprins.json`, 200 de texte de
150–3.000 de cuvinte; scris înainte de crate): bucăți tăiate 10 / 25 / 50 % → 1,000; perechi (început + bucată) ≥ 0,895;
bucată cu antet ≥ 0,868; bucată cu 1 % / 2 % / 5 % cuvinte schimbate: p10 0,906 / 0,851 / 0,686 → prinse până la ~3 %;
**ce nu trebuie prins:** text nou cu un citat de 40 de cuvinte 0,107; jumătate luată 0,490–0,495; text scurt cu 40 din 60
de cuvinte luate 0,643–0,661; paragraf comun 0,247–0,253; fără legătură 0,000.

## §4. Limba — `curata --limba TEXTE.jsonl PREFIX`
Intrarea ca la §3. Ieșirea: `PREFIX.limba.jsonl` (pe fiecare text: `limba`, `litere`, `trigrame`, `ro_mii`, `en_mii`) și
`PREFIX.limba-rezumat.json`. **Limba** e `ro`, `en`, `altceva` sau `scurt`.
1. **Normalizare:** literele (§0) făcute mici ca la §3 (și `ş ţ` → `ș ț`); orice șir de semne care nu sunt litere = un
   spațiu; fără spații la capete. **Sub 10 litere → `scurt`** (nu se ghicește).
2. **Trigramele:** toate bucățile de câte 3 semne din „ ” + text + „ ”.
3. **Tabelele** (`src/tabele_limba.rs`, de `unelte/fa_tabele_limba.py`; de unde vin: `vectori/limba_tabele.json`):
   numărătorile trigramelor din propozițiile (`# text =`) împărțirii `train` din **UD_Romanian-RRT** (8.043 de propoziții) și
   **UD_English-EWT** (12.544), amândouă **CC BY-SA 4.0**, text scris de oameni; se păstrează trigramele care apar de cel
   puțin 3 ori (7.198); valoarea = `round(1000 · ln((număr + 0,5) / (total + 0,5 · (7.198 + 1))))`, la fel pentru o trigramă
   nevăzută cu număr 0. În hub intră **doar numărătorile** (nu text).
4. **Hotărârea:** sumele `S_ro`, `S_en` pe trigrame; mediile `⌊S / n⌋` (`ro_mii`, `en_mii`). Câștigă `ro` dacă `S_ro > S_en`,
   altfel `en` (la egalitate `en`); dacă media celui câștigător e **sub −7.875 → `altceva`**.

**Pragul −7.875 — ales pe `dev`** (`unelte/proba_limba.py`, `vectori/limba_prag.json`: cel mai mic număr de greșeli pe
11.496 de probe `dev` — propoziții și câte 3 propoziții — din ro, en față de fr, de, es, pt, tr), **apoi proba pe `test`**,
neatins până atunci (`vectori/limba_proba.json`). Surse în plus doar pentru probă: UD_French-GSD, UD_German-GSD,
UD_Portuguese-Bosque, UD_Turkish-BOUN (CC BY-SA 4.0), UD_Spanish-AnCora (CC BY 4.0); maghiara (NC) și italiana (acord de
folosire) le-am lăsat deoparte.

| proba `test` (fără „scurt”) | o propoziție | câte 3 propoziții |
|---|---|---|
| română → `ro` | **711 / 727 (97,8 %)**; 16 → `altceva` | **242 / 243 (99,6 %)** |
| engleză → `en` | **1.542 / 1.770 (87,1 %)**; 218 → `altceva`, 10 → `ro` | **632 / 691 (91,5 %)**; 59 → `altceva` |
| franceză → `altceva` | 399 / 414 (96,4 %); 3 → ro, 12 → en | 138 / 138 |
| germană → `altceva` | 934 / 966 (96,7 %); 3 → ro, 29 → en | 324 / 325 |
| spaniolă → `altceva` | 1.657 / 1.698 (97,6 %); 30 → ro, 11 → en | 573 / 573 |
| portugheză → `altceva` | 1.111 / 1.145 (97,0 %); 22 → ro, 12 → en | 389 / 389 |
| turcă → `altceva` | 972 / 973 (99,9 %) | 326 / 326 |

**Ce înseamnă pentru bibliotecă:** româna se recunoaște bine (din 3 propoziții, 1 greșeală la 243); engleza din EWT (mesaje,
recenzii, adrese web) iese des `altceva` — un text englezesc respins ca `altceva` nu se pierde, ci trece la mâna omului.
Greșeala gravă (o limbă străină luată drept `ro`) e 0 la 3 propoziții și sub 3 % la o propoziție (mai ales spaniolă,
portugheză). Pragul nu s-a schimbat după `test`.

## §5. Sita — `curata --sita TEXTE.jsonl PREFIX [--limba ro|en]` (runda R8, 24 dec 2026)
Regulile pe care laboratorul le-a pus în grabă înaintea cititorilor (gol sau prea scurt, rupt, resturi de marcaj, altă
limbă, pagini de sensuri) și tiparele strânse de cititori (valori lipsă din șabloane, articole fără diacritice, texte care se
termină în liste), făcute **reguli cu nume, aceleași la fiecare rulare**. Intrarea ca la §3; ieșirea: `PREFIX.sita.jsonl`
— un rând pe text, în ordinea intrării: `id`, `verdict` (`deoparte` / `semn` / `trece`), `reguli` (cele atinse, în ordinea de
mai jos), `cuvinte`, `marcaj_mii`, `limba`, `diacritice_mii`, `lacune` — și `PREFIX.sita-rezumat.json` (câte pe verdict, câte
pe regulă, pragurile). **Nimic nu se șterge:** `deoparte` = stă deoparte cu numele regulii; `semn` = merge la cititori cu
semnul. Ce nu poate judeca un program — `GRESIT`, `URAT`, `DELICAT`, `OAMENI`, `VECHI`, `MASINA`, `ADULT`, `INTERN`,
`NUME` — **nu e în sită** (rămâne al cititorilor; numele de utilizator le scoate programul cerut lui `e25-pachete`).
Cuvintele = ca la §3; „spațiu” = ` \t \r \v \f` și U+00A0; un rând = bucata dintre două `\n`; rând plin = are ceva în afară de spații.

**Pun textul deoparte** (în ordinea verificării; `GOL` și `SCURT` opresc restul):
1. `GOL` — niciun cuvânt. (La cititori: `GOL`.)
2. `SCURT` — sub **25** de cuvinte (pus dinainte). (`GOL` / `RUPT`.)
3. `MARCAJ` — semnele de marcaj sunt **≥ 100 ‰** din semnele textului (fără spații și rânduri noi). Semne de marcaj: `{{ }}
   [[ ]] {| |}`; două sau mai multe `'` la rând; o etichetă `<x…>` / `</x…>` (literă ASCII după `<`, `>` în cel mult 200 de
   semne, fără `<` sau rând nou între ele); o entitate `&nume;` (2–8 litere ASCII), `&#123;` (1–7 cifre), `&#x1F;` (1–6 cifre
   hexa); o adresă care începe cu `http://`, `https://` sau `www.` (nelipită de o literă sau cifră din față), până la primul
   spațiu; un rând întreg care începe (după spații) cu `|`, `!` sau `{|` (tabel). (`MARCAJ`.)
4. `LIMBA` — ghicirea §4 pe textul întreg, cu pragul „altceva” al sitei **−8.125** (la §4, −7.875, e pentru propoziții), dă
   altă limbă decât raftul (`--limba`, implicit `ro`). (`LIMBA`.)
5. `SENSURI` — pagină de sensuri: textul (litere mici, restul un spațiu) are „se poate referi la”, „se mai poate referi la”,
   „se pot referi la” sau „dezambiguizare”, are **sub 600** de cuvinte, cel puțin 3 rânduri pline și dintre rândurile pline de
   după primul **cel puțin 60 %** au cel mult 15 cuvinte. (Foaia cititorilor: pagina „se poate referi la” = `GOL`.)

**Pun doar semn:**
6. `TAIAT` — ultimul rând plin are **≥ 8** cuvinte și ultimul lui semn (fără spații) nu e unul din `. ! ? … " ” “ » ) ] ’ ' }
   >`. **Era gândită să scoată; a trecut la semn** după regula scrisă dinainte în `PREDICTIE.md` (pe `dev` scotea 2,9 % din
   textele bune — liste de lege încheiate cu `;` sau `:` — peste 1 %). (`RUPT`.)
7. `MARCAJ_PUTIN` — are marcaj, dar sub 100 ‰ (se poate curăța prin program).
8. `COADA_LISTA` — cel puțin 8 rânduri pline, iar din ultimele max(5, ⌈30 %⌉) cel puțin 80 % sunt rânduri de listă (încep cu
   `* - • – #` sau cu cifre urmate de `.` / `)`, ori au cel mult 4 cuvinte). (Tiparul cititorilor: texte `RUPT` care se termină
   în liste.)
9. `LACUNE` — urme de valori lipsă (tiparul: „lipsesc cuvinte și valori din șabloane”), **≥ 3 și ≥ 5 la mia de cuvinte**:
   paranteză goală (doar spații, `, ; – -` înăuntru); spații între o literă / cifră și `, . ; :` urmat de spațiu sau sfârșit;
   două sau mai multe spații între două litere; două virgule cu doar spații între ele.
10. `FARA_DIACRITICE` — raftul e `ro`, textul e ghicit `ro`, are **≥ 300** de litere și diacriticele (`ăâîșțşţ` și cele mari)
   sunt **sub 2 ‰** din litere. (Tiparul: articole întregi fără diacritice; refacerea lor e altă regulă — punctul 5 din lista
   bibliotecii, cu întrebare la centru.)

Verdictul: `deoparte` dacă e atinsă una din 1–5; altfel `semn` dacă e atinsă una din 6–10; altfel `trece`. Dublurile nu sunt
în sită: se rulează `--dubluri` (§3, §3b) pe ce a trecut.

**Pragurile:** 25, 600, 60 %, 8, 3 / 5 ‰, 300 / 2 ‰ puse dinainte; **100 ‰** (marcaj) și **−8.125** (limba) alese pe `dev` (=
împărțirea `train` a UD, `unelte/proba_sita.py`): textele bune au marcaj cel mult 12 ‰, marcajul pus pe 5 % din semne dă cel
mult 81 ‰, pe 20 % cel puțin 155 ‰; la limbă, cele mai puține greșeli pe textele întregi (ro nou, ro vechi față de en, fr, es,
pt): 3 din 5.332 la −8.125 și la −8.000 — la egalitate am ales pragul care păstrează textele (ce trece de sită tot e citit).

## Cifrele (MĂSURAT, 24 dec 2026; SIMULARE pe procesor)
**§4:** crate = martor la **153 din 153** colecții (`vectori/limba.jsonl.z`, 2.435 de texte: cuvintele noastre, litere la
întâmplare, majuscule, cazuri găsite prin căutare la prag și la egalitate) și la **10.752 din 10.752** texte `test` UD
(nesalvate, în afara hub-ului), din prima; mutațiile §4 **9 din 9** (la prima rulare 6 din 9: lipseau textele exact la prag,
la egalitate peste prag și cu semne la sfârșit; am adăugat vectori găsiți prin căutare).

**§2b (24 dec 2026, R8):** crate = martor la **397 din 397** vectori `--lipeste` (`vectori/lipire.jsonl.z`; cu `\r\n`,
spații la capăt, pagini, cratime la capăt de rând urmate de literă mică și mare, rânduri exact la 79 / 80 / 84 / 85 % din
lățime, 4 / 5 / 6 rânduri, lățimea 38–41, liste cu `1)`, dialog, rânduri doar cu tab; cu §1 și fără, cu §2 și fără) + **5 × 421**
nesalvate, toate din prima; întoarcerea din jurnal dă intrarea la toți; vectorii vechi (§1, §2) neschimbați și tot identici
(fără `--lipeste` nimic nu se mișcă). Mutații §2b **15 din 15** (la prima rulare 10 din 15 — lipseau vectorii la marginea
plinului, cu `1)`, U+2010, `…` și rândul cu tab; adăugați). **Toată proba de mutație** (`unelte/mutatii.py`, 112 greșeli):
la rularea întreagă de dinaintea §2b, **94 din 97** — cele 3 scăpate sunt echivalente (scrise la §1, §3b, §5).

**§5 (24 dec 2026, R8):** **câte texte bune ar fi scos** — proba pe `test` (= `dev` + `test` ale UD, neatinse până atunci;
`vectori/sita_proba_test.json`): UD_Romanian-RRT 103 texte (28.850 de cuvinte) și UD_Romanian-Nonstandard (texte vechi) 77
(33.677): **deoparte 0 din 180**; semn 4 (`TAIAT` 3, `MARCAJ_PUTIN` 1). Pe `dev` (1.363 de texte): deoparte 0, semn 17. **Ce
prinde:** engleză 181 / 181, franceză 84 / 84, spaniolă 379 / 379, portugheză 331 / 331 (`LIMBA`); marcaj pus pe 20 % / 40 % din
semne 180 / 180, pe 10 % 52 / 180, pe 2–5 % 0 (rămân `MARCAJ_PUTIN`); pagini de sensuri scrise de noi 295 / 300; text tăiat
într-un loc la întâmplare 161 / 180 (scapă când tăietura cade după un punct); diacritice scoase 103 / 103; lacune puse 175 /
180. **Crate = martor:** **211 din 211** colecții (`vectori/sita.jsonl.z`; texte din propozițiile noastre și din cuvintele
noastre, cu fiecare regulă împinsă la margine: 24 / 25 / 26 de cuvinte, marcajul la 99 / 100 / 101 ‰, etichete de 199–202 de
semne, 299 / 300 / 301 de litere, diacriticele exact la 2 ‰, 598–600 de cuvinte la sensuri, raftul `en`) din prima, + 5 × ~209
nesalvate + **272 de colecții UD** (6.487 de texte, fiecare la raftul `ro` și la `en`; nesalvate) identice. Mutații §5 **23 din 24** (cea
scăpată — marginea căutării etichetei — e echivalentă: verificarea de după o oprește); la prima rulare 20 din 23 (lipseau
vectorii de 299 / 300 de litere, de 2 ‰ exact și eticheta de 202). **Cinstit:** prima formă (cu `TAIAT` scoțând și cu pragul
limbii de la propoziții) punea deoparte pe `dev` 11 din 375 texte RRT (`TAIAT`) și 25 din 988 texte vechi (`LIMBA` 24): de aici
`TAIAT` → semn (hotărât dinainte) și pragul −8.125 (ales pe `dev`), înainte de `test`.

**§3b (24 dec 2026, R8):** crate = martor la **261 din 261** colecții (`vectori/dubluri.jsonl.z`, versiunea 2 — toate
colecțiile §3 refăcute cu regulile noi: 2.113 păstrate, 1.153 identice, 477 aproape, 389 cuprinse, 439 goale; cu 19 / 20 / 21
de cuvinte, mama înainte și după, lanțuri, doi copii înghițiți deodată, egalitate între mame, liste pline la 63–70 de texte,
cuprinderea exact la 0,799 / 0,800 / 0,801) din prima, + 5 × 272 nesalvate; mutațiile §3b **12 din 13** (cea scăpată, „mama
de aceeași mărime”, e echivalentă: la mărimi egale cuprinderea ≥ 0,8 dă Jaccard ≥ 0,67, deci iese deja `aproape`); la prima
rulare 9 din 11 — „necunoscutele uitate” n-avea vector, am adăugat bucăți pe jumătate în listele pline. Măsura pe colecții ca
la bibliotecă (`unelte/masura_cuprins.py`, `vectori/cuprins_masura.json`: fire cu subsol comun, perechi tăiate din fire,
articole preluate în pagini, texte fără legătură; 2.378 de texte): **1.016 din 1.016** bucăți găsite cu mama bună, **0**
texte scoase fără motiv; plafonul 64 față de fără plafon: **0** hotărâri diferite. Benzile + plafonul față de compararea cu
toate (`unelte/masura_dubluri.py`): 1.448 = 1.448 aproape, 1.049 = 1.049 cuprinse. **Cinstit:** prima formă a regulii n-avea
punctul 4; măsura a arătat 142 de pagini scoase în locul articolului lor (mama pierdută) — am îndreptat **regula** în martor și
crate deodată și am refăcut vectorii; pragul nu s-a schimbat.

**§3 (versiunea 1):** crate = martor la **231 din 231** colecții (`vectori/dubluri.jsonl.z`; 2.229 de texte păstrate, 1.319 identice, 426
aproape, 624 goale; cu egalitățile, scăpările `\u`, cheile în plus, `\r\n`) din prima, + 5 × 231 nesalvate; mutațiile §3
**11 din 11** (la prima rulare 10 din 11: egalitatea nu avea vector; am adăugat 6 colecții țintite). Benzile față de
compararea cu toate (`unelte/masura_dubluri.py`, `vectori/dubluri_masura.json`): pe 12.626 de texte, **1.318 = 1.318**
dubluri aproape identice găsite, cu doar 3.027 de comparații exacte.

**§2:** crate = martor la **464 din 464** vectori de formă (`vectori/forma.jsonl.z`, cu și fără §1; pagini, antete
alternate, numere deasupra antetului, cuvinte rupte, spații, `\r\n`) + **5.000 din 5.000** nesalvați; mutațiile §2:
**16 din 16** (la prima rulare 12 din 16 — vectorii aveau o greșeală a mea la semnele nevăzute și prea puține antete
alternate; am îndreptat **vectorii**). Măsura a doua (`unelte/masura_forma.py`, `vectori/forma_masura.json`, 300 de texte cu
3–12 pagini, rupturi cu cel puțin 2 litere de fiecare parte, ca la culegere): cuvinte rupte refăcute exact **685 din 749**
(41 de compuse rămase fără cratimă — „nord-vest”, „bună-dimineața”, fără altă apariție; 23 cu literă mare lăsate ambigue;
0 cratime puse greșit); antete și numere de pagină scoase **3.126 din 3.247** (cele rămase: pe sub 3 pagini); **0 din
9.512** rânduri bune scoase.

**§1:**
- **Crate = martor:** 616 din 616 vectori salvați (`vectori/diacritice.jsonl.z`) + **10.000 din 10.000** nesalvați (10 semințe
  × 1.000, pe regulile de acum): text, jurnal, ambigue, rezumat identice la octet; întoarcerea din jurnal dă intrarea la toți;
  tabelele de codare = codecurile Python la 3 × 128 de octeți; șirurile JSON = `json.dumps`; programul cap la cap
  (`tests/program.rs`: fișierele, refuzul unui fișier care nu e UTF-8, `--cod cp1250`, `--intoarce`).
- **Mutații** (`unelte/mutatii.py`, 24 de greșeli puse pe rând): **23 din 24 prinse**; cea scăpată („’” scos din semnele
  sigure) e **echivalentă**: „’” e semn cp1252 (0x92), deci tot sigur prin regula „octet sub 0xA0”.
- **Cât întoarce exact** (`vectori/restaurare.json`, texte românești scrise de noi, câte 300, o singură stricare):
  UTF-8 citit cp1252 cu pierderi 278/300 (toate pierderile: „”” de mai sus); cp1252 cu semne C1 299/300; latin1 299/300;
  de două ori 289/300; sedilă 300/300; `ã` 292/300; NFD 300/300; cp1250 citit latin1 246/300 și ISO-8859-2 citit latin1
  94/104 (doar textele care se pot scrie în acea codare). Ce rămâne: „ș” singur / „nº”, texte scurte fără semne românești,
  „ã” lipit de „e” / „o” de la cuvântul următor — toate **lăsate neschimbate și scrise la ambigue**, nu schimbate greșit.
- **Schimbări nedorite pe texte curate** (3.000 de texte fără nicio stricare, cu 0–80 % cuvinte străine): **85 din 3.000**
  atinse (la prima formă a regulilor: 258). Ce rămâne: cuvinte turcești fără litere turcești („şey”, „baş”) într-un text
  vechi, cu sedilă peste tot (nu se pot deosebi fără dicționar), și lipituri de cuvinte făcute de generatorul meu
  („ĂȘTIAnº”, „înÂ–”), care în text adevărat au spațiu între ele.
- **Istoria regulilor (cinstit):** după prima generare, cifrele de mai sus erau mai slabe (de două ori 0/300, ISO-8859-2
  56/104, 258 de texte curate atinse); am îndreptat **regulile** (C1 primit la UTF-8 dublu, cerința semnelor sigure, paza
  latin2, „textul are deja ă / ș”) în martor și în crate deodată, apoi am refăcut vectorii. Pragul (identic la octet) nu s-a
  schimbat și a trecut la fiecare formă, din prima.
