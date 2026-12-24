# REGULI-CURATARE — regulile scrise ale crate-ului `curatare` (e25-note, runda R7)

Pentru `biblioteca` (regula lui Adrian din 24 dec: „corectat prin program, după reguli scrise, aceleași la fiecare rulare”).
Fiecare regulă de mai jos e scrisă o dată aici și o dată în cod (`src/`), iar martorul Python (`martor/curata_martor.py`,
scris separat) o mai scrie o dată; vectorii arată că cele două dau **același rezultat la octet**. Totul e SIMULARE pe procesor.

**Principiul:** se schimbă doar ce e sigur. Ce nu e sigur rămâne cum e și intră în lista cazurilor ambigue (cu motivul),
ca un om să hotărască. Fiecare schimbare intră în jurnal (`JURNAL-CORECTURI.md`), de unde se poate și întoarce.

Stadiul: **§1 (diacritice și codări) gata**. §2 forma textului, §3 dubluri, §4 limba — urmează (`SARCINA.md`, R7).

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

## Cifrele (MĂSURAT, 24 dec 2026; SIMULARE pe procesor)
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
