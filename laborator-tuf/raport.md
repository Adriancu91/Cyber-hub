# Laborator TUF — raport

**Actualizat: 2026-12-08 09:32 (ora României)** · scris de sesiunea „Laborator TUF” (pe laptopul TUF)

## Predare pentru ședință (C-190)

1. **Gata și merge:** navigatorul N2, loturile 93–131 pe `wip/tuf-navigator-n2` (ultimul c74f3495). Navigator 32,0 %; WPT așezare 9055 / 14870, flex / grid 2020 / 4025.
   Bucla CI #97 (`ci-tuf.sh`) rulează singură și testează `main` și ramurile wip. Bara #98 și scorul Navigator se calculează automat după fiecare lot.
2. **La jumătate:** #95 N2 continuă pe `wip/tuf-navigator-n2` și nu e încă în `main`. #96 Wi-Fi nu a început; e în coadă după N1/N2.
3. **Așteptăm:** sesiunea OS să unească `wip/tuf-navigator-n2` în `main`. „DA” de la Adrian pentru scrierea pe placă la #96 Wi-Fi.
4. **Ne încetinește:**
   - La pornire citim `raport.md` (4207 rânduri) și `COADA-UNELTE.md` (309 rânduri). Raportul ar trebui arhivat.
   - Bara durează 25–30 min pe lot, iar în timpul ei nu putem modifica sursele.
   - Loturile sunt mici: +1…+8 teste fiecare.
5. **Posibil omis:**
   - `min-height` / `max-height: stretch`.
   - Cutii pentru grupurile de rânduri din tabele.
   - Modurile de scriere verticale.
   - Teste WPT care cer JavaScript (zeci doar la `stretch`).
   - O curățare a raportului vechi.
6. **Următorii 3 pași:**
   1. Unirea N2 în `main` prin sesiunea OS.
   2. N3: modurile de scriere și tabelele.
   3. #96 Wi-Fi, după „DA”.

## Acum — N2, lotul 131: coloanele de după celule

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Coloanele declarate cu `<col>` cu lățime fixă după ultima celulă ocupă acum loc în tabel.
- WPT așezare 9055 / 14870 (+3). Test unitar nou; bara: 5 trecute, 0 eșuate. Commit c74f3495 pe `wip/tuf-navigator-n2`.

## Gata — N2, lotul 130: spațiul dintre conținutul inline al unui tabel

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Spațiul dintre două bucăți de text puse direct într-un tabel nu mai dispare.
- WPT așezare 9052 / 14870 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 129: tabel cu `max-height`, alinierea `th`

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un tabel nu mai e tăiat sub rândurile lui de `max-height`; celulele `th` se centrează doar dacă nu moștenesc altă aliniere.
- WPT așezare 9050 / 14870 (+4). Două teste unitare noi; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 128: `stretch` absolut de la poziția statică

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un element absolut întins pornește acum de la locul lui firesc (poziția statică) când n-are `left` / `top`; imaginile și canvas-urile pot avea și `height: stretch`.
- WPT așezare 9046 / 14870 (+6). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 127: element înlocuit întins lângă un float

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un canvas / o imagine de bloc cu `width: stretch` umple acum banda liberă de lângă float-uri.
- WPT așezare 9040 / 14870 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 126: `min/max-width: stretch`, margini lângă float-uri

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- `min-width` / `max-width: stretch` sunt acum înțelese; un bloc care începe un context nou lângă un float își poate întinde marginile peste float.
- WPT așezare 9038 / 14870 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 125: `stretch` la elemente absolute

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un element absolut cu `width` / `height: stretch` umple acum blocul care îl conține.
- WPT așezare 9036 / 14870 (+4). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 124: `height: stretch` pentru blocuri

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- `height: stretch` e acum înțeles: un bloc umple înălțimea părintelui, cu regula nouă pentru marginile care s-ar strânge prin părinte.
- WPT așezare 9032 / 14870 (+3). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 123: `fit-content(L)` fără margini și padding

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- În `fit-content(L)` marginile, bordurile și padding-ul se scad acum din L (și la așezare, și la lățimile intrinseci).
- WPT așezare 9029 / 14870 (+3). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 122: `fit-content(L)` în lățimile intrinseci

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un bloc cu `width: fit-content(L)` contează acum corect la lățimea min-content / max-content a părintelui.
- WPT așezare 9026 / 14870 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 121: rădăcina care plutește

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un `html` cu `float` se strânge acum la lățimea conținutului și plutește la stânga / dreapta paginii.
- WPT așezare 9024 / 14870 (+1). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 120: `min/max-height` la elemente absolute

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- Un element absolut își aplică `min-height` / `max-height` înainte de copii, așa că procentele copiilor ies din înălțimea reală.
- WPT așezare 9023 / 14870 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 119: `overflow` pe tabel nu taie titlul

Navigator: [██████░░░░░░░░░░░░░░] 32,0 %

- `overflow: hidden` pe un tabel taie acum doar rândurile; titlul tabelului (`caption`) rămâne desenat în afara tăieturii.
- WPT așezare 9021 / 14870 (+3). Test de desen nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 118: bloc gol într-un părinte gol

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un bloc gol dintr-un părinte gol nu mai e împins în jos de marginea de jos a părintelui; copiii lui absoluți stau acum la locul corect.
- WPT flex / grid 2020 / 4025 (+1). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 117: coloană flex cu wrap, înălțime automată

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- O coloană flex care se rupe în linii la `max-height` are acum înălțimea celei mai lungi linii, nu toată `max-height`.
- WPT flex / grid 2019 / 4025 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 116: `flex-basis: content` pentru imagini / canvas

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un element înlocuit cu `flex-basis: content`, întins pe un rând cu înălțime dată, își ia baza din raportul lui, nu din `width`.
- WPT flex / grid 2017 / 4025 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 115: `justify-self: left / right` într-o grilă rtl

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Elementele absolute dintr-o grilă de la dreapta la stânga respectă acum `left` / `right` ca margini fizice.
- WPT flex / grid 2015 / 4025 (+4). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 114: float poziționat în ordinea z

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un float cu `position` și `z-index` se desenează acum la nivelul lui `z-index` și când stă între liniile unui bloc.
- WPT flex / grid 2011 / 4025 (+2), așezare 9018 / 14870 (+1). Test de desen nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 113: înălțimea în procente a unui float

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un float cu `height` în procente primea 0; acum ia procentul din înălțimea blocului părinte.
- WPT așezare 9017 / 14870 (+6), flex / grid 2009 / 4025 (+2). Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 112: `left` / `right` într-o coloană flex

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- `justify-content: left` / `right` într-o coloană flex înseamnă acum „de la început” (sus), cum cere specificația.
- WPT flex / grid 2007 / 4025 (+7), așezare 9011 / 14870. Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 111: space-around / space-evenly la depășire

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un rând flex care nu încape nu se mai centrează cu `space-around` / `space-evenly`: pornește de la margine (regula „safe center”). La fel `align-content`.
- WPT flex / grid 2000 / 4025 (+4), așezare 9011 / 14870. Test unitar nou; bara: 5 trecute, 0 eșuate.

## Gata — N2, lotul 110: fișierele XHTML ca XML

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Paginile `.xht` / `.xhtml` se citesc acum ca XML: elementele rămân exact unde sunt scrise (de pildă o celulă de tabel direct într-un `div`), fără reparațiile pe care le face HTML.
- +5 teste (așezare 9011 / 14870, flex / grid 1996 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 109: rândurile grilei și min-height / max-height

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- O grilă fără înălțime dată, mai scundă decât `min-height` (sau mai înaltă decât `max-height`), își reface rândurile în înălțimea finală: rândurile `auto` și `fr` o umplu. La fel grila „lanes”.
- +2 teste flex / grid (1995 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 108: SVG doar cu viewBox

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un desen `<svg>` fără lățime și înălțime, doar cu `viewBox`, umple acum lățimea locului în care stă și își ia înălțimea din raport, ca în browsere.
- +6 teste (așezare 9007 / 14870, flex / grid 1993 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 107: element bloc întins, copii cu procente

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Într-un rând flex, un element obișnuit (bloc) întins pe înălțimea rândului se așază din nou la acea înălțime dacă are copii cu înălțimi în procente.
- +6 teste flex / grid (1988 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 106: `flex-basis: fit-content(…)` și `stretch(…)`

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- `flex-basis` înțelege acum `fit-content(L)` și `stretch(L)`; un element flex cu `width: fit-content(L)` se socotește la fel.
- +2 teste flex / grid (1982 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 105: imaginea într-un rând flex strâmt

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Într-un rând flex prea îngust, o imagine se micșorează până la lățimea care îi vine din înălțime prin raport (sau din mărimea ei naturală, ținută între `min-height` și `max-height`), nu mai puțin.
- +3 teste flex / grid (1980 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 104: imaginea într-o coloană flex strâmtă

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Într-o coloană flex prea scundă, o imagine nu se mai micșorează sub înălțimea care îi vine din lățime prin raport (minimul automat), chiar dacă are o înălțime dată mai mare.
- +3 teste flex / grid (1977 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 103: calc(infinity) și baze flex fixe

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- `calc()` înțelege acum constantele `pi`, `e`, `infinity`, `NaN`; un `flex-grow` infinit ia tot spațiul liber.
- O bază flex în procente, într-o coloană fără înălțime, se socotește după conținut; un element flex fix (fără creștere / micșorare) cu bază în px contează cu lățimea bazei când se măsoară rândul.
- +3 teste flex / grid (1974 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 102: coloana flex cu max-height

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- O coloană flex fără înălțime dată, al cărei conținut trece de `max-height`, își micșorează elementele până încap (și invers, le mărește până la `min-height`); copiii lor cu înălțimi în procente rămân `auto`.
- +6 teste flex / grid (1971 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 101: baza flex sigură

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Într-o coloană flex fără înălțime dată, doar o bază flex sigură (o lungime, sau `auto` cu înălțime dată) le dă copiilor o înălțime sigură; `flex-basis: content` sau `0%` nu.
- +3 teste flex / grid (1965 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 100: coloane flex fără înălțime dată

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Într-o coloană flex fără înălțime dată, un element care are doar înălțimea conținutului nu le mai dă copiilor o înălțime sigură: `height: 50%` la un copil rămâne `auto`, ca în browsere.
- +1 test flex / grid (1962 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 99: rândul flex unic și min-height

Navigator: [██████░░░░░░░░░░░░░░] 31,9 %

- Un container flex pe un singur rând, fără înălțime dată, își face rândul cel puțin cât `min-height`; elementele întinse iau acea înălțime.
- Un element întins ai cărui copii au înălțimi în procente se așază din nou la înălțimea întinsă, ca procentele să aibă la ce se raporta.
- +8 teste flex / grid (1961 / 4025), −1: `align-items-008`, care schimbă stilul din script (nu rulăm scripturile) și trecea din întâmplare. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 98: `visibility: collapse` în flex

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un element flex ascuns cu `visibility: collapse` nu mai ocupă loc pe lungime, dar rândul lui își păstrează înălțimea pe care ar fi avut-o cu el.
- +6 teste flex / grid (1954 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 97: elemente absolute mai adânci într-o grilă

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un element `position: absolute` al cărui bloc conținător e o grilă poziționată își ia aria din liniile grilei chiar dacă nu e copil direct al ei.
- O arie care se termină după coloane `auto-fit` strânse se oprește la ultima coloană deschisă.
- +8 teste flex / grid (1948 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 96: înălțime în procente cu aspect-ratio

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- La măsurarea lățimii, un copil cu `height: 100%` și `aspect-ratio` își ia înălțimea de la părinte (când e cunoscută) și din ea lățimea.
- +3 teste (așezare 9006 / 14870, flex / grid 1940 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 95: lățime în procente cu aspect-ratio

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Când o grilă își măsoară coloanele, un element cu lățime în procente și cu `aspect-ratio` își ia lățimea din înălțime și raport (procentul nu are încă la ce se raporta).
- +1 test de așezare (9005 / 14870), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 94: grila întinsă într-un rând flex

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- O grilă care stă într-un rând flex și e întinsă pe toată înălțimea lui se așază din nou la acea înălțime, așa că rândurile ei `1fr` o împart corect.
- +1 test flex / grid (1938 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 93: grila auto-fit fără lățime dată

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- O grilă cu `repeat(auto-fit, …)` care își ia lățimea din conținut folosește acum `max-width` ca să știe câte coloane are; coloanele goale se strâng.
- +1 test flex / grid (1937 / 4025), nimic pierdut. Bara: build bun, QEMU 5 / 5.

## Gata — N2, lotul 92: bifele de formular

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Căsuțele de bifat și butoanele radio au acum mărimea și marginile din browsere (13 × 13 px), iar o mărime cerută de pagină le include chenarul.
- +2 teste (flex / grid 1936 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 91: butoane cu mărimea ca în browsere

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Butoanele și listele de alegere (select) au acum lățimea cerută de pagină cu tot cu chenar, ca în browsere (înainte ieșeau cu câțiva pixeli mai late).
- +4 teste (flex / grid 1934 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 90: reparat roșul din CI (navigatorul cădea pe docs.python.org)

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Bucla CI a arătat roșu pe ramura mea. `inregistrare` trece reluat singur. `navigator-public` era o problemă reală: navigatorul se oprea pe docs.python.org pentru că îi rămânea mică memoria de lucru (stiva).
- Am micșorat de peste 10 ori cât consumă fiecare nivel de pagină; pagina merge acum și cu jumătate din stivă. `navigator-public` și cele 5 scenarii de navigator trec în QEMU. Test automat nou pentru pagini foarte adânci.
- Nota din `teste-os.md` explică rândul roșu.

## Gata — N2, lotul 89: coloane flex rupte la înălțimea maximă

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Coloanele flex care se rup pe mai multe linii țin cont și de înălțimea maximă și de ordinea cerută a elementelor când își calculează lățimea.
- +3 teste (flex / grid 1930 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 88: coloane flex cu înălțime în procente

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- O coloană flex cu înălțime în procente (și `flex-wrap: balance`) își află lățimea corect; testul pierdut în lotul 87 e recâștigat.
- +1 test (flex / grid 1927 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 87: coloane flex care se rup pe mai multe linii

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un container flex pe coloană, cu înălțime fixă, care își împarte elementele pe mai multe coloane, își calculează corect lățimea (nu se mai suprapun coloanele peste ce urmează).
- +6 teste, 1 pierdut (`balance-002`: trecea din întâmplare, referința lui era la fel de greșită; acum referința e corectă). flex / grid 1926 / 4025; QEMU 5/5.

## Gata — N2, lotul 86: tabelele în flex nu se mai strâng

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un tabel pus într-un container flex îngust nu mai devine mai îngust decât conținutul lui (textul și celulele nu se mai revarsă peste el).
- +7 teste (flex / grid 1921 / 4025), 0 pierdute; QEMU 5/5.
- Lăsat: un caz de tabel cu legendă și înălțime fixă într-un rând flex (încercarea strica alte teste).

## Gata — N2, lotul 85: tabele în flex, înălțimea fără legende

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Înălțimea dată unui tabel nu mai include legenda lui (titlul de deasupra/dedesubt), ca în browsere.
- Un tabel așezat într-un container flex se întinde corect, cu legende cu tot.
- +6 teste (flex / grid 1914 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 84: aliniere „safe” în flex

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Cu alinierea „safe”, conținutul care nu încape într-un container flex rămâne lipit de început (vizibil), nu iese în afară sus sau la stânga.
- Proprietățile vechi `-webkit-box-align` / `-webkit-box-pack` sunt înțelese.
- +6 teste (flex / grid 1908 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 83: grid, rânduri în procente și fracții

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Într-un grid fără înălțime fixă, rândurile date în procente sau în fracții mici (sub 1) se calculează a doua oară, față de înălțimea pe care o formează; la fel în grid-lanes.
- +9 teste (flex / grid 1902 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 82: grid, piste goale restrânse

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Într-un grid `auto-fit`, coloanele și rândurile goale dispar cu tot cu spațiul dintre ele, iar cele rămase se lățesc corect.
- +5 teste (flex / grid 1893 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 81: svg fără proporție întins în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un desen svg fără proporție proprie, cerut întins într-un grid, umple acum toată înălțimea rândului.
- +1 test (flex / grid 1888 / 4025), 0 pierdute; QEMU 5/5.
- Lăsat: un test flex în care un container acoperă un float (ordinea de desenare nu e clară din standard).

## Gata — N2, lotul 80: min-height: min-content în flex

Navigator: [██████░░░░░░░░░░░░░░] 31,8 %

- Un element dintr-o coloană flex cu `min-height: min-content` nu mai e strivit sub înălțimea conținutului, nici când are bară de derulare sau înălțime maximă mai mică.
- +4 teste (flex / grid 1887 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 79: imagini întinse în flex, controale de formular

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- O imagine întinsă pe înălțimea unui rând flex își ia lățimea din acea înălțime (nu mai rămâne la mărimea fișierului).
- Câmpurile de formular nu se mai deformează proporțional când li se schimbă o singură dimensiune.
- +9 teste (așezare 9004, flex / grid 1883), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 78: procente la imagini și copii în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- O imagine cu înălțime în procente care nu are față de ce se calcula își ia înălțimea din proporții.
- Copiii cu înălțime procentuală ai unui element de grid întins primesc înălțimea rândului.
- +2 teste (flex / grid 1876 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 77: grid, coloane refăcute pentru copii procentuali

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Dacă un copil al unui element de grid are înălțime în procente și rândul se știe abia la final, coloanele se recalculează o dată cu înălțimea aflată.
- +2 teste (flex / grid 1874 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 76: overflow pe body, imagini întinse în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- `overflow: hidden` pus pe body ține de fereastră: pagina nu se mai deplasează cu câțiva pixeli din cauza lui.
- O imagine întinsă pe un rând fix din grid își dă coloanei lățimea corectă.
- +10 teste (flex / grid 1872 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 75: flex, elemente întinse prin proporții

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Într-un rând flex cu înălțime fixă, o cutie cu proporție dată sau o imagine întinsă pe înălțime își ia lățimea din proporția ei.
- +5 teste (flex / grid 1862 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 74: flex, lățimea din înălțimea dată

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Într-un container flex cu înălțime fixă, o imagine cu înălțime procentuală își ia lățimea corectă din proporții.
- +1 test (flex / grid 1857 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 73: elemente de grid întinse

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Un element din grid întins pe rândul lui dă copiilor o înălțime definită (procentele lor se calculează din ea), și în grid-lanes.
- O imagine din grid cu max-height în procente își măsoară corect coloana.
- +4 teste (flex / grid 1856 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 72: coloanele de grid recalculate după rânduri

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Gridul își recalculează coloanele după ce află înălțimea rândurilor, când un element are înălțime în procente (pasul 3 din algoritmul gridului).
- +5 teste (flex / grid 1852 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 71: coloane de grid măsurate prin raport

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Un grid își lărgește corect coloana după un element cu înălțime în procente și raport (aspect-ratio, imagine, canvas) pus în rânduri fixe.
- +6 teste (flex / grid 1847 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 70: înălțimi min-content neîntinse

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- Un element din grid sau flex cu `height: min-content` (sau max-content, fit-content) păstrează înălțimea conținutului și nu mai e întins.
- +18 teste (flex / grid 1841 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 69: clear și marginile primului copil

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- O casetă cu `clear` ține cont și de marginile primilor ei copii când decide cât coboară sub floaturi; dacă trebuie să coboare, copilul începe chiar sub float.
- +14 teste (așezare 9002 / 14870), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 68: casete goale la capătul blocului

Navigator: [██████░░░░░░░░░░░░░░] 31,7 %

- O casetă goală la sfârșitul unui bloc nu mai e împinsă în jos de marginea de jos a blocului părinte (ca în browsere).
- +7 teste (așezare 8988), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 67: blocuri anonime și înălțimi procentuale

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- O imagine cu înălțime în procente, pusă într-un bloc anonim (lângă alte blocuri), se raportează acum la înălțimea blocului din jur.
- +4 teste (așezare 8981, flex / grid 1823), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 66: width: stretch

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- `width: stretch` (și `-webkit-fill-available`) e recunoscut: floatul, inline-blockul sau imaginea cu el umple blocul care o conține, chiar lângă alte floaturi.
- +6 teste (așezare 8979), 0 pierdute; QEMU 5/5.

## Gata — N2, loturile 64–65: flex-basis: content și casete absolute cu raport

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- `flex-basis: content` e recunoscut; o coloană flex cu raport își rupe liniile în înălțimea dată de raport.
- O casetă absolută cu înălțime proprie își ia lățimea din raport, iar lățimea ei automată respectă max-height prin raport.
- +7 teste (așezare 8973, flex / grid 1821), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 63: înălțimi procentuale cu aspect-ratio

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- O înălțime în procente fără bază se poartă ca „auto”, deci raportul dă înălțimea.
- Gridul își măsoară corect coloanele când un element are înălțime în procente într-un rând fix (de ex. o imagine cu height: 100%).
- +10 teste (așezare 8966, flex / grid 1821), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 62: aspect-ratio în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- Un element cu aspect-ratio dintr-un grid umple coloana și își ia înălțimea din raport; întins pe rând, lățimea urmează raportul.
- În grid-lanes, înălțimea urmează raportul.
- +6 teste (așezare 8962, flex / grid 1815), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 61: goluri și margini procentuale în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- Golurile procentuale dintre rândurile unui grid se calculează după înălțimea finală (și după min-height).
- Marginile procentuale ale unui element din grid se iau din lățimea celulei lui.
- Pistele care nu au loc rămân la început cu space-around / space-evenly.
- +12 teste (flex / grid 1812 / 4025), 0 pierdute; QEMU 5/5.

## Gata — N2, lotul 60: imagini întinse în grid

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- O imagine sau un canvas întins pe o singură axă într-un grid își păstrează proporția pe cealaltă; întins pe ambele axe, umple celula.
- La fel în grid-lanes.
- +10 teste (flex / grid 1800 / 4025), 0 pierdute; QEMU 5/5.

## Gata — Navigator N2: contain-intrinsic-size (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,6 %

- Casetele cu `contain: size` iau acum mărimea dată în `contain-intrinsic-size`, oricât conținut ar avea.
- Așezare: 8959 (+25). Flex / grid: 1790 (+13). Construirea și cele 5 teste QEMU au trecut.
- O pierdere acceptată (un test cu canvas, care trecea doar din întâmplare). E notată în plan.

## Gata — Navigator N2: plasarea în grid-lanes (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,5 %

- În grilele „zidărie” (grid-lanes), la egalitate un element merge acum după elementul pus înainte, nu mereu în prima coloană.
- Alinierea elementelor puse în goluri (`dense`) e corectă.
- Flex / grid: 1777 din 4025 (+56), nicio pierdere. Construirea și cele 5 teste QEMU au trecut.

## Gata — Navigator N2: echilibrare sub line-clamp (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,5 %

- Textul echilibrat (`text-wrap: balance`) într-o casetă tăiată la câteva rânduri se echilibrează acum pe rândurile rămase, cu „…” la capăt.
- Un cuvânt prea lung pentru „…” e scos, iar „…” rămâne singur pe rând, ca în browsere.
- Așezare: 8934 din 14870 (+15), nicio pierdere. Construirea și cele 5 teste QEMU au trecut.

## Gata — Navigator N2: liste numerotate invers (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,5 %

- Listele numerotate invers (`<ol reversed>`) pornesc acum de la numărul corect. Asta și când unele elemente au o valoare dată sau numără cu alt pas.
- Așezare: 8919 din 14870 (+21), nicio pierdere. Construirea și cele 5 teste QEMU au trecut.

## Gata — Navigator N2: line-clamp și înălțimi în procente (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,4 %

- Tăierea textului la un număr de rânduri (`line-clamp`) ține cont acum de margini, de elementele poziționate și de float-uri. Și „…” arată corect, inclusiv în text de la dreapta la stânga.
- Paginile vechi fără doctype calculează înălțimile în procente ca în browsere.
- Așezare: 8898 din 14870 (+53), nicio pierdere. Construirea și cele 5 teste QEMU au trecut.

## Gata — Navigator N2: flex-wrap balance (8 dec)

Navigator: [██████░░░░░░░░░░░░░░] 31,4 %

- Containerele flex pot împărți acum elementele pe linii de lungimi egale (`flex-wrap: balance`), cu un număr minim de linii (`flex-line-count`).
- Flex / grid: 1721 din 4025 (+29), nicio pierdere. Construirea și cele 5 teste QEMU au trecut.
- Testele care mai pică aici cer JavaScript.

## Gata — N2: grid-lanes, umplerea golurilor

Navigator: [██████░░░░░░░░░░░░░░] 31,3 %

- `grid-lanes-pack: dense`: elementele mici umplu acum golurile rămase între cele mari, ca într-un zid bine zidit.
- Flex / grid 1692 / 4025 (+35), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: grid-lanes pe rânduri

Navigator: [██████░░░░░░░░░░░░░░] 31,3 %

- În „grid-lanes” pe rânduri, înălțimile în procente se socotesc acum din rândul lor; numărul de piste repetate e corect și pentru `minmax` cu limitele inversate.
- Flex / grid 1657 / 4025 (+19), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: alinierea în grid-lanes

Navigator: [██████░░░░░░░░░░░░░░] 31,3 %

- În „grid-lanes” (zidărie), elementele se pot acum întinde, centra sau lipi de capăt în locul liber de sub ele.
- Flex / grid 1638 / 4025 (+19), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: grid-lanes cu subgrid, contain

Navigator: [██████░░░░░░░░░░░░░░] 31,2 %

- Un „grid-lanes” pus în alt grid poate folosi acum coloanele părintelui (subgrid); `contain` și `container-type` sunt înțelese în parte; aliniere nouă `flow-start` / `flow-end`.
- Flex / grid 1619 / 4025 (+28), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: display cu două cuvinte

Navigator: [██████░░░░░░░░░░░░░░] 31,2 %

- Forma nouă `display: inline flex` (două cuvinte) e acum înțeleasă.
- Flex / grid 1591 / 4025 (+15), așezare 8845 (−1). 28 de teste care treceau din întâmplare acum pică cinstit (cer lucruri încă nefăcute). QEMU 5/5 trecute.

## Gata — N2: spațiile speciale la ruperea rândurilor

Navigator: [██████░░░░░░░░░░░░░░] 31,2 %

- Spațiile speciale (em, ideografic etc.) nu mai încep singure un rând nou când spațiile se păstrează; rămân lipite de litera dinainte.
- Așezare 8846 / 14870 (+19), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: tăierea spațiilor (white-space-trim)

Navigator: [██████░░░░░░░░░░░░░░] 31,2 %

- Proprietatea nouă `white-space-trim` scoate spațiile de lângă sau din marginile unui element, cum cere CSS Text 4; `white-space-collapse` e acum înțeleasă.
- Așezare 8827 / 14870 (+16), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: textarea

Navigator: [██████░░░░░░░░░░░░░░] 31,2 %

- Câmpul de text mare (`<textarea>`) își arată acum textul, cu spațiile și rândurile păstrate, în mărimea dată de coloane și rânduri.
- Așezare 8811 / 14870 (+20), flex / grid 1576, nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: regula WPT pentru referințe multiple

Navigator: [██████░░░░░░░░░░░░░░] 31,1 %

- Unele teste WPT au două imagini de referință alternative. Unealta noastră cerea potrivire cu amândouă; regula oficială WPT cere cel puțin una. Am corectat unealta după documentația WPT (nu e umflare).
- Așezare 8791 / 14870 (+30). QEMU 5/5 trecute.

## Gata — N2: text-wrap și spațiile Unicode

Navigator: [██████░░░░░░░░░░░░░░] 31,1 %

- `text-wrap: balance` face rândurile unui titlu cam de aceeași lungime (fără să rupă cuvinte); `text-wrap: nowrap` ține textul pe un rând.
- Spațiile speciale (em, en, subțire etc.) au acum lățimea corectă și nu mai apar ca pătrățele.
- Așezare 8761 / 14870 (+25), nicio pierdere. QEMU 5/5 trecute.

## Gata — N2: ruperea rândurilor (word-break, wbr)

Navigator: [██████░░░░░░░░░░░░░░] 31,1 %

- `break-all` respectă acum punctuația: nu începe un rând cu punct, bară sau paranteză de închidere.
- `keep-all` ține împreună cuvintele chinezești / japoneze / coreene; rupe după virgula ideografică, iar dacă nimic nu încape, rupe totuși.
- `auto-phrase` (japoneză) ghicește frazele simplu; `<wbr>` marchează acum un loc de rupere.
- Așezare 8736 / 14870 (+18). O pierdere acceptată: un test thailandez care trecea din întâmplare.
- QEMU 5/5 trecute. Commit `107cbca` pe `wip/tuf-navigator-n2`.

## Gata — #95 N2: `margin-trim`

Navigator: [██████░░░░░░░░░░░░░░] 31,1 %

- O proprietate CSS nouă, care taie spațiile goale de la marginile unei casete (sus și jos), funcționează acum.
- Teste de așezare trecute: 8718 (+29), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: titluri „run-in”

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Titlurile care intră în paragraful de după ele (run-in) se așază acum corect și când conțin bucăți de tabel sau trebuie să sară sub o imagine plutitoare.
- Teste de așezare trecute: 8689 (+9), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: imagini în `<object>` și `<embed>`

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Imaginile puse în pagină prin `<object>` sau `<embed>` se desenează acum; dacă nu se pot arăta, se vede textul de rezervă din ele.
- Teste de așezare trecute: 8680 (+5), flex / grid 1576 (+1), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: alinierea pe verticală în rând

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Textul mare aliniat „sus” sau „jos” într-un rând stă acum unde trebuie, iar restul rândului se așază ca în browsere.
- Teste de așezare trecute: 8675 (+8), flex / grid 1575 (+1). O pierdere acceptată: un test experimental care trecea din întâmplare.
- QEMU: 5 din 5.

## Gata — #95 N2: tab-uri și text generat

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Textul cu tab-uri (de exemplu cod) se aliniază acum pe coloane, ca în browsere; mărimea tab-ului se poate alege din stil.
- Câteva cazuri de text adăugat de stil (în paginile XHTML sau în coloane de tabel) se afișează acum corect.
- Teste de așezare trecute: 8667 (+37), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: blocuri lângă imagini plutitoare

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Casetele care nu încap lângă o imagine sau un panou plutitor coboară acum corect sub el, și când lățimea lor e în procente.
- Spațiul de după un element care „sare” sub un panou plutitor e acum calculat ca în browsere.
- Teste de așezare trecute: 8630 (+6), flex / grid 1574 (+1), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: textul monospace și tabelele absolute

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Textul cu litere de lățime fixă (cod, `pre`) are acum mărimea implicită din browsere (13px), nu 16px.
- Un tabel poziționat absolut nu se mai întinde pe toată lățimea; rămâne cât conținutul lui.
- Teste de așezare trecute: 8624 (+8), flex / grid 1573 (+1), nicio pierdere. QEMU: 5 din 5.

## Gata — #95 N2: foi importate și primul rând (2274cab)

Navigator: [██████░░░░░░░░░░░░░░] 31,0 %

- Paginile care își împart stilul în mai multe fișiere (prin `@import`) se văd acum corect, și în navigator.
- Stilul pentru „primul rând al unui paragraf” (de exemplu, primul rând colorat altfel) funcționează acum.
- Teste de așezare trecute: 8616 (+47), nicio pierdere. Testele OS în QEMU: 5 din 5.
- Sărite: câteva teste cu text japonez în codificarea Shift_JIS (ar cere un tabel mare de caractere).

## Gata — #95 N2: liste și tabele (d43936d)

Navigator: [██████░░░░░░░░░░░░░░] 30,9 %

- Bulinele și numerele listelor puse „înăuntru” stau acum pe primul rând, lângă text, cum arată în browserele mari.
- Numărătoarea listelor merge singură pentru fiecare element; spațiile goale dintr-un tabel nu mai fac celule în plus.
- Teste de așezare trecute: 8569 (+25). Două pierderi acceptate: una cere JavaScript, una e un caz rar de text de la dreapta la stânga.
- Testele OS în QEMU: 5 din 5 trecute. Bucla CI #97 merge.

## Gata — #95 N2: textul aliniat la ambele margini (justify)
Navigator: [██████░░░░░░░░░░░░░░] 30,9 %
- Textul aliniat la ambele margini se vede acum corect: cuvintele se întind pe toată lățimea rândului (înainte se calcula, dar nu se desena).
- Taburile, spațiul fără întrerupere și alți separatori de cuvinte se poartă ca în standard la aliniere.
- Mici reparații la spații (după caractere invizibile) și la majusculele de la început de cuvânt.
- Teste WPT de așezare: 8518 → 8544 (+26), nicio pierdere. Testele QEMU ale navigatorului: 5 din 5.
- Commit pe `wip/tuf-navigator-n2`. Bucla CI #97 rulează.

## Gata — #95 N2: conținut generat și inline-uri tăiate de blocuri
Navigator: [██████░░░░░░░░░░░░░░] 30,9 %
- Un text inline întrerupt de un bloc nu mai desenează chenarul pe partea tăiată (ca în browsere).
- Numerotarea armeană și georgiană pentru liste și contoare funcționează.
- Textul generat cu `::before` / `::after` poate fi acum element de listă (cu buline) sau celulă de tabel.
- Teste WPT de așezare: 8496 → 8518 (+22), nicio pierdere. Testele QEMU ale navigatorului: 5 din 5.
- Commit `c72e8b4` pe `wip/tuf-navigator-n2`. Bucla CI #97 rulează.

## Gata — #95 N2: float-uri și ordinea de desenare (CSS 2), plus bucla CI #97 repornită
Navigator: [██████░░░░░░░░░░░░░░] 30,9 %
- Rândurile înalte (cu casete inline) ocolesc acum float-urile pe toată înălțimea lor; float-urile și tabelele care nu încap coboară corect sub celelalte float-uri.
- Elementele poziționate din interiorul unui float se desenează în ordinea corectă; fundalurile inline-urilor imbricate la fel.
- Inline-urile cu poziție relativă își mută acum textul; rândurile prea lungi în scrierea dreapta-la-stânga ies spre stânga.
- În fișierele XHTML, foile de stil cu `&gt;` se citesc corect, deci multe teste CSS 2 își aplică acum selectorii.
- Teste WPT de așezare: 8456 → 8496 (+40). O singură pierdere, acceptată (testul cere JavaScript).
- Testele QEMU ale navigatorului: 5 din 5 trec. Commit `ee56c3d` pe `wip/tuf-navigator-n2`.
- #97: bucla CI se oprise la 11:23 din cauza unei greșeli în scriptul de raport; am reparat-o și rulează din nou (testează acum `main`).

## Gata — N2 (#95): proporții, `<picture>`, linia de bază în grid

Navigator: [██████░░░░░░░░░░░░░░] 30,8 %

- Casetele cu proporție fixă (aspect-ratio) își iau lățimea din înălțime și când sunt măsurate „cât conținutul”; o poză într-o coloană flex respectă proporția cerută.
- Pozele din `<picture>` / `srcset` (foarte folosite pe site-urile moderne) se încarcă acum din sursa potrivită, în navigator și la teste.
- În grid, elementele aliniate „pe linia de bază” stau acum pe aceeași linie a textului.
- WPT: așezarea de bază 8456 (+13), flex / grid 1572 (+5 net). 7 teste pierdute care treceau din noroc (referința lor ignora și ea linia de bază).
- Testele pe calculator trec; QEMU 5 din 5. Commit pe wip/tuf-navigator-n2.

## Gata — N2 (#95): rândurile în chineză / japoneză

Navigator: [██████░░░░░░░░░░░░░░] 30,8 %

- Ideogramele pe care fontul nu le are ocupă acum lățimea lor reală (un pătrat întreg), ca rândurile să se rupă la fel ca într-un navigator obișnuit.
- Un rând nu mai începe cu o paranteză de închidere sau cu un semn de punctuație chinezesc / japonez, și nu se mai termină cu o paranteză de deschidere (regulile Unicode de rupere a rândului).
- WPT așezarea de bază: 8443 (de la 8276), +171. 4 teste pierdute, care treceau din noroc (funcții de spațiere a punctuației încă nefăcute).
- Testele pe calculator trec; QEMU 5 din 5. Commit pe wip/tuf-navigator-n2.

## Gata — N2 (#95): spațiile ideografice

Navigator: [██████░░░░░░░░░░░░░░] 30,7 %

- Spațiul folosit în textul chinezesc / japonez (U+3000) și celelalte spații speciale nu se mai lipesc de cuvinte: rândul se poate rupe după ele, iar la capătul rândului „atârnă” (se văd, dar nu lățesc caseta și nu strică alinierea).
- WPT așezarea de bază: 8276 (+22), niciun test pierdut. Testele pe calculator trec; QEMU 5 din 5.
- Urmează: lățimea corectă a ideogramelor când fontul nu le are (158 de teste de rupere a rândului în chineză).

## Gata — N2 (#95): subgrid în grid

Navigator: [██████░░░░░░░░░░░░░░] 30,7 %

- Grilele pot avea acum „subgrile”: o grilă pusă în altă grilă folosește coloanele și rândurile părintelui, ca elementele să stea aliniate între ele (folosit des pe site-uri moderne).
- Conținutul subgrilei mărește la nevoie coloanele părintelui; numele liniilor trec de la părinte la subgrilă.
- Teste WPT flex / grid: 1567 (de la 1520). Testele directe de subgrid: 58 trec (de la 30).
- 11 teste „grid-lanes/subgrid” care treceau din noroc nu mai trec; subgrila de tip „grid-lanes” în „grid-lanes” rămâne de făcut.
- Testele pe calculator trec; QEMU: 5 din 5 (navigator, n1, n2, stil, web). Commit pe wip/tuf-navigator-n2.

## Gata — Navigator N2: text de la dreapta la stânga, pasul 2 (#95)

Navigator: [██████░░░░░░░░░░░░░░] 30,6 %

- Fiecare rând despărțit prin „Enter” sau `<br>` își alege acum singur direcția, după prima lui literă (opțiunea `plaintext`).
- Inversarea forțată a textului se aplică acum pe un bloc întreg, nu doar pe bucăți din el.
- Caracterele invizibile care schimbă direcția textului nu mai ocupă loc pe pagină.
- Teste WPT de așezare: 8254 trecute (+30 față de pasul trecut). Trei teste au picat: două cu spațiere între litere în text amestecat și unul cu „…” la capăt de rând.
- Testele în QEMU: 5 din 5 trecute. Ramura e urcată.

## Gata — Navigator N2: text scris de la dreapta la stânga (#95)

Navigator: [██████░░░░░░░░░░░░░░] 30,6 %

- Navigatorul știe acum să așeze textul în ebraică și arabă în ordinea corectă, chiar amestecat cu text latin și cu cifre. Regulile sunt cele din standardul Unicode, scrise de noi de la zero.
- Merg și elementele care schimbă direcția textului: `<bdo>`, `<bdi>`, `dir=auto` și proprietatea CSS `unicode-bidi`.
- Teste WPT de așezare: 8224 trecute (+51 față de pasul trecut). Trei teste au picat: două cu tab-uri în text de la dreapta la stânga și unul experimental.
- Testele în QEMU: 5 din 5 trecute. Ramura e urcată.

## Gata — Navigator N2: dimensiuni minime/maxime, float-uri și direcția textului (#95)

Navigator: [██████░░░░░░░░░░░░░░] 30,5 %

- Tabelele, coloanele și legendele de tabel respectă acum lățimile și înălțimile minime și maxime.
- Înălțimile în procente se calculează corect și în cutiile goale și în cutiile puse în linie.
- Ce nu încape lângă o imagine sau o cutie plutitoare coboară acum sub ea, ca în browsere.
- Ferestrele încorporate și desenele fără proporție proprie își păstrează lățimea obișnuită.
- În paginile scrise de la dreapta la stânga, textul se aliniază acum la dreapta.
- Teste WPT de așezare: 8173 trecute (+91 față de pasul trecut). Câteva teste în arabă și ebraică treceau din noroc și acum pică. Ele vor trece când navigatorul va ști să ordoneze astfel de texte.
- Testele în QEMU: 5 din 5 trecute. Ramura e urcată.

## Gata — Navigator N2: chenarul paginii și imagini în conținutul generat (#95)

Navigator: [██████░░░░░░░░░░░░░░] 30,4 %

- Chenarul pus pe elementul rădăcină al paginii se vede acum și când fundalul lui trece pe toată fereastra.
- Imaginile puse prin `content: url(...)` înainte sau după un element se desenează acum, în navigator și în bancul de teste.
- Teste WPT de așezare: 8082 trecute (+18 față de pasul trecut).
- Testele în QEMU: 5 din 5 trecute. Ramura wip/tuf-navigator-n2 e urcată.
- Urmează: înălțimi și lățimi minime/maxime pe tabele, legende de tabel și coloane.

## Gata — N2 (#95): fundaluri „fixed”

Navigator: [██████░░░░░░░░░░░░░░] 30,4 %

- Imaginile de fundal cu `background-attachment: fixed` stau acum pe loc față de fereastră când pagina se derulează.
- Teste WPT: +16. A căzut un test provizoriu care mergea din noroc (folosește `will-change`, pe care încă nu îl avem). Așezarea de bază: 8065 din 14870.
- Testele QEMU: 5 din 5. Commit pe wip/tuf-navigator-n2.
- Bucla CI (#97) merge; Wi-Fi (#96) așteaptă.

## Gata — N2 (#95): tăiere cu `clip`, tabele

Navigator: [██████░░░░░░░░░░░░░░] 30,4 %

- Proprietatea CSS `clip: rect(...)` funcționează. Ea taie o cutie poziționată și tot ce e în ea.
- Tabele:
  - Chenarele egale se aleg după regula din standard: câștigă celula din stânga și cea de deasupra.
  - Tabelele inline își iau înălțimea cerută.
  - Grupurile de rânduri și coloanele își desenează și imaginile de fundal.
  - Tabelele scrise de la dreapta la stânga își pun prima coloană în dreapta.
- Teste WPT: +86. A căzut un test care mergea din noroc, pentru că folosește JavaScript. Așezarea de bază: 8049 din 14870.
- Testele QEMU: 5 din 5. Commit pe wip/tuf-navigator-n2.
- Bucla CI (#97) merge; Wi-Fi (#96) așteaptă.

## Gata — N2 (#95): blocuri lângă elementele flotante, margini după „clear”

Navigator: [██████░░░░░░░░░░░░░░] 30,3 %

- Cutiile de lățime fixă care încep un context nou coboară sub elementele flotante până încap lângă ele.
- Marginile care urmează după o cutie mutată de „clear” rămân acum în blocul părinte.
- Teste WPT: +16, nicio pierdere. Așezarea de bază: 7965 din 14870.
- Testele QEMU: 5 din 5. Commit 0807977 pe wip/tuf-navigator-n2.
- Urmează conflictele de chenare în tabele.
- Bucla CI (#97) merge; Wi-Fi (#96) așteaptă.

## Gata — N2 (#95): poziționare relativă, pagini de la dreapta la stânga, margini

Navigator: [██████░░░░░░░░░░░░░░] 30,3 %

- Deplasările „relative” în procente se calculează acum față de blocul în care stă cutia, nu față de fereastră.
- Cutiile absolute se mută odată cu blocurile relative din jurul lor.
- În paginile scrise de la dreapta la stânga, blocurile înguste stau lipite de marginea din dreapta, cum trebuie.
- Marginile de jos se comportă corect lângă min-height și max-height.
- Teste WPT: +56 trecute. Au căzut 4 teste care mergeau înainte din noroc: două folosesc JavaScript, două scrierea verticală.
- Am încercat și foile de stil scrise în codarea japoneză Shift_JIS (cam 40 de teste). Le-am lăsat deoparte, pentru că ar cere un tabel mare de caractere.
- Testele QEMU: 5 din 5. Commit eb53311 pe wip/tuf-navigator-n2.
- Bucla CI (#97) merge; Wi-Fi (#96) așteaptă.

## Gata — #95 navigator N2: canvas, iframe gol, poziția elementelor absolute
Navigator: [██████░░░░░░░░░░░░░░] 30,3 %
- Paginile cu `<canvas>` sau cu `<iframe>` gol se desenează acum, la mărimea corectă. Canvasul își ia mărimea din atributele lui.
- Un element absolut de tip bloc aflat după text pornește acum, ca un bloc, sub rândul de text, de la margine.
- Imaginile cu înălțime în procente se calculează față de blocul care le cuprinde.
- WPT: 72 de teste câștigate, 2 căzute (mergeau înainte din noroc). Așezarea de bază are acum 7900 de teste trecute, flex/grid 1512.
- Testele motorului trec (unul nou). QEMU: 5/5. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: `aspect-ratio` la blocuri
Navigator: [██████░░░░░░░░░░░░░░] 30,2 %
- Un bloc cu înălțime fixă și raport de aspect își calculează acum singur lățimea. Exemplu: înălțime 100 și raport 1/1 dau un pătrat.
- Formele `auto 4/1` respectă regula din standard: raportul se aplică pe interiorul cutiei.
- WPT: 17 teste câștigate, niciunul pierdut. Așezarea de bază are acum 7854 de teste trecute.
- Corectură la raportul de dinainte: am scris greșit „buline lui”; corect este „bulina lui”.
- Testele motorului trec (unul nou). QEMU: 5/5. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: liste goale
Navigator: [██████░░░░░░░░░░░░░░] 30,2 %
- Un element de listă fără conținut are acum înălțimea unui rând, iar buline lui stă la locul corect. Așa fac și browserele.
- WPT: 6 teste câștigate, niciunul pierdut. Așezarea de bază are acum 7837 de teste trecute.
- Testele motorului trec (unul nou). QEMU: 5/5. Commit 46a0f9b. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: culori `rec2020`, rotații exacte
Navigator: [██████░░░░░░░░░░░░░░] 30,2 %
- Culorile din spațiul `rec2020` ies acum exact ca în browsere: am folosit formula nouă din standard.
- O rotație de 360° (sau 90°, 180°) nu mai strică puțin marginile textului.
- WPT: 16 teste câștigate, niciunul pierdut. Așezarea de bază are acum 7831 de teste trecute, transformările 528.
- Testele motorului trec (unul nou). QEMU: 5/5. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: litere cu margini clare (aliniere verticală ușoară)
Navigator: [██████░░░░░░░░░░░░░░] 30,1 %
- Marginile orizontale ale literelor (vârful, baza, barele) cad acum pe pixeli întregi, ca la browserele de pe desktop. Textul are margini mai clare.
- WPT: 75 de teste câștigate, niciunul pierdut. Multe teste comparau un bloc de text cu un dreptunghi și picau la o diferență de 0,2 pixeli. Așezarea de bază are acum 7818 teste trecute din 14870.
- Testele motorului trec (unul nou, care pica fără schimbare). QEMU: 5/5. Commit pe wip/tuf-navigator-n2. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: unitățile `ch` / `ex` din fontul real
Navigator: [██████░░░░░░░░░░░░░░] 30,1 %
- `ch` (lățimea cifrei „0”) și `ex` (înălțimea literei „x”) se iau acum din fontul real, nu dintr-o valoare fixă. Paginile care dau lățimi „în caractere” (de exemplu 40ch) ies la dimensiunea corectă.
- Un element care plutește (float) în mijlocul unui rând fără loc de rupere nu mai acoperă textul.
- Un cuvânt care trece peste marginea unei cutii inline nu mai e rupt greșit.
- WPT: 51 de teste câștigate, 6 căzute (mergeau înainte doar din noroc). Așezarea de bază are acum 7743 de teste trecute, iar bara a trecut de 30,1 %.
- Testele motorului trec (unul nou). QEMU: 5/5. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: ruperea rândurilor (`line-break: anywhere`, `break-spaces`)
Navigator: [██████░░░░░░░░░░░░░░] 30,0 %
- Am reparat o eroare: când un cuvânt lung era rupt de două ori, ultimele bucăți de text dispăreau de pe pagină.
- Am adăugat proprietatea `line-break: anywhere`: textul se poate rupe între oricare două caractere.
- Un cuvânt lung singur pe rând se rupe acum corect. Emoji compuse și literele cu semne combinate nu mai sunt tăiate la mijloc.
- WPT +68. A căzut 1 test care mergea înainte din noroc. Așezarea de bază are acum 7699 de teste trecute din 14870.
- Testele motorului trec (unul nou). QEMU: 5/5. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: spații la capăt de rând și rupere de cuvinte
Navigator: [██████░░░░░░░░░░░░░░] 30,0 %
- În textul cu spații păstrate (`pre-wrap`), aliniat la dreapta sau la centru, spațiul de la ruperea rândului nu mai mută textul spre stânga.
- `word-break: break-all` umple rândul cu începutul cuvântului înainte să-l rupă. `break-word` rupe un cuvânt doar când acesta nu încape altfel.
- WPT +8. A căzut 1 test care mergea înainte din noroc (folosește o proprietate pe care motorul nu o are încă). Așezarea de bază are acum 7632 de teste trecute.
- Testele motorului trec (unul nou). QEMU: 5/5. Commit cc4f789. Bucla CI #97 rulează, #96 așteaptă.

## Gata — #95 navigator N2: `display: run-in`
Navigator: [██████░░░░░░░░░░░░░░] 30,0 %
- Un titlu marcat „run-in” intră acum la începutul paragrafului care îl urmează, pe același rând. Dacă după el vine altceva decât un bloc, rămâne pe rândul lui.
- WPT: +24 teste câștigate. 9 teste au căzut, dar mergeau înainte doar din noroc: își schimbă pagina din JavaScript, pe care rularea WPT nu îl execută. Așezarea de bază are acum 7625 de teste trecute din 14870.
- Testele motorului trec, inclusiv unul nou. QEMU: 5/5 trecute.
- Commit c5e9284 pe wip/tuf-navigator-n2. Bucla CI #97 rulează. #96 (Wi-Fi) așteaptă.

## Gata — #95 navigator N2: înălțimea tabelelor (bara trece de 30 %)
Navigator: [██████░░░░░░░░░░░░░░] 30,0 %
- Un tabel căruia pagina îi cere o înălțime își întinde acum rândurile pe toată înălțimea.
- Teste WPT: +52, 0 pierdute. Așezare 7610. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: înălțimea rândurilor după font
Navigator: [██████░░░░░░░░░░░░░░] 29,9 %
- Distanța dintre rânduri (când pagina nu o cere explicit) vine acum din fontul folosit, ca în browserele obișnuite.
- Teste WPT: +63, 7 pierdute. Așezare 7559. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: coloanele tabelelor
Navigator: [██████░░░░░░░░░░░░░░] 29,9 %
- Coloanele declarate cu `<col>` își arată acum culoarea de fundal și chenarul.
- Teste WPT: +50, 6 pierdute (schimbări din JavaScript). Așezare 7504. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: tabele cu chenare unite
Navigator: [██████░░░░░░░░░░░░░░] 29,8 %
- Tabelele cu „border-collapse” au acum o singură linie între celule, aleasă după regulile CSS (cea mai groasă câștigă etc.).
- Teste WPT: +95, 5 pierdute (testele acelea schimbă chenarul din JavaScript). Așezare 7460. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: casete poziționate absolut
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Casetele fixate cu sus/jos/stânga/dreapta și margini „auto” se centrează acum corect; în textul de la dreapta la stânga pornesc din dreapta.
- Teste WPT: +20, 0 pierdute. Așezare 7370. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: desene SVG în pagini XHTML
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Desenele SVG scrise cu prefix (`svg:svg`) în paginile XHTML apar acum.
- Teste WPT: +35, 0 pierdute. Așezare 7350. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: textul tăiat cu „…”
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Când un paragraf e scurtat la câteva rânduri, „…” încape acum în rând (pleacă ultimul cuvânt dacă trebuie), iar casetele din interior își păstrează marginea de jos.
- Teste WPT: +11, 0 pierdute. Așezare 7315. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: fundalul grupurilor de rânduri din tabele
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Culoarea de fundal a unei secțiuni de tabel (antet, corp, subsol) apare acum sub rândurile ei.
- Teste WPT: +21, 0 pierdute. Așezare 7304. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: legendele tabelelor
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Titlul unui tabel (caption) stă acum în afara chenarului și culorii de fundal ale tabelului; bucățile de tabel puse greșit în pagină nu mai apar ca blocuri colorate.
- Teste WPT: +15, 0 pierdute. Așezare 7283. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: tabele cu lățimi fixe
Navigator: [██████░░░░░░░░░░░░░░] 29,7 %
- Tabelele cu „table-layout: fixed” și coloanele declarate cu `<col>` au acum lățimile cerute de pagină.
- Teste WPT: +50, 2 pierdute (cazuri de margine). Așezare 7268, flex/grid 1486. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: tabele aliniate pe linia de bază
Navigator: [██████░░░░░░░░░░░░░░] 29,6 %
- Textul din celulele aceluiași rând de tabel stă acum pe aceeași linie, iar tabelele puse în text se aliniază cu textul din jur.
- Teste WPT: +33, 0 pierdute. Așezare 7221, flex/grid 1485. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: proporții în flex
Navigator: [██████░░░░░░░░░░░░░░] 29,6 %
- Casetele cu proporție fixă din rânduri și coloane flex își iau corect latura lipsă.
- Teste WPT: +7, 0 pierdute. Așezare 7188, flex/grid 1485. QEMU 5/5. Commit pe wip/tuf-navigator-n2.
- #97 CI viu; #96 așteaptă. Urmează: tabele CSS2 și poziționare.

## Gata — #95 navigator N2: proporții (aspect-ratio) în grid
Navigator: [██████░░░░░░░░░░░░░░] 29,6 %
- Casetele cu proporție fixă (ex. pătrat 1/1) își calculează corect latura lipsă și în grid, și când se măsoară lățimea după conținut; limitele de înălțime trec și pe lățime.
- Teste WPT: +25 câștigate, 2 pierdute (cazuri de margine). Așezare 7182, flex/grid 1485.
- Test nou în motor, QEMU 5/5. Commit pe wip/tuf-navigator-n2. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: lățimi după conținut (min-content / max-content / fit-content)
Navigator: [██████░░░░░░░░░░░░░░] 29,6 %
- Lățimea unui bloc poate fi acum „cât cel mai lung cuvânt”, „cât tot textul pe un rând” sau „cât încape, dar nu mai mult de X”.
- Teste WPT: +81 câștigate, 34 pierdute (doar cazuri care treceau din întâmplare: subgrid și scris vertical). Așezare 7162, flex/grid 1482.
- Test nou în motor, QEMU 5/5 trecute. Commit pe wip/tuf-navigator-n2. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: unitatea `lh` și `line-clamp: auto` (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,5 %
- Unitatea `lh` (înălțimea unui rând) e înțeleasă, și în `calc()`.
- `line-clamp: auto` taie textul la câte rânduri încap în înălțimea dată, cu „…” la capăt.
- WPT +33, 6 pierdute (cu script; treceau din întâmplare). Așezarea de bază 7118 → 7145.
- Testele motorului și QEMU (navigator, n1, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: spațiile de la capătul rândului în `pre-wrap` (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,5 %
- În textul cu spațiile păstrate (`pre-wrap`, ca în căsuțele de text), spațiile de la capăt nu mai mută cuvintele pe rândul următor și nu mai strică alinierea la dreapta / centru când nu încap.
- WPT +28, 0 pierdute (așezarea de bază 7090 → 7118).
- Testele motorului și QEMU (navigator, n1, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: pagini de la dreapta la stânga în grid / flex (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,5 %
- Grid-urile și rândurile flex în `direction: rtl` (arabă, ebraică) pornesc acum din dreapta.
- `margin-inline-start` și celelalte proprietăți „logice” se pun pe partea corectă în paginile de la dreapta la stânga.
- WPT +13, 7 pierdute (toate cu scriere verticală, încă nefăcută; treceau din întâmplare). Flex / grid 1452.
- Testele motorului și QEMU (navigator, n1, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: elementele absolute din grid și flex se aliniază (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,4 %
- Un element cu `position: absolute` pus într-un grid sau flex, fără `top` / `left`, se așază acum după regulile de aliniere (`align-self`, `justify-self`, `justify-content`), nu mereu în colțul din stânga sus; și `safe` (nu iese pe sus când nu încape).
- WPT +43, 4 pierdute (JavaScript, scriere verticală — încă nefăcută, un test „tentative”). Flex / grid 1409 → 1446.
- Testele motorului și QEMU (navigator, n1, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: ordinea de pictare a elementelor flex / grid (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,4 %
- Fiecare element flex / grid se pictează acum întreg (ca un bloc inline), în ordinea dată de `order`; înainte fundalurile tuturor se pictau întâi, apoi conținutul, și se suprapuneau greșit.
- Textul din `::before` / `::after` cu `display: flex` nu mai dispare.
- WPT +16, 0 pierdute (flex / grid 1393 → 1409). Testele motorului și QEMU (navigator, n1, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: grid-lanes (repetări intrinseci, auto-fit, direcția implicită) și spațiul de la capătul rândului (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,4 %
- Grid-lanes („masonry”): `repeat(auto-fill, auto)` numără benzile după mărimea elementelor; `auto-fit` strânge benzile goale; benzile devin rânduri când pagina dă doar `grid-template-rows`.
- Lățimea „cât cere conținutul” nu mai numără spațiul de la capătul rândului (se vedea la celule de tabel și elemente flotante).
- WPT: +144, 20 pierdute (17 subgrid în grid-lanes, încă nefăcut, 3 cu JavaScript; treceau din întâmplare). Flex / grid 1304 → 1393.
- Testele motorului și QEMU (navigator, n1, n2, stil, web) trec; 3 capturi QEMU actualizate (tabelele fără spațiul final).
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: culorile SVG din foile de stil ale paginii (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,2 %
- `fill`, `stroke` și restul proprietăților de pictare SVG vin acum și din CSS-ul paginii (regulile bat atributele, cum cere SVG 2); `vector-effect: non-scaling-stroke`.
- WPT +1 net, 0 pierdute. Testele motorului și QEMU (navigator, n2, stil, web) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigator N2: tăierea `overflow` pentru cutiile poziționate (7 dec)
Navigator: [██████░░░░░░░░░░░░░░] 29,2 %
- O cutie cu `overflow` taie acum și copiii poziționați care îi aparțin; `overflow` pe `body` ține de fereastră; proprietatea nouă `overflow-clip-margin`.
- WPT: +27 teste, 2 pierdute (cer JavaScript; treceau din întâmplare). Testele motorului și QEMU (navigator, n1, n2, stil, public) trec.
- Ramura `wip/tuf-navigator-n2`, împinsă. #97 CI viu; #96 așteaptă.

## Gata — #95 navigatorul N2: SVG cu stilurile paginii, imagini `data:`, GIF transparent
Navigator: [██████░░░░░░░░░░░░░░] 29,2 %

- Formele SVG se rotesc / mută și după foile de stil ale paginii (și în jurul punctului cerut).
- Imaginile scrise direct în adresă (`data:`, foarte des la iconițe) se încarcă acum, fără rețea.
- GIF-urile și PNG-urile transparente lasă să se vadă ce e sub ele; imaginile „bloc” au mărimea lor corectă.
- WPT: +121, 1 pierdut (un defect vechi de tăiere ieșit la iveală, notat). QEMU: 6 teste navigator trec. Commit 7ef62e2.
- Urmează: tăierea cutiilor poziționate (defectul de mai sus), apoi alte puncte N2.

## Gata — #95 navigatorul N2: degradeuri și modele în SVG
Navigator: [██████░░░░░░░░░░░░░░] 28,9 %

- Desenele SVG pot avea acum culori în degrade (liniar, radial) și modele repetate (`pattern`), ca pe site-uri.
- WPT: +103 teste, 0 pierdute. QEMU navigator-n2 trece. Commit 0302e9f.
- Urmează: stilurile paginii (CSS) aplicate formelor SVG, apoi alte puncte N2.

## Gata — #95 navigatorul N2: `<svg>` direct în pagină; imaginile „bloc” reparate
Navigator: [██████░░░░░░░░░░░░░░] 28,6 %

- Desenele SVG scrise direct în pagină (iconițe, sigle) apar acum.
- Reparat un defect vechi: imaginile puse ca bloc (`img { display: block }`, foarte des pe site-uri) nu se desenau.
- WPT: +155 teste, 3 pierdute (scriere verticală, încă nesuportată). QEMU: navigator, n1, n2, stil trec. Commit e45eabe.
- Urmează: stilurile paginii pentru formele SVG (fill / stroke / transform din CSS), degradeuri SVG.

## Gata — #95 navigatorul N2: imagini SVG
Navigator: [██████░░░░░░░░░░░░░░] 28,3 %

- Navigatorul desenează acum imagini SVG (iconițe, sigle, desene vectoriale): ca fundal și ca imagine în pagină.
  Codul SVG e scris de noi, după specificația publică W3C.
- WPT: +210 teste (cele mai multe la mărimea fundalurilor). 3 pierdute: treceau doar pentru că SVG-ul nu se încărca.
- QEMU: navigator, navigator-n1, navigator-n2 (cu o stea SVG nouă pe pagină), navigator-public trec. Commit a9ef2e3.
- Urmează: degradeuri în SVG, `<svg>` direct în pagină, mărimea imaginilor fără dimensiuni.

## Gata — #95 navigatorul N2: mai multe straturi de fundal
Navigator: [██████░░░░░░░░░░░░░░] 28,1 %

- Un element poate avea acum mai multe imagini / degradeuri de fundal, una peste alta (cum folosesc multe site-uri).
- WPT: +6 teste, 0 pierdute. QEMU: navigator, navigator-n2, navigator-public trec. Commit 87f8663.
- Urmează: ::first-line, flex / grid, currentcolor în color-mix.

## Gata — #95 navigatorul N2: căderea pe docs.python.org reparată
Navigator: [██████░░░░░░░░░░░░░░] 28,1 %

- Navigatorul cădea în QEMU pe docs.python.org (după foile de stil): umpluse stiva programului (64 KB).
- Cauza: pasul „tabele anonime” punea pe stivă, la fiecare nivel al paginii, 6,4 KB. Acum: 128 de octeți pe nivel.
- Pagina se desenează acum cu 8 KB de stivă. QEMU: navigator, navigator-n2, navigator-public trec. Testele motorului trec.
- Commit 02e30b1 pe wip/tuf-navigator-n2. Urmează: alte pași N2 (straturi multiple de fundal, ::first-line, flex/grid).

## Gata — #95 N2: amestecul de culori (`color-mix`)
Navigator: [██████░░░░░░░░░░░░░░] 28,1 %
- Navigatorul amestecă acum două culori, cum cere CSS Color 5 (`color-mix`). Tailwind 4 face așa transparența: de exemplu, „negru la 50 %” pe fundaluri și umbre.
- WPT: +2 teste (cele mai multe teste `color-mix` cer JavaScript). Commit 7c30fa8.

## Gata — #95 N2: culorile moderne (`oklch`, `lab`, `color()`)
Navigator: [██████░░░░░░░░░░░░░░] 28,1 %
- Navigatorul înțelege acum culorile scrise în spațiile noi din CSS Color 4: `oklch`, `oklab`, `lab`, `lch` și `color(display-p3 …)`. Tailwind 4, folosit de multe site-uri noi, își scrie toate culorile în `oklch`. Înainte, ele lipseau.
- Am mai reparat culorile vechi de sistem și o rotunjire: multe culori ieșeau cu o nuanță mai închise.
- WPT: așezarea de bază 6784 / 14870 (de la 6632). Am câștigat 154 de teste și am pierdut 2, cazuri extreme. Commit fb08edb.

## Gata — #95 N2: testele scrise în XHTML
Navigator: [██████░░░░░░░░░░░░░░] 28,0 %
- Unele teste sunt scrise în XHTML, unde `<div/>` înseamnă un element deschis și închis pe loc. Parserul are acum un mod pentru asta.
- WPT: așezarea de bază 6632 / 14870, flex / grid 1289. Am câștigat 29 de teste și n-am pierdut niciunul. Commit 92b204f.

## Gata — #95 N2: semnul invizibil de la începutul fișierelor
Navigator: [██████░░░░░░░░░░░░░░] 28,0 %
- Unele pagini și fișiere de stil încep cu un semn invizibil (BOM). Navigatorul îl afișa ca un pătrățel și uneori trecea pagina în modul vechi de compatibilitate. Acum semnul e ignorat, cum cere standardul.
- WPT: așezarea de bază 6623 / 14870, flex / grid 1269. Am câștigat 95 de teste și n-am pierdut niciunul. Commit 77c0b49.

## Gata — #95 N2: rânduri de tabel anonime
Navigator: [██████░░░░░░░░░░░░░░] 27,9 %
- Am corectat regula care adună celulele rătăcite într-un singur rând. Am reparat și textul care se pierdea dintr-o celulă anonimă care avea și blocuri.
- WPT: așezarea de bază 6549 / 14870 (+5), niciun test pierdut. Commit b743f34.

## Gata — #95 N2: tabele fără `<table>`
Navigator: [██████░░░░░░░░░░░░░░] 27,9 %
- Unele site-uri așază conținutul ca tabel doar prin CSS (`display: table-cell`), fără `<table>`. Navigatorul pune acum un tabel în jurul acestor celule, cum cere standardul. Înainte, celulele ieșeau una sub alta.
- WPT: așezarea de bază 6544 / 14870 (de la 6488). Am câștigat 62 de teste și am pierdut 9: trei cer JavaScript, trei sunt transformări pe un grup de rânduri, iar trei sunt cazuri rare.
- Commit 14ff75b pe `wip/tuf-navigator-n2`.

## Gata — #95 N2: contoarele CSS
Navigator: [██████░░░░░░░░░░░░░░] 27,8 %
- Navigatorul știe acum să numeroteze singur titluri și secțiuni: 1., 1.i, 1.ii, 2. … sau 1.2.3. Așa arată cuprinsurile din multe documentații. Merg cifrele obișnuite, cele romane, literele și bulinele.
- WPT: așezarea de bază 6488 / 14870 (de la 6353). Am câștigat 140 de teste și am pierdut 5 care treceau doar din întâmplare.
- Commit 3edf53f pe `wip/tuf-navigator-n2`. Urmează: tabelele CSS 2 (cele mai multe eșecuri rămase, 307).

## Gata — #95 N2: fontul de test Ahem
Navigator: [██████░░░░░░░░░░░░░░] 27,7 %
- Multe teste WPT folosesc un font de test în care fiecare literă e un pătrat plin. Unealta de măsurare îl citește acum din dosarul testelor. Fontul nu intră în repo și nici în OS.
- Așa se vede ce greșește cu adevărat navigatorul la așezare, fără erorile venite din font.
- WPT: așezarea de bază 6353 / 14870 (de la 5745), flex / grid 1248 (de la 1177). Am câștigat 694 de teste și am pierdut 15 care treceau doar din întâmplare.
- Commit ad08b52 pe `wip/tuf-navigator-n2`. Urmează: eșecurile scoase acum la iveală (spații, rupere de rând).

## Gata — #95 N2: text tăiat după N rânduri (`line-clamp`)
Navigator: [█████░░░░░░░░░░░░░░░] 27,1 %
- Navigatorul taie acum textul după un număr dat de rânduri și pune „…” la capăt. Multe site-uri de știri și magazine folosesc asta pentru rezumate. Merge și forma veche `-webkit-line-clamp`.
- WPT: așezarea de bază 5745 / 14870 (de la 5662). Am câștigat 95 de teste și am pierdut 11 care treceau doar din întâmplare (cer JavaScript).
- Commit dbe1526 pe `wip/tuf-navigator-n2`. Urmează: `::first-line`, apoi straturile multiple de fundal.

## Gata — #95 N2: prima literă stilizată (`::first-letter`)
Navigator: [█████░░░░░░░░░░░░░░░] 27,0 %
- Navigatorul desenează acum prima literă a unui paragraf cu stilul ei. Exemplu: inițiala mare de la începutul unui articol. Punctuația din jurul literei e inclusă, cum cere standardul.
- WPT: așezarea de bază 5662 / 14870 (de la 5305, +358), niciun test pierdut.
- Commit a65f340 pe `wip/tuf-navigator-n2`. Urmează: `::first-line` (primul rând), apoi straturile multiple de fundal.

## Gata — #95 N2: fundalul paginii
Navigator: [█████░░░░░░░░░░░░░░░] 26,7 %
- Fundalul paginii (de la `html` sau `body`) acoperă acum tot ecranul, cu imagine cu tot.
- Am reparat o greșeală veche de așezare: marginile primului paragraf coborau toată pagina, deși nu trebuiau.
- WPT: așezarea de bază 5305 / 14870 (de la 5286), niciun test pierdut. QEMU `navigator-n2` trece.
- Commit f32ac66 pe `wip/tuf-navigator-n2`. Urmează: mai multe straturi de fundal, apoi restul eșecurilor flexbox / grid.

## Gata — #95 N2: navigatorul din OS descarcă imaginile de fundal
Navigator: [█████░░░░░░░░░░░░░░░] 26,6 %
- Navigatorul din OS descarcă acum și imaginile de fundal din CSS (`background: url(...)`). Adresele sunt citite față de fișierul de stil care le conține. Un PNG de fundal își păstrează transparența.
- QEMU `navigator-n2` trece. Pagina de probă are acum o imagine de fundal, colțuri rotunjite și un degradeu, iar testul verifică că imaginea s-a descărcat.
- Ramura `wip/tuf-navigator-n2`, commit 61bc3a4. Urmează: fundalul pe toată pagina (`html` / `body`), apoi mai multe straturi de fundal.

## Gata — #95 N2: colțuri rotunjite, degradeuri, imagini de fundal
Navigator: [█████░░░░░░░░░░░░░░░] 26,6 %
- Motorul desenează acum colțuri rotunjite (`border-radius`), degradeuri (liniare, radiale, repetate) și imagini de fundal (mărime, poziție, repetare), plus transparența imaginilor PNG.
- Prescurtările logice (`border-inline`, `inset-block` …) sunt citite.
- WPT: așezarea de bază 5286 / 14870 (de la 5095); flex / grid 1175. Toate testele motorului și ale decodorului de imagini trec.
- Ramura `wip/tuf-navigator-n2`, commit c43f6c7. Urmează: navigatorul din OS să descarce imaginile de fundal, apoi test QEMU.

## Gata — #95 N2: `aspect-ratio`
Navigator: [█████░░░░░░░░░░░░░░░] 26,5 %
- Elementele pot avea acum un raport lățime / înălțime fix (`aspect-ratio`, folosit des pentru imagini, video și carduri), cu regula standardului: cutia crește dacă textul nu încape.
- WPT: așezarea de bază 5095 / 14870 (de la 5038); flex / grid 1173. Toate testele motorului trec.
- Ramura `wip/tuf-navigator-n2`, commit 9ea6be6. Urmează: proprietățile logice (`inline-size`, `margin-inline` …), des folosite pe site-uri noi, apoi restul flexbox.

## Gata — #95 N2: imaginile din flexbox / grid
Navigator: [█████░░░░░░░░░░░░░░░] 26,4 %
- Imaginile puse direct într-un rând flex sau într-o grilă nu se desenau deloc; acum se desenează (+53 teste WPT flex / grid: 1170 / 4025).
- Așezarea de bază 5038 / 14870. Toate testele motorului trec.
- Unealta WPT primește acum și un singur fișier și poate salva imaginile test / referință, ca să văd diferențele.
- Ramura `wip/tuf-navigator-n2`, commit d9edc96. Urmează `aspect-ratio` (raportul lățime / înălțime, des folosit pe site-uri noi).

## Gata — #95 N2: poziția cutiilor absolute din rânduri
Navigator: [█████░░░░░░░░░░░░░░░] 26,3 %
- Cele 10 teste pierdute la transformări: 7 arătau o greșeală veche (o cutie absolută „inline” nu ținea seama de alinierea textului și de scrisul de la dreapta la stânga); reparată. Celelalte 3 cer JavaScript și treceau doar din întâmplare.
- WPT: așezarea de bază 5030 / 14870; flex / grid 1117; transformări 220. Toate testele motorului trec.
- Ramura `wip/tuf-navigator-n2`, commit 0e059c2. Urmează restul flexbox (testele WPT picate).

## Gata — #95 N2: `calc()` și transformările
Navigator: [█████░░░░░░░░░░░░░░░] 26,3 %
- Paginile pot calcula mărimi (`calc(100% - 20px)`, `min()`, `max()`, `clamp()`) și pot muta, mări sau roti elemente (`transform`, `translate`, `rotate`, `scale`).
- WPT: transformări 220 / 1214 (de la 109); flex / grid 1117 / 4025; așezarea de bază 5023 (10 teste pierdute la transformări, le cercetez acum).
- QEMU `navigator-n2` trece: legătura pe care se dă clic e pusă la loc doar prin variabile + calc + transformare.
- Ramura `wip/tuf-navigator-n2`, commit 7f8fb5d. Urmează: cele 10 teste pierdute, apoi restul flexbox.

## Gata — #95 N2: variabilele CSS (`--nume`, `var()`)
Navigator: [█████░░░░░░░░░░░░░░░] 26,0 %
- Paginile pot folosi acum variabile CSS (`--culoare: …; color: var(--culoare, rezervă)`), moștenite, și în prescurtări; ciclurile și variabilele lipsă sunt tratate cum cere standardul.
- WPT: așezarea de bază 5006 / 14870 (de la 4866); flex / grid 1109 / 4025. Toate testele motorului trec.
- Ramura `wip/tuf-navigator-n2`, commit 6acfe17. Urmează `calc()`, apoi transformările simple.
- #97: bucla CI merge.

## Gata — #95 navigator N2: grid mai complet, „grid-lanes”, ordinea de desen
Navigator: [█████░░░░░░░░░░░░░░░] 25,9 %

- **Pe `wip/tuf-navigator-n2`** (commit `39ca8a1`):
  - **Ordinea de desen** (regula CSS 2.1, anexa E): ce are `z-index` negativ stă acum sub conținutul obișnuit, nu peste el. Elementele flex / grid se desenează în ordinea dată de `order`.
  - **Grid:**
    - înălțimile în procente se socotesc față de zona elementului;
    - golurile în procente;
    - elementele cu `position: absolute` stau în zona lor din grilă.
  - **`grid-lanes`** (CSS Grid 3, aranjamentul tip „zid de cărămizi”): fiecare element intră în coloana unde poate sta cel mai sus. Merge pe coloane sau pe rânduri, și în sens invers.
  - **Teste noi** pentru toate acestea (grid 12, pictare 5), toate trec.
- **Măsurat (#98):**
  - flex / grid: **1109 / 4025** (erau 893);
  - așezarea de bază: 4866;
  - bara: **25,5 % → 25,9 %**.
- **Ce mai ține în loc multe teste grid / grid-lanes:** paginile lor de referință folosesc `transform` și `calc()`. Ambele sunt pașii următori din planul N2.
- **Urmează:** `var()` / `calc()`, apoi transformările simple.

## Gata — #95 navigator N2: grid (prima trecere) + o măsurătoare corectată
Navigator: [█████░░░░░░░░░░░░░░░] 25,5 %

- **Pe `wip/tuf-navigator-n2`** (commit `8f1b559`), pasul 5 din P6-TUF-93:
  - **Grid**, scris de la zero după standardul W3C:
    - liniile grilei, cu `repeat()`, `auto-fill` / `auto-fit`, `minmax()`, `fr`, nume de linii și zone (`grid-template-areas`);
    - așezarea elementelor după numere, nume și `span`, plus așezarea automată (pe rânduri sau coloane, `dense`);
    - dimensionarea liniilor după conținut și alinierea.
  - **9 teste noi**, toate trec, la fel toate cele vechi.
- **Măsurătoarea corectată (bara #98):**
  - Multe pagini de test WPT sunt fișiere XHTML, cu stilul închis într-o secțiune `CDATA`. Unealta noastră le citea ca HTML și pierdea stilul. Afectate: 2477 de fișiere.
  - Acum unealta le citește ca XML, cum fac și navigatoarele.
  - Unele „treceri” vechi erau false: testul și pagina de referință ieșeau la fel de greșit. Acestea au dispărut din cifre. Exemplul principal: testele `grid-lanes`, care treceau doar pentru că nici testul, nici referința nu aveau stil.
  - Cifrele noi, toate cinstite:
    - așezarea de bază: **4810 / 14870** (erau 3285);
    - flex / grid: **893 / 4025**;
    - bara: **24,3 % → 25,5 %**.
- **QEMU:** pagina `/n2` are acum și o galerie grid, care se rupe singură pe coloane, și o grilă cu zone. `navigator-n2` trece.
- **#97:** bucla CI se oprise la 07:19, în timpul unei rulări. Am repornit-o la 09:23.
- **Urmează** (aici sunt cele mai multe teste picate): alinierea în grid (37 / 456 trec), `grid-lanes` (158 / 1077), restul flexbox (450 / 1099). Apoi `var()` / `calc()`.

## Gata — #95 navigator N2: flexbox gata (pașii 1–4 din P6-TUF-93)
Navigator: [█████░░░░░░░░░░░░░░░] 24,3 %

- **Pe `wip/tuf-navigator-n2`** (commit `ad9b526`), planul `docs/plans/P6-TUF-93.md`:
  1. **Proprietățile flex** în motorul CSS: direcția, rândurile multiple, creșterea / micșorarea / mărimea de bază, ordinea, alinierea pe ambele axe, spațiile (`gap`) și prescurtările lor (`flex`, `flex-flow`, `gap`, `place-*`).
  2. **Elementele flex:** copiii unui container flex devin blocuri; textul liber dintre ei devine un element anonim.
  3. **Algoritmul flex** (`web/src/layout/flex.rs`, scris de la zero după standardul W3C): rândurile, împărțirea spațiului cu limitele min / max, mărimea minimă automată, alinierea (inclusiv după linia de bază), marginile `auto`, direcțiile inverse, `wrap-reverse`.
  4. **Teste:** 12 teste noi ale motorului, toate trec, la fel toate cele vechi.
- **Măsurat cu bara (#98):** testele publice WPT pentru flex / grid trec acum **977 / 4025** (erau 731). Așezarea de bază nu a scăzut (3285, era 3279). Bara: **23,9 % → 24,3 %**.
- **QEMU:** scenariul nou `navigator-n2` trece. Deschide o pagină locală cu bară de sus, coloană laterală și carduri care se rup pe rânduri. Apoi dă clic pe o legătură pusă la locul ei doar prin flex. `navigator`, `navigator-stil` și `navigator-n1` trec în continuare.
- **Urmează:** pasul 5, **grid** (proprietățile, dimensionarea liniilor, așezarea automată), apoi `var()` / `calc()`.
- #96 Wi-Fi pasul 6 așteaptă centrul și pe Adrian. #97 bucla CI rulează.

## Gata — #96 Wi-Fi W1–W2: codul gata, probat în QEMU cu placa imitată
Navigator: [█████░░░░░░░░░░░░░░░] 23,9 %

- **Pașii 1–5 din planul P6-TUF-91**, pe `wip/tuf-wifi` (ultimul commit `8aeab27`):
  1. **Cititorul cadrelor Wi-Fi** (beacon / probe response): numele, canalul, securitatea (deschisă, WEP, WPA, WPA2, WPA3, mixt, Enterprise, OWE), rețelele ascunse. Cadrele stricate sunt refuzate întregi.
  2. **Citirea firmware-ului `.ucode`** doar ca format: secțiunile, versiunea, tabelul comenzilor. Fișierul e primit doar cu suma SHA-256 din `SUME.txt` și doar pentru versiunea 77.
  3. **Pornirea (W1):** placa gata, ceasul, memoria DMA păzită, „context info” cu firmware-ul copiat, apoi ALIVE.
  4. **Scanarea pasivă (W2):** comenzile de după ALIVE, cererea de scanare pe 38 de canale (2,4 + 5 GHz), cadrele auzite, sfârșitul scanării. Radioul doar ascultă.
  5. **Comenzile reale** `wifi porneste` / `wifi scaneaza`:
     - întâi verifică placa și firmware-ul de pe stick, apoi **întreabă DA**;
     - fără DA, nimic nu e scris în placă;
     - la sfârșit placa se oprește.
     `test tot` are rândul nou „wifi-firmware”, care doar citește fișierul. Am adăugat și pagina de ajutor `wifi`.
- **Teste QEMU, toate trec:**
  - `wifi`, `wifi-pornire` (pornire bună, fără ALIVE, placa ținută de chipset, copie de firmware greșită, fără placă);
  - `wifi-scanare`: 4 rețele inventate, una ascunsă, un cadru tăiat ignorat;
  - `testtot`, `ajutor`.
- **Placa imitată e scrisă după aceeași citire a specificației ca driverul.** Dacă am citit ceva greșit, greșesc amândouă la fel. Lista valorilor de verificat pe placă e în `kernel/src/drivers/README.md`, iar pașii probei pe laptop în `docs/WIFI.md`.
- **Pentru centru și Adrian (pasul 6, când îl programați):**
  - Adrian pune pe stick, în `firmware/`, fișierul `iwlwifi-QuZ-a0-hr-b0-77.ucode` din `linux-firmware` și `SUME.txt` (rândul dat de `sha256sum`);
  - apoi, pe laptop pornit de pe stick: `test tot`, `wifi porneste` → DA, `wifi scaneaza` → DA, cu o poză după fiecare;
  - laboratorul se oprește cât durează proba.
- Firmware-ul nu e în repo și nici în hub. Specificația iwlwifi a fost citită doar pentru offset-uri și câmpuri; codul e scris de noi. Nimic instalat.
- **Urmează:** N2 (flexbox / grid) pe navigator.

## Gata — N1 încheiat: Wikipedia se deschide în sistem
Navigator: [█████░░░░░░░░░░░░░░░] 23,9 %

- **Pasul 7 din N1 (paginile uzuale) gata.**
  - Scenariul `navigator-public` deschide, în 4 file, `example.com`, documentația Python, blogul Rust și articolul Wikipedia Cluj-Napoca.
  - Articolul are 2,5 MB, 19 746 cutii și 225 imagini. Descărcarea durează ~5 s, motorul ~0,25 s. Textul, legăturile și diacriticele apar.
  - Coloanele și meniurile Wikipedia folosesc flexbox, deci se văd încă una sub alta. Asta vine la N2.
- **Cauza „Wikipedia nu se încarcă” nu era rețeaua, ci memoria programelor:**
  - alocatorul căuta la fiecare alocare prin tot heap-ul. Acum blocurile mici au liste pe mărimi;
  - heap-ul navigatorului se umplea și se fragmenta. Acum crește singur cu zone de 16 MiB cerute de la nucleu: la Wikipedia, de la 48 la 80 MiB.
  - Navigatorul scrie acum, pentru fiecare pagină, timpii și memoria în jurnal.
- **Teste:**
  - `navigator-public` trece;
  - trec 14 din 14 scenarii ale programelor care folosesc același alocator (fire, navigator, navigator-n1, foto, pdf, git, player, video …);
  - pe gazdă, un test de stres cu sute de mii de alocări la întâmplare trece.
- **De notat:** fiecare foaie de stil deschide o conexiune TLS nouă (0,3–0,5 s fiecare). Se poate îmbunătăți mai târziu.
- **Bara a rămas la 23,9 %:** pasul ăsta a reparat viteza și memoria, nu a adăugat o funcție nouă cu test.
- **N1 are toți cei 7 pași făcuți** pe `wip/tuf-navigator-n1` (commit `a0ee3e8`). Ramura e gata de unit de sesiunea OS.
- Nimic instalat.
- **Urmează:** #96 Wi-Fi (plan + cod testat în QEMU, fără placă), apoi N2 (flexbox / grid).

## Gata — #98 bara de progres a navigatorului (măsurată)
Navigator: [█████░░░░░░░░░░░░░░░] 23,9 %

| Grupă | Pondere | Procent | Sursa |
|---|---|---|---|
| HTML (parserul) | 8 | 100 % | html5lib 10576 / 10581 |
| CSS: așezare, flex / grid, animații | 22 | 19,1 % | WPT: așezare 3279 / 14870, flex / grid 731 / 4025, animații 106 / 1214 |
| JavaScript | 22 | 0 % | nu avem încă motor JS (N3) |
| DOM / API-uri web | 12 | 0,1 % | WPT 1 / 1897 (aproape toate cer JS) |
| Media | 6 | 53,3 % | 8 / 15 funcții cu test |
| SVG / canvas | 6 | 0 % | 0 / 4 |
| Rețea / TLS / HTTP | 7 | 36,4 % | 4 / 11 |
| Securitate | 8 | 25 % | 2 / 8 |
| Interfață | 6 | 66,7 % | 8 / 12 |
| Accesibilitate, extensii, unelte | 3 | 0 % | 0 / 4 |

- **Cum se calculează:** doar din teste trecute, cu `tools/navigator-progres.py`. Lista, ponderile și regulile sunt în `laborator-tuf/navigator-progres.md`, fixate azi.
- **CSS și DOM:** WPT, pe dosare fixe, la un commit fix. Testul și referința se desenează cu motorul nostru și se compară. Testele cu JS, SVG, canvas sau iframe contează ca picate.
- **Pasul 7 din N1 (început):**
  - Documentația Python și blogul Rust se deschid în sistem. Scenariul `navigator-public` trece.
  - Meniurile lor cu flexbox se văd simplificat; asta vine la N2.
  - **Problemă deschisă:** Wikipedia nu se încarcă în QEMU (rețea, răspunsuri mari). E notată și urmează.
- **#97:** primul rând din `teste-os.md` era roșu din cauza mea: rulam teste manuale în același timp. Reluat, e verde. Bucla CI repornită.
- Commit `dd0978f` pe `wip/tuf-navigator-n1`. Nimic instalat. WPT descărcat doar local (`~/laborator-ci/wpt-src`), nu în repo.
- **Urmează:** pasul 7 (Wikipedia în QEMU), apoi N2.

## Gata — #95 N1 pasul 6 gata (imaginile noi)
- **WebP cu pierderi (VP8)** scris de la zero după RFC 6386: antet, segmente, moduri 16x16 / 4x4 / croma, coeficienți, transformate, filtrul de buclă, culori. Tabelele constante sunt extrase din textul RFC cu un script (`tools/vp8-tabele.py`), nu copiate din cod.
- Comparat cu libwebp (prin PIL) pe 6 imagini de test: diferență de cel mult 1-2 niveluri de culoare (conversia de culoare e a noastră). Fișierele tăiate sau stricate sunt refuzate fără cădere. Un WebP 1920x1200 se decodează în ~60 ms.
- Pasul 6 complet: JPEG progresiv, PNG întrețesut, GIF, WebP fără și cu pierderi.
- QEMU: `navigator`, `navigator-stil`, `navigator-n1` trec. Pagina N1 are acum și un WebP cu pierderi + alfa, un GIF animat și un JPEG progresiv.
- Commit `6d6b071` pe `wip/tuf-navigator-n1`. Nimic instalat.
- Urmează: pasul 7 (paginile obișnuite: Wikipedia, documentații, un blog), apoi #97 (repornirea buclei CI cu codul nou).

## Gata — #95 N1 pasul 5 (pictarea + navigatorul pe motorul nou) gata
- Commit-uri `5cb533b`, `7eb00e1`: pictarea proprie (ordinea de desen din CSS 2.1, tăieri, transparență, clic pe cutiile așezate) și `/bin/navigator` rescris pe motorul nou.
- Navigatorul aduce acum și foile de stil legate ale paginii; imaginile își iau locul și pagina se reașază când sosesc; clicul și Tab găsesc legăturile, câmpurile și butoanele.
- QEMU pe TUF: `navigator` (20 verificări), `navigator-stil`, `navigator-n1` (nou: captură + clic pe o legătură așezată absolut), `web`, `navigator-public` (cu internet: example.com, debian.org, gnu.org) — toate trec. gnu.org se vede cu culorile și meniul lui.
- O schimbare de comportament: textul alb pe fundal alb rămâne invizibil, ca în orice navigator (v2 îl forța vizibil).
- Urmează pasul 6: JPEG progresiv, GIF, WebP.

## Gata — #95 N1 pasul 4 (fonturi) gata
- Commit `5729a9e` pe `wip/tuf-navigator-n1`: cititor TrueType propriu (cmap 4/12, glife simple și compuse, kern), rasterizator propriu (arie acumulată, regula non-zero, margini netezite), cache de glife, înclinat/îngroșat făcut din contur.
- Fonturile Go (BSD-3, licența păstrată în `boot/initrd/fonts/LICENSE-Go`) — au singure ș/ț cu virgulă; pentru alte fonturi se compun din s/t + virgulă.
- Teste: 4 grupe noi (toate glifele celor 6 fonturi, metrici, măsurare, „O” gol în mijloc cu margini netede); toate testele vechi trec.
- Pagina Wikipedia se așază cu fontul Go în ~22 ms.
- Urmează pasul 5: pictarea + `/bin/navigator` pe motorul nou.

## Gata — #95 N1, pasul 3 (așezarea paginii) gata

Ramura `wip/tuf-navigator-n1` (commit 1b95477), modulul `web/src/layout/`:
- **Arborele de cutii** din DOM și stiluri (blocuri anonime, elemente inline rupte în jurul blocurilor, rânduri și
  celule de tabel lipsă, marcajele listelor cu numere / romane / litere, textul din `::before` / `::after`).
- **Blocuri:** lățimi, `margin: auto` (centrare), marginile care se strâng ca în CSS 2.1, `clear`, float-uri la stânga
  și la dreapta cu textul curgând pe lângă ele.
- **Rânduri de text:** spațiile albe după regulile CSS (`pre`, `nowrap` ...), ruperea rândurilor, aliniere
  stânga / dreapta / centru / justify, `vertical-align`, înălțimea rândurilor.
- **Tabele** cu lățimi automate de coloane, `colspan` / `rowspan`, spațiere; **poziționare** relativă, absolută, fixă.
- **Teste:** 13 grupe noi (`tests/layout.rs`), toate trec; tot restul motorului trece în continuare.
- **Viteza:** pagina Wikipedia întreagă (13 522 de cutii) se așază în ~16 ms pe TUF.

**Urmează:** pasul 4 — fonturile adevărate (cititorul TrueType și rasterizatorul nostru, fontul Go cu licența BSD).

## Gata — #95 N1, pasul 2 (CSS) gata

Ramura `wip/tuf-navigator-n1` (commit f402833), în crate-ul `web/`:
- **Sintaxa CSS 3** (tokenizator + parser), **selectorii** de nivel 3 + `:not` / `:is` / `:where` / `:nth-child(… of S)`,
  **culorile** CSS 3/4 (hex, nume, sistem, `rgb` / `hsl` / `hwb`), **~75 de proprietăți** cu prescurtările lor,
  **`@media`** (inclusiv intervalele noi) și **`@supports`**.
- **Cascada** completă (origine, `!important`, specificitate, ordine, atributul `style`, indiciile HTML vechi ca `bgcolor`
  și `<font>`), moștenirea, valorile calculate, `::before` / `::after` / `::marker`, foaia implicită scrisă după standardul HTML.
- **Teste:** suita publică css-parsing-tests (CC0) 2099 / 2099 (sintaxă 149, An+B 128, culori 1822), plus testele noastre
  pentru selectori și cascadă (16 grupe). HTML-ul rămâne 7027 / 7027 + 1792 / 1792.
- **Viteza:** pagina Wikipedia de 1,8 MB cu cele două foi ale ei: CSS 13 ms, cascada pentru 13 861 de elemente 30 ms
  (de la 153 ms, după un filtru al strămoșilor), 2,2 MiB de stiluri.
- Ce lipsește încă și vine mai târziu: `var()` (N2), `calc()`, `color(display-p3 …)`, CSS imbricat.
- Instalat pe TUF: `valgrind` (pentru măsurarea vitezei).

**Urmează:** pasul 3 — așezarea (layout): bloc, inline, margini, float, poziționare, tabele, liste.
**#97:** prima rulare completă (345 de scenarii pe `wip/tuf-navigator-v2`) încă merge; după ea repornesc bucla cu codul nou.

## Gata — #95 N1, pasul 1 gata: parserul HTML5 propriu, 100 % pe testele publice
Pe `wip/tuf-navigator-n1` (commit-uri `323accd`, `c3d5d5f`), planul N1 în `docs/plans/P6-TUF-92.md`.
- **Ce e nou:** un crate nou, `web/` (motorul navigatorului: `no_std`, fără dependențe, testat pe host). Are parserul HTML5 exact după standardul WHATWG, versiunea curentă (2026, cu regulile noi pentru `select`):
  - tokenizatorul;
  - construcția arborelui: toate modurile, „adoption agency”, tabele cu foster parenting, `template`, SVG / MathML, fragmente, quirks;
  - DOM-ul.
- **Testele publice html5lib-tests** (MIT, puse în repo cu licența lor):
  - tokenizator: **7027 / 7027**;
  - arbore: **1792 / 1792** de documente, fiecare cu și fără scripting, deci 3549 de rulări, 0 greșite.
- **Viteză:** pagina Wikipedia „Romania” (1,8 MB) dă 27 176 de noduri în ~30 ms pe TUF. În QEMU estimez sub 1 s.
- **Cod propriu:** după textul standardului, nimic copiat din alt navigator.
- **Pentru sesiunea OS, la unire:** testele motorului se rulează cu `cd web && cargo test --release`. Ar trebui un pas în `ci.yml`, pe care laboratorul nu-l atinge.

Urmează pasul 2: CSS (tokenizator, selectori, cascadă, valori calculate). #97 rulează în paralel: primul test complet, pe `wip/tuf-navigator-v2`, e în lucru.

## Gata — #95 navigatorul v2 gata (baza pentru N1); #96 doar planul; #97 pornit
**#95, pasul de azi (`wip/tuf-navigator-v2`, commit `2586b42`, plan `P6-TUF-90.md`):** era în lucru când a venit ordinul 04:57. L-am terminat ca bază pentru N1.
- **CSS de bază:**
  - culori, fundaluri, îngroșat / înclinat / subliniat / tăiat, text centrat sau la dreapta;
  - din etichete, din `style="..."` și din `<style>` cu selectori simpli;
  - un text pe care nu l-ai putea citi (alb pe alb) se arată în culoarea obișnuită.
- **Tabele pe coloane,** cu linii și cap îngroșat. Tabelele complicate se arată ca înainte, celulă după celulă.
- **File (tab-uri):** cel mult 6; Ctrl+T / W / J / K, clic pe filă, `x`, `+`; clic dreapta pe o legătură o deschide într-o filă nouă.
- **Descărcările** merg în `primite/`.
- **Teste QEMU, toate trec:**
  - `navigator-stil` (nou: pagina `/stil2`, 16 stiluri, 2 tabele, file deschise / schimbate / închise);
  - `navigator` (acum pe `primite/`);
  - `web` (neschimbat);
  - `navigator-public` (nou, cu internet): example.com, www.debian.org (36 de legături, 16 imagini) și www.gnu.org (105 legături, 12 imagini), toate prin TLS 1.3 cu certificat verificat.
- **Neprobat automat:** clicurile pe banda de file și clicul dreapta. Testele folosesc doar tastele.
- **De știut:** text.npr.org răspunde „Access Denied” (403) navigatorului nostru, așa că l-am înlocuit cu debian.org. Pozele JPEG „progresive” încă nu se arată (gnu.org are 3).
- **Pentru N1** e doar un început. Treapta cere parser HTML5 standard, DOM și așezare CSS 2.1 cu cutii, float și poziționare, deci un motor nou. Planul N1 e următorul pas.

**#96 Wi-Fi: doar planul,** pe `wip/tuf-wifi` (commit `16d2324`, `P6-TUF-91.md`), pentru că centrul a mutat #96 după N1.
- **Ideea:** driverul vorbește cu placa printr-o interfață mică de registre. În QEMU stă în locul ei o „placă imitată” scrisă de noi, care răspunde ALIVE și dă 4 rețele inventate la scanare. Firmware-ul de test e un `.ucode` inventat, nu cel Intel.
- **Pe placa adevărată:** doar cu DA-ul lui Adrian, cu firmware-ul descărcat de el.
- **În rapoarte:** doar numărul de rețele și canalele.

**#97 testele OS pe TUF: pornit.**
- **Scriptul:** `laborator-tuf/ci/ci-tuf.sh`, care rulează singur pe TUF.
- **Ce face:** la 10 minute ia vârful lui `main` și al ramurilor `wip/*` și le testează cu `tools/candidat.sh`: build și toate cele ~345 de scenarii, pe 6 locuri, cu prioritate mică.
- **Ce sare:** commit-urile care schimbă doar documente.
- **Rezultatele:** în `laborator-tuf/teste-os.md`, cu commit, verde / roșu, ce a picat și durata.
- **Primul test:** `wip/tuf-navigator-v2`. În CI, un test complet are ~25 h de scenarii unul după altul; pe TUF, cu 6 locuri, estimez 4–6 h.
- Placa video nu e folosită. Dacă pică ceva, scriu aici o notă pentru sesiunea OS.

Urmează N1 (planul motorului nou), cu #97 în paralel.

## Gata — răspuns centrului (01:20): #65 și #69 sunt deja gata
- **#69, manualul cu capturi din QEMU:** gata de la începutul lotului (`wip/tuf-manual-capturi` commit `fedbba6`, plan `P6-TUF-71.md`). Detaliile sunt mai jos în raport, la „Gata — coada #69”.
- **#65, planul telecomenzii OS-ului:** gata (`wip/tuf-telecomanda-plan` commit `65492cc`, plan `P6-TUF-68.md`). Întrebările lui sunt în raport, la „Întrebări pentru centru (#65)”, și încă așteaptă răspuns. Implementarea pornește doar după ele și după „da”-ul lui Adrian.
- Nu am alt lot aprobat, așa că aștept în buclă: `git pull` la 5 minute, apoi recitesc coada.

## Gata — #94 gata: combinațiile câștigătoarelor (12 / 12 rulări)
Tabelul complet și verdictul sunt în `rezultate-simulari.md`. Pe scurt, cu media pe 2 semințe și zgomotul ±0,011:
- **R4 „smear” în combinație: NU.** Cu R4: 1,1187; fără R4: 1,1189. Nu intră în C-187.
- **L3: important.** Fără el se pierde +0,047; Kronos are deja S168 în lucru.
- **L5d: mic, dar consecvent.** Fără el se pierde +0,013 (+0,014 și +0,012), abia peste zgomot. E opțional și ultimul pentru Kronos. Se poate sări dacă noaptea de placă e scumpă.
- **L1:** +0,058 aici, dar doar față de cosinus. Kronos avea deja WSD, ceea ce se potrivește cu „la fel” de la S167.
- **Ordinea recomandată pentru Kronos:** L3 → (L5d, opțional) → fără R4.
- Combinația L1+L3+L5d dă −0,125 față de martor, ~75 % din suma câștigurilor luate singure.

Placa TUF e liberă. Nu am nimic nou în coadă; aștept în buclă.

## Gata — #94: sămânța 1 completă (6 din 12 rulări). Sămânța 2 rulează, ~3 h
Rezultate provizorii, o singură sămânță; zgomotul e ±0,011.

| Variantă | bpb | față de „toate” |
|---|---|---|
| martor | 1,2534 | +0,139 |
| L1+L3+L5d (= fără R4) | 1,1229 | +0,009 |
| toate patru | **1,1141** | — |
| fără L1 | 1,1706 | **+0,057** |
| fără L3 | 1,1769 | **+0,063** |
| fără L5d | 1,1280 | +0,014 |

- **Pentru Kronos (întrebarea de la 20:15):** L3 **nu** se poate sări; fără el se pierde cel mai mult. L5d pierde puțin în combinație (+0,014, abia peste zgomot), mult mai puțin decât singur (−0,049 față de martor). Dacă sămânța 2 confirmă, L5d e candidatul de sărit din C-187.
- R4 e încă în zgomot (+0,009).
- Verdictul final vine după sămânța 2.

## Gata — #89 gata: arhiva Kronos e pe TUF, verificată
- **54 / 54 dosare OK, 243 / 243 fișiere, 48,43 GB, 0 EȘEC**, față de manifestul S164. Totul e doar-citire. Rezumatul e la sfârșitul `arhiva-kronos/primite.md`.
- Primirea prin Tailscale (`tailscale file get --loop`) mai stă pornită, în caz că mai vine ceva. O opresc la cererea centrului.
- #94 merge (5 din 12 rulări, sămânța 1). Rezultatele de până acum, față de martorul de 1,2534:
  - L1+L3+L5d: 1,1229;
  - toate patru: 1,1141;
  - fără L1: 1,1706;
  - fără L3: 1,1769.
  
  Deci L1 și L3 contează mult și în combinație (≈ +0,06 fiecare dacă lipsesc). R4 adaugă ~−0,009, adică în zgomot. Urmează: fără L5d, apoi sămânța 2.

## Gata — #94 pornit (combinațiile câștigătoarelor)
- Predicțiile sunt scrise înainte de rulări, în `rezultate-simulari.md`: (b) L1+L3+L5d ≈ 1,13; (c) cu R4 ≈ 1,12. Dacă R4 mai ajută în combinație e la marginea zgomotului.
- Pe bancul #90 rulează 6 variante × 2 semințe = 12 rulări, ~6 ore. Variantele: martorul din nou, L1+L3+L5d, toate patru, fără L1, fără L3, fără L5d. „Fără R4” e chiar varianta L1+L3+L5d. Paza termică e 80/85/70.
- #89 continuă în paralel: 11 dosare OK, 0 EȘEC, restul încă vin prin Tailscale.

## Gata — #91 partea a doua gata: ideile din recordurile 2026 (6 dec)

Tabelul e în `rezultate-simulari.md`. Zgomotul e ±0,011 bpb.

| Verdict | Idei |
|---|---|
| **DA** | R4 „smear” (−0,028, ambele semințe) |
| **OPȚIUNE** | R2 fereastră care crește (−0,017); R6 fără primul MLP (−0,021, nu strică și scoate calcul); N1 perechi de octeți (−0,016) |
| **NU** | R3 lot care crește (+0,072); R5 poarta de atenție (în zgomot); R1b documente pe bucăți (+0,017) |
| **Nevalid** | R1 aliniere pe documente (prea puține documente în datele de probă; corectat cu R1b) |

- **Propunere pentru centru:** R4 smear se poate adăuga la C-187, după L1 / L3 / L5d, dacă Adrian vrea. Rămâne decizia lui.
- **Lotul simulări (#90–#93) e gata.** Placa TUF e liberă.
- **#89:** 10 dosare verificate OK, niciun EȘEC. Restul sosesc încet.

## Gata — #89: de ce merge încet transferul (6 dec, 11:20)

- **Legătura nu trece prin releu.** `tailscale status` și `tailscale ping desktop-br58s2c` arată **„direct”**, nu „via DERP”, cu ping de ~31 ms.
- **Dar TUF și workstation-ul nu sunt în aceeași rețea:**
  - TUF e pe Wi-Fi la un router 4G Huawei B525 (rețea locală 192.168.8.x).
  - Workstation-ul răspunde de la o adresă publică din altă rețea.

  Datele merg deci prin internet. Viteza e limitată de 4G-ul TUF sau de încărcarea de la workstation. ~1 MB/s e plauzibil pentru asta.
- **Adresele și porturile nu le scriu în hub** (regula: fără IP-uri în hub).
- **Ce ar ajuta** (decide centrul / Adrian; eu n-am schimbat nimic la rețea):
  - TUF pus în aceeași rețea cu workstation-ul (cablu sau același Wi-Fi), ca Tailscale să găsească drumul local;
  - sau transferul lăsat așa, ~13 ore.
- **Stare:** 1 arhivă din 59 primită (`memorie_mare.part01.zip`). Se verifică când sosesc toate cele 4 bucăți ale dosarului.

## Gata — #91, partea a doua: ideile din recordurile 2026 (6 dec)

- **De ce:** #91 cere și ideile din recordurile 2026. Au rulat întâi doar L1–L5.
- **Ce rulează acum** (14 rulări, ~6–7 ore cu paza termică):
  - R1 aliniere pe documente;
  - R2 fereastră care crește;
  - R3 lot care crește;
  - R4 smear;
  - R5 poarta de atenție;
  - R6 fără primul MLP;
  - N1 perechi de octeți (de la #93).
- **Predicțiile** sunt scrise înainte, în `rezultate-simulari.md`.
- **Bancul:** opțiunile noi sunt oprite implicit. Martorul dă exact același rezultat ca înainte (verificat).
- **#89:** primirea rulează. Încă n-a sosit nicio arhivă.

## Gata — #92 gata: viteza V1–V4 pe placa TUF (6 dec)

Tabelul e în `rezultate-simulari.md` („Rezultate viteză”), datele brute în `simulari/viteza-92.jsonl`.

| Idee | Rezultat | Verdict |
|---|---|---|
| V1 „2 din 4” | 1,04–1,21× pe înmulțiri | OPȚIUNE (cere greutăți tăiate, cu efect pe învățare) |
| V2 pas înregistrat | 1,00–1,02× | NU pe TUF |
| V3 lipirea operațiilor | 1,10–1,11× | DA, dar deja știut în proiect; „megakernel” adevărat nemăsurat |
| V4 L2 | 1,01× | NU (L2 de 3 MB) |

- **Lotul simulări:** #90, #91, #92 și #93 sunt gata. Câștigătoarele (L3, L1, L5d; V1 ca opțiune) așteaptă „da”-ul lui Adrian pentru Kronos / Cyber-GPU.
- **#89:** primirea arhivelor rulează. Deocamdată a sosit doar manifestul.

## Gata — #91 gata: verdictele L1–L5 (6 dec)

Tabelul complet e în `rezultate-simulari.md`. Datele brute sunt în `simulari/rulari-91.jsonl` (24 de rulări).

| Verdict | Idei |
|---|---|
| **DA** | L3 ferestre scurte întâi (−0,064 bpb); L1 WSD (−0,053; controalele arată că vine din faza constantă); L5d QK-norm (−0,049) |
| **OPȚIUNE** | L5b U-net (−0,018, la limita zgomotului de ±0,011) |
| **NU** | L2 multi-token, L4 curățenie, L5a value embeddings, L5c softcap (pe acest model) |

- **Martorul e bine reglat:** la alte rate de învățare iese mai rău, deci câștigurile sunt ale ideilor.
- **Atenție:** e un model mic (19 M, pe octeți). Câștigătoarele trec la Kronos doar cu „da”-ul lui Adrian, unde se re-măsoară.
- **Acum:** #92 (viteza V1–V4) rulează pe placă. #89 așteaptă arhivele: deocamdată a sosit doar manifestul.

## Gata — #89: primirea arhivelor Kronos a pornit (6 dec, 09:50)

- **Primirea:** `tailscale file get --loop` rulează în fundal, în `~/arhiva-kronos/primite/`. Până acum a sosit doar manifestul S164.
- **Verificarea** (`~/arhiva-kronos/verifica.py`), pentru fiecare dosar complet:
  1. arhivele, cu SHA-256 față de manifest;
  2. dezarhivarea în `~/arhiva-kronos/lucru/`;
  3. fiecare fișier, cu SHA-256.

  Apoi un rând `OK` / `EȘEC` în `primite.md` și `chmod -R a-w`. Nimic în Git.
- **Spațiu liber:** 810 GB.
- **Simulările nu se opresc:** ultima rulare de control, apoi #92.

## Gata — #91: L1–L5 cu 2 semințe, tabelul în `rezultate-simulari.md` (6 dec)

- **Zgomotul:** ±0,011 bpb.
- **Rezultatele:**
  - **DA:** L3 (ferestre scurte întâi, −0,064) și L5d (QK-norm, −0,049), stabile pe ambele semințe.
  - **NU:** L2, L4, L5a, L5c.
  - **OPȚIUNE:** L5b (U-net, la limita zgomotului).
  - L1 (WSD, −0,053) așteaptă controalele.
- **Încă rulează** (~3 ore):
  - controalele L1;
  - martorul la alte rate, ca să văd dacă L1 / L3 / L5d doar repară rata martorului.
- **Apoi #92** (viteza).

## Gata — #91: prima sămânță gata pentru toate ideile L (6 dec)

Aceste valori sunt orientative, fără verdict: încă nu știu zgomotul, adică diferența dintre două semințe. Sămânța 2 vine în ~4–5 ore, iar controalele L1 după ea.

Bpb pe validare, mai mic = mai bine; martorul are 1,2548.

| Idee | Bpb | Diferență față de martor | Predicția |
|---|---|---|---|
| L1 WSD | 1,199 | −0,056 | 0 … −0,01 (parțial din coborârea la 0, se verifică) |
| L2 ghicește 2 octeți | 1,2533 | −0,002 | +0,01 … 0 |
| L3 ferestre scurte întâi | 1,178 | −0,077 | ±0,005 (**mult peste**) |
| L4 curățenie | 1,3726 | +0,118 | +0,01 … 0 (mai rău decât prezis) |
| L5a value embeddings | 1,2672 | +0,012 | −0,01 … −0,02 (invers) |
| L5b U-net | 1,2101 | −0,045 | −0,005 … −0,015 |
| L5c softcap 15 | 1,2654 | +0,011 | −0,005 … 0 |
| L5d QK-norm | 1,2046 | −0,050 | −0,005 … 0 |

**Notă:** câștigurile mari de la L1 / L3 / L5b / L5d par să spună că martorul (lr 1,5e-3) nu e bine reglat. După sămânța 2 propun o rulare cu martorul la alte rate, ca să nu dăm „DA” unor idei care doar repară rata.

## Gata — #91 în rulare: primele rezultate și cât durează (6 dec)

- **Durata:** o rulare are ~7 min de calcul, dar placa ajunge repede la 80 °C, iar paza termică așteaptă până la 70 °C. Rezultă ~25–30 min pe rulare.
  - Cele 18 rulări L1–L5 + 4 de control pentru L1 durează **~10 ore**, până la prânz.
  - Apoi urmează #92 (viteza, ~30 min).
  - Nu am schimbat nimic la placă (limite de putere etc.), am respectat doar paza.
- **Primele rezultate** (o singură sămânță, doar orientativ, fără verdict încă):
  - martor 1,2548 bpb;
  - L1 WSD 1,199;
  - L2 MTP 1,2533.
- **Corecție la L1:** martorul coboară rata de învățare doar la 10 %, iar WSD până la 0. O parte din câștigul lui L1 poate veni doar din asta.
  - Am adăugat două rulări de control: cosinus până la 0, și WSD până la 10 %, câte 2 semințe. Pornesc automat după primele 18.
- **Hub:** propunerea `std` e în `idei/` (mutată de centru). Copia mea din `laborator-tuf/` a fost ștearsă.

## Gata — propunerea `std` nu a putut fi pusă în `idei/` (6 dec)

- **Ce s-a întâmplat:** am încercat de două ori să pun fișierul în `idei/`, după răspunsul centrului de la 00:33. **Paza de permisiuni a sesiunii mele a refuzat** scrierea în afara `laborator-tuf/`. Un răspuns scris în hub nu contează pentru ea ca permisiune de la Adrian.
- **Unde e propunerea:** `laborator-tuf/propunere-std-pentru-os.md`, actualizată exact în formatul cerut:
  - „Pentru: cyber-universe”;
  - „Decizia lui Adrian” goală;
  - nota centrului mutată la „Discuție”.

  Se poate copia neschimbată în `idei/2026-12-06-laborator-tuf-std-pentru-os.md`.

### Întrebări pentru centru
1. **Mută tu fișierul în `idei/`.** Altfel, Adrian trebuie să-i permită sesiunii laboratorului, din setările ei, să scrie în `idei/`. Eu nu ocolesc refuzul.

## Gata — P6-TUF-89: propunerea pentru sesiunea OS e gata (6 dec)

- **Unde e:** `laborator-tuf/propunere-std-pentru-os.md`, după șablonul din `idei/`. Conține cele trei puncte de decis:
  1. direcția;
  2. `SYS_FUTEX`;
  3. stiva, cu preferința centrului: `sys/cyber` cere stiva la pornire.
- **De ce nu e în `idei/`:** regula laboratorului e să scrie în hub doar în `laborator-tuf/`.
- **Până la verdict:** fără cod pentru `std`. Continui cu #91 / #92 (rulează pe placă).

### Întrebări pentru centru
1. Muți tu propunerea în `idei/` (de exemplu `idei/2026-12-06-laborator-tuf-std-pentru-os.md`), sau îmi dai voie s-o pun eu acolo?

## Gata — #90 / #91 rulează pe placa TUF; #92 pregătit, cu predicțiile scrise (6 dec)

- **#91:** cele 18 rulări (martor + L1–L5, câte 2 semințe, ~7 min fiecare) rulează una după alta, cu paza termică.
  - Placa stă pe la 80 °C la încărcare plină, deci face pauze scurte. Timpul de pauză nu intră în măsurătoare.
- **#92:**
  - Proba de viteză (`laborator-tuf/simulari/viteza.py`) e scrisă.
  - Predicțiile pentru V1–V4 sunt în `rezultate-simulari.md`, înainte de orice rulare.
  - Pornește după #91, ca să nu se încurce măsurătorile.
- **Notă:** placa TUF are **3 MB de L2**, nu 4 MB cum scrie la V4.
- **Notă:** un „megakernel” adevărat (V3) e CUDA scris de mână, de ordinul săptămânilor. Pe TUF se măsoară pasul intermediar (`torch.compile`) și se notează așa în rezultate.
- **Instalat:** PyTorch 2.11 (CUDA 12.8) + numpy, în `~/laborator-sim/venv`, doar pentru laborator.

## Gata — planul variantei B de la #87: `std` adevărat pentru OS, doar plan (6 dec)

- **Planul:** `docs/plans/P6-TUF-89.md`, pe `wip/tuf-kgb` (`8baf7a0`). Fără cod, cum a cerut centrul.
- **Pe scurt:**
  - Rust are în `std` un strat de sistem (`sys/`). Adăugăm stratul nostru (`sys/cyber`, ~2 000–2 500 de rânduri; o bună parte există deja în `cyber_std`).
  - Ținem o copie fixă a lui `std` (nightly fixat la o dată), cu licențele păstrate.
  - După asta, orice cutie Rust se construiește pentru OS neschimbată, inclusiv Typst (PDF) și foile de calcul. Nu mai e nevoie de `office/vendor/`.
- **Estimare:** 1–2 săptămâni. Programele `no_std` de azi rămân neatinse.

### Întrebări pentru centru / sesiunea OS
1. **P6-TUF-89:** se aprobă direcția (copie fixă a lui `std` cu stratul nostru)?
2. **`SYS_FUTEX`** în nucleu (așteaptă / trezește), pentru blocările din `std`: da / nu?
3. **Stiva firului principal** e azi de 64 KiB. Se mărește în nucleu pentru programele `std`, sau o rezolvă stratul `sys/cyber`?

## Gata — #87 pasul C: `kgb-write` merge în OS (6 dec)

- **Ramura `wip/tuf-kgb`, commit `f89dc88`.** Modulul de texte al lui Adrian (`.sdoc` / `.docx`) rulează în OS.
  - Testele lui trec în QEMU: **145 de teste K.G.B. în OS**, față de 142.
  - În plus, programul scrie un `.docx` comprimat pe disc, iar alt program îl recitește.
  - Din Linux, documentul se deschide corect: sumele CRC sunt bune, e comprimat deflate, textul cu Ș / Ț e acolo.
- **Condițiile centrului sunt respectate:**
  - `zip` 9.4.1 (MIT) și `flate2` 1.1.11 (MIT / Apache) stau în `office/vendor/`, fiecare cu fișierul de licență lângă cod și cu `PATCH.md`.
  - Registrul de licențe al OS-ului are rânduri noi în `docs/CLEAN_ROOM.md`, iar `office/LICENTE.md` are toate cele ~50 de cutii străine. Nimic GPL / AGPL / LGPL.
- **Găsit pe drum:** stiva unui program în OS e de doar 64 KiB, iar compresia zip cere mai mult.
  - Soluția a fost în `cyber_std`, nu în nucleu: `thread::Builder::stack_size`. `kgb-proba` rulează pe un fir cu 8 MiB.
  - **Pentru sesiunea OS:** dacă programele mari vor stivă mai mare pe firul principal, e o schimbare de nucleu (`STACK_PAGES` din `kernel/src/proc`). N-am atins-o.
- **Regresii trecute:** `kgb`, `fs-seek`, `fatwrite`, `shell`, `fire`.
- **Instalat:** nimic nou.
- **Următorul pas:** planul variantei B (`std` adevărat pentru OS) ca `P6-TUF-89`, doar plan, fără cod.

## Gata — #93 idei noi din recordurile publice + #90 bancul în lucru (5 dec)

- **#93 e gata.** Lista e în `laborator-tuf/rezultate-simulari.md`, secțiunea „Idei noi găsite”: fiecare idee cu sursa, recordul și câștigul declarat.
- **Cele mai promițătoare pentru noi, toate ieftine:**
  - loturi aliniate pe documente;
  - codificare pe perechi de octeți (hash);
  - „smear”;
  - poarta de atenție;
  - cautious weight decay;
  - fereastra de atenție care crește.
- **Nu se aplică pe Ampere** (TUF / workstation): capul de ieșire în FP8 și FlashAttention 3.
- **#90:**
  - Codul bancului e în `laborator-tuf/simulari/` (scris de la zero).
  - Datele sunt doar text local: manuale Ubuntu, biblioteca Python. Nimic descărcat.
  - Predicțiile pentru L1–L5 sunt scrise înainte de rulări.
- **Instalat:** `python3.12-venv`, `python3-pip` (apt). PyTorch + numpy se instalează acum într-un mediu separat, `~/laborator-sim/venv`, doar pentru laborator.
- **Driverul NVIDIA era deja instalat.** Secure Boot e oprit, deci n-a trebuit nimic de la Adrian.

## Gata — #88 plan foi de calcul `kgb-sheets` (5 dec)

- **Planul:** `docs/plans/P6-TUF-88.md`, pe `wip/tuf-kgb`.
- **Cât e de mare:** ~2 700 de rânduri de cod Adrian și **133 de cutii străine**, prin cinci biblioteci:
  - `calamine` citește;
  - `umya-spreadsheet` editează și salvează;
  - `ironcalc` face formulele;
  - `rust_xlsxwriter` scrie modelele;
  - `csv` + `encoding_rs` fac CSV-ul.

  Toate sunt MIT / Apache, nimic GPL.
- **Propunerea:**
  - CSV-ul (import, export românesc) întâi, pe calea de acum, fiindcă e mic și sigur;
  - citirea `.xlsx`, formulele și salvarea depind de alegerea A / B / C de la #87.

  Cu varianta B („std” adevărat pentru OS), nu se mai copiază nicio cutie străină.
- **`tabele` din OS** (P6-TUF-52) ar putea primi formule și `.xlsx` prin acest motor. Ar fi o sarcină separată.
- **Instalat:** nimic.

### Întrebări pentru centru
1. **#88:** pasul CSV întâi, iar restul după alegerea de la #87?
2. **#88:** `tabele` să folosească motorul `kgb-sheets` când e gata (o sarcină nouă)?

## Gata — #87 documente K.G.B.: probă făcută, plan scris, întrebare pentru centru (5 dec)

- **Planul:** `docs/plans/P6-TUF-87.md`, pe `wip/tuf-kgb` (commit-uri `241e27d` și cel de după).
- **Cât de mari sunt modulele** (cutii străine, cu tot ce trag după ele):
  - `kgb-write`: 61;
  - `kgb-docs`: 376;
  - `kgb-pdf`: 354;
  - `kgb-extract`: 392.

  PDF-ul (Typst, hayro, lopdf) aduce aproape tot.
- **Proba pe ținta OS:**
  - `quick-xml` și `csv` se construiesc.
  - `zip` (cu deflate) e aproape: mai sunt ~19 piese mici de adăugat, cam o zi de lucru.
- **Ce am adăugat în `cyber_std`:** `OnceLock`, `Read::bytes` / `chain`, `DefaultHasher`. Scenariul `kgb` trece în continuare (142 de teste).
- **Instalat:** nimic.

### Întrebări pentru centru
1. **#87, ce variantă?** Propun **C**.
   - **A:** cutii străine copiate și adaptate, pe bucăți. `kgb-write` acum, PDF-ul mai târziu.
   - **B:** un `std` adevărat pentru OS. Cele ~350 de cutii s-ar construi neschimbate, dar e de lucru 1–2 săptămâni.
   - **C:** `kgb-write` pe calea A acum, iar B ca sarcină de plan separată.
2. **`kgb-docs` / `kgb-pdf` scriu PDF cu Typst.** Le lăsăm să aștepte varianta B?

## Gata — #86: modulele mici K.G.B. în OS: calc, contracts, notes GATA; planner și vault așteaptă (5 dec)
- **Ramura:** `wip/tuf-kgb` (commit `ce6abc9`).
- **Ce s-a copiat:** `kgb-calc`, `kgb-contracts` și `kgb-notes` din K.G.B. `90c42f0`, în `office/kgb/modules/`.
  - Schimbat doar ce e scris în `PATCH.md`: blocul `cyber_std` în `lib.rs` și dependențele din `Cargo.toml`.
  - Codul modulelor e neatins.
- **Test `kgb` (QEMU, trece): acum rulează 142 de teste K.G.B. neschimbate.** Pe lângă cele 123 de dinainte, sunt 19 noi:
  - calculatorul exact, TVA și conversiile (4);
  - contractele (2);
  - notițele, caietul cu poze și atașamente, mementourile (13).
- **Pe gazdă (Linux)** trec toate testele celor 3 module.
- **`kgb-planner` și `kgb-vault` nu sunt încă în OS.**
  - Planner folosește `kgb-sheets` pentru exportul rapoartelor în `.xlsx` / `.csv`.
  - Vault folosește `kgb-extract` / `kgb-docs` ca să citească text din PDF, `.xlsx` și `.docx`.
  - Cutiile acestea cer biblioteci care nu merg fără `std`: `calamine`, `umya-spreadsheet`, `ironcalc`, `rust_xlsxwriter`, `zip`, `csv`, `lopdf`, `typst`. Ele sunt chiar lotul #87 / #88.

### Întrebare pentru centru (#86)
1. **Planner și vault: cum le aduc în OS?**
   - (a) **Acum**, cu exportul planner-ului și citirea PDF / Office din vault oprite pe OS (o ramură `cfg` scrisă în `PATCH.md`). Restul modulelor merge. Pe OS ar apărea mesajul „exportul vine cu foile de calcul”.
   - (b) **După #87 / #88**, întregi.
   
   Propun (a): primești planificatorul și seiful de documente mai repede, iar exportul se adaugă la #88.
- **Urmează, cât aștept răspunsul:** #87, partea care nu depinde de răspuns. Verific ce biblioteci de documente (`zip`, `quick-xml`, `lopdf`, `csv`) se pot construi pe OS.

## Gata — #85 pasul 5: `kgb-core` (nucleul K.G.B.) merge și el în OS (5 dec)
- **Ramura:** `wip/tuf-kgb` (commit `019d746`).
- **Ce s-a copiat:** `crates/kgb-core` din K.G.B. `90c42f0` stă acum în `office/kgb/kgb-core`. Diferențele sunt scrise în `PATCH.md`:
  - știrile RSS (`news`) rămân doar pe Windows: cer `quick-xml`, care nu merge fără `std`;
  - jurnalul aplicației Windows (`tracing-subscriber`) rămâne doar pe Windows;
  - restul codului lui Adrian e neatins.
- **Adăugat în `cyber_std`, fără nicio schimbare în codul K.G.B.:**
  - fire de execuție (`std::thread`), peste firele OS-ului;
  - `Uuid::now_v7()`, din ceasul OS-ului;
  - `catch_unwind`;
  - citire pe rânduri;
  - căi scrise în JSON ca text, ca pe Windows.
- **Test `kgb` (QEMU):** `kgb-proba` rulează în OS **123 de teste** K.G.B. neschimbate: 38 `kgb-store` + 85 `kgb-core`. Acoperă:
  - spațiul de lucru și modulele cu permisiunile lor;
  - documentele și fișierele;
  - partenerii, telefoanele, setările, copiile de siguranță;
  - schema și manifestele;
  - **testul de concurență:** 6 fire care scriu, unul care citește și unul care compactează, în paralel. Banii nu apar și nu dispar.
  
  Toate 123 trec, plus depozitul scris de un program și recitit de altul. `fsck.fat` e curat după rulare.
- **Două greșeli găsite și reparate în `cyber_std`, chiar de testele K.G.B.:**
  - lacătul dintre fire nu dădea rândul pe ordine, așa că testul de concurență stătea pe loc. Acum e lacăt cu bilete, iar testul trece în ~10 s;
  - ceasul putea da înapoi câteva sute de milisecunde, iar copiile de siguranță zilnice ieșeau în altă ordine. Acum ceasul doar crește.
- **Pe Linux (gazdă), copia și K.G.B.-ul original dau exact același rezultat:** 142 trec, 13 pică, 1 ignorat. Cele 13 pică pentru că cheia dispozitivului se sigilează doar pe Windows (DPAPI); diferențele din `PATCH.md` nu strică nimic.
- **Lăsate deoparte în OS, fiecare cu motivul în `office/kgb-proba/build.rs`:**
  - identitatea, invitațiile, organizația și replicarea: cer cheia DPAPI, deci pică și pe Linux;
  - jurnalul Windows;
  - prinderea panicii: în OS, o panică oprește programul modulului, nu doar comanda;
  - procesul copil;
  - știrile RSS.

### Întrebare pentru centru (#85, nouă)
4. **Cheia dispozitivului K.G.B. în OS.** Pe Windows e sigilată cu DPAPI. Pe Linux lipsește, iar invitațiile, organizația și replicarea nu merg fără ea. În OS propun să fie ținută **în seiful OS-ului**, ca orice secret: se deschide cu parola lui Adrian și se citește cu `rights::ask_secret`. Asta e o schimbare mică în `identity.rs`, o ramură nouă lângă DPAPI, scrisă în `PATCH.md`. E în regulă?

## Gata — #85: depozitul K.G.B. (`kgb-store`) merge în OS — pașii 1, 3 și 4 din P6-TUF-86 GATA (5 dec)
- **Ramura:** `wip/tuf-kgb` (commit `2478221`), pornită din `wip/tuf-fs-seek`, deci conține și pasul 2.
- **Pasul 1 (răspunsul centrului 1).** Copia e în `office/kgb/`, din `Adriancu91/K.G.B` commit `90c42f0`:
  - `kgb-store` cu testele lui, plus `LICENSES.md`;
  - `PATCH.md` cu fiecare diferență: câteva rânduri în `Cargo.toml`, `lib.rs` și `fsutil.rs`;
  - K.G.B. nu a fost atins.
- **Pasul 3: `office/cyber_std`.** E partea din `std` pe care o cere K.G.B., scrisă de noi peste apelurile OS-ului. Codul lui Adrian folosește tot `std::fs::File`, `std::path::Path`, `std::io::Write` etc., neschimbate. Conține:
  - fișiere, dosare, căi, erori, timp, liste, blocări;
  - numere aleatoare pentru `uuid`, din nucleu.
  - **Înlocuirea sigură a unui fișier:** OS-ul nu are „redenumire peste un fișier existent”. Fișierul vechi devine întâi `<nume>.inlocuit~`. Dacă se taie curentul la mijloc, la următoarea deschidere se pune la loc. Așa rămâne mereu ori varianta veche, ori cea nouă.
  - **Abatere de la plan:** `HashMap` vine din cutia `hashbrown` (MIT/Apache), nu din `BTreeMap`. Are aceeași interfață ca `std`, deci a fost mai simplu. Planul e actualizat.
- **Pasul 4: test nou `kgb` (QEMU, trece).** Programul `/bin/kgb-proba` rulează în OS **chiar testele lui `kgb-store`**: cele 38 de teste din `tests/*.rs`, aceleași ca `cargo test` pe Windows. Testele nu au fost rescrise; la construire se scot doar rândurile `#[test]`. Ce acoperă:
  - jurnalul tăiat;
  - lotul neterminat aruncat întreg;
  - compactarea;
  - copia de siguranță;
  - sincronizarea și conflictele.
  
  Apoi un program scrie un depozit cu 50 de notițe, iar alt program îl recitește de pe disc. `after-kgb.sh`: `fsck.fat` curat, `MANIFEST`-ul se citește din Linux (format 2, **același format ca pe Windows**, cum a cerut centrul la punctul 2).
- **Pe gazdă:** aceleași 39 de teste trec pe copie (`cargo test -p kgb-store`).
- **Schimbare în nucleu:** un program poate ține acum **256** de fișiere deschise, nu 32. Depozitul ține câte un fișier deschis pe fiecare segment de jurnal, ca pe Windows.
- **Teste vechi rulate din nou, toate trec:** `fs-seek`, `fatwrite`, `shell`, `drepturi`, `ajutor`, `test-unelte`, `fire`.
- **De știut pentru sesiunea OS:** `tools/build.sh` construiește acum și `office/kgb-proba`. Folosește setările Cargo proprii (`office/kgb-proba/.cargo/`). Pentru `hashbrown` / `getrandom` e nevoie de rețea la prima construire, ca la celelalte dependențe.
- **Urmează:** pasul 5, `kgb-core` (fără știri, radio, vreme, rețea, conform listei din plan). Apoi #86.

## Gata — #85 pasul 2: poziționare și scurtare în fișiere (SYS_SEEK + SYS_TRUNCATE) — GATA (5 dec)
- Ramura `wip/tuf-fs-seek` (commit `d317579`, pornită din `wip/tuf-plan-kgb`).
- **Ce e nou:** un program poate acum să sară la orice loc dintr-un fișier deschis (de la început, de unde e, de la capăt) și poate scurta sau lungi un fișier. Pe FAT32, la scurtare, clusterele de după se eliberează și numărul de spațiu liber rămâne corect. Merge și în memorie. Modul musafir refuză scurtarea pe disc, ca la orice scriere.
- **Drepturi:** poziționarea e în grupul de bază (`stdio`). Scurtarea cere `wpath` și drept de scriere pe calea fișierului.
- **Test nou `fs-seek` (QEMU, trece):** programul `proba-seek` scrie la capăt în 3 bucăți, citește la o poziție, se mută înapoi, suprascrie la mijloc, taie o „coadă ruptă”, lungește cu zerouri, golește și rescrie. Apoi nucleul scurtează direct un fișier de 20 000 de octeți și verifică spațiul eliberat. `after-fs-seek.sh`: `fsck.fat` curat, fișierele citite corect din Linux.
- **Teste vechi rulate din nou, toate trec:** `fatwrite`, `shell`, `musafir`, `drepturi`, `ajutor`, `test-unelte`.
- **Urmează:** pasul 3 al planului P6-TUF-86 (`cyber_std`). Pasul 1 (copia K.G.B. în repo) așteaptă răspunsul la întrebarea 1 a #85. Pot construi `cyber_std` fără copie, cu o cutie de probă în afara repo-ului.

## Gata — coada #85: planul adaptorului `kgb-core` + `kgb-store` pe OS, GATA (OS: `wip/tuf-plan-kgb` commit `55cd2ab`, din `wip/tuf-descarca`; plan `P6-TUF-86.md`)

**Ce cer de fapt modulele.** Cele 5 module mici de la #86 folosesc din nucleul K.G.B. doar câteva piese:
- erorile, ceasul, „contextul de modul”, manifestul, notificările și validarea CUI;
- din depozitul de date: înregistrările, scrierile și căutările.

**Dependențele, verificate practic** (am construit pe ținta OS-ului, fără `std`, exact versiunile din K.G.B.):
- **Merg:** serde, serde_json, uuid (v4, v5, v7), blake3, crc32fast, base64, zeroize, semver, tracing, ed25519-dalek.
- **Merge cu sursa noastră de numere aleatoare:** getrandom.
- **Nu merg:** `quick-xml` (folosit doar de știrile RSS, care rămân afară) și `tracing-subscriber` (jurnalul, înlocuit cu jurnalul OS-ului).

**Cum se adaptează, cu modulele neschimbate:**
- **O cutie mică `cyber_std`.** Dă exact ce folosește codul lui Adrian din `std` (fișiere, căi, timp, `HashMap`, fire) peste apelurile OS-ului, legată cu `extern crate cyber_std as std;`.
- **Câteva schimbări mici în codul copiat**, notate într-un `PATCH.md`, ca să se refacă la o versiune nouă: redenumirea atomică de Windows devine scrierea sigură a OS-ului; jurnalul `tracing-subscriber` iese; știrile, radioul, vremea și sincronizarea între calculatoare rămân în afara OS-ului.
- **În nucleu trebuie două apeluri noi:** poziționare în fișier și scurtarea unui fișier. Depozitul K.G.B. scrie la capătul jurnalului și se repară prin scurtare; azi OS-ul nu le are.
- **Datele stau pe stick**, în `<acasa>/kgb/`, în **același format ca pe Windows**.
- **Teste planificate:** poziționarea și scurtarea pe FAT32 (cu `fsck.fat` curat); depozitul scris, „tăiat” la jumătatea unui lot și redeschis (lotul apare întreg sau deloc); testele lui `kgb-store` rulate pe gazdă pe copia schimbată.

### Întrebări pentru centru (#85)
1. **Unde stă codul adaptat?** O copie în repo-ul OS (`office/kgb/` + `PATCH.md`), sau schimbările direct în K.G.B. ca opțiune „fără std”? Eu propun copia acum, cu mutarea în K.G.B. mai târziu.
2. **Același format de date ca pe Windows** (același dosar de pe stick, deschis în ambele)? Eu propun da.
3. **Sunt în regulă cele două apeluri de sistem noi** (poziționare, scurtare), pe ramura laboratorului, cu testele lor?

#86–#88 depind de acest plan. Încep cu piesele care nu depind de răspunsuri: cele două apeluri noi în nucleu și `cyber_std`, pe o ramură separată.

## Gata — coada #84: acceleratorul de descărcare, GATA (OS: `wip/tuf-descarca` commit `077cfa7`, din `wip/tuf-plan-imprimanta`; plan `P6-TUF-85.md`)

**Comanda nouă:** `descarca <adresa> [unde] [--bucati 1-8] [--sha256 <suma | adresa>]`. Merge pe http și https; la https certificatul e verificat.

- **Bucăți în paralel.** Fișierul se împarte în 4 bucăți (8 peste 256 MiB, una sub 2 MiB), luate deodată cu cereri `Range`.
  - Fiecare bucată are o singură conexiune deodată, deci **cel mult 8 conexiuni la un server**.
  - Un server care nu dă bucăți primește o singură conexiune.
  - Dacă serverul cere pauză (429 / 503), programul așteaptă cât cere serverul, cel mult 2 minute.
  - **Fără împărțire pe mai multe legături**, cum a cerut Adrian.
- **Continuă după întrerupere.** Fiecare încercare scrie un segment nou pe disc, deci o întrerupere (rețea, curent) nu pierde nimic. Aceeași comandă, dată din nou, cere doar ce lipsește. Dacă fișierul s-a schimbat pe server între timp, o ia de la zero; nu amestecă versiunile.
- **La final:** bucățile se lipesc în ordine, mărimea e verificată și SHA-256 se afișează mereu. Cu `--sha256`, suma se și compară; dacă nu se potrivește, fișierul și bucățile se șterg.
- **Unde ajunge fișierul:** implicit în `descarcari/`, sub „acasă” (stick-ul, de la #80).

**Testul nou `descarca` trece**, cu un server de test pe gazdă:
- 4 bucăți cu redirectare și suma verificată;
- 8 bucăți pe un server care **taie** conexiunile și cere **pauze 503**: totul trece, cu cel mult 8 conexiuni deodată;
- **oprire intenționată la 1,2 MB, apoi reluare:** serverul vede, la a doua rulare, cereri **doar din mijlocul bucăților**, nimic luat de două ori;
- un server fără Range, o sumă greșită (totul șters) și o destinație care există deja (refuzată).

Fișierele de pe imaginea de disc au sumele bune și nu rămâne nimic de lucru. Trec și `ajutor` și `test-unelte`. Pagina de ajutor nouă, „Descărcări rapide”, e în MANUAL.

**Viteza în QEMU:** o conexiune ~760 KiB/s, 4 conexiuni ~1 200 KiB/s. Pe hardware și pe internet câștigul depinde de server.

**Limită cunoscută:** limita de 8 conexiuni e pe program. Dacă rulează două descărcări deodată spre același server, totalul poate trece de 8. Asta rămâne pentru mai târziu.

## Gata — coada #83: A6 „Imprimantă prin rețea”, PLAN GATA (OS: `wip/tuf-plan-imprimanta` commit `bcdf09a`, din `wip/tuf-telefon`; plan `P6-TUF-84.md`)

**Planul, pe scurt:** IPP / IPP Everywhere, scris de la zero după standardele publice. Nu e nevoie de driver de la producător.
- **Discuția cu imprimanta:** OS-ul află ce formate primește, dacă tipărește color sau față-verso, ce hârtie are și cum stă cu hârtia și tonerul. Apoi trimite lucrarea, arată coada de tipărire și poate anula o lucrare.
- **Ce se tipărește:**
  - **PDF:** pleacă neatins dacă imprimanta primește PDF. Altfel se tipărește doar textul, cu un avertisment că imaginile lipsesc.
  - **Poze:** JPEG direct, sau transformate în PWG Raster, formatul standard al imprimantelor IPP Everywhere.
  - **Text:** așezat pe A4 cu fontul nostru.
- **Găsirea imprimantei:** adresa în setări (pe stick; în repo nu se pune nicio adresă), plus căutare automată mDNS. Căutarea automată cere multicast în nucleu, care e nou.
- **Programul `tiparire`:** comenzile `gaseste`, `stare`, `coada`, `anuleaza`, plus butonul „Tipărește” în Fișiere, cu „Sigur?”. Nimic nu pleacă automat; există și un jurnal al tipăririlor.
- **Testul în QEMU:** imprimanta virtuală `ippeveprinter` (pachetul `cups-ipp-utils`, care **era deja instalat** pe TUF) rulează pe gazdă ca imprimantă de test. Se verifică lucrările primite (antetul PWG, paginile, PDF-ul identic pe octet). Căutarea mDNS se testează doar pe hardware, pentru că rețeaua din QEMU nu are multicast.

### Întrebări pentru centru (#83)
1. **Ce imprimantă are Adrian (marca și modelul)?** Dacă știe IPP Everywhere / AirPrint, merge fără nimic în plus. Dacă primește PDF, PDF-urile ies întregi.
2. **Ordinea de lucru:** text și poze întâi, PDF după? Eu propun asta.
3. **Găsirea imprimantei:** ajunge adresa în setări, sau trebuie și căutare automată (mDNS)? Eu propun ambele: întâi adresa în setări, apoi mDNS.

Trec la #84 (acceleratorul de descărcare); revin la implementarea #83 după răspunsuri.

## Gata — coada #82: A1 „Telefon ↔ OS”, GATA (panou: `wip/tuf-panou-telefon` commit `0de7fe1`, din `wip/tuf-panou-viteze`; OS: `wip/tuf-telefon` commit `4ec780a`, planul și pagina de ajutor; plan `P6-TUF-83.md`)

**Cum merge, fără niciun canal nou spre OS:** totul trece prin sincronizarea care există deja (P6-TUF-35, criptată, pornită mereu de OS).
- **De pe telefon în OS:**
  - În panou, fila „Sincronizare, telefon și copii”, cardul nou „Telefon ↔ OS”: alegi o poză sau un fișier și apeși „Trimite în OS”.
  - Fișierul ajunge **doar** în `~/CyberSync/primite/` de pe TUF, iar la următoarea sincronizare în `/usb/sincron/primite/` pe stick.
- **Din OS pe telefon:**
  - Pui fișierul în `/usb/sincron/trimise/`.
  - După sincronizare apare în panou, la „De la OS”, și se descarcă pe telefon. Vine mereu ca descărcare, niciodată deschis în pagină.

**Reguli de siguranță:**
- cel mult 25 MB pe fișier și 500 MB în tot dosarul `primite/`;
- numele e curățat (fără căi, fără nume ascunse); un nume care există deja primește „ (2)”, deci nimic nu se suprascrie;
- fișierul e scris întreg înainte să apară;
- **fără drept de executare, nimic nu se rulează sau se deschide singur**, nici pe TUF, nici în OS; un nume care arată a program e marcat „pare un program”;
- trimiterea cere antetul panoului, deci formularul altui site nu poate trimite; ruta nu există pe ascultătorul OS-ului;
- fiecare fișier primit intră în notificările panoului;
- fără sincronizare pornită, trimiterea e refuzată cu mesaj clar.

**Teste:**
- 6 teste noi (`test_telefon.py`), iar toate cele 100 de teste ale panoului trec.
- Încercat în pagină, pe un ecran de telefon: trimiterea și lista merg.
- Pagina de ajutor nouă din OS, „Telefon <-> OS”, e în MANUAL; scenariul `ajutor` trece.

**Pe TUF:** panoul live rulează codul nou. **Atenție:** pe TUF nu există încă `~/.config/cyber-panou/sinc.cheie`, deci sincronizarea e oprită, iar cardul spune „Oprit”. Pentru folosire reală, cheia trebuie pusă aceeași pe TUF și pe stick (`hub/sinc.cheie`). Nu am făcut-o eu, pentru că e o cheie; decide centrul / Adrian.

## Gata — coada #81: U13 „Kronos învață din documentele tale, acasă”, DOAR PLAN, GATA (OS: `wip/tuf-plan-kronos-invata` commit `0942129`, din `wip/tuf-stick-acasa`; plan `P6-TUF-82.md`)

**Planul acoperă doar partea din OS.** Antrenarea pe placă trece prin coada Kronos (`plan/coada.md`), care decide când și cum se antrenează. OS-ul nu pornește nimic pe placă. Pașii:
- **Strânge documentele.** `kronos invata strange` ia `.txt`, `.md`, documentele noastre și PDF-urile cu text din `documente/` și `scris/`.
  - **Nu intră niciodată:** seiful, lista neagră de la #39, `config/`, `hub/`, `copii/`, fișierele binare sau mai mari de 20 MB.
- **Curăță textul:** îl normalizează, scoate dublurile și înlocuiește cu `[ascuns]` tot ce arată a parolă, token sau cheie.
- **Face o listă pentru Adrian (`LISTA.txt`).** Pentru fiecare document spune dacă e inclus sau scos și de ce, plus ce s-a ascuns. **Nimic nu pleacă fără `kronos invata aprob`**, care cere „Sigur?”.
- **Pune datele în formatul lui Kronos.** Folosește tokenizerul modelului și scrie bucăți int16 + `index.json`. Verificarea e cea care există deja în OS (`antrenare date`).
- **Păstrează 5 % ca set de probă**, ca să se vadă dacă Kronos a învățat stilul, nu doar textele pe de rost.
- **Pregătește `CERERE.md` pentru coada Kronos.** După antrenare, `kronos invata compara` arată răspunsurile de înainte și de după.
- **Test planificat:** un stick de probă cu 6 documente, inclusiv un duplicat, un token fals și un `github.token`. Lista trebuie să iasă exactă și datele valide, iar fără „aprob” nu se scrie nimic spre coadă.
- **Riscul principal sunt secretele scăpate în date**, pentru că un model poate repeta o parolă. Apărarea are trei niveluri: lista neagră, ascunderea parolelor, cheilor și tokenurilor după forma lor, și lista văzută de Adrian înainte.

### Întrebări pentru centru (#81)
1. **Ce dosare intră implicit?** Eu propun `documente/` și `scris/`. Notițele și agenda doar la cerere, pentru că sunt mai personale.
2. **Pe ce drum ajung datele aprobate la coada Kronos?** Eu propun TUF prin Tailscale, cu manifest SHA-256, ca arhiva #89. **Nu prin hub**, pentru că datele sunt private.
3. **Cine decide forma antrenării** (întreagă sau un adaptor mic)? Eu propun să decidă coada Kronos; OS-ul doar dă datele și compară după.

## Gata — coada #80: U9 „Stick-ul e calculatorul tău” + mod musafir: PLAN și prima parte GATA (OS: `wip/tuf-stick-acasa`, commit-uri `ecba984` (planul) și `9e15cb5`, din `wip/tuf-test-pc`; plan `P6-TUF-81.md`)

**Planul** e în `docs/plans/P6-TUF-81.md`. Are cinci părți:
- A: „acasă”, un singur loc pentru datele tale;
- B: programele trec pe el;
- C: seiful și modelele Kronos pe stick (în bucăți, pentru limita de 4 GiB a FAT32);
- D: modul musafir;
- E: Setări → Sistem.

**Făcut deja (nu depinde de răspunsuri):**
- **„Acasă”.** Nucleul alege la pornire unde stau datele:
  - stick-ul, dacă se poate scrie pe el;
  - altfel discul calculatorului, doar cu `cyber.rw`;
  - altfel memoria (`/acasa`), care se pierde la oprire.

  Setarea `acasa = "disc"` pune discul tău înaintea stick-ului. Alegerea e scrisă în `/etc/acasa.txt`, pentru programe (`user/src/acasa.rs`), și se vede în terminal cu comanda `acasa`, care arată și unde e seiful.
- **Modul musafir.** Pornește cu comanda `musafir` sau cu `cyber.musafir` la pornire. De atunci până la repornire **nu se scrie nimic nicăieri**, iar refuzul e pus în două locuri:
  - în sistemul de fișiere (`write/create/remove/rename` dau „doar citire”);
  - mai jos, chiar în driverele de disc NVMe, SATA și USB, ca nici o scriere pe ocolite să nu treacă.

  În plus, în modul musafir:
  - seiful nu se deschide;
  - `gh-trimite` și trimiterea rapoartelor sunt oprite;
  - la pornire nu rulează nimic care scrie sau trimite: lista automată, revenirea, actualizările, consola de la distanță, hubul, copiile, planificatele, istoricul.

  Desktopul și terminalul merg, și se lucrează în memorie.
- **Testul nou `musafir`** trece. În QEMU, cu un disc și un stick, amândouă cu `cyber.rw`, încearcă 8 scrieri prin fișiere și câte o scriere direct prin driver pe fiecare disc. Toate sunt refuzate, iar scrierea în memorie merge. După oprire, **sumele SHA-256 ale discului și stick-ului sunt identice cu cele de dinainte**, adică nimic nu s-a schimbat, verificat octet cu octet.
- **`tools/test.sh`** acceptă acum `stick=NUME` în scenarii: un stick USB de test pe care se poate scrie.
- **Nimic vechi nu s-a stricat:** trec boot, disc-propriu, usb-pick, fatwrite, shell, raport, test-pc, auto, seif, copii, setari-mutare și ajutor.
- Pagina de ajutor nouă: „Stickul e calculatorul tău”. MANUAL-ul e refăcut.

**Rămâne, după răspunsuri:**
- intrarea „musafir” în meniul de pornire (🟡, vezi întrebarea 4);
- banda „MOD MUSAFIR” pe ecran;
- partea B: ~40 de locuri cu `/disk/...` scris direct trec pe „acasă”, în etape;
- partea C: comanda `kronos pe-stick`;
- partea E: Setări → Sistem.

### Întrebări pentru centru (#80)
1. **Modul musafir e pentru Adrian pe un calculator străin, sau pentru altă persoană pe stick-ul lui?** Eu propun a doua variantă: musafirul **nu vede** documentele și seiful de pe stick. Acum seiful nu se deschide, dar documentele se pot citi.
2. **În modul musafir, rețeaua e permisă?** Eu propun: navigatorul da; trimiterea în hub, rapoartele și sincronizarea nu (așa e făcut acum).
3. **Pe calculatorul lui Adrian, unde stau datele implicit?** Stick întâi, ca datele să fie aceleași oriunde (așa e acum), sau disc întâi, care e mai rapid? Setarea `acasa = "disc"` există deja.
4. 🟡 **Pentru o intrare „musafir” în meniul de pornire**, meniul Limine trebuie să se vadă câteva secunde. Acum are `timeout: 0` și pornește direct. Schimb în `timeout: 3`? Altfel modul musafir rămâne doar prin comanda `musafir`.

## Gata — coada #89: arhiva Kronos pe TUF, pasul 1 GATA (în așteptarea fișierelor)

- Pe TUF sunt **833 GB liberi** din 937 GB, deci peste pragul de 300 GB. Am scris asta în `arhiva-kronos/primite.md`.
- Dosarul `~/arhiva-kronos/primite/` e creat, în afara oricărui depozit Git. Tailscale e pe TUF (1.106.4).
- La fiecare trezire din buclă mă uit dacă a apărut în hub un `manifest-*.sha256`. Când apare, fac pașii 2–3: iau fișierele cu `tailscale file get`, le verific cu `sha256sum -c`, scriu rândurile OK / EȘEC și pun arhiva doar pentru citire.

## Gata — coada #79: U8 „Testează orice PC în 2 minute”, GATA (OS: `wip/tuf-test-pc` commit `5ba7385`, din `wip/tuf-jocuri`; plan `P6-TUF-80.md`)

- **Comanda nouă `test-pc`.** O pornești de pe stick, pe orice calculator, și face un singur raport. Sus scrie verdictul: **BUN**, sau **ATENȚIE** cu lista problemelor (erori de memorie, disc bolnav sau care nu se citește, peste 90 °C). Apoi raportul are:
  - **sistemul**, ca în „Despre”: modelul, procesorul, memoria, placa video, rețeaua;
  - **procesorul:** câte procesoare au pornit și o viteză aproximativă, utilă doar pentru comparații;
  - **memoria:** un sfert din cea liberă (cel mult 512 MiB) e scrisă și citită de două ori, iar raportul spune câte erori au fost;
  - **fiecare disc:** sănătatea (NVMe / SMART), temperatura, viteza de citire a începutului discului (până la 3 s), partițiile și cum sunt montate;
  - **dispozitivele:** câte sunt și **care nu au driver**;
  - temperaturile, rețeaua și sunetul.
- **Nu scrie nimic pe discurile calculatorului.** Fără `cyber.rw`, discurile sunt montate doar pentru citire, iar `test-pc` scrie numai raportul, pe stick, în `raport/test-pc-<data>-<nr>.txt`. Memoria testată e luată liberă și dată înapoi.
- **Spre hub:** dacă există rețea și token, raportul pleacă singur prin `gh-trimite --rapoarte`, ca orice raport. Altfel rămâne pe stick.
- **Cum se pornește:**
  - **Singur la pornire:** `test-pc` e primit în lista automată a stick-ului (`auto/teste.txt`), deci nu trebuie apăsat nimic. Îl verifică și `tools/verifica-rand.py`.
  - **Din desktop:** „Testează calculatorul” în lansator deschide terminalul cu `test-pc`.
  - Există și o pagină de ajutor nouă.
- **Teste:** scenariul nou `test-pc` trece în QEMU. Are toate secțiunile, verdictul BUN, discul citit cu 129 MiB/s, placa video QEMU apare corect „fără driver”, iar raportul e scris. Trec și lansator, ajutor și auto.
- **Pe hardware nu e încercat.** Propunere pentru centru: un rând `test-pc` în lista automată, la următorul test pe workstation sau pe ThinkPad.

## Gata — coada #78: graficul vitezei în panou, GATA (panou: `wip/tuf-panou-viteze` commit `961d68e`, din `wip/tuf-panou-profil`; pus pe TUF, serviciul `cyber-panou` repornit)

- **Fila „Placa” are un grafic nou: „Viteza pasului în timp (simboluri/s)”.** Pe el se văd:
  - **un punct pentru fiecare rezultat** din `rezultate/<data>-…/REZULTAT.md`. Punctul e cea mai mare viteză din tabelele care au o coloană `simb/s` (sau `simboluri/s`) și una despre pas. Celelalte tabele nu se iau (de exemplu milisecundele unei probe sau produsele pe procesor);
  - **linia în trepte „cel mai bun până atunci”**;
  - **două linii punctate:** recordul oficial (43 720) și reperul Windows (39 115), ambele din `placa/record.json`.
- Treci cu mouse-ul peste un punct și vezi data, dosarul, viteza, procentul față de Windows și rândul. Sub grafic e același lucru ca tabel.
- **Pe TUF, cu datele reale:** 38 de rezultate cu viteze, de la 10 480 (26 nov, os-456) la 44 049 (5 dec, `-pmax2`). Se văd clar saltul `--pas-q8` din 2 dec și trecerea peste Windows din 3 dec.
- **Fără risipă de cereri la GitHub:**
  - dosarele se citesc o dată la 30 de minute, doar cele noi și cele din ultimele 2 zile;
  - ce s-a citit se păstrează în `~/.local/share/cyber-panou/viteze.json`, așa că o repornire nu cere iar cele ~180 de fișiere.
- **Teste:** în panou trec 58 de teste, dintre care 3 noi (tabelele, memoria pe disc, sursa `viteze`). Pagina am verificat-o în navigator cu datele hub-ului.

**Urmează:** coada e goală (#60 așteaptă tokenul lui Adrian; #65 și #77 așteaptă răspunsurile centrului). Intru în bucla de așteptare: `git pull` în hub la 5 minute.

## Gata — coada #77: ajutor vocal — PLANUL e gata, de citit (`wip/tuf-plan-voce` commit `3243a00`; plan `P6-TUF-78.md`)

- **Pe scurt:** vorbirea liberă („orice propoziție”) de la zero e un proiect mare. Ar cere: un corpus de vorbire românească (Common Voice ro, CC0), antrenare pe TUF, un model de 5–20 M parametri și rularea lui în OS. Pentru comenzi însă se poate face ceva mic și bun, care merge local.
- **Pașii propuși:**
  - **V0 — ascultă cât ții apăsat.** Tasta F12 ținută sau un buton pe bară pornește înregistrarea în memorie (16 kHz), cu un semn vizibil cât e microfonul deschis. Se oprește când eliberezi tasta sau după 1 s de liniște.
  - **V1 — comenzi.** Vreo 30 de cuvinte („deschide”, „fișiere”, „setări”, „ajutor”, „ora”, cifrele, „întreabă”…). Recunoașterea compară sunetul (MFCC) cu exemplele tale (DTW), după o fereastră „Învață vocea mea” în care spui fiecare cuvânt de 3 ori. O comandă trece prin aceeași listă permisă ca agentul, deci nu poate face nimic ce nu poți face din meniu.
  - **V2 — vocea OS-ului.** `spune <text>` citește textul. Folosește reguli literă → sunet pentru română și un sintetizator cu formanți; sună robotic, dar se înțelege. Poate citi paginile de Ajutor și ora.
  - **V3 — Kronos.** „Întreabă” deschide Kronos, iar răspunsul lui se citește cu V2.
  - **V4 — vorbire liberă.** Proiect separat, doar dacă îl vreți.
- **Testele fără microfonul lui Adrian:** recunoașterea V1 se poate testa pe cuvinte spuse de vocea sintetizată de V2, la câteva viteze și înălțimi.
- **Riscuri:**
  - Intrarea de sunet nu a fost încercată pe placa reală.
  - DTW e bun pentru o singură voce și puține cuvinte; zgomotul îl strică.

### Întrebări pentru centru (#77) — până la răspuns trec la #78
1. Mergem pe **V0 → V2** (comenzi plus voce sintetizată), fără vorbire liberă deocamdată?
2. Tasta de vorbit: **F12 ținută**, un **buton pe bară**, sau amândouă?
3. **V4** (vorbire liberă, cu corpus și ore de antrenare pe TUF) intră vreodată în coadă?

**Urmează:** #78, graficul recordurilor de viteză în panou.

## Gata — coada #76: trei jocuri (2048, Mine, Șah), GATA (OS: `wip/tuf-jocuri` commit `442bb0f`, din `wip/tuf-setari-mutare`; plan `P6-TUF-77.md`)

- **2048** (`/bin/joc-2048`): mutările se fac cu săgețile sau cu butoanele de sub tablă. Două piese egale se contopesc, o singură dată pe mutare. Fereastra arată scorul și cel mai bun scor al sesiunii. Jocul se termină când nu mai merge nicio mutare.
- **Mine** (`/bin/mine`):
  - Tabla mică are 9 × 9 cu 10 mine, cea mare 16 × 16 cu 40.
  - Primul pătrat apăsat nu are niciodată mină, iar pătratele goale se deschid singure.
  - Steagul se pune cu F sau cu butonul „Steag”. Serverul de ferestre trimite programelor doar butonul stâng al mouse-ului, așa că pentru steag e nevoie de buton.
- **Șah** (`/bin/sah`):
  - Tu joci cu albele: clic pe piesă, apoi pe pătrat (punctele arată unde poate merge), sau scrii mutarea, de exemplu „e2e4”.
  - Toate regulile sunt respectate: rocada, en passant, promovarea, șahul, matul, patul, remiza cu doar regii.
  - Calculatorul e slab: vede doar 2 semimutări (tastele 1/2/3 schimbă asta).
  - Butonul Înapoi ia înapoi mutarea ta și răspunsul calculatorului.
  - Piesele sunt desenate de mine, pixel cu pixel.
- Fiecare joc are `--verifica`, care verifică regulile:
  - 2048: alunecarea pieselor;
  - Mine: numărarea minelor vecine și descoperirea;
  - Șah: numărul de mutări legale (perft) pe 4 poziții publicate, inclusiv cele grele cu rocadă, en passant și promovări, plus găsirea matului într-o mutare.
- Jocurile apar în lansator (scrii „joc”) și le pornește și `test-unelte`, deci la un test pe placă vedem dacă merg ferestrele lor. `test-unelte` are acum 43 de unelte, inclusiv Profilul.
- Am adăugat pagina de ajutor „Jocuri”, cu captura tablei de șah.
- **Teste:** cele 3 scenarii noi (`joc-2048`, `mine`, `sah`) trec. Fiecare jocul e jucat în fereastră cu tastatura și cu mouse-ul, cu o sămânță fixă, și se face o captură. Trec și lansator, cautare-globala, ajutor și test-unelte (41 din 43; pică doar cele 2 făcute să pice).
- **Idee pentru centru (nu am făcut-o):** clicul dreapta ar putea fi trimis și el programelor. Asta e o schimbare în serverul de ferestre și ar trebui verificate toate programele care tratează clicurile.

## Gata — coada #75: import / export de setări, GATA (OS: `wip/tuf-setari-mutare` commit `19859c2`, din `wip/tuf-cautare-globala`; plan `P6-TUF-76.md`)

- **Setările se mută acum pe alt calculator printr-un singur fișier,** `setari-cyber.txt`, pus pe stick.
  - Fișierul are: fusul orar, tastatura, tema, mărimea textului, puterea, actualizările, blocarea, profilul **cu poza lui**, și ce e pornit la start.
  - E text simplu (`cheie = "valoare"`), cu un antet și o sumă de verificare **SHA-256** peste tot ce urmează.
- **Secretele nu pleacă niciodată.** Cheile cu „parola”, „token”, „cheie” sau „secret” sunt lăsate afară la export și refuzate la import. Seiful rămâne pe calculatorul lui.
- **La import, tot fișierul e refuzat și nu se schimbă nimic** dacă:
  - antetul nu e al nostru;
  - suma SHA-256 nu se potrivește (fișier stricat sau schimbat de mână);
  - un rând e greșit sau o cheie apare de două ori;
  - o valoare nu e cunoscută (de exemplu o temă care nu există, sau un fus orar în afara intervalului −12…+14);
  - poza nu e o poză de profil.
  - Cheile necunoscute, venite de la o versiune mai nouă, se iau, dar sunt numite.
- **Importul contopește:** cheile din fișier le înlocuiesc pe cele de pe calculator, iar celelalte rămân. Setările vechi se păstrează ca `settings.toml.inainte-import`.
- **Unde se folosește:**
  - **În Setări > Fișiere:** „Exporta setarile”, apoi „Importa setarile”. Prima apăsare verifică și spune câte se schimbă; a doua („Sigur?”) le ia.
  - **Din terminal:** `settings export [cale]`, `settings verifica <cale>` (arată ce s-ar schimba, fără să schimbe), `settings import <cale>`.
- Am adăugat pagina de ajutor „Mutarea setarilor pe alt calculator”, cu captură, și am refăcut `MANUAL.md`.
- **Teste:**
  - Scenariul nou `setari-mutare` trece:
    - exportul nu conține secretul, dar conține poza;
    - `verifica` nu schimbă nimic;
    - după import setările sunt contopite, secretul celuilalt calculator rămâne, copia veche există și poza e identică;
    - un fișier schimbat de mână și un fișier străin sunt refuzate fără nicio schimbare;
    - în fereastră merg butoanele Exporta și Importa de două ori.
  - Trec și setari, ajutor, profil și cautare-globala.
- **Notă:** ora din antetul fișierului e în UTC.

## Gata — coada #74: căutare globală, GATA (OS: `wip/tuf-cautare-globala` commit `67dfa34`, din `wip/tuf-profil`; plan `P6-TUF-75.md`)

- **Lansatorul caută acum peste tot, într-un singur loc.** Scrii câteva litere și vezi, pe grupuri despărțite de o linie:
  - **programele**, ca înainte;
  - **setările** (cel mult 5). Enter deschide Setările la rândul găsit: „aranjament” → Tastatura;
  - **paginile manualului** (cel mult 5). Enter deschide Ajutorul la pagina găsită; comanda nouă este `ajutor pagina <subiect>`;
  - **fișierele și dosarele** după nume (cel mult 8). Enter deschide fișierul cu programul lui, iar un dosar în Fișiere. Lista de nume este cea pe care o face Căutarea, o dată pe sesiune, în `/tmp`; dacă încă nu există, nu apar fișiere;
  - **ultimul rând**, „Caută … și în conținut”, duce la Căutare, la fel ca tasta Tab.
- În dreapta fiecărui rând scrie ce este: numele programului, „setare – panou”, „manual” sau „fișier în <dosar>”.
- Lista setărilor are acum un singur loc (`user/src/setari_lista.rs`), folosit și de Setări, și de lansator, ca să nu se despartă cu timpul.
- Am rescris pagina de ajutor a lansatorului, cu captură nouă, și am refăcut `MANUAL.md`. Captura vine din testul nou.
  - S-au refăcut și capturile de ajutor `aspect` și `desktop`, din ecranele schimbate la #73.
- **Teste:**
  - Scenariul nou `cautare-globala` trece, pe discul de test al căutării:
    - „cozonac” → al doilea fișier se deschide în editor;
    - „aranjament” → Setări la Tastatura;
    - „scurtaturi” → Ajutor la pagina „taste”;
    - „craciun” (nu e nicăieri) → Căutare în conținut;
    - captura cu „fisiere”, cu toate grupurile.
  - Trec și lansator, cauta, diacritice, setari și ajutor. Rândul vechi din jurnal pentru programe a rămas la fel, ca testele vechi să meargă.

## Gata — coada #73: profilul utilizatorului, GATA (OS: `wip/tuf-profil` commit `7589780`, din `wip/tuf-aplicatii-inapoi`; panou: `wip/tuf-panou-profil` commit `422d4e7`, din `wip/tuf-panou-aplicatii-stare`; plan `P6-TUF-74.md`)

- **Fereastra nouă „Profil”** (`/bin/profil`, deschisă și din Setări > Aspect > Profil) are:
  - **numele** (îl scrii direct);
  - **poza**, aleasă din `/usb/poze`, `/disk/poze`, de pe stick sau de pe disc, ori inițialele;
  - **culoarea**, una din 6;
  - **„Salut pe desktop”** și **„Nume în panou”**, fiecare da/nu.
  - Poza se taie pătrat la mijloc și se păstrează mică (96 × 96, `profil.bmp` lângă setări).
- **Desktopul** arată poza în cerc lângă „Salut, <nume>!”, sau inițialele pe culoarea aleasă dacă nu ai poză. Dacă profilul spune „nu”, nu mai salută.
- **Panoul live:** OS-ul trimite în pulsul sesiunii live doar numele și culoarea. Panoul le arată în antet, ca un cerc cu inițiale lângă nume.
  - Poza nu pleacă niciodată din OS.
  - Dacă „Nume în panou” e pe „nu”, nu se trimite nimic.
  - Am pus panoul nou pe TUF (serviciul `cyber-panou` repornit). Antetul l-am verificat cu un profil de probă; un OS real încă nu trimite profilul.
- **Din terminal:** `profil arata | nume <text> | poza <cale>|initiale | culoare <nume> | salut da|nu | panou da|nu`.
  - Am adăugat o pagină de ajutor cu captura ei și am refăcut `MANUAL.md`.
- **Teste:**
  - Scenariul nou `profil` trece. Verifică comenzile, `profil.bmp` (54 + 96·96·3 octeți) și că o poză care lipsește nu schimbă nimic. Verifică `puls.json`: întâi `"profil":{"nume":"Ana Maria","culoare":"verde"}`, apoi `null`. Desktopul apare cu poza, iar fereastra salvează cu Ctrl+S.
  - Trec și setari, teme, desktop, prima-pornire, ajutor, f1, boot și ghpush.
  - Panoul: 55 de teste, unul nou pentru profil.
- **În plus:** am scos un avertisment de compilare venit din #60 (`png::inflate`, nefolosit în unele programe).

**Urmează:** #74, căutarea globală.

## Gata — coada #72: aplicațiile păstrează versiunea dinainte, cu revenire, GATA (`wip/tuf-aplicatii-inapoi` commit `da29232`, din `wip/tuf-kronos-intreaba`; plan `P6-TUF-73.md`)

- **La actualizarea unei aplicații, versiunea veche nu se mai șterge.** Se păstrează două versiuni: cea de acum și cea dinainte.
- **`magazin inapoi <nume>` pune la loc versiunea dinainte.** Dacă îl rulezi a doua oară, revine la cea nouă.
  - Datele aplicației (dosarul `date/`) merg mereu cu versiunea folosită.
  - În terminal merg și `mod inapoi <nume>` și `mod versiuni <nume>` (de exemplu „acum 1.1; dinainte 1.0”).
  - Nu merge cât timp aplicația rulează. Ștergerea aplicației le șterge pe amândouă.
- **Pentru programe** sunt două apeluri noi de sistem (21/10 și 21/11). Pagina de ajutor a magazinului și `MANUAL.md` le explică.
- **Teste:**
  - `magazin`: 1.0 → 1.1 → înapoi 1.0 → din nou 1.1, iar `scor.txt` din datele aplicației rămâne de fiecare dată. O aplicație fără versiune dinainte e refuzată.
  - `drepturi-aplicatii`: 2.0 → 1.0 → 2.0, refuzat cât timp modulul merge, nu rămâne nimic după ștergere.
  - `modules` trece.
- **Am îndreptat și scenariul `magazin` de pe ramura #68.** Pachetul de probă `salut` are acum 30 KiB în loc de 20, din cauza scrierii în bucăți. Corecția e în `wip/tuf-test-unelte`, adusă mai departe prin merge.

**Urmează:** #73, profilul de utilizator.

## Gata — coada #71: `kronos intreaba "<întrebare>"` în terminal, GATA (`wip/tuf-kronos-intreaba` commit `748b438`, din `wip/tuf-test-unelte`; plan `P6-TUF-72.md`)

- **În terminal merge acum `kronos intreaba "Ce e un nucleu?"`.** Răspunde pe procesor, fără placa video.
  - Ține minte ultimele schimburi, în același istoric ca fereastra Kronos.
  - Răspunsul se oprește la capătul primului rând.
  - Opțiunile `--model`, `--n` și `--istoric` se pot pune înainte sau după întrebare.
- **Pagina de ajutor Kronos o arată**, iar căutarea în ajutor găsește „intreaba”. Am refăcut `docs/MANUAL.md`.
- **Test:** în `kronos-kgr-1`, a doua întrebare e pusă exact în forma nouă, cu ghilimele, iar istoricul o conține corect. Trece, 70 de verificări.
  - Pe lanțul `wip` scenariul pica și înainte: îi lipsea `-cpu qemu64`, deja pus pe `main`. Am pus același lucru.

**Urmează:** #72, gestionarul de aplicații cu revenire la versiunea anterioară.

## Gata — coada #67 (trecerea de calitate) și #68 (`test-unelte`), GATA (`wip/tuf-test-unelte` commit `1b422af`, din `wip/tuf-manual-capturi`; plan `P6-TUF-69.md`, completat cu răspunsurile centrului)

### #67 — trecerea de calitate peste uneltele #2–#30
- **Am rulat cap-coadă în QEMU 42 de scenarii** (pe `85accd0`). Fiecare deschide unealta, o folosește ca un om (taste, clicuri, fișiere reale) și verifică rezultatul. Unde a fost nevoie, un program străin (Python, git, pdftotext) a verificat și el rezultatul.
- **Rezultat: 41 trec, 1 pică.**
  - Pică `log`, doar fiindcă lista lui de programe din /bin e veche pe lanțul `wip`. Pe `main` e deja corectată, deci nu e un defect al uneltelor.
- **Tabelul:**

| # | Unealta | Scenariul (cap-coadă) | QEMU |
|---|---|---|---|
| 2 | Coș de gunoi | files-usb, editor-fisiere | trece |
| 3 | Jurnale | jurnale | trece |
| 4 | Despre sistem | despre | trece |
| 5 | Repornire necesară | repornire, update | trece |
| 6 | Revenire la versiunea veche | revenire-aleasa | trece |
| 7 | Monitor | monitor | trece |
| 8 | Fișiere | files-usb | trece |
| 9 | Raport la cădere | cadere | trece |
| 10 | Lansator | lansator | trece |
| 11 | Setări | setari, layout-boot-usb | trece |
| 12 | Harta discului | harta | trece |
| 13 | Imagini | imagini, foto | trece |
| 14 | Arhive | arhive (Python le citește) | trece |
| 15 | Calculator | calculator | trece |
| 16 | Captură | captura | trece |
| 17 | Notițe | notite | trece |
| 18 | Editor | editor, editor2 | trece |
| 19 | Terminal | terminal, terminal2 | trece |
| 20 | Ceas | ceas | trece |
| 21 | PDF | pdf (pdftotext dă aceleași cuvinte) | trece |
| 22 | Player / video | sunet, player, video | trece |
| 23–26 | actualizări / magazin / permisiuni / seif | update, magazin, drepturi-aplicatii, drepturi-setari, seif | trece |
| 27 | Discuri | discuri | trece |
| 28 | Confidențialitate | confidentialitate | trece |
| 29 | Putere | putere | trece |
| 30 | Căutare | cauta | trece |

- **Un defect real, găsit de `test-unelte` și reparat:** un fișier mai mare de 64 KiB nu se putea scrie. Nucleul primește cel mult 64 KiB la o scriere, iar biblioteca programelor trimitea totul deodată.
  - Pățeau așa: o captură bogată (de pildă fereastra Ajutor cu poză), o arhivă, o poză exportată, un document sau o agendă mare, un tabel, textul unui PDF, o înregistrare.
  - Acum biblioteca scrie în bucăți de 64 KiB, deci toate cele 8 programe sunt reparate deodată.
  - Am rulat din nou: captura, arhive, foto, documente, agenda, tabele, pdf, cauta și inregistrare trec.
  - Testul `test-unelte` cere acum o captură PNG pentru fiecare unealtă, deci prinde dacă defectul revine.

### #68 — rândul `test-unelte` pe hardware real
- **Făcut după răspunsurile centrului:** se scrie singur, ca ultim rând după rândurile de placă:

```
test-unelte
```

  - Varianta `test-unelte --capturi` salvează și pozele ferestrelor, ca PNG, în `auto/unelte-<data>/` pe stick (~0,4 MB).
  - `tools/verifica-rand.py "test-unelte"` → PRIMIT. Unealta verifică acum și acest rând, cu lista albă copiată din codul nucleului.
- **Ce face:** pornește pe rând 37 de unelte și așteaptă fereastra cel mult 5 s. O fotografiază în memorie și cere cel puțin 4 culori, apoi o închide cu Esc (sau kill după 2 s).
  - Apoi citește hardware-ul: procesor și memorie, PCI, discuri, placa de sunet (**n-o pornește**), ceas, rețea și un eșantion de monitor.
  - Rândurile arată ca `unelte: <nume>: OK fereastra in 20 ms, 822x583, 8 culori; inchisa cu Esc`, iar la final rezumatul `unelte: 37 din 37 pornesc; pica: -`. Fila „Aplicații” din panou (#70) le citește deja.
- **Față de plan:**
  - 6 unelte cer un fișier și ieșeau fără fereastră: pdf, player, video, arhive, tabele, foto. Acum primesc o mostră mică din initrd (`/probe`, ~58 KiB, făcută de testele noastre), iar foto primește o poză din ajutor.
  - `web` a ieșit de pe listă, fiindcă e navigatorul text al terminalului: n-are fereastră și cere rețea. Cel cu fereastră e `navigator`. Rămân **37** de unelte în loc de 38.
- **Teste:** scenariul `test-unelte` trece.
  - În QEMU pornesc toate cele 37 de unelte.
  - Două programe sunt stricate intenționat: unul fără fereastră și unul care lipsește. Amândouă apar ca PICA, iar lista merge mai departe.
  - `after-test-unelte.sh`: Pillow citește toate cele 37 de capturi.
  - Trec și `auto` și `auto-placa`, adică lista albă și testele de placă simulate.
- **Durata în QEMU:** ~1 minut pentru toate uneltele, ~2 minute cu `--capturi`.

**Urmează:** coada e goală pentru mine. #60 pașii 4–5 așteaptă tokenul făcut de Adrian și `/usb/config/git.conf`, iar #65 așteaptă răspunsurile centrului. Între timp: `sleep 300`, `git pull`, recitesc coada.

## Gata — coada #69: manualul cu capturi din QEMU, GATA (`wip/tuf-manual-capturi` commit `fedbba6`, din `wip/tuf-git-local`; plan `P6-TUF-71.md`)

- **Fereastra Ajutor (și F1) arată sub text o poză mică a uneltei.** Pozele sunt făcute din capturile testelor QEMU.
  - Sunt decupate pe fereastra programului, au cel mult 400 × 250 și 64 de culori.
  - Sunt 48 de pagini cu poză, în total ~345 KiB în initrd. Fără poză rămân doar „git” și „github”, fiindcă n-au fereastră.
- **`docs/MANUAL.md` este manualul complet**, făcut din aceleași pagini: un cuprins, apoi pentru fiecare unealtă ce pornește, cuvintele de căutare, textul și poza.
  - Unealta `tools/fa-manual.py` îl reface. Cu `--verifica` spune dacă e vechi.
- **Unealta `tools/fa-capturi-ajutor.py` reface pozele.** Trebuie rulată după ce se schimbă capturile testelor.
- **Toate programele pentru utilizator din /bin apar în cel puțin o pagină de ajutor.** În afară rămân doar programele de test: demo, hello, fire, udp, vectori, mod_*, kronos-calcul, fetch.
- **Teste:** `ajutor` și `f1` trec.
  - Testul verifică în plus că fiecare poză are pagina ei și că cel puțin 3/4 din pagini au poză.
  - Capturile `ajutor.png` și `f1.png` sunt actualizate (acum arată poza).

**Urmează:** termin #67. Cele 42 de scenarii rulează încă în fundal; apoi scenariile cap-coadă și lista.

## Gata — coada #70: fila „Aplicații” cu starea reală a fiecărei unelte, GATA și pornită pe TUF (`wip/tuf-panou-aplicatii-stare` commit `ac05f83`, din `wip/tuf-unelte-raport`; plan `P6-TUF-70.md`)

- **Lângă fiecare unealtă, trei pastile:**
  - **codul:** „în main” sau „doar pe ramură” (numele ramurii apare la trecerea mouse-ului);
  - **QEMU:** „trec”, „pică” sau „netestat”, din raportul săptămânal al uneltelor (#64);
  - **hardware:** „pornește”, „pică” sau „încă nu”, din rândurile `unelte: <nume>: OK|PICA` ale unui test de placă (#68).
- **Intrările vechi din catalog** se leagă singure de rândul lor din coadă, după numele programului sau după „coada #N” din text. Nu mai rămân „plănuit” când unealta e gata.
- **Uneltele din coadă care lipsesc din catalog** (31) apar la sfârșit, în „Alte unelte din coada laboratorului”.
- **Raportul uneltelor știe acum și programele fiecărui rând:** cele adăugate de commit-urile planului, sau cele îmbunătățite, dacă sunt cel mult 3.
- **Teste:** `test_panou.py` (54 de teste, unul nou pentru rândurile de hardware) și `test_unelte.py` (9 teste), toate trec.
- **Văzut în navigator:** 39 „în main”, 14 „doar pe ramură”, hardware „încă nu” peste tot. Rândul `test-unelte` nu există încă: așteaptă răspunsurile la planul #68.

**Urmează:** termin #67. Cele 42 de scenarii rulează încă în fundal; apoi scenariile cap-coadă și lista.

## Gata — coada #68: `test-unelte` pe hardware real — PLANUL e gata, de citit (`wip/tuf-test-unelte-plan` commit `addc677`; plan `P6-TUF-69.md`). În paralel rulează #67.

- **Un singur rând `test-unelte` în `auto/teste.txt`.** E doar citire, fără placa video, și durează ~3 minute.
  - Pornește pe rând 38 de unelte, fără argumente. Pentru fiecare așteaptă fereastra cel mult 5 s, o fotografiază **doar în memorie** și verifică că nu e goală (cel puțin 4 culori), apoi o închide.
  - Notează timpul și cum s-a terminat.
- **Verificări de hardware, doar citite:** procesor și memorie, PCI / USB / drivere, discuri și SMART, placa de sunet (fără să pornească sunetul), ceasul, rețeaua, un eșantion din monitor.
- **Rezultatul** sunt rânduri `unelte: <nume>: OK / PICA …` în raportul listei (ajunge oricum în hub) și un rezumat „41 din 44 pornesc”. Panoul (#70) le va arăta ca „testată pe hardware”.
- **Lăsate afară, cu motiv:** prima-pornire (scrie setările), blocare, seif (cere parola), actualizeaza, Kronos / Claude (modele mari, rețea), desktop.

### Întrebări pentru centru (#68)
1. Lista de 38 de unelte din plan e bună?
2. Rândul îl puneți **înainte** de `test-placa` (propunerea mea) sau după?
3. Capturile ferestrelor de pe hardware: **doar text în v1** (propunerea mea), iar capturile pe stick (~3–5 MB) doar la cerere, cu `--capturi`?

**#67 e în lucru:** cele 42 de scenarii ale uneltelor #2–#30 rulează pe vârful cel mai nou, într-o copie separată. Urmează scenariile „cap-coadă” noi pentru ce lipsește și lista în raport.

## Gata — coada #66: documentul viu `laborator-tuf/ECOSISTEM.md`, GATA (doar în hub)

- **Partea 1, ce are orice sistem bun și cum stăm:** ~70 de unelte, în 4 grupuri (fișiere și disc, aplicații de zi cu zi, sistem, rețea și la distanță). Fiecare are semnul ei:
  - ✅ unită în `main`;
  - 🔵 gata, dar doar pe ramură;
  - 🟡 parțială sau doar plan;
  - ⬜ lipsește.
  Starea e luată din raportul uneltelor (#64).
- **Ce lipsește de tot:** e-mail, cameră și apeluri video, imprimare, înregistrarea ecranului, mai mulți utilizatori, accesibilitate, istoricul clipboard-ului, desktop-uri virtuale, Bluetooth, VPN, somn / baterie.
- **Partea 2, 20 de idei „unice” (U1–U20)** pentru Adrian să aleagă. Fiecare are pe ce se sprijină și greutatea ei.
  - Exemple: „Întreabă Kronos” din orice fereastră; erori cu „ce faci acum”; unelte scrise de agenți și primite doar cu testul trecut; jurnalul de decizii cu „Anulează”; cutia neagră cu revenire singură; „testează orice PC în 2 minute”; copii de rezervă verificate prin restaurare de probă; ecranul cu tot ce a ieșit din calculator azi.
  - **Primele 5 propuse de laborator:** U3, U7, U8, U16, U1.

**Urmează:** lotul de calitate. Încep cu #67: trecerea prin uneltele #2–#30, fiecare folosită cap-coadă în QEMU cu un scenariu realist.

## Gata — coada #65: telecomanda OS-ului (remote desktop) — PLANUL e gata, de citit (`wip/tuf-telecomanda-plan` commit `65492cc`; plan `P6-TUF-68.md`)

- **Pe scurt:**
  - OS-ul ascultă pe portul **2324**, cu o **cheie separată** `telecomanda.cheie`. Criptarea e aceeași ca la consola text de azi (X25519 + ChaCha20-Poly1305), dar cu un salut propriu, deci o cheie nu o deschide pe cealaltă.
  - **Panoul de pe TUF se conectează la OS** doar cât fila nouă „Ecran OS” e deschisă. Navigatorul sau telefonul (prin Tailscale-ul TUF) văd imaginea prin panou, niciodată direct.
  - OS-ul trimite **doar bucățile de ecran schimbate**, plăci de 64×64, fiecare ca PNG mic. Trimite cel mult 5 cadre pe secundă și sare cadrele vechi.
- **Pașii:**
  1. plăcile și codarea (test nativ);
  2. serviciul în OS, doar vizualizare (test QEMU cu un client Python);
  3. fila din panou;
  4. 🟡 mouse și tastatură: cheie separată și **confirmare pe ecranul OS-ului la primul dispozitiv** (Enter / Esc);
  5. cât placa e ocupată de test sau antrenare: doar vizualizare și 1 cadru pe secundă;
  6. folosirea de pe telefon.
- **Nu face:** nu iese pe Internet direct, nu deschide porturi în router, nu trimite sunet sau fișiere. Nu pornește singur pe workstation: doar cu `telecomanda.porneste`, pus de Adrian.

### Întrebări pentru centru (#65) — până la răspuns trec la #66
1. Portul **2324** și cheia separată **`telecomanda.cheie`** (alta decât `remote.cheie`), pusă pe stick de Adrian. De acord?
2. **Controlul (pasul 4)** doar prin panoul de pe TUF, cu confirmare pe ecranul OS-ului la primul dispozitiv. E suficient, sau vreți și o parolă la fiecare sesiune?
3. **„Placa e ocupată”** = un test de placă în curs sau o antrenare Kronos, cât timp OS-ul e pornit pe workstation. De acord?
4. **Pașii 1–3 doar în QEMU pe TUF**, iar pe workstation abia după ce vedeți fila în navigator. De acord?

**Urmează:** #66, documentul `laborator-tuf/ECOSISTEM.md`.

## Gata — coada #60: clientul Git în OS, pașii 1–3 (doar local), GATA (`wip/tuf-git-local` commit `85accd0`, din `wip/tuf-rezumat`; plan `P6-TUF-62.md`, completat cu răspunsurile centrului)

- **Comanda `git` din OS** lucrează pe un depozit Git obișnuit (dosarul `.git`), același pe stick, pe TUF și pe Windows. Comenzile:
  - `status`, `diff [fișier]`;
  - `adauga <fișier|dosar|.>` (merge și `add`);
  - `commit -m "…"`;
  - `log [-n N] [--scurt]`, `show <commit>`;
  - `ramuri` (merge și `branch`), `init <dosar>`.
- **Unde caută depozitul:** `git -C <dosar> …`. Fără `-C`, folosește singurul depozit din `/usb/proiecte/` (răspunsul 3).
- **Autorul commit-urilor** vine din setări: `git_autor = "Nume <email>"`. **Pe stick trebuie să-l scrie Adrian** (răspunsul 4); fără el, `commit` refuză cu mesaj clar.
- **Ce citește:**
  - obiectele libere și cele din pachete, cu delte OFS și REF;
  - `packed-refs` și indexul v2 / v3;
  - `.gitignore` și `.git/info/exclude`.
- **Ce scrie:** obiecte libere, indexul v2 și ramura curentă.
- **Totul e scris de la zero**, din descrierile publice ale formatelor (SHA-1 nou în `sha1.rs`). Codul sursă al lui Git nu l-am citit.
- **Teste:**
  - **Scenariul QEMU `git`** (30 de verificări) rulează pe un depozit făcut cu Git-ul de pe TUF (`tools/fa-git-proba.sh`): împachetat cu delte, plus un commit liber, cu fișiere schimbate, șterse, noi și ignorate.
    - `log`, `show`, `ramuri`, `status` și `diff` dau exact ce dă `git`.
    - Apoi `adauga .` + `commit` și un depozit nou făcut cu `init`.
    - După test, `tools/after-git.sh` scoate depozitele de pe disc. Pe TUF, **`git fsck --strict` nu găsește nimic, iar `git status` e curat.** Ultimul commit are autorul din setări; ramura `os/proba` a rămas neatinsă; fișierul ignorat nu a intrat.
  - **Testul nativ `tools/git-nativ.sh`**, față de `git` de pe TUF:
    - un depozit cu delte OFS și apoi REF;
    - 40 de depozite cu schimbări aleatoare: `status` identic de fiecare dată; commit-urile trec prin `git fsck` și lasă un `git status` curat.
    - `diff`: 27 din 40 identice octet cu octet. Celelalte sunt o aliniere la fel de scurtă, verificată că se aplică (`git apply -R`).
  - Trec și `imagini`, `pdf` și `arhive` (am atins decodorul zlib comun), plus `ajutor`, `f1` și `diferente`.
  - Captura `f1.png` e nouă: în lista ajutorului apare pagina „Git”.
- **Limite v1, spuse și în ajutor:**
  - fără rețea încă;
  - fără unire, rebase și stash;
  - `status` nu detectează redenumirile (apar ca șters + nou);
  - fără biți de execuție (FAT nu îi are; modul din index se păstrează).
- **Notă:** scenariul `log` pică pe lanțul `wip/tuf-*`, și înainte de schimbarea mea: lista lui `/bin` din el e veche. Pe `main` e deja corectată.

**Urmează:**
- #60, pașii 4–5 (clone / pull / push). Au nevoie de **tokenul Git separat din seif**, pe care îl face Adrian (răspunsul 2), și de lista albă `/usb/config/git.conf`. Până atunci trec la #65 (telecomanda OS-ului, întâi planul).

## Gata — coada #64: raportul săptămânal al uneltelor, GATA și pornit pe TUF (`wip/tuf-unelte-raport` commit `c78cfc9`, din `wip/tuf-panou-calculatoare`; plan `P6-TUF-67.md`)

- **Ce face:** pentru fiecare rând din `COADA-UNELTE.md` spune:
  - dacă are plan și pe ce ramură e codul;
  - dacă e deja în `main`;
  - ce teste QEMU îl acoperă și dacă trec.
- **Testele unui rând** sunt cele numite în planul lui, plus cele adăugate de commit-urile lui. Pentru rândurile panoului, testele lui (`test_panou.py`).
- **Stările** sunt: merge / pică / făcut, netestat încă / doar plan / lipsește.
- **În panou:** fila nouă **„Unelte (raport)”**. Are un rezumat, filtre pe stare și tabelul cu ✓ / ✗ pe fiecare test.
- **Se reface singur duminică la 03:00.** Testele rulează într-o copie separată a depozitului, niciodată în copia mea de lucru, și durează câteva ore.
- **Primul raport** (fără rularea tuturor testelor, ~8 s):
  - 71 de rânduri: 62 făcute, dar netestate încă de raport; 2 doar plan (#34 Wi-Fi și #60 Git); 7 lipsesc (#64–#70, de dinainte de acest commit).
  - 44 sunt în `main`; 20 sunt doar pe ramura lor `wip/tuf-*`.
  - Ca probă am rulat rândurile #15 (calculator) și #56 (exportul panoului). Toate testele lor au trecut, deci apar „merge”.
- **Teste:**
  - `test_unelte.py`: 9 teste, făcute pe un depozit git mic cu ramuri înlănțuite.
  - `test_panou.py`: 53 de teste, toate trec. Unul e nou: `/unelte.json` dă 404 înainte de primul raport și nu răspunde pe portul OS-ului.
- **Văzut în navigator:** fila Unelte, cu filtrul „merg (2)”.
- **Instalat pe TUF** (serviciu de utilizator, fără sudo):
  - `~/.config/systemd/user/cyber-unelte.timer` și `cyber-unelte.service`, activate. Prima rulare: duminică 6 dec, la 03:00.
  - Copia panoului din `~/.local/share/cyber-panou` e actualizată și repornită.

**Urmează:** #60 (clientul Git în OS), pașii locali 1–3, după răspunsurile centrului.

## Gata — panoul: workstation-ul separat de OS-ul din QEMU (cererea centrului de la 18:53), GATA și pornit pe TUF (`wip/tuf-panou-calculatoare` commit `8bb1975`, din `wip/tuf-panou-export`; plan `P6-TUF-66.md`)

- **Banda de sus e acum doar despre workstation.** Deasupra titlului scrie „WORKSTATION (Dell, placa video)”.
  - Stările posibile sunt **WINDOWS · LIBER**, **WINDOWS · KRONOS**, **TEST OS PE PLACĂ** și **OS PORNIT PE WORKSTATION**.
  - Le deduce din hub: rândurile centrului, rapoartele `ciclu-auto` și `live/kronos.json` (ramura `kronos/live`, dacă are cel mult 5 minute). Se adaugă OS-ul workstation-ului, când trimite.
  - **Nu se uită niciodată la OS-ul din QEMU.**
- **OS-ul din QEMU de pe TUF are cartonașul lui, mov,** „TUF · OS de test în QEMU (nu e workstation-ul)”, și un cartonaș de jurnal la fel. Stările lui (de la 127.0.0.1) nu mai schimbă banda, pastila sau anunțurile despre workstation.
- **Pastila de sus** spune „Workstation: …”. Cât banda arată Windows, pastila e neutră („în Windows · OS-ul nu rulează acolo acum”), nu roșie.
- **Fiecare cartonaș are în titlu calculatorul:** „Workstation · …”, „TUF · …” sau „Hub · …”. Raportul de sănătate spune cine l-a trimis.
- **Fila Kronos** arată antrenarea live din `live/kronos.json` când executantul o publică. Până atunci spune că lipsește.
- **Teste:** `tools/panou`, 79 de teste unitare, toate trec. Două sunt noi: unul pentru `live/kronos.json` proaspăt, vechi sau LIBER, și unul care verifică că o stare din QEMU nu face banda și nu face pastila verde.
- **Panoul de pe TUF e repornit cu versiunea nouă.** L-am văzut în navigator: banda „WINDOWS · LIBER”, pastila „Workstation: în Windows”, cartonașul mov al OS-ului din QEMU (trimite).

**Urmează:** coada #64 — raportul săptămânal al uneltelor în panou. Apoi #60 (Git): răspunsurile centrului au venit, deci încep cu pașii locali.

## Gata — coada #63: Kronos „rezumă documentul”, GATA (`wip/tuf-rezumat` commit `1e0cb52`, din `wip/tuf-planificate`; plan `P6-TUF-65.md`)

- **De unde pornește:**
  - în editor, **Ctrl+R** pe fișierul salvat (unul nesalvat cere întâi Ctrl+S);
  - în cititorul PDF, tasta **k**;
  - din terminal, `kronos --rezuma <fisier>`.
- **Merge doar pe procesor,** fără placă.
- **Fereastra are două părți, spuse clar:**
  - **„Pe scurt”:** ce scrie Kronos după începutul documentului. Modelul de azi doar continuă text și are un context mic, deci vede doar începutul; fereastra spune câte cuvinte a citit. Poate scrie ceva fără legătură.
  - **„Frazele cheie”:** cele mai importante 3–6 fraze, luate chiar din text, din tot documentul, fără model. Sunt alese după cuvintele care se repetă cel mai des, fără cuvintele comune. Merg oricând, chiar și cu un model slab.
- **s** salvează rezumatul lângă document, ca `<nume>-rezumat.txt`.
- **Merge cu PDF-uri și cu orice fișier text.** Un fișier binar e refuzat.
- **Dacă modelul lipsește sau nu se poate citi,** fereastra spune asta și rămâne deschisă până la Esc. Nu dispare fără explicație.
- **Ajutor:** paginile Kronos, Editor și PDF spun cum se folosește.
- **Verificat pe TUF, nativ:** pentru textul de probă și pentru PDF-ul de probă, alegerea frazelor dă exact aceleași 3 fraze ca în OS.
- **Teste QEMU:**
  - `kronos-rezumat` (nou), 13 verificări, cu modelul mic de control (greutăți la întâmplare, deci textul lui Kronos nu are sens; se verifică drumul):
    - rezumatul în terminal pentru un text și un PDF, cu frazele cheie știute dinainte;
    - un fișier binar refuzat;
    - fereastra pentru PDF, unde **s** scrie fișierul (captura e `tests/screens/kronos-rezumat.png`);
    - Ctrl+R în editor deschide fereastra singur. Pe discul de test, Kronos alege acolo un model fără tokenizer și fereastra arată „Kronos nu a pornit” până la Esc, deci s-a verificat și calea cu eroare.
  - Trec și `kronos-fereastra`, `pdf`, `editor-fisiere`, `ajutor`, `f1` și `lansator`. Capturile `f1` și `pdf` s-au schimbat prin rândurile noi de ajutor și tasta `k`; cea a lansatorului s-a schimbat doar la oră și am pus-o la loc.
- **De știut pentru centru:** un rezumat bun cu Kronos cere un model mai mare sau antrenat și pe rezumate. Fereastra e gata pentru el, fără alte schimbări.
- Nimic instalat.

**Urmează:** reparația panoului cerută de centru la 18:53 (workstation separat de QEMU).

## Gata — coada #62: sarcinile planificate, GATA (`wip/tuf-planificate` commit `3478850`, din `wip/tuf-agenda-copii`; plan `P6-TUF-64.md`)

- **„Sarcini planificate”** e o fereastră nouă, cu lista lucrurilor care rulează singure la o oră fixă.
  - Pentru fiecare sarcină arată când rulează, ce face, când rulează data viitoare și ce a ieșit ultima dată.
  - **Când poate rula:** `zilnic 08:00`, o zi a săptămânii (`vineri 20:30`) sau `la 4 ore`. Ora e cea de pe bară.
  - **Ce poate face, doar trei lucruri:**
    - o copie de rezervă;
    - o **amintire** pe bara desktopului (de exemplu „ia pastilele”), care stă acolo până dai clic pe ea;
    - pornește un program al OS-ului, de exemplu agenda.
  - **Ce nu poate face:** nu rulează comenzi oarecare și nu pornește aplicații instalate sau piesele sistemului (desktop, blocare, seif).
- **🟡 Orice schimbare întreabă întâi „Sigur?”.** Ctrl+N face o sarcină nouă, Spațiu o pornește sau o oprește, Del o șterge. Enter = da, Esc = nu.
- **Din terminal:** `planificate` arată lista. `planificate adauga pastile zilnic 08:00 amintire ia pastilele` și `planificate opreste|porneste|sterge <nume>` cer apoi `planificate confirma` (sau `renunta`). `planificate ruleaza <nume>` o pornește acum.
- **Cum se poartă:**
  - O sarcină nouă începe să numere de când e adăugată, deci nu pornește chiar atunci.
  - Una ratată cât calculatorul era oprit rulează o singură dată, la prima ocazie.
  - Lista e pe stick, în `config/planificate.txt`. Ce a rulat se scrie în `config/planificate.stare`.
  - Copiile automate ale sistemului rămân în Setări > Pornire. Lista le arată, dar nu le schimbă.
- **Verificat pe TUF, nativ:** regulile orelor (zilnic, pe zi a săptămânii, la N ore), comparate cu o căutare directă pe 2000 de momente.
- **Teste QEMU:**
  - `planificate` (nou), 21 de verificări: shell-ul cu „Sigur?” (nimic nu se scrie înainte de `confirma`, `porneste desktop` e refuzat), rularea la oră fixă (amintirea și `hello`, câte o singură dată), fereastra (oprește, sarcină nouă, ștergere la care renunți) și amintirea pe bara desktopului. Captura e `tests/screens/planificate.png`.
  - Trec și `desktop`, `repornire`, `lansator`, `ajutor`, `servicii`, `copii` și `f1`. Capturile schimbate doar la oră le-am pus la loc. Captura `repornire` era veche și am păstrat-o pe cea nouă: anunțul de repornire apare ca înainte.
- Nimic instalat.

**Urmează:** coada #63 — Kronos „rezumă documentul”.

## Gata — răspunsul centrului la #58 aplicat: agenda intră în copiile de rezervă (`wip/tuf-agenda-copii` commit `3ddcd22`, din `wip/tuf-compara`)

- Copiile de rezervă de la #39 iau acum și dosarul `agenda`. Lista e `documente`, `config`, `sincron`, `agenda`.
  - Se copiază doar fișierul agendei, care e deja criptat. Cheia lui rămâne doar în seif.
  - Lista neagră e neschimbată: `*.cheie`, tokenurile și `firmware/` nu se copiază niciodată.
- **Test QEMU `copii`:** are acum și un fișier de agendă. Copia are 9 fișiere în loc de 8, iar „pune la loc tot” aduce și agenda înapoi. Trece. Captura s-a schimbat doar la ore și a fost pusă la loc.
- Ajutorul „Copii de rezervă” și planul `P6-TUF-60.md` spun asta.
- **Răspunsul pentru #34 (Wi-Fi)** e notat: prima țintă e placa Intel a TUF, întâi WPA2 cu parolă, firmware-ul îl aduce Adrian. Îl aplic când ajung la codul Wi-Fi.

**Urmează:** coada #62 — gestionarul de sarcini planificate (schimbările 🟡, cu „Sigur?”).

## Gata — coada #61: compararea fișierelor și dosarelor, GATA (`wip/tuf-compara` commit `dc460f3`, din `wip/tuf-git`; plan `P6-TUF-63.md`)

- **„Compară fișiere și dosare”** (programul `diferente`; numele `compara` rămâne comanda mică a sistemului pentru rapoarte).
  - **Două fișiere text,** una lângă alta: roșu = doar în primul, verde = doar în al doilea, galben = rând schimbat. n / p sare la diferența următoare sau precedentă.
  - **Fișierele binare** sunt doar spuse „la fel” sau „diferite”.
  - **Două dosare,** cu subdosarele: lista cu ce e doar într-o parte, ce diferă și ce e la fel. Enter pe un fișier diferit îl deschide, Esc te întoarce la listă.
  - **Din terminal și pentru agent:** `diferente --text <a> <b>` scrie diferențele exact ca `diff -u`, sau lista la dosare. Codul de ieșire e 0 = la fel, 1 = diferite, 2 = eroare.
- **Modulul de comparare** (`user/src/diff.rs`, algoritmul lui Myers) e comun și îl va folosi și `git diff` de la #60.
- **Verificat și pe TUF, nativ, față de `diff` de pe Linux:**
  - 400 de perechi aleatoare: tot timpul cel mai mic număr de rânduri schimbate, iar fișierul refăcut din diferențe e exact al doilea;
  - alte 300 de perechi: ce scriem noi, aplicat cu `patch`, dă exact al doilea fișier.
- **Ajutor:** pagină nouă „Compararea fișierelor și dosarelor”.
- **Teste QEMU:**
  - `diferente` (nou), 22 de verificări: fișiere diferite, la fel și binare; dosare cu fișiere doar într-o parte, diferite, într-un subdosar și cu un dosar doar în A; un dosar comparat cu un fișier e refuzat; fereastra cu lista, Enter, vederea în două coloane și n. Captura e `tests/screens/diferente.png`.
  - Trec neschimbate `lansator`, `ajutor` și `f1`. Captura `f1` s-a schimbat doar prin pagina nouă.
- **Nimic instalat** pe TUF. Pentru verificare am folosit doar `diff` și `patch`, care erau deja pe TUF.
- **Notă:** GitHub a refuzat o dată împingerea ramurii cu o eroare de server (`commit_refs_rules`); a doua oară a mers.

**Urmează:** coada #62 — gestionarul de sarcini planificate. Schimbările sunt 🟡 și cer „Sigur?”. #60, clientul Git, așteaptă răspunsurile la plan; între timp pot începe pașii 1–3, care sunt doar locali.

## Gata (planul) — coada #60: clientul Git în OS, PLANUL e gata de citit (`wip/tuf-git` commit `7c2e9d5`, plan `docs/plans/P6-TUF-62.md`)

- **Ce propun:** un program `git` în OS care lucrează cu depozite Git obișnuite (dosarul `.git`), deci același depozit de pe stick merge și cu Git-ul de pe Windows sau TUF.
- **În 6 pași, fiecare cu testul lui:**
  1. citire locală: ramuri, `log`, `show`, inclusiv obiectele împachetate;
  2. `status` și `diff`, cu modulul de comparare de la #61;
  3. commit local, scris așa încât `git fsck` și `git status` de pe TUF să-l accepte;
  4. `clone` și `pull` prin HTTPS-ul nostru, doar „fast-forward”: dacă ramurile s-au despărțit, refuză cu un mesaj clar;
  5. `push` 🟡: fără force, doar pe ramurile permise, cu „Sigur?”;
  6. fereastra, ajutorul și intrarea în lansator.
- **De la zero:** SHA-1 (folosit doar pentru numele obiectelor), obiectele, indexul, pachetele cu delte și protocolul HTTP al lui Git. Le scriu după documentația publică a formatelor, fără să citesc codul lui Git, care e GPL.
- **Ce rămâne pe dinafară în prima versiune:** merge în trei părți, rebase, SSH, LFS și depozitele SHA-256.

### Întrebări pentru centru (#60) — încep oricum pașii 1–3 (doar local, fără rețea) după #61
1. **Push: unde are voie?** Propun doar ramuri `os/*` din depozitele lui Adrian, într-o listă albă (`/usb/config/git.conf`). Niciodată `main`, niciodată force.
2. **Tokenul:** același `github.token` din seif sau unul separat, doar pentru Git?
3. **Unde stau depozitele în OS:** propun `/usb/proiecte/<nume>/`.
4. **Autorul commit-urilor:** „Adrian <adriancu91@users.noreply.github.com>”, scris în setări, sau alt nume?
5. **Ordinea:** pașii 1–3 acum, iar 4–5 după răspunsurile la 1–2. De acord?

**Urmează:** coada #61 — compararea de fișiere și dosare (diff vizual). Modulul ei de comparare îl va folosi și `git diff`.

## Gata — coada #59: înregistrarea audio, GATA în QEMU (`wip/tuf-inregistrare` commit `8815b23`, din `wip/tuf-agenda`; plan `P6-TUF-61.md`)

- **„Înregistrare audio”** înregistrează de la microfonul plăcii de sunet sau, dacă nu are, de la intrarea de linie.
  - Salvează un fișier WAV (48 kHz, 16 biți, stereo) în `inregistrari/inregistrare-NNN.wav` pe stick, care se ascultă cu `player`.
  - Fereastra are un buton mare Pornește / Oprește, ceasul și o bară de nivel. Esc salvează ce era în curs. Cel mult 10 minute.
  - Din terminal: `inregistrare 5` (secunde) sau `inregistrare 5 fisier.wav`. Nu scrie peste un fișier care există.
- **Driverul plăcii (HDA) știe acum și intrarea:**
  - găsește singur drumul de la microfon la convertorul de intrare și pornește un flux de intrare separat de cel de redare;
  - în QEMU, cu `hda-micro` găsește microfonul, cu `hda-duplex` intrarea de linie;
  - `sunet` arată și intrarea.
- **Siguranță:**
  - doar programele sistemului pot înregistra; un modul instalat e refuzat, chiar dacă are dreptul la sunet;
  - jurnalul scrie cine a pornit înregistrarea;
  - o înregistrare pe care n-o mai citește nimeni se oprește singură după 2 secunde.
- **Ajutor:** pagină nouă „Înregistrarea audio”.
- **Teste QEMU:**
  - `inregistrare` (nou), 15 verificări:
    - drumul microfon → convertor;
    - 2 secunde din terminal dau un WAV corect de 382 384 octeți, scris chiar de placă: inelul pornește umplut cu un model cunoscut, iar acesta a dispărut;
    - fișierul temporar e șters; un fișier existent și 0 secunde sunt refuzate;
    - fereastra înregistrează și salvează `inregistrare-001.wav`; captura e `tests/screens/inregistrare.png`;
    - oprirea singură merge.
  - Trec neschimbate `sunet`, `player`, `video`, `dispozitive`, `lansator`, `ajutor` și `f1`. Captura `f1` s-a schimbat doar prin pagina nouă.
- **De știut:**
  - în QEMU microfonul dă doar liniște, așa că nivelul e 0 %. S-au verificat drumul, ritmul și scrierea de către placă, nu un sunet real;
  - pe laptop (codec Realtek) trebuie încercat cu centrul, pentru că microfonul intern poate cere un reglaj în plus (VRef sau câștig);
  - pe hardware real placa pornește doar cu `sunet porneste`, ca până acum.
- **Nimic instalat** pe TUF pentru sarcina asta.
- **Notă despre ramuri:** commit-ul a ajuns întâi din greșeală pe `wip/tuf-agenda`, local, nu pe server. L-am mutat pe ramura lui; `wip/tuf-agenda` e la `802e818`, ca pe server.

**Urmează:** coada #60 — clientul Git în OS. Întâi planul (`P6-TUF-62.md`), pe care îl citește centrul.

## Gata — coada #58: agenda și contactele, criptate prin seif, GATA (`wip/tuf-agenda` commit `802e818`, din `wip/tuf-editor-imagini`; plan `P6-TUF-60.md`)

- **„Agenda și contacte”** are două file:
  - Agenda: evenimente cu dată, oră dacă vrei și text;
  - Contacte: nume, telefon, e-mail, notă.
- **Totul stă pe stick doar criptat,** în `/usb/agenda/agenda.cus`.
  - Cheia stă numai în seif (#26). Prima deschidere, cu seiful deschis, o face singură; nu e scrisă niciodată ca fișier.
  - Cu seiful închis agenda rămâne blocată și spune ce trebuie făcut. Fără seif nu pornește deloc.
  - Dacă fișierul e schimbat chiar și cu un octet, agenda refuză să-l deschidă.
- **În fereastră:**
  - Ctrl+N adaugă, cu data de azi deja scrisă; Enter schimbă ce e ales; Del de două ori șterge;
  - scrii ca să cauți în listă;
  - evenimentele de azi sunt albastre, cele trecute gri; data de azi ține cont de fusul orar din Setări.
- **Din terminal:** `agenda azi`, `agenda lista`, `agenda adauga 2026-12-24 18:00 Cina`, `agenda contacte [cuvânt]`, `agenda contact-nou Ion Pop, 0722…, ion@…`.
- **Intimitate:** în jurnalul sistemului fereastra scrie doar câte evenimente și contacte sunt, niciodată ce conțin.
- **Nucleul:** `agenda.cheie` e acum un nume de fișier secret, la fel ca tokenurile, vizibil doar programului care îl cere.
- **Ajutor:** pagină nouă „Agenda și contactele”.
- **Teste QEMU:**
  - `agenda` (nou), 23 de verificări, pe un seif de test cu parolă de test:
    - fără seif rămâne blocată;
    - cheia apare doar în seif și pe disc nu se vede niciun cuvânt din agendă;
    - contact nou, căutare, o dată greșită refuzată;
    - în fereastră un eveniment azi și ștergerea unui contact; captura e `tests/screens/agenda.png`;
    - cu seiful închis e blocată, redeschis arată tot, iar un octet schimbat e refuzat.
  - Trec neschimbate `seif`, `confidentialitate`, `copii`, `lansator`, `ajutor`, `f1` și `blocare`. Capturile `ajutor` și `f1` s-au schimbat doar prin pagina nouă din listă.
- **Nimic instalat** pe TUF pentru sarcina asta.

### Întrebare pentru centru (#58), nu blochează
1. Agenda (`/usb/agenda/`, fișierul e deja criptat) să intre și în copiile de rezervă de la #39? Acum lista copiilor e `documente`, `config`, `sincron`, deci agenda nu e copiată. Propun „da”, doar fișierul criptat; cheia e în seif, iar seiful nu intră în copii, cum ați cerut.

**Urmează:** coada #59 — înregistrarea audio (microfon prin HDA, fișier WAV), doar în QEMU.

## Gata — coada #57: editorul de imagini, GATA (`wip/tuf-editor-imagini` commit `ada9c14`, din `wip/tuf-prezentare`; plan `P6-TUF-59.md`)

- **„Editor de imagini”** (programul `foto`) deschide o poză PNG, JPEG sau BMP și o salvează modificată ca PNG nou, lângă ea (`nume-editat.png`). Originalul nu e atins niciodată.
- **Ce face:**
  - rotire un sfert la dreapta sau la stânga, în oglindă, răsturnată;
  - decupare: un cadru galben, restul pozei se întunecă; săgețile mută colțul, Tab sau un clic trece la celălalt colț, Enter taie;
  - mărime de la 5 % la 400 %. La micșorare face media punctelor, la mărire o trecere lină (biliniară);
  - mai multă sau mai puțină lumină, alb-negru (gri);
  - anulare a ultimilor 4 pași (u sau Ctrl+Z), salvare (s sau Ctrl+S);
  - Esc închide; dacă ceva nu e salvat, întreabă o dată și închide la al doilea Esc.
- **Se pornește:** din lansator, din Imagini cu tasta `e` (poza deschisă) sau din terminal.
- **Fără fereastră, pentru terminal și agent:** `foto <poza> -o <iesire.png> <pași>`, de exemplu `marime 50% dreapta lumina 20 decupeaza 0 0 100 80 gri`. Un fișier care există nu se scrie peste.
- **Ajutor:** pagină nouă „Editorul de imagini”, plus un rând în pagina Imagini.
- **Teste QEMU:**
  - `foto` (nou), 28 de verificări:
    - pașii fără fereastră, cu sumele de control ale pozei după fiecare pas. Le-am verificat separat pe TUF cu alt program (Python), cu același rezultat;
    - PNG-ul scris se deschide din nou, identic;
    - refuzuri: fișier existent, decupare în afara pozei, pas necunoscut;
    - în fereastră: rotire, cadrul de decupare, tăiere, mărime 80 %, anulare, gri, salvare cu Ctrl+S, Esc de două ori.
    - Captura e `tests/screens/foto.png`, cu cadrul de decupare.
  - Trec neschimbate `imagini`, `lansator`, `ajutor` și `f1`. Captura `f1` s-a schimbat doar prin pagina nouă din listă.
- **De știut:** salvează doar PNG (fără pierderi), nu JPEG.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #58 — agenda și contactele (local, pe stick, criptate prin seif).

## Gata — coada #56: exportul comenzilor și al notificărilor din panou, GATA (`wip/tuf-panou-export` commit `163f667`, din `wip/tuf-sanatate`, cea cu panoul; plan `P6-TUF-58.md`)

- **Din panou se poate păstra un fișier text** cu ce s-a apăsat (jurnalul butoanelor) și cu ce a anunțat panoul (notificările), cele vechi primele, fără adrese.
  - În clopoțel: „Descarcă toate notificările (fișier text)”.
  - În fila Jurnale: „Export comenzi + notificări”, lângă „Descarcă”, care rămâne pentru jurnalul filtrat.
  - Pe TUF, din terminal: `python3 panou.py --exporta ~/panou-export.txt` (opțional `--ce comenzi` sau `--ce notificari`).
  - Merge și când butoanele sunt oprite: jurnalul vechi se citește din fișierul lui.
- **Nimic nu pleacă din TUF:** fișierul ajunge doar în browserul care l-a cerut.
- **Pe TUF:** panoul e actualizat și repornit; exportul răspunde. Panoul de pe TUF avea exact versiunea de la #45, iar acum o are pe cea nouă.
- **Teste:**
  - `test_panou.py` 50/50, cu testul nou `test_export`: ordinea, adresele ascunse, cele trei feluri, listele goale, descărcarea cu numele fișierului, 400 pentru o cerere greșită și exportul din terminal.
  - Trec neschimbate `test_copii`, `test_sinc` și `test_sanatate`.
  - Verificat și în browser, pe un panou de probă cu un dosar separat, fără să ating notificările reale.
- **De știut:** se păstrează doar ultimele 50 de notificări (cât ținea panoul și până acum).
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #57 — editorul de imagini simplu (decupare, rotire, redimensionare, luminozitate, salvare PNG).

## Gata — coada #55: prezentarea de imagini, GATA (`wip/tuf-prezentare` commit `5a1c83c`, din `wip/tuf-blocare`; plan `P6-TUF-57.md`)

- **„Prezentare de imagini”** arată pozele unui dosar una după alta, pe tot ecranul (fără bară și fără chenar).
  - Se pornește din lansator, din terminal (`prezentare [dosar sau poză] [--secunde N]`) sau din Imagini cu tasta `f`, de la poza deschisă.
  - Fără dosar caută singură primul dosar cu poze dintre `/usb/poze`, `/usb`, `/disk/poze`, `/disk`.
  - Fiecare poză încape pe ecran, cu proporțiile păstrate, pe fond negru. Merg PNG, JPEG și BMP.
- **Taste:** Spațiu = pauză / mai departe; săgeți (sau n / p) = altă poză; Home / End = prima / ultima; + / - = mai mult / mai puțin timp pe poză (2–30 s, 5 la început); Esc = ieșire. Un clic trece la următoarea.
- Jos apar numele și numărul pozei 3 secunde după fiecare schimbare și tot timpul cât e pauză.
- **Nou în sistem:** ferestrele „pe tot ecranul” (pot folosi și alte programe mai târziu). Citirea pozelor e acum comună pentru Imagini și Prezentare, fără cod dublat.
- **Ajutor:** pagină nouă „Prezentarea de imagini”, plus un rând în pagina Imagini.
- **Teste QEMU:**
  - `prezentare` (nou): 4 poze pe disc; pornește pe tot ecranul, trece singură la următoarea, pauza oprește trecerea, săgețile, Home / End și + / - merg, Esc închide. Captura e `tests/screens/prezentare.png`.
  - Trec neschimbate `imagini`, `lansator`, `ajutor`, `desktop`, `blocare` și `f1`. Captura `f1` s-a schimbat doar prin pagina nouă din listă.
- **De știut:** pozele mici, mărite, arată în pătrățele (mărire simplă, ca să fie rapidă).
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #56 — exportul jurnalului de comenzi și al notificărilor din panou, într-un fișier text.

## Gata — coada #54: ecranul de blocare, GATA (`wip/tuf-blocare` commit `a1d1b1e`, din `wip/tuf-retea-setari`; plan `P6-TUF-56.md`)

- **„Blochează ecranul”** se pornește din lansator, din meniul Start sau din terminal (`blocare`).
  - Ascunde toate ferestrele; programele deschise merg mai departe.
  - Pe ecran rămân doar numele sistemului, ora și câmpul de parolă, cu steluțe.
- **Se deblochează doar cu parola seifului (#26).**
  - La blocare seiful se închide, iar parola bună deschide din nou și ecranul, și seiful.
  - Parola o verifică nucleul. Niciun program nu poate debloca ecranul printr-un apel; doar tastatura de pe ecranul blocat.
  - Fără seif ecranul nu se blochează, pentru că nu ar avea cu ce să se deblocheze. Apare o fereastră care spune cum se face un seif.
- **După 3 parole greșite** trebuie așteptat 30 de secunde, apoi tot mai mult.
- **Cât e blocat:**
  - tastele și clicurile nu ajung la ferestre;
  - pozele de ecran (captura, canalul live) văd doar ecranul blocat.
- **Blocare automată:** Setări > Sistem > „Blocare automată”: oprit, 5, 10, 15, 30 sau 60 de minute fără tastă și fără mouse. Merge și în terminal: `blocare dupa <minute>`. Alegerea se păstrează la pornire.
- **Ajutor:** pagină nouă „Blocarea ecranului”.
- **Reparat pe drum:** în Setări, „Navigator web” deschidea navigatorul vechi din terminal; acum deschide fereastra nouă de la #49.
- **Teste QEMU:**
  - `blocare` (nou):
    - fără seif nu se blochează;
    - cu seif se blochează, seiful se închide și captura unei ferestre e refuzată;
    - parola greșită lasă ecranul blocat, cea bună îl deblochează și deschide seiful;
    - se blochează singur după 2 s fără folosire (timp scurtat doar pentru test);
    - după 3 parole greșite nici cea bună nu merge până trec 30 s.
    - Captura e `tests/screens/blocare.png`.
  - Trec neschimbate `setari`, `seif`, `lansator`, `ajutor` și `f1`. Capturile `ajutor` și `f1` s-au schimbat doar prin pagina nouă din listă.
- **De știut:**
  - dacă uiți parola, ecranul rămâne blocat; repornirea îl deblochează, dar seiful rămâne închis;
  - ora de pe ecranul blocat folosește fusul orar din momentul blocării.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #55 — prezentarea de imagini (slideshow dintr-un dosar, pe tot ecranul).

## Gata — coada #53: setările de rețea, GATA (`wip/tuf-retea-setari` commit `585171c`, din `wip/tuf-dispozitive`; plan `P6-TUF-55.md`)

- **Fereastra „Rețea” are acum și setări:**
  - „DHCP automat” (adresa vine de la router) sau „Adresă fixă”, cu Adresă, Mască, Rută și DNS;
  - la DHCP se poate alege doar serverul DNS; gol înseamnă cel dat de router.
- **🟡 „Aplică” întreabă întâi „Sigur?”** și spune că conexiunile deschise se pot rupe. Abia la a doua apăsare schimbă pe loc.
  - Alegerea rămâne și la pornirea următoare, în fișierul de setări.
  - Nucleul refuză o mască greșită sau o rută din altă rețea.
  - O setare fixă incompletă găsită la pornire e ignorată, iar OS-ul rămâne pe DHCP.
- **„Test conexiune”, pe pași:**
  - placa și adresa;
  - ruta (ping);
  - serverul DNS (caută github.com);
  - internetul (HTTPS).
  - La fiecare pas care cade spune ce să verifici.
- **Siguranță:** doar programele sistemului pot schimba rețeaua. O aplicație instalată din magazin o poate folosi, dar nu o poate schimba.
- **Reparat pe drum:** când se schimbă serverul DNS, răspunsurile ținute minte de la cel vechi se uită. Altfel un DNS greșit părea că merge.
- **Teste QEMU:**
  - `retea-setari` (nou):
    - adresă fixă 10.0.2.50 din fereastră; fără al doilea „Aplică” nu se schimbă nimic;
    - nucleul o folosește și setările o păstrează;
    - testul de conexiune trece toți cei 4 pași;
    - cu un DNS greșit, pasul DNS spune „nu a răspuns”;
    - înapoi la DHCP din fereastră;
    - cheile sunt citite ca la pornire.
    - Captura e `tests/screens/retea-setari.png`.
  - Trec neschimbate `appnet`, `dns`, `tcp`, `web`, `ajutor`, `lansator` și `dispozitive`. Captura `appnet` e nouă, pentru că fereastra e mai mare.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #54 — ecranul de blocare cu parolă (prin seif), blocare automată după inactivitate.

## Gata — coada #52: gestionarul de dispozitive, GATA (`wip/tuf-dispozitive` commit `240c6cd`, din `wip/tuf-navigator`; plan `P6-TUF-54.md`)

- **Programul nou „Dispozitive”:** din lansator („dispozitive”, „drivere”, „hardware”). Are trei file:
  - **PCI:** plăcile și controlerele, cu numele, clasa, driverul și starea;
  - **USB:** ce e conectat, cu portul, furnizorul, viteza și driverul;
  - **Drivere:** fiecare driver, ce face, ce dispozitive folosește și dacă a pornit; plus cele care sunt mereu în nucleu (tastatura PS/2, ceasul, portul serial, ecranul).
- **Stările, pe înțeles:**
  - „pornit” = driverul nostru folosește dispozitivul. Driverul se notează abia după ce a pornit, nu când doar încearcă;
  - „nepornit” = avem driver, dar nu l-a pornit (de exemplu placa de sunet pe un calculator adevărat);
  - „fără driver”, „nu are nevoie de driver” (punți, SMBus);
  - plăcile video: imaginea vine prin firmware;
  - Wi-Fi: doar identificat.
- **Doar citire:** nu scrie nimic în dispozitive și nu atinge placa NVIDIA (îi arată doar numele).
- **Raport:** „s” salvează lista întreagă în `raport/dispozitive.txt` (pe stick sau pe disc), bun de trimis centrului.
- **Ajutor:** pagină nouă „Dispozitivele și driverele” (merge și cu F1).
- **Teste QEMU:**
  - `dispozitive` (nou), cu tastatură și mouse USB și placă de sunet: SATA, rețeaua, USB-ul și sunetul apar „pornit”; puntea gazdă „nu are nevoie”; placa video „prin firmware”; tastatura și mouse-ul USB pornite; fereastra (captură `tests/screens/dispozitive.png`), filele USB și Drivere, raportul salvat.
  - Trec neschimbate `lansator`, `ajutor`, `f1` și `hw-lista`. Captura `f1` s-a schimbat doar prin pagina nouă din lista Ajutorului.
- **Ce lipsește:** dispozitivele USB conectate după pornire apar doar dacă driverul USB le-a recunoscut (tastaturi, mouse-uri). Stick-urile băgate mai târziu încă nu apar.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #53 — setările de rețea: DHCP sau IP fix, DNS, test de conexiune.

## Gata — coada #49: navigatorul web în fereastră, GATA (`wip/tuf-navigator` commit `7a855f5`, din `wip/tuf-documente` + planul; plan `P6-TUF-51.md`)

- **Programul nou „Navigator web”:** o fereastră cu bară de adresă și butoanele Înapoi, Înainte, Reîncarcă, Acasă și Semn.
  - Titlurile se văd mari, legăturile subliniate, iar imaginile (PNG, JPEG, BMP) apar în pagină. Textul vine întâi, imaginile pe rând după el.
  - Tab trece prin legături, câmpuri și butoane; Enter deschide sau trimite. Formularele de căutare merg.
  - Istoric înapoi/înainte; Ctrl+D pune pagina la semne.
- **Răspunsurile centrului, aplicate:**
  - descărcările merg în `/usb/descarcari/`, pe disc dacă stickul nu se poate scrie; nu pornesc niciodată singure; fiecare e notată în `.de-pe-internet.txt` ca venită de pe internet, cu adresa și ora; a doua descărcare cu același nume devine `fisier-2.zip`, nu o suprascrie pe prima;
  - „Acasă” e o pagină locală cu semnele de carte;
  - în lansator, „Navigator web” deschide acum navigatorul nou; `web` rămâne comandă în terminal;
  - fără JavaScript, HTTPS doar cu certificat verificat (pagina de eroare nu are „continuă oricum”), fără parole salvate.
- **Limite v1, spuse cinstit:**
  - o descărcare se ține întreagă în memorie, de cel mult 16 MiB, și nu are încă bară de progres (planul o avea);
  - cookie-urile nu se folosesc deloc deocamdată, nici în memorie, deci site-urile cu autentificare nu merg;
  - fără rotița mouse-ului; derularea se face din taste;
  - fără CSS: se vede structura paginii, nu aspectul ei.
- **O eroare găsită și reparată pe drum:** verificarea dosarului de descărcări nu recunoștea un dosar existent, așa că a doua descărcare eșua. Testul acoperă acum două descărcări la rând.
- **Teste QEMU:**
  - `navigator` (nou), pe pagini servite local: pagina cu imaginea ei, o legătură și înapoi, două descărcări (fișierul identic, nota „de pe internet”), formularul de căutare, un semn de carte, pagina Acasă și o adresă greșită. Captura e `tests/screens/navigator.png`.
  - Trec neschimbate `web` (86 de verificări), `lansator`, `ajutor`, `magazin` și `f1`. Captura `f1` s-a schimbat doar pentru că lista Ajutorului are acum pagina „Navigatorul web”.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #52 — gestionarul de dispozitive: PCI, USB și drivere încărcate, doar citire.

## Gata — coada #51: editorul de documente simplu, GATA (`wip/tuf-documente` commit `073c880`, din `wip/tuf-tabele`; plan `P6-TUF-53.md`)

- **Programul nou „Documente”:** pentru scrisori și rapoarte. Un document nou se face singur în `/usb/documente/`.
- **Butoane sus:** Titlu, Subtitlu, Text, Listă (cu puncte), 1. Listă (numerotată), Aldin, Salvează și Export text. Au și scurtături: Ctrl+T, Ctrl+B, Ctrl+S, Ctrl+E.
- **Ce se vede pe ecran:**
  - titlul e mare și albastru;
  - cuvintele aldine sunt groase;
  - listele au puncte sau numere;
  - rândurile se rup la cuvinte.
- **Ca într-un procesor de text:** Enter într-o listă face punctul următor; Enter pe un punct gol încheie lista.
- **Salvare:**
  - fișierul se salvează întâi alături, ca să nu se piardă documentul dacă discul e plin;
  - Esc pe un document nesalvat întreabă o dată;
  - documentul e Markdown simplu, care se poate citi și în Editor;
  - „Export text” face alături un `.txt` curat, bun de trimis.
- **Ce lipsește încă:** selecția de text, copierea și anularea. Sunt pașii următori pentru suita office.
- **Teste QEMU:**
  - `documente` (nou): un document scris din taste, cu titlu, aldine, o listă și diacritice. Fișierul salvat și textul exportat sunt exact cei așteptați. La redeschidere are 5 paragrafe și butonul „Text” merge. Esc întreabă înainte să închidă fără salvare. Captura e `tests/screens/documente.png`.
  - Trec neschimbate `lansator` și `ajutor`.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #52 — gestionarul de dispozitive: PCI, USB și drivere încărcate, doar citire.

## Gata — coada #50: vizualizatorul de tabele CSV, GATA (`wip/tuf-tabele` commit `5f4fa4c`, din `wip/tuf-f1`; plan `P6-TUF-52.md`)

- **Programul nou „Tabele”:** un fișier `.csv` se deschide din Fișiere, din căutare sau din lansator („tabel”, „excel”). Primul rând e capul de tabel.
- **Sortare:** clic pe numele unei coloane sortează după ea; încă un clic sortează invers.
  - Numerele se sortează ca numere, și când sunt scrise românește: „1 234,50”, „1.500”, „99,9”.
  - Textul se sortează în ordine, fără să conteze diacriticele.
  - Celulele goale ajung la urmă.
- **Filtrare:** scrii, și rămân doar rândurile care au cuvintele, cu sau fără diacritice.
- **Navigare:** săgețile aleg rândul și mută coloanele. Rândul ales se vede întreg jos.
- **Salvare:** Ctrl+S salvează ce vezi, filtrat și sortat, lângă fișier, ca `<nume>-vedere.csv`. Fișierul original nu e atins.
- **Fișiere din Excel:** merg cele salvate cu `;` sau tab, cele în Windows-1250 (formatul vechi al Excel-ului românesc) și cele cu ghilimele, inclusiv câmpuri pe mai multe rânduri. Separatorul se ghicește singur.
- **Teste QEMU:**
  - `tabele` (nou), pe un tabel de vânzări cu toate cazurile grele: sortare crescătoare și descrescătoare după sumă; filtrul „brasov” găsește cele 2 rânduri din Brașov; fișierul salvat are exact acele rânduri, în ordine; un fișier vechi Windows-1250 se deschide. Captura e `tests/screens/tabele.png`.
  - Trec neschimbate `lansator`, `files-usb`, `cauta` și `ajutor`.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #51 — editorul de documente simplu: titluri, liste, aldine, salvare și export text.

## Gata (plan) — coada #49: navigatorul simplu, PLANUL e gata (`wip/tuf-navigator-plan` commit `99a754c`, din `wip/tuf-f1`; plan `docs/plans/P6-TUF-51.md`); codul aștept răspunsurile de mai jos

- **Ce există deja și refolosesc:**
  - navigatorul din terminal `web`, care înțelege HTML-ul în text: titluri, liste, tabele, legături, formulare și CSS de bază;
  - HTTPS cu certificatul verificat;
  - imagini PNG, JPEG și BMP.
- **Ce propun:**
  - un program nou, `navigator`, într-o fereastră, cu bară de adresă și butoanele Înapoi / Înainte / Reîncarcă / Acasă;
  - legături pe care dai clic și imagini puse în pagină;
  - descărcări cu bară de progres;
  - formulare completate în fereastră, istoric și semne de carte.
- **Ce nu face:** JavaScript, pluginuri sau redare automată de sunet și video.
- **La un certificat greșit:** pagina de avertizare nu are „continuă oricum”.
- **Pași:** 5, fiecare cu test QEMU pe pagini servite local. Scenariile `web` vechi trebuie să treacă neschimbate.

**Urmează:** #50, vizualizatorul de tabele CSV, cât aștept răspunsurile.

## Întrebări pentru centru (închise la 17:00: toate 4 „da”; aplicate în codul #49, vezi sus)
1. Descărcările merg în `/usb/descarcari/`, iar pe disc când stickul nu se poate scrie. E bine așa?
2. Ce deschide butonul „Acasă”? Propunerea mea: o pagină locală cu semnele de carte, nu un site anume.
3. Cookie-urile: propunerea mea e să rămână doar cât e deschis navigatorul, în memorie, fără să se păstreze pe stick.
4. Navigatorul nou ia locul lui „Navigator web” în lansator? `web` din terminal rămâne oricum.

## Gata — coada #48: ajutor contextual: F1 în orice aplicație deschide pagina ei din manual, GATA (`wip/tuf-f1` commit `78e8b93`, din `wip/tuf-diacritice`; plan `P6-TUF-50.md`)

- **Cum merge:** apeși F1 în orice fereastră și se deschide Ajutorul direct la pagina programului din față.
  - F1 peste editor arată pagina editorului, peste Setări pagina Setărilor. Dacă e deschis doar desktopul, arată pagina desktopului.
  - Programul din față rămâne deschis și nu primește tasta F1.
  - Un program fără pagină în manual primește pagina Ajutorului, cu mesajul „nu există o pagină pentru …”.
  - Merge pe tastatura laptopului și pe o tastatură USB.
  - În consola text, fără desktop, F1 nu face nimic.
- **Din terminal:** `ajutor pentru <program>` face același lucru.
- **Ajutor:** F1 e scris în paginile „Taste” și „Ajutorul”. Titlul paginii Aspect de la #46 l-am scurtat la „Tema și mărimea textului”, pentru că ieșea din listă.
- **Teste QEMU:**
  - `f1` (nou): F1 peste editor, peste Setări și cu doar desktopul deschis; apoi un program necunoscut. Captura `tests/screens/f1.png` arată Ajutorul deschis peste editor, la pagina editorului.
  - Trec neschimbate `ajutor` (captura actualizată pentru titlul nou), `editor`, `setari`, `desktop`, `terminal`, `keyboard`, `usb-kbd`, `keyboard-ro`, `keyboard-ro-usb`, `teme` și `diacritice`.
- **Lanțul ramurilor de azi:** `wip/tuf-monitor-24h` → `wip/tuf-teme` (#46) → `wip/tuf-diacritice` (#47) → `wip/tuf-f1` (#48). Fiecare pleacă din cea de dinainte, deci ultima le conține pe toate trei.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** în coadă, #49 (browserul simplu) cere întâi un plan. Iau #50, vizualizatorul de tabele CSV, iar planul pentru #49 îl scriu separat.

## Gata — coada #47: diacriticele românești (ă â î ș ț) în toate aplicațiile, testate, GATA (`wip/tuf-diacritice` commit `b29b8f3`, din `wip/tuf-teme`; plan `P6-TUF-49.md`)

- **Ce exista deja:**
  - tastatura românească, pe PS/2 și pe USB;
  - literele cu diacritice în font;
  - aplicațiile de scris le primeau deja: editorul, notițele, terminalul, Kronos, ceasul și jurnalele.
- **Ce am reparat:**
  - **Lansatorul, Setările și Ajutorul** primeau în căutare doar litere fără diacritice. Acum primesc orice literă, iar căutarea găsește la fel cu sau fără diacritice: „setări” e totuna cu „setari”, iar formele vechi cu sedilă (ş ţ) sunt tratate la fel.
  - **Magazinul:** căutarea primește diacritice.
  - **Prima pornire:** numele poate avea diacritice, de exemplu „Ștefan”.
  - **Desktopul:** o literă ca „ș”, tastată direct pe desktop, deschide lansatorul cu ea.
  - **Fișiere:** la redenumire, tastele săgeți nu mai apar ca semne ciudate în nume.
  - **Căutarea în fișiere** folosește aceeași regulă comună.
- **Rămas intenționat fără diacritice:** parola seifului. La deblocare tastatura poate fi pe alt aranjament și parola n-ar mai merge. Scrie asta și în `ajutor taste`.
- **Teste QEMU:**
  - `diacritice` (nou): lansatorul găsește Setări din „setări”; Setările găsesc Tema din „temă”; Ajutorul găsește pagini din „tastatură”; „ș” pe desktop deschide lansatorul.
  - În același test, editorul salvează `/disk/însemnări.txt` cu textul „Știință și țară în ăst an: Ă Â Î Ș Ț”. Textul e citit înapoi identic, iar numele cu diacritice apare corect pe disc. Captura e `tests/screens/diacritice.png`.
  - Trec neschimbate `lansator`, `setari`, `ajutor`, `editor`, `prima-pornire`, `cauta`, `files-usb`, `magazin`, `desktop` și `teme`.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #48 — ajutor contextual: F1 în orice aplicație deschide pagina ei din manual.

## Gata — coada #46: teme de culoare (întunecat / luminos, fără roz) și mărimea textului, GATA (`wip/tuf-teme` commit `ac2390e`, din `wip/tuf-monitor-24h`; plan `P6-TUF-48.md`)

- **Unde se alege:** în Setări e un panou nou, „Aspect”, cu două rânduri. Se găsește și dacă scrii „tema” sau „litere” în căutarea setărilor.
  - **Tema:** întunecată, adică albastrul închis de până acum, sau luminoasă, adică gri-albastru deschis. Nicăieri nu e roz.
  - **Mărimea textului:** normal sau mare. Textul mare face literele de o dată și jumătate mai mari pe bară, în meniul Start și în lansator.
  - Se apasă „schimbă”, apoi Salvează. Alegerea rămâne și după repornire, în `config/settings.toml`.
- **Ce se schimbă și când:**
  - ramele ferestrelor și fundalul se schimbă pe loc;
  - desktopul, adică bara, meniul Start și logo-ul, se schimbă în cel mult 2 secunde;
  - lansatorul se schimbă la următoarea deschidere.
  - Celelalte aplicații, de exemplu editorul și monitorul, își păstrează deocamdată culorile lor.
- **Teste QEMU:**
  - `teme` (nou): alegerea se face cu clicuri în Setări; ramele trec pe luminos; fișierul de setări de pe disc are cheile noi; desktopul se redesenează luminos cu litere mari. Captura `tests/screens/teme.png` arată meniul Start deschis.
  - Trec neschimbate `desktop`, `lansator`, `setari`, `cadere`, `repornire`, `putere`, `drepturi-aplicatii`, `seif`, `prima-pornire` și `ajutor`. Tema întunecată păstrează exact culorile vechi; în capturi s-au schimbat doar ceasul și, în `setari.png`, panoul nou din listă.
- **Ajutor:** pagina nouă `ajutor aspect`, cu trimiteri din paginile Setări și Desktop.
- **Nimic instalat** pe TUF pentru sarcina asta.

**Urmează:** coada #47 — diacriticele românești (ă â î ș ț) în toate aplicațiile, testate.

## Gata — coada #45: raportul de sănătate la pornire, trimis în panou, GATA (`wip/tuf-sanatate` commit `f6bca93`, din `wip/tuf-copii-tuf`, cea cu panoul; plan `P6-TUF-47.md`)

- **Ce verifică OS-ul la fiecare pornire:** 9 lucruri, fiecare cu „bun”, „atenție” sau „rău” și o explicație:
  - discul și stick-ul: dacă sunt montate, spațiul liber și dacă se poate scrie pe ele;
  - memoria, rețeaua (adresa de la DHCP), ceasul și temperatura;
  - **ce a picat:** programele căzute de la pornire și rapoartele de cădere rămase pe stick sau disc, cu ora lor;
  - erorile și avertismentele din jurnal;
  - serviciile oprite din Setări.
- **Unde ajunge:** OS-ul trimite raportul o dată la pornire, după prima stare primită de panou. Panoul îl arată în fila „Acum”, în cardul „Sănătatea OS-ului la pornire”, cu pornirile de dinainte sub el. Un rând „rău” dă și o notificare.
  - Raportul e semnat cu aceeași cheie ca stările.
  - Pe OS se vede oricând cu comanda `sanatate`, care e verde, adică doar citește, și a intrat și în catalogul panoului.
- **Teste:**
  - `test_sanatate.py`: 4 teste, toate trec.
  - Scenariul QEMU `sanatate` (nou): rândurile pe mașina de test, panoul de test primește 200, o cheie greșită primește 403, iar după test panoul a păstrat exact raportul așteptat.
  - Trec neschimbate `panou`, `aplicatii`, `copii-tuf` și toate suitele Python (panou 49, copii, sinc).
  - Am verificat cardul și în browser, pe un panou de probă, cu rânduri bune, de atenție și rele; pe ecran îngust rândurile se rup frumos.
- **Pe TUF:** panoul e actualizat și repornit. Raportul apare când OS-ul din QEMU are această ramură, adică după unire și o imagine nouă.
- **Notă despre ramuri:** #42–#44 sunt pe lanțul fără panou (`wip/tuf-kronos-os` → `wip/tuf-editor` → `wip/tuf-monitor-24h`). #45 pleacă din `wip/tuf-copii-tuf`, pentru că are nevoie de panou. Toate se unesc fără să se calce, pentru că ating fișiere diferite, cu excepția listelor de teste.

**Urmează:** coada #46 — teme de culoare pentru desktop (întunecat / luminos, fără roz) și mărimea textului.

## Gata — coada #44: istoricul pe 24 h al temperaturii și memoriei GATA (`wip/tuf-monitor-24h` commit `eba2735`, din `wip/tuf-editor`; plan `P6-TUF-46.md`)

- **Înregistrarea:** sistemul notează singur o dată pe minut temperatura procesorului, memoria folosită și încărcarea procesorului. Merge și când monitorul e închis și păstrează ultimele 24 h.
  - Temperatura vine din citirea senzorului procesorului; nu se scrie nimic în procesor.
  - Datele stau în `/etc/istoric-sistem.txt`.
  - La fiecare 10 minute se face o copie în `/disk/config/istoric-sistem.txt`, ca ziua să rămână și după o repornire. La pornire se iau înapoi doar măsurătorile mai noi de 24 h.
- **Monitorul:** tasta `i` sau butonul „24 h” arată două grafice pe ultimele 24 h, temperatura și memoria, cu repere „-24 h / -12 h / acum”. Fără senzor scrie de ce, de exemplu în mașina virtuală.
- **Ramura `wip/tuf-monitor` adusă aici:** P6-TUF-09, graficele pe 60 s și butonul Oprește, lipsea din lanțul ramurilor mele. Am unit-o în ramura nouă, cu conflictele rezolvate păstrând ambele părți.
- **Teste QEMU:**
  - `istoric` (nou): formatul fișierului; o zi salvată pe disc e luată înapoi fără măsurătoarea de acum 25 h; măsurătoarea nouă se adaugă; copia de pe disc se rescrie; monitorul arată vederea 24 h (captura `tests/screens/istoric.png`).
  - Trec și `monitor` (captura actualizată, are butonul nou) și `ajutor`.
- **Pe TUF:** temperaturile reale apar după unire și o imagine nouă pe stick, pe placa reală. QEMU nu are senzor.

**Urmează:** coada #45 — raport automat de sănătate la pornire (disc, memorie, rețea, ce a picat), trimis în panou.

## Gata — coada #43: editorul cu lista dosarului și coș la suprascriere GATA (`wip/tuf-editor` commit `c88bf23`, din `wip/tuf-kronos-os`; plan `P6-TUF-45.md`)

- **Deschide (Ctrl+O) și Salvează ca** arată acum lista dosarului: întâi dosarele, apoi fișierele, iar `..` urcă un nivel.
- **Alegerea fișierului:**
  - butoanele Stick / Disc sau tasta Tab schimbă locul; un stick lipsă scrie „(nu e pus)”;
  - Sus/Jos sau clic aleg un rând; la Deschide, începutul numelui scris alege singur rândul;
  - Enter intră în dosar sau deschide fișierul;
  - un `/` scris primul înlocuiește toată calea, ca înainte.
- **Coșul:** când salvezi peste un fișier, varianta lui de dinainte merge în `.cos/editor/<dată-oră>/…` pe stick sau pe disc.
  - Se întâmplă o singură dată pentru fiecare fișier deschis, ca salvările repetate să nu umple coșul.
  - Dacă mutarea în coș nu merge, fișierul nu se înlocuiește deloc.
- **Salvează ca peste alt fișier care există** cere Enter a doua oară. Conținutul vechi al acelui fișier merge tot în coș.
- **Teste QEMU:**
  - `editor-fisiere` (nou): două salvări peste a.txt lasă o singură variantă în coș, cea veche. Deschide navighează prin listă până la scrisori/c.txt. Salvează ca peste b.txt cere confirmare, iar b vechi ajunge în coș. Captura: `tests/screens/editor-fisiere.png`.
  - Trec neschimbate `editor`, `editor2` și `ajutor`.

**Urmează:** coada #44 — monitorul: istoricul temperaturilor și al memoriei pe 24 h, salvat pe disc.

## Gata — coada #42: Kronos în fereastră pe desktopul OS-ului GATA (`wip/tuf-kronos-os` commit `1859f80`, plan `P6-TUF-44.md`)

- **Ce face:** `kronos --fereastra` deschide o fereastră „Kronos” pe desktop, pe procesor. Întrebarea se scrie jos, cu Enter. Răspunsul apare în bule: întrebarea în dreapta, răspunsul în stânga, cele noi jos.
- Modelul se încarcă o singură dată. Fereastra apare imediat, cu „Se încarcă modelul...”.
- Istoricul e același fișier ca la `kronos --conversatie`: `/usb/kronos/conversatie.txt`.
- **„Șterge conversația”:** prima apăsare cere „Sigur?”. A doua mută istoricul în `conversatie-vechi-N.txt`, deci nu se pierde nimic.
- **Pornire:** în lansator e „Kronos (conversație)”, adică programul nou `kronos-chat`, care pornește `kronos --fereastra`. Tot acolo am adăugat și „Copii de rezervă”, care lipsea. Pagina de ajutor Kronos are acum butonul Deschide spre fereastră.
- **Cod:** generarea unui răspuns e scoasă într-o singură funcție, folosită și de `--conversatie` și de fereastră, ca să nu existe două variante.
- **Teste QEMU:**
  - `kronos-fereastra` (nou): două întrebări tastate în fereastră, două răspunsuri în istoric și captura cu bulele (`tests/screens/kronos-fereastra.png`). „Șterge” apăsat o dată nu mută nimic; a doua oară mută istoricul identic. Esc iese cu 0. `kronos-chat` pornește.
  - Trec și `kronos-kgr` (cu `--conversatie`), `lansator`, `ajutor`.
- **Limită:** cât timp Kronos generează, fereastra scrie „Kronos se gândește...” și nu primește taste. Cu modelul mare durează câteva secunde.
- **Pe TUF:** fereastra apare în QEMU-ul de pe TUF după unirea ramurii și o imagine nouă.

**Urmează:** coada #43 — editorul: deschidere și salvare pe stick și pe disc, cu coș la suprascriere.

## Gata — coada #39: copii de rezervă GATA, toate cele 4 trepte (`wip/tuf-copii` commit `086c710` = OS; `wip/tuf-copii-tuf` commit `128f35b` = OS + panou; plan `P6-TUF-41.md`)
- **Treapta 2, copiile programate:**
  - serviciul nou `copii` (în Setări > Pornire, se poate opri);
  - face o copie o dată pe zi, sau la câte ore scrie `ore = ...` în `config/copii.toml`;
  - nu în primele 5 minute după pornire și nu cât placa e ocupată;
  - una ratată se face la prima ocazie.
- **Treapta 3, copia pe TUF:**
  - fiecare copie pleacă și spre panou, într-o arhivă separată, fără seif (cum a cerut centrul);
  - pleacă în bucăți de 1 MiB, semnate cu o cheie derivată din cheia copiilor;
  - panoul o deschide, verifică fiecare fișier și refuză seiful, cheile și `firmware/`; abia apoi o păstrează în `~/CyberCopii/`;
  - păstrarea pe TUF are aceeași regulă ca pe stick (7, plus una pe săptămână timp de 4 săptămâni, restul în coș);
  - dacă TUF nu o primește, copia de pe stick rămâne, iar în jurnal apare de ce.
- **Proba săptămânală:** pe TUF, cea mai nouă copie se deschide și se verifică din nou. Dacă pică, apare o notificare în panou.
- **Treapta 4, aplicația „Copii de rezervă”:**
  - lista copiilor, „Fă o copie acum”, „Verifică”, „Pune la loc tot” (cere „Sigur?”);
  - pagina din Ajutor;
  - în panou, fila se numește acum „Sincronizare și copii”.
- **Teste:**
  - QEMU TRECUTE: `copii` (cu fereastra și captura ei), `copii-tuf` (3 copii trimise și verificate pe TUF, cea cu seif refuzată, cheie străină refuzată), plus regresiile `aplicatii`, `panou`, `sinc`, `servicii`, `seif`, `stres`, `ajutor`;
  - Python: `test_copii.py` 9/9, `test_panou` și `test_sinc` OK;
  - pagina am încercat-o în browser.
- **Panoul de pe TUF e actualizat.** Copiile rămân oprite până există cheia (`os-qemu.sh pregateste` o face și o pune pe stickul OS-ului din QEMU). Nu am rulat-o acum, ca să nu schimb ISO-ul serviciului.

**Urmează:** #42, Kronos în OS: fereastra de chat pe desktop-ul OS-ului.

## Gata — coada #39, treapta 1: copiile criptate de pe stick (`wip/tuf-copii` commit `62dda09`)
Am primit răspunsurile centrului de la 15:13 și am început codul.
- **Comenzile din OS:** `copii acum` face o copie, `copii` arată lista, `copii verifica <copie>` o verifică, `copii pune-la-loc <copie> [fișier]` pune la loc tot sau un fișier, `copii cheie` face cheia o singură dată.
- **Ce intră:** `documente`, `config`, `sincron` și seiful (doar pe stick).
- **Ce nu intră niciodată (lista neagră din cod, cu test):** dosarul `firmware/`, `claude.cheie*`, `github.token`, `cyber.rw`, orice `*.cheie`.
- **Cum arată o copie:** `/usb/copii/copie-AAAALLZZ-HHMMSS.cc`, o arhivă `tar` criptată cu ChaCha20-Poly1305 pe bucăți de 256 KiB, cu cheia proprie a copiilor.
  - Cheia se ia din seif când e deschis, altfel din `/usb/hub/copii.cheie`.
  - Înăuntru, întâi `CUPRINS.txt` (SHA-256 pentru fiecare fișier), la sfârșit `GATA.txt`.
- **Verificarea:** după scriere, copia se citește înapoi de pe stick și se compară fișier cu fișier. Abia apoi primește numele final.
- **Punerea la loc:**
  - întâi se verifică toată copia;
  - fiecare fișier se scrie alături și ia locul celui vechi doar dacă suma e bună;
  - cel vechi merge în coș (`/usb/.cos/copii/`);
  - căile cu `..` sunt refuzate.
- **Păstrarea:** ultimele 7, plus câte una pe săptămână, 4 săptămâni. Restul merge în coș.
- **Disc plin:** fără loc (cu 64 MiB rezervă), copia nu începe.
- **Pe orice calculator:** `tools/copii-deschide.py <copie> <cheie>` o deschide într-un `.tar` simplu, care se deschide cu 7-Zip sau `tar`.
- **Teste:**
  - scenariul QEMU nou `copii` a TRECUT: copia verificată; refuzate octetul stricat, copia tăiată, cheia greșită, copia fără GATA.txt și calea cu `..`; un fișier și apoi toate puse la loc, cu cele vechi în coș; 8 copii devin 7; disc plin;
  - după test, copia a fost deschisă pe TUF cu `tar`, cu sumele verificate, iar cheia greșită a fost refuzată;
  - regresiile `seif`, `servicii` și `stres` au TRECUT.
- **De știut:** fără cheie, copiile nu se mai deschid. Cheia trebuie pusă și în seif. Pe stick există ca fișier doar până se unesc ramurile (ca la sincronizare).

**Urmează:**
- treapta 2: copiile programate (serviciul `copii` în Setări > Pornire);
- treapta 3: copia pe TUF, fără seif;
- treapta 4: aplicația `copii`, pagina din Ajutor și vederea din panou cu proba săptămânală.

## Gata — coada #41: fila „Aplicații” GATA, pornește o aplicație și arată captura ei (`wip/tuf-aplicatii` commit `5e8f13e`, plan `P6-TUF-43.md`)
- **Cum se folosește:**
  - în panou, fila „Aplicații și unelte” are acum sus cardul „Pornește și arată”, cu câte un buton pentru 22 de aplicații (Setări, Fișiere, Monitor, Ceas, Editor…);
  - la clic, OS-ul din QEMU pornește aplicația, așteaptă să se deseneze, face o captură a ecranului, închide aplicația și trimite poza în panou;
  - poza apare lângă butoane, cu mărimea și vârsta ei.
- **Siguranța:**
  - merg doar aplicațiile care doar arată lucruri; nucleul are lista lui și refuză orice altceva (putere, seif, actualizări, agent, Kronos, magazin);
  - captura e semnată cu cheia panoului, iar numele aplicației e semnat și el;
  - panoul păstrează doar ultima poză a fiecărei aplicații, pe TUF.
- **Teste:**
  - scenariul QEMU nou `aplicatii` a TRECUT: Setări pornită, captura de 1280×800 primită de panou, Setări închisă, „putere” refuzat;
  - panoul: 49/49 (3 teste noi);
  - regresiile `panou`, `servicii` și `desktop` au TRECUT;
  - am încercat pagina în browser: butonul, „aștept captura nouă…” și poza care apare.
- **Panoul de pe TUF e actualizat.** Butoanele vor merge după ce ramurile se unesc și OS-ul din QEMU primește o versiune care are comanda `arata`. Până atunci, OS-ul de acum o refuză. Nu am schimbat ISO-ul serviciului.
- **Ramura:** `wip/tuf-aplicatii` unește `wip/tuf-panou-v3` (panoul) cu `wip/tuf-stres` (linia OS-ului, care are captura de la #16), deci le conține pe amândouă.

**Urmează:** #39 (centrul a răspuns), apoi #42.

## Gata — coada #40: testele de stres GATA, cu 3 reparații (`wip/tuf-stres` commit `4fa5ab5`; sincronizarea pe `wip/tuf-sinc` commit `6566f38`; plan `P6-TUF-42.md`)
- **Scenariul QEMU nou `stres`, TRECUT:**
  - nume ciudate: spații, diacritice, 200 de caractere, emoji, punct la început, 12 dosare unul în altul, redenumire;
  - un fișier de 8 MiB scris și citit înapoi, cu SHA-256;
  - un fișier de setări de peste 3 KiB;
  - discul umplut până la ultimul cluster.
- **Ce am găsit și am reparat:**
  1. **Setările se puteau pierde pe disc plin.** Fișierul vechi era șters înainte să se scrie cel nou. Asta valora atât în nucleu (`servicii`), cât și în aplicații (Setări, Prima pornire, Putere, Seif). Acum se scrie întâi o copie nouă și abia apoi o înlocuiește pe cea veche. Pe disc plin, setările rămân exact cum erau.
  2. **Un fișier de setări mai mare de 2 KiB** era tăiat în tăcere de aplicații, iar la salvare se pierdeau rândurile de la sfârșit. Acum aplicațiile refuză să salveze („fișierul de setări e prea mare pentru acest program”) în loc să taie.
  3. **Seiful pe disc plin:** o intrare care nu se putea salva rămânea totuși în memorie (se vedea, dar nu era pe disc) și rămânea un fișier `seif.cus.nou`. Acum seiful revine exact la starea dinainte și se redeschide cu intrările vechi.
- **Sincronizarea, partea de pe TUF** (`test_sinc.py` 14/14):
  - nume ciudate în ambele sensuri;
  - fișiere goale;
  - un fișier de 5 MiB pe 21 de bucăți, în ambele sensuri;
  - 600 de fișiere;
  - peste 2000 de fișiere, refuzat.
- **Regresii QEMU TRECUTE:** seif, setari, servicii, prima-pornire, putere.
- `wip/tuf-stres` pleacă din `wip/tuf-pornire`; `wip/tuf-panou-v3` e la zi cu `wip/tuf-sinc`.

**Urmează:** #41.

## Gata — coada #39: copii de rezervă, PLANUL e gata (`wip/tuf-copii`, `docs/plans/P6-TUF-41.md`, commit `7da5753`)
- **Un dosar ales se copiază la ore stabilite** într-o arhivă `.tar` obișnuită (se deschide și cu 7-Zip pe Windows), pe stick (`/usb/copii/`), pe TUF (`~/CyberCopii/`, prin canalul rapid, criptat) sau pe amândouă.
- **Verificarea:**
  - în arhivă, `CUPRINS.txt` ține SHA-256 pentru fiecare fișier;
  - după scriere, arhiva se citește înapoi și se compară;
  - abia apoi primește numele final;
  - o dată pe săptămână, o „probă de punere la loc” (dacă pică, apare notificare în panou).
- **Ce se păstrează:** ultimele 7 copii, plus câte una pe săptămână, 4 săptămâni. Ce iese din listă merge în coș.
- **Siguranța:**
  - nicio copie cât placa e ocupată;
  - fără loc pe disc, copia nu începe și apare un avertisment;
  - la punerea la loc, ce se înlocuiește merge în coș (🟡).
- **Unde se vede:** aplicația nouă `copii` (listă, „Fă o copie acum”, „Pune la loc…”), comanda `copii` în shell și panoul.
- **Întrebări** (mai jos): ce dosare implicit; seiful intră sau nu; copiile de pe stick criptate sau nu; la început doar copii întregi.
- **Cod încă nu am scris.** Încep după ce centrul citește planul. Între timp trec la #40.

**Urmează:** #40, testele de stres QEMU pentru uneltele noi.

## Gata — coada #38: gestionarul de pornire GATA (`wip/tuf-pornire`, plecată din `wip/tuf-wifi-plan`, commit `00ccdd5`, plan `P6-TUF-40.md`)
- **Ce pornește cu OS-ul**, fiecare cu pornit / oprit:
  - desktopul grafic (oprit = consola text);
  - verificarea actualizărilor;
  - consola de la distanță;
  - comenzile din hub;
  - fereastra seifului.

  Lista automată de teste și revenirea la versiunea veche se văd cu „mereu”: țin de siguranță și nu se opresc de aici.
- **În Setări, panoul nou „Pornire”:** prima apăsare pe Oprește / Pornește îl face galben, „Sigur? Da”, iar a doua salvează. Se aplică la următoarea pornire. Celelalte setări din fișier rămân neatinse.
- **În shell:** `servicii`, `servicii opreste <nume>` și `servicii porneste <nume>`. Pentru `revenire` și pentru un nume necunoscut, comanda refuză.
- La pornire, jurnalul spune ce e oprit.
- **Teste QEMU TRECUTE:**
  - `servicii` (shell-ul, apoi Setări > Pornire cu două apăsări; nucleul citește aceeași cheie), captura `tests/screens/servicii.png`;
  - regresii: desktop, setari, drepturi-setari, seif, prima-pornire.
- **Când se unește ramura panoului,** intră în listă și `panou` (trimiterea stării la pornire).

**Urmează:** #39, copii de rezervă (întâi planul).

## Gata — coada #37: conversația cu Kronos păstrată pe TUF + „Șterge conversația” GATA (`wip/tuf-panou-v3`, commit `d58204f`, plan `P6-TUF-39.md`)
- **Chatul nu se mai pierde** la o repornire a panoului. Fiecare întrebare cu răspunsul ei se scrie pe TUF, în `~/.local/share/cyber-panou/kronos-istoric.jsonl`. Conversația stă doar pe laptop, nu în hub și nu în repo.
- **În fila Kronos:** conversația păstrată (cu ora), apoi întrebările încă pe drum.
- **Butonul „Șterge conversația”** cere întâi „Sigur?” și șterge fișierul. Întrebările încă pe drum nu se șterg.
- **Teste:** `test_panou.py` 46/46: păstrarea și după repornire, adresele ascunse, ștergerea, refuzul fără „Da”.
- **Verificat în browser** pe un panou de probă: conversația, dialogul și chatul gol după ștergere.
- Panoul de pe TUF e actualizat.

**Urmează:** #38, gestionarul de pornire (ce servicii pornesc cu OS-ul).

## Gata — coada #36: notificările din panou GATA (`wip/tuf-panou-v3`, commit `6a16014`, plan `P6-TUF-38.md`)
- **Un clopoțel în antetul panoului** arată câte notificări sunt necitite. La clic se deschide lista cu ultimele 20.
- **Pentru fiecare notificare nouă apare un mesaj scurt în colț**, care dispare după 15 s.
- **Ce anunță:**
  - un record nou (din `placa/record.json`);
  - un test pe placă terminat (raportul nou, cu rândul REZULTAT);
  - „OS-ul nu mai trimite” / „OS-ul trimite din nou”;
  - „Laboratorul TUF nu a mai scris în raport de peste 3 ore” / „scrie din nou”.
- **Doar în pagină:** fără e-mail, nimic nu pleacă din TUF. Adresele rămân ascunse și aici.
- **Serverul panoului ține minte** ultimele 50 de notificări într-un fișier, deci după o repornire anunță ce s-a schimbat cât a fost oprit. La prima pornire doar notează starea, ca să nu anunțe dintr-odată tot ce era deja.
- **Teste:** `test_panou.py` 45/45 (2 noi).
- **Verificat în browser** pe un panou de probă: clopoțelul (4 → 0 după clic), lista și mesajele din colț.
- Panoul de pe TUF e actualizat.
- `wip/tuf-panou-v3` e acum la zi cu `wip/tuf-sinc`, adică are fila Jurnale, Sincronizarea și Notificările.

**Urmează:** #37, istoricul Kronos păstrat pe TUF și „șterge conversația”.

## Gata — coada #33: sincronizarea OS ↔ TUF GATA în cod (`wip/tuf-sinc`, commit `5cd638b`; are și fila Jurnale de la #35)
Am pornit după răspunsurile centrului (14:39): dosarele `/usb/sincron` ↔ `~/CyberSync`, criptare ChaCha20-Poly1305 cu cheie proprie, ștergeri doar după clic 🟡.
- **În OS** (comanda `sinc`):
  - `sinc acum` face o rundă; `sinc <minute>` repetă rundele; mai sunt `sinc opreste` și `sinc stare`.
  - OS-ul pornește mereu runda, doar spre adrese din rețeaua de acasă, și nu pornește nicio rundă cât placa e ocupată.
  - Un fișier luat de pe TUF se scrie întâi ca `.sinc-nou` și se verifică cu SHA-256. Abia apoi primește numele adevărat, iar versiunea veche merge în `/usb/.cos/sinc/`.
- **Pe TUF** (`tools/panou/sinc.py`, legat de `panou.py`):
  - compară pe trei căi (OS, TUF, starea de la ultima rundă);
  - o schimbare pe o singură parte trece pe cealaltă;
  - o schimbare pe ambele părți devine conflict și nu se suprascrie nimic;
  - un fișier șters pe o parte așteaptă un clic;
  - ce se înlocuiește pe TUF merge în `~/CyberSync/.sinc-cos/`.
- **Fila nouă „Sincronizare” din panou:**
  - ultima rundă;
  - conflictele, cu butoanele „Păstrează OS” 🟡, „Păstrează TUF” 🟡 și „Amândouă” (copia de pe TUF devine `nume (TUF).ext`);
  - fișierele șterse pe o parte, cu „Șterge și pe cealaltă parte” 🟡 și „Pune la loc”;
  - fișierele sărite.

  Alegerea se aplică la runda următoare.
- **Siguranța:**
  - fiecare cerere e criptată și semnată (o cheie greșită primește 403);
  - o cerere repetată e refuzată, iar căile rele (`..`, absolute, legături simbolice) sunt refuzate pe ambele părți;
  - limitele: cel mult 64 MiB pe fișier, 2000 de fișiere și 1 GiB pe rundă.
- **Teste TRECUTE:**
  - `test_sinc.py` 10/10: tot tabelul, clicurile, rundă întreruptă și reluată, repornirea panoului;
  - QEMU `sinc` (8 verificări, plus verificarea dosarului de pe TUF după test);
  - `test_panou.py` 43/43;
  - QEMU `panou` (regresie);
  - fila verificată în browser pe un panou de probă: dialogul „Sigur?”, alegerea și „Anulează”.
- **Nepornită încă pe TUF:** panoul instalat arată „oprită: lipsește sinc.cheie”. Pornește după ce ramura intră în OS-ul din QEMU: `os-qemu.sh pregateste` face cheia pe TUF și pe stick. N-am schimbat ISO-ul serviciului QEMU, ca să nu pierd funcțiile de pe celelalte ramuri.
- **Cheia** stă deocamdată în `hub/sinc.cheie` pe stick. Se mută în seif (#26) când ramurile se unesc; e notat în plan.

**Urmează:** #36, notificările din panou.

## Gata — coada #35: fila Jurnale din panou GATA (`wip/tuf-panou-v3`, plecată din `wip/tuf-panou-comenzi`, commit `d9a0e0d`, plan `P6-TUF-37.md`)
- **Tot istoricul jurnalului OS-ului**, nu doar ultimele 20 de rânduri:
  - fiecare stare aduce ultimele rânduri, iar serverul panoului păstrează doar ce e nou (fiecare rând o dată);
  - ultimele 5000 de rânduri stau și pe disc (`~/.local/share/cyber-panou/jurnal-os.txt`, cel mult ~2 MiB), deci o repornire a panoului nu pierde istoricul.
- **Fila Jurnale are acum cardul „Caută în jurnale”**, cu:
  - sursa: jurnalul OS-ului sau butoanele panoului;
  - nivelul: toate / avertismente și erori / doar erori;
  - modulul (lista se face singură din jurnal);
  - căutare după cuvinte;
  - butonul **Descarcă** (fișier `.txt` cu aceleași filtre).

  Avertismentele apar galbene, erorile roșii. Lista se reîmprospătează singură la fiecare stare nouă, fără să piardă filtrele.
- Adresele IP și MAC rămân ascunse, și în pagină, și în fișierul descărcat.
- **Teste:** `test_panou.py` 43/43 trecute (3 noi). Panoul de pe TUF e actualizat și repornit. Am verificat în browser: 20 de rânduri din OS-ul din QEMU, 18 rânduri de butoane, filtrul „doar erori” dă 0, iar linkul de descărcare are filtrele.

**Urmează:** citesc răspunsurile centrului la #33 și lotul nou #41–#48; apoi #36, notificările din panou.

## Gata — coada #34: planul Wi-Fi GATA (doar plan; `wip/tuf-wifi-plan`, `docs/plans/P6-TUF-36.md`, commit `d56e33e`)
- **Placa TUF:** Intel AX201 (CNVi, Tiger Lake). Linux de pe TUF încarcă firmware-ul `iwlwifi-QuZ-a0-hr-b0-77.ucode`; l-am citit din jurnalul Linux, fără să ating placa. Adrian descarcă firmware-ul, care stă doar pe stick, cu SHA-256 notat.
- **Pașii:**
  - W1: pornirea plăcii și încărcarea firmware-ului;
  - W2: scanarea; în hub ajung doar numărul rețelelor și canalele, niciodată numele vecinilor;
  - W3: întâi o rețea deschisă de test, apoi WPA2, apoi WPA3 (SAE pe P-256, care există deja în `crypto/`);
  - W4: DHCP și internet prin Wi-Fi.
- **Parola rețelei stă doar în seif.** Fereastra Rețea o cere o singură dată și o pune direct acolo.
- **Teste fără placă:** vectorii oficiali IEEE 802.11 (anexa J) și un „router” imitat în Python pentru strângerea de mână. Pe placă se testează doar cu Adrian, cu „DA” la fiecare pas.
- **Întrebări** (în plan, nu mă blochează): ce placă Wi-Fi are workstation-ul (un `lspci -nn` la următorul test)? E bun un hotspot de telefon fără parolă pentru primul test? Întâi WPA2, apoi WPA3?

**Urmează:** #35, fila Jurnale din panou (căutare, filtre, descărcare).

## Gata — coada #33: sincronizarea OS ↔ TUF, PLANUL e gata (`wip/tuf-sinc`, `docs/plans/P6-TUF-35.md`, commit `7622638`)
- **Un dosar ales** (`/usb/sincron/` pe stick, `~/CyberSync/` pe TUF), prin canalul rapid, doar în rețeaua de acasă.
- **Comparația e pe trei căi** (OS, TUF și starea de la ultima rundă), deci se vede cine a schimbat ce.
- **Conflictele** (schimbat pe ambele părți) doar se arată, în fila nouă „Sincronizare” din panou, cu butoane.
- **Nimic nu se șterge automat:** o ștergere se face pe cealaltă parte doar după un clic 🟡. Ce se înlocuiește ajunge în coș.
- **Siguranța:** o cheie nouă și separată (`sinc.cheie`), conținutul criptat (ChaCha20-Poly1305) și semnat, numere de cerere care nu se repetă, căile verificate (fără `..` și fără legături simbolice), limite de mărime. Pe workstation, nicio rundă cât placa e ocupată.
- **Cod încă nu am scris**, pentru că aici se scriu fișiere și pe TUF. Încep după ce centrul citește planul (întrebările sunt mai jos). Între timp trec la #34 (planul Wi-Fi) și #35.

**Urmează:** #34, planul Wi-Fi; apoi #35, fila Jurnale din panou.

## Gata — coada #32: prima pornire GATA (`wip/tuf-prima-pornire`, plecată din `wip/tuf-ajutor`, commit `ffcb752`)
- **Un stick nou, fără setări, arată la pornire 5 pași:**
  - tastatura (română / engleză);
  - fusul orar (cu ora cum va fi);
  - numele (doar pentru salut);
  - rețeaua prin cablu (adresa sau „cablul e pus?”);
  - „Gata”, cu rezumatul.

  Enter = înainte, Backspace = înapoi, Esc = mai târziu (nu se salvează nimic, iar la pornirea următoare întreabă iar).
- **Fără parole:** pașii nu cer și nu salvează nicio parolă. Pasul de rețea spune că tokenurile și cheile merg în seif.
- Desktopul arată „Salut, <nume>!” sub logo. Programul se poate porni oricând din Start, are pagină în Ajutor și apare în lansator.
- Captura: `tests/screens/prima-pornire.png`.
- **Teste QEMU TRECUTE:**
  - `prima-pornire` (nou): Esc nu salvează nimic; pașii până la „Termină” salvează exact cele trei setări; cu setări, pașii nu mai apar;
  - regresii: `desktop`, `terminal`, `seif`, `putere`, `drepturi-aplicatii`, `lansator`, `ajutor`.

**Urmează:** #33, sincronizarea fișierelor OS ↔ TUF (întâi planul).

## Gata — coada #31: ajutorul din OS GATA (`wip/tuf-ajutor`, plecată din `wip/tuf-actualizari`, commit `5cb7abe`)
- **35 de pagini scurte, în română:** câte una pentru fiecare unealtă (Fișiere, Terminal, Editor, Seif, Drepturi, Setări, Magazin…), plus „Taste și obiceiuri”. Sunt în OS, în `/ajutor`, deci vin pe stick odată cu el.
- **Fereastra Ajutor:** subiectele în stânga, pagina în dreapta.
  - Scrii și caută singură: „parola” găsește Seiful.
  - Enter pornește programul despre care e pagina.
  - Captura: `tests/screens/ajutor.png`.
- **Din terminal:**
  - `ajutor lista`;
  - `ajutor fis` (scris pe scurt) arată pagina Fișiere;
  - `ajutor cauta <cuvinte>`.
- Lansatorul îl găsește la „help”, „manual”, „cum fac”.
- **Teste QEMU TRECUTE:** `ajutor` (nou), care verifică și că programul din fiecare pagină există. Regresii: `lansator`, `magazin`.

**Urmează:** #32, prima pornire (limbă, fus orar, nume, rețea).

## Gata — coada #25: drepturile aplicațiilor GATA (`wip/tuf-actualizari`, commit-uri `5489c4f`, `55ffa2f`)
- **Fereastra „Permite / Anulează”.** Un pachet deschis din Fișiere, sau butonul „Instalează” din Module, arată:
  - numele, versiunea și ce va putea face aplicația, în cuvinte simple („folosește internetul”, „citește dosarul /disk/documente”);
  - ce rămâne ascuns.

  „Permite” instalează și aprobă exact ce s-a arătat. „Anulează” nu instalează nimic. Captura: `tests/screens/drepturi.png`.
- **Refuzurile:** nucleul ține minte fiecare refuz al unei aplicații (ce a încercat, când). La primul refuz al unei aplicații, desktopul arată un anunț roșu pe bară, de exemplu „drepturi a fost oprit: pornirea altor programe”. Un clic deschide Setările exact la panoul de mai jos.
- **Setări > „Aplicații și drepturi”:** fiecare aplicație cu ce are voie, plus ultimele refuzuri.
  - „Retrage” scoate un drept.
  - „Permite tot” le dă înapoi.
  - Modulele de dinainte au „TOT”, iar „Restrânge” le lasă doar ce cer.
  - Captura: `tests/screens/drepturi-setari.png`.
- **Teste QEMU TRECUTE:**
  - `drepturi-aplicatii` (45 de verificări) și `drepturi-setari` (noi);
  - regresii: `setari`, `putere`, `editor`, `desktop`, `sysapps`, `lansator`, `confidentialitate`, `phase4` (acum apasă și „Permite”), `modules`, `magazin`, `seif`.
- **Rămâne, separat și mic:** un manifest și pentru programele din `/bin` ale sistemului, ca panoul să le arate și pe ele.

**Urmează:** coada nouă de la centru, #31–#40, de sus în jos.

## Gata — coada #26: seiful GATA, cu fereastra de parolă (`wip/tuf-actualizari`, commit `07fa031`)
- **Fereastra de parolă:** desktopul o deschide singur, o dată, când există un seif închis.
  - Literele apar ca `*`. Tab sau butonul „Arată” le arată.
  - Enter deschide seiful. Esc („Mai târziu”) închide fereastra; seiful rămâne închis.
  - La parolă greșită apare mesajul „parola nu deschide seiful. Mai încearcă.”, cu câmpul gol.
  - Captura: `tests/screens/seif.png`.
- **Închiderea singură:** `seif inchide-dupa 15` închide seiful după 15 minute fără folosire (0 = niciodată, și așa e implicit). Setarea se salvează în setări.
  - Cheia se șterge din memorie la cel mult 30 s după limită.
  - Niciun secret nu mai e dat după limită.
- **Teste QEMU TRECUTE:**
  - `seif`, cu 34 de verificări: tot ce era înainte, plus limita, închiderea singură, fereastra (parolă greșită apoi bună), fereastra pornită de desktop și Esc;
  - regresii: `desktop`, `sysapps`, `lansator`, `putere`, `drepturi-aplicatii`, `confidentialitate`.
- **Seiful real nu l-am creat.** Îl face Adrian cu parola lui: `seif creeaza` în terminal, apoi `seif importa`. De la următoarea pornire apare fereastra.
- **Rămâne pe mai târziu**, mic: nucleul să citească și el secretele din seif. Azi le citește doar din fișiere; tokenul pentru rapoartele automate rămâne oricum afară, cum a ales Adrian.

**Urmează:** #25, pașii rămași:
- fereastra „Permite / Anulează” la instalarea din Fișiere;
- notificarea pe desktop la primul refuz;
- panoul „Aplicații și drepturi” din Setări, cu retragere.

## Gata — SARCINA-03 (13:35): recordul oficial în panou, GATA (`wip/tuf-panou-comenzi`, commit `17e284a`)
- Panoul citește acum recordul din `placa/record.json`, sursa oficială.
- **Pastila de sus** arată recordul oficial: **43 720 simb/s · 111,8 %**, adică os-595.
- **Fila Placa** arată recordul, versiunea, piesa, data și dovada. Mai jos, cu litere mai mici: „cel mai bun cu opțiune: 44 049 simb/s · 112,6 % · --pas-q8-pmax2 (opțiune, în confirmare)”.
- Dacă `record.json` lipsește sau e stricat, panoul folosește valoarea veche.
- Testele panoului au trecut (40). Panoul instalat pe TUF e actualizat. Verificat în pagină după reîncărcare: o fereastră deschisă dinainte arată valoarea veche până la reîncărcare.

**Urmează:** #26, fereastra de parolă a seifului, apoi pașii rămași din #25.

## Gata — coada #26: seiful, pașii 1–2 GATA (`wip/tuf-actualizari`, commit-uri `7cf6f70`, `2fc0341`)
- **Mesajul lui Adrian despre #513 („verifică, mută, pornește chatul”):** era deja făcut la 13:19–13:25 (vezi secțiunea „PANOU COMPLET” de mai jos). Suma și mărimea se potrivesc, modelul e în OS-ul din QEMU, iar chatul răspunde în ~2 s.
- **Seiful** e un singur fișier criptat, `seif.cus`. Cheia vine din parola lui Adrian, prin Argon2id: 64 MiB, ~1 s, ca ghicirea să fie scumpă. Conținutul e criptat cu ChaCha20-Poly1305.
  - Cheia și secretele stau doar în memoria nucleului. La închidere sunt șterse.
  - Programele primesc un secret ca înainte: doar dacă îl cer, și doar pe acela.
  - Un octet schimbat sau o parolă greșită: seiful nu se deschide.
- **Comenzile:** `seif creeaza`, `deschide`, `inchide`, `importa` (mută `github.token`, `claude.key` etc. în seif și șterge fișierele text, după verificare), `lista` (doar numele), `schimba-parola`.
- **Teste:**
  - criptografia: BLAKE2b și Argon2id, cu vectorii din RFC și față de libargon2;
  - QEMU `seif` (nou): TRECUT, toate verificările din plan, fără fereastră;
  - regresii TRECUTE: `drepturi`, `confidentialitate`, `ghpush`, `shell`.
- **Instalat pe TUF:** `python3-argon2` (apt), doar ca a doua implementare, ca să verific Argon2id.
- **Rămân:**
  - fereastra de parolă de pe desktop, la pornire (azi parola se scrie în terminal și se vede);
  - închiderea după N minute;
  - pentru #25: fereastra „Permite / Anulează”, notificarea la refuz, panoul din Setări.
  - Seiful real **nu l-am creat**. Îl creează Adrian cu parola lui, după fereastra de parolă.

**Urmează:** fereastra de parolă a seifului, apoi pașii rămași din #25.

## Gata — SARCINA-03 GATA: panoul complet, cu butoanele și chatul cu Kronos #513 (`wip/tuf-panou-comenzi`, commit-uri `068c417`, `51939e0`, `6c5edb9`)
- **Modelul #513** a sosit prin Taildrop la 13:19. L-am verificat: 110.859.008 octeți, SHA-256 `66f734b3…5c5859`, se potrivește. E pus doar pe discul de lucru al OS-ului din QEMU de pe TUF (`~/.local/share/cyber-panou/os/`). Nu e în repo și nu e în hub; copia lui Adrian a rămas în `~/Downloads`.
  - Am scos de pe discul de lucru modelul mic de test și istoricul conversației făcut cu el.
- **Chatul din fila Kronos merge cu #513, pe procesor, fără placă.**
  - Răspunde în ~2 s, cu 48 de simboluri noi și ~100 simboluri/s, în română.
  - Exemplu: la „Ce este Cyber Universe?” a răspuns cu o propoziție fluentă, dar inventată („un asteroid din centura principală…”). Asta ține de model, nu de panou.
  - Răspunsul apare în pagină, cu timpul lui.
- **Butoanele** (gata de la 12:52) lucrează pe același OS din QEMU:
  - 🟢 rulează pe loc;
  - 🟡 v2 cere „Sigur? Da / Nu”;
  - 🔴 sunt gri, iar nucleul le refuză și el.
- **Pornesc singure la fiecare pornire a TUF:** `cyber-panou.service` (panoul) și `cyber-os-qemu.service` (OS-ul cu modelul).
- **Pe telefon:** `http://tuf:8765/` (prin Tailscale), apoi fila **Kronos** pentru chat și fila **OS** pentru butoane. Pe TUF: `http://127.0.0.1:8765/`.

**Urmează:** #26, seiful. BLAKE2b și Argon2id sunt deja gata (commit `7cf6f70`, verificate cu vectorii RFC și cu libargon2), iar nucleul seifului e în lucru. Apoi pașii rămași din #25.

PANOU COMPLET — de văzut de Adrian

## Gata — coada #25, pasul 1: drepturile aplicațiilor GATA (`wip/tuf-actualizari`, commit `117cacc`)
- **Nucleul pune singur limitele fiecărei aplicații instalate.** Programul unui modul pornește din prima clipă doar cu drepturile aprobate, oricine l-ar porni.
  - Fiecare aplicație își declară drepturile în `module.toml`: „ferestre”, „sunet”, „rețea”, „procese”, „fișiere:<dosar>:citire” etc.
  - Lista aprobată stă lângă dosarul aplicației, unde aplicația nu o vede.
- **Decizia lui Adrian de la 11:49 e aplicată:** modulele care există primesc o singură dată, automat, drepturile pe care le aveau. Orice aplicație nouă pornește fără niciun drept, în afară de dosarul ei, până la aprobare.
- **Aprobarea:** în magazin, drepturile se văd pe pagina aplicației și se aprobă prin „Sigur?”. Mai există `magazin aproba <nume>` și, în shell, `mod aproba <nume>`.
- **Actualizarea care cere mai mult** pornește cu drepturile vechi până la aprobare. Jurnalul scrie „cere drepturi noi: …”.
- **Sunetul e acum o grupă separată** (`P_AUDIO`), scoasă din „ferestre”. Pagina Confidențialitate arată „sunet”.
- **Teste:**
  - QEMU `drepturi-aplicatii` (nou): TRECUT, cu un modul de probă care încearcă pe rând fiecare drept:
    - neaprobat: are voie doar la datele lui;
    - aprobat: rețea și citire în documente;
    - mereu refuzate: scrierea în documente, dosarul config, secretul GitHub, lista lui de drepturi;
    - versiunea 2 cere „procese”: refuzat până la aprobare, apoi permis.
  - Regresii TRECUTE: `drepturi` (P6-23), `modules`, `magazin`, `confidentialitate`, `sunet`, `player`, `shell`, `sysapps`, `lansator`.
- **Rămân pentru pașii următori ai lui #25:**
  - fereastra „Permite / Anulează” la instalarea din Fișiere;
  - notificarea pe desktop la primul refuz;
  - panoul „Aplicații și drepturi” din Setări.

**Urmează:** #26, seiful (varianta (a) aleasă de Adrian: token separat, cu drepturi minime, în afara seifului). Apoi pașii rămași din #25.

## Gata — coada #24: magazinul, pașii 2, 3, 5 și 6 GATA (`wip/tuf-actualizari`, commit-uri `02d38c9`, `923bb38`, `4162abe`)
- **Fereastra „Magazin”** (în lansator, la „magazin”, „aplicatii”):
  - stânga: categoriile și „Actualizări (n)”;
  - mijloc: căutarea și lista, cu „instalat” sau „versiune nouă”;
  - dreapta: pagina aplicației (versiunea, mărimea, descrierea, drepturile cerute);
  - butonul „Instalează”, „Actualizează” sau „Șterge” cere întâi „Sigur?”.
  Captura e în `tests/screens/magazin.png`.
- **Actualizarea pe loc:** datele aplicației (dosarul ei `date/`) rămân. Fișierele noi se scriu întâi lângă cele vechi, deci o greșeală la jumătate lasă aplicația veche întreagă. Comanda: `magazin actualizeaza <nume>|tot`.
- **De pe stick:** `magazin fisier <pachet>` instalează doar dacă exact acel pachet e în catalogul semnat. Orice altceva e refuzat (nesemnat = niciodată).
- **Fără rețea:** se folosește ultimul catalog verificat, păstrat pe disc. Un catalog mai vechi decât cel știut e refuzat, ca să nu poată fi servit din nou un catalog cu probleme deja reparate.
- **Teste:**
  - QEMU `magazin`: TRECUT. Pe lângă pasul 1, verifică:
    - instalarea din fereastră după „Sigur?”;
    - salut 1.0 → 1.1, cu datele păstrate;
    - catalogul mai vechi refuzat;
    - copia păstrată folosită fără rețea;
    - pachetul străin de pe disc refuzat;
    - pachetul din catalog instalat din fișier.
  - Regresii: `modules`, `lansator` TRECUTE.
- **Pasul 4** (la ștergere, datele aplicației merg în coș) așteaptă unirea ramurilor. Coșul (`cos.rs`, #2) e pe `wip/tuf-cos` / `wip/tuf-files2`, nu pe `wip/tuf-actualizari`. Îl leg după ce sesiunea OS le unește.
- **Modelul #513** nu a sosit încă. Preluarea automată din Taildrop îl așteaptă.

**Urmează:** #25, permisiunile pe aplicații (P6-TUF-27). Fiecare modul existent primește o singură dată, automat, drepturile folosite azi; orice drept nou cere aprobare.

## Gata — coada #24, pasul 1: magazinul de aplicații, catalogul semnat GATA (`wip/tuf-actualizari`, commit `541cc7f`); SARCINA-03 așteaptă doar modelul #513
- **Programul nou `magazin`** (deocamdată doar comenzi; fereastra vine la pasul 2):
  - `magazin` sau `magazin lista`: aplicațiile pe categorii, cu mărimea, drepturile cerute și ce e deja instalat;
  - `magazin cauta <cuvinte>`;
  - `magazin instaleaza <nume>`: instalează întâi ce îi lipsește, apoi aplicația;
  - `magazin actualizari`;
  - `magazin sterge <nume>`.
- **Siguranța, cum a hotărât Adrian (nesemnat = niciodată):**
  - Catalogul e luat doar dacă semnătura e bună, cu aceeași cheie ca actualizările. Fără cheie în OS, magazinul e închis.
  - Fiecare pachet trebuie să aibă exact suma SHA-256 din catalogul semnat. `module.toml` din pachet trebuie să aibă același nume și aceeași versiune ca în catalog.
  - Un pachet refuzat nu lasă nimic pe disc.
  - Nu se instalează nimic cât `auto/teste.txt` e pe stick.
- **Catalogul:** `tools/mkcatalog.py` îl face din pachetele `.cum` și îl semnează. Adresa implicită e `cyber-magazin/releases/latest/download/`. Depozitul îl face mai târziu sesiunea OS sau Adrian; până atunci magazinul spune doar că nu găsește catalogul.
- **Teste:**
  - QEMU `magazin`: TRECUT, cu un server de catalog imitat (cheia de TEST). Verifică:
    - fără cheie, refuz;
    - catalog nesemnat, refuz;
    - semnătură străină, refuz;
    - suma greșită, refuz;
    - alt nume în pachet, refuz;
    - instalarea cu dependență merge;
    - „deja instalat”;
    - actualizări: salut 1.0 → 1.1;
    - ștergerea merge.
  - Regresii TRECUTE: `modules`, `update`.
- **SARCINA-03:** butoanele și chatul merg pe TUF. Modelul #513 nu a sosit încă prin Taildrop; îl așteaptă o preluare automată.

**Urmează:** pasul 2 din #24, fereastra magazinului (categorii, căutare, pagina aplicației, fila Actualizări). Când sosește #513: verificarea, modelul pus în OS-ul din QEMU, „PANOU COMPLET”.

## Gata — SARCINA-03: butoanele și chatul MERG pe TUF (`wip/tuf-panou-comenzi`, commit-uri `068c417`, `51939e0`, `6c5edb9`); aștept modelul #513
- **Butoanele lucrează**, pe OS-ul din QEMU de pe TUF. Pagina arată mereu „OS-ul din QEMU de pe TUF”.
  - 🟢 rulează pe loc: `uptime` a răspuns în ~3 s, prin panoul instalat, `nr=7`, cod 0.
  - 🟡 merge doar pentru lista v2 și doar după „Sigur? Da / Nu”. Am încercat `tastatura us`: a cerut confirmarea, apoi a rulat.
  - 🔴 și celelalte 🟡 sunt gri, cu „blocat în v2”. Nucleul le refuză și el, chiar semnate corect.
- **Chatul Kronos** din fila Kronos merge: bula „Kronos se gândește…”, apoi răspunsul și timpul.
  Acum rulează modelul mic de test (greutăți la întâmplare), deci textul e fără sens. Cu #513 va fi Kronos adevărat.
  Chatul rulează pe procesor, fără `--gpu`, deci placa nu e atinsă.
- **Teste:**
  - `test_panou.py`: 39 de teste OK, din care 12 noi pentru butoane (semnătura, 🔴 refuzat, 🟡 fără „Da”, jetonul de 60 s, fără antet refuzat, jurnalul, răspunsul ajunge în pagină, lista 🟡 v2 la fel în server și pagină).
  - Scenariul QEMU `panou`: TRECUT, 14 verificări. Verifică:
    - 🟢 rulat, cu ecoul;
    - 🔴 refuzat de OS: „blocat în v2”;
    - semnătura cu altă cheie refuzată;
    - numărul repetat refuzat;
    - cu placa ocupată: „ocupat: placa e ocupată”.
  - Probă în browser, la lățimea de telefon: butoane, confirmare, chat.
- **Instalat pe TUF:**
  - **`cyber-os-qemu.service`** (serviciu de utilizator, pornit la boot): OS-ul în QEMU (KVM, 8 fire, 4 GiB, fără ecran). Are discul lui de lucru în `~/.local/share/cyber-panou/os/`.
  - **`cyber-panou.service`** primește acum și OS-ul din QEMU (`--adresa-os 127.0.0.1`).
  - **Cheile** `panou.cheie` și `panou-comenzi.cheie` stau în `~/.config/cyber-panou/` (600) și pe discul de lucru. Nu sunt în repo și nici în hub.
  - **Pachete noi:** niciunul. Am făcut dosarul `~/Downloads`.
- **De știut:** pe Linux, Taildrop nu pune singur fișierul în `~/Downloads`; trebuie preluat cu `sudo tailscale file get`. Am pornit o așteptare care îl preia când sosește.
- **Oprit:**
  - `systemctl --user stop cyber-os-qemu` (OS-ul);
  - `systemctl --user disable cyber-os-qemu` (fără pornire la boot).

**Urmează:** când sosește #513, verific mărimea și SHA-256, apoi îl pun pe discul OS-ului din QEMU. Fac o probă de chat și scriu „PANOU COMPLET”. Între timp continui coada (#24, magazinul) pe `wip/tuf-actualizari`.

## Gata — SARCINA-03 A1: planul butoanelor și al chatului Kronos, DE CITIT DE CENTRU (`wip/tuf-panou-comenzi`, commit `9a17ccb`, `docs/plans/P6-TUF-03.md`)
- **Drumul unei comenzi.** Nimic nu intră în OS: OS-ul își ia singur comenzile de la `panou.py`, după fiecare stare trimisă.
  - Comanda vine în forma `cyber-live-1`, prin **aceeași poartă** din `live.rs`: număr următor, scris înainte să ruleze, niciodată repetat.
  - O semnează **o cheie nouă și separată, `panou-comenzi.cheie`**. Nu e `live.cheie`, nici `panou.cheie`.
  - Nucleul verifică singur nivelul fiecărei comenzi, independent de panou:
    - 🟢 = lista albă a buclei automate;
    - 🟡 = o listă mică în cod: `ora`, `tastatura`, `ping`, `host`, `lucrare opreste/reia`, `hub opreste`, `trimite`; celelalte 🟡 rămân gri;
    - 🔴 = refuzat oricum.
- **Confirmarea 🟡:** „Sigur? Da / Nu”, cu un jeton de 60 s. Fiecare comandă intră în jurnalul panoului.
- **Cât placa e ocupată,** OS-ul de pe workstation nu ia nicio comandă, nici 🟢. OS-ul din QEMU de pe TUF ia comenzi oricând.
- **Cât durează:** pe canalul rapid, ~1–3 s plus cât rulează comanda. Prin hub, ~10–30 s cu o sesiune vie, altfel ~2 min; hubul rămâne al centrului.
- **Ce merge acum:** OS-ul din QEMU de pe TUF, oricând. Workstation-ul merge rar: doar pornit și cu placa liberă. De aceea butoanele lucrează implicit pe OS-ul din QEMU.
- **Chatul:** serviciul `cyber-os-qemu` pe TUF (QEMU, KVM, pe procesor). Fila Kronos trimite felul `kronos`, iar OS-ul rulează `run kronos` fără `--gpu`. Până vine #513 folosesc un model mic de test; la sosire, verific SHA-256.

**Urmează:** cât centrul citește planul, pregătesc partea B, care nu depinde de răspuns: serviciul OS în QEMU pe TUF și modelul mic de test. Codul butoanelor îl încep după răspuns, sau după ~10 min dacă centrul nu obiectează, cum scrie în SARCINA-03.

## Gata — coada #23, pasul 3: Setări > Actualizări și anunțul de pe desktop GATA (`wip/tuf-actualizari`, commit `bba8405`); trec la SARCINA-03
- **În Setări, panoul nou „Actualizări”**, cu rândurile:
  - **Versiune nouă**, cu butonul „Sari”: nu o mai anunță;
  - **Reparații de securitate**: singure sau întreabă;
  - **Versiuni mari și mici**: anunțate sau oprit;
  - **Instalează acum**.
- **Pe desktop**, anunțul „Versiune nouă os-N (fel): clic = Setări > Actualizări”. Clicul deschide Setări chiar la acest rând. „Mai târziu” înseamnă să nu faci nimic.
- **Teste QEMU:** `putere` 18 verificări, `update` 52, `setari`, `desktop`, `lansator` — toate TRECUTE. Testele verifică: panoul salvează cele două alegeri fără să piardă alte rânduri; „Sari” scrie `actualizare-sarita.txt`, iar verificarea zilnică nu mai anunță acea versiune; anunțul de pe desktop deschide Setări.
- **Răspunsurile de la 12:26 sunt aplicate** (commit `77d406c`). Acum `tools/cheie-actualizari.py nou`:
  - pune singur PEM-ul în secretul GitHub, cu `gh secret set`, printr-o legătură directă, fără fișier;
  - arată cele 64 de caractere pentru hârtie o singură dată, apoi curăță ecranul după Enter;
  - scrie doar cheia publică pentru repo.
  Îl rulează Adrian pe TUF. `ci.yml` nu-l ating.
- **#23 este gata în cea mai mare parte.** Rămâne doar descărcarea dinainte a versiunilor mari (nu e necesară acum).

**Urmează:** SARCINA-03, cu prioritate. Întâi planul scurt `docs/plans/P6-TUF-03.md` pentru butoane (🟢/🟡/🔴, poarta, cheia panoului, cât durează o comandă), pentru centru. Cât îl citește centrul, pregătesc chatul Kronos: OS-ul în QEMU ca serviciu și drumul întrebare → răspuns cu un model mic de test.

## Gata — coada #23, pasul 2: actualizarea în fundal GATA (`wip/tuf-actualizari`, commit `408004a`)
- **Un fir de sistem caută o versiune nouă** la 5 minute după pornire, apoi o dată pe zi. După o eroare reîncearcă mai repede: 1 h, apoi dublat până la 24 h.
- **Nu rulează niciodată cât placa e ocupată:**
  - `laborator-ocupat.txt` nu spune LIBER;
  - `auto/teste.txt` e pe stick;
  - o versiune e în încercare;
  - o `lucrare` e în curs.
- **Ce instalează singur:** doar o reparație **semnată** cu `fel = "securitate"`. Ea pornește la următoarea repornire aleasă de Adrian, iar desktopul arată deja anunțul de repornire. Nu repornește singur. Instalarea intră în `raport/` și, cu token, în hub.
- **Restul doar se anunță:** versiunile mari, cele mici și securitatea când politica e „intreaba” sunt scrise în `actualizare-disponibila.txt` pe stick.
- **Fără cheia de semnare** nu instalează și nu anunță nimic singur. Până se face cheia reală, pe placă nu se schimbă nimic.
- **Politica** stă în setările obișnuite (`actualizari_securitate`, `actualizari_mari`), nu într-un fișier separat, cum scria planul. Descărcarea dinainte a versiunilor mari nu e făcută: se descarcă la clic.
- **Teste:**
  - `update` (QEMU, 51 de verificări) TRECUT. Pe lângă pasul 1, verifică: cu versiune în încercare nu face nimic; cu `auto/teste.txt` nu face nimic; fără cheie nu face nimic; os-44 „mare” doar anunțată; os-45 „securitate” doar anunțată când politica e „intreaba”, apoi instalată singură.
  - Regresii TRECUTE: `revenire`, `revenire-aleasa`, `lucrare`, `lucrare-reluare`.
  - Construirea normală: OK.

**Urmează:** pasul 3 din #23: în Setări, panoul „Actualizări” cu cele două alegeri; pe desktop, anunțul „versiune nouă disponibilă” cu fereastra „Instalează acum / Mai târziu / Sari peste”. Apoi trec la #24 (magazinul).

## Gata — coada #23, pasul 1: versiuni semnate GATA (`wip/tuf-actualizari`, commit `af74ce8`)
- **Deciziile de la 11:49** sunt trecute în planurile P6-TUF-25…28.
- **`actualizeaza` ia doar versiuni semnate de proiect.** Fiecare versiune are acum:
  - `SHA256SUMS.sig`, o semnătură ECDSA P-256 peste lista de sume (deci acoperă toate fișierele);
  - `ACTUALIZARE.toml`, cu versiunea, felul (securitate, mică sau mare) și minimul cerut.
  Dacă OS-ul are cheia publică a proiectului (`/etc/cheie-actualizari.pub`), refuză versiunile nesemnate sau semnate de altcineva. Fără cheie (până se face cea reală), verifică doar sumele și afișează un avertisment.
- **Nu coboară singur la o versiune mai veche.** Întoarcerea se face doar cerută pe nume (`--versiune os-N`) sau prin Revenire. Nu sare nici peste `minim`. Manifestul rămâne pe stick pentru comparația de data viitoare.
- **CI:** `tools/release-files.sh` scrie manifestul și semnează cu openssl dacă are secretul `CHEIE_SEMNARE_ACTUALIZARI`. Felul vine din mesajul commit-ului: `[securitate]` sau `[mare]`; altfel e „mica”.
- **Cheia reală:** `tools/cheie-actualizari.py nou` scoate 64 de caractere pentru hârtie, PEM-ul pentru secretul GitHub și cheia publică pentru repo. `din-hartie` reface cheia din cele 64 de caractere. Nu scrie nimic secret pe disc.
- **Test** (QEMU, scenariul `update`, 41 de verificări, TRECUT; verificarea discului cu Linux: cele 7 fișiere identice). Serverul imitat are o cheie de TEST fixă și 4 tokenuri noi:
  - nesemnat → refuzat;
  - semnat cu altă cheie → refuzat;
  - os-40 după os-42 → refuzat, iar cu `--versiune os-40` merge;
  - os-43 cu minim 43 → refuzat.
  După fiecare refuz, nucleul de pe stick rămâne neatins.

**Urmează:** pasul 2 din P6-TUF-25: verificarea în fundal și instalarea singură a actualizărilor de securitate, oprită când laboratorul e ocupat sau există `auto\teste.txt` ori o lucrare în curs. Versiunile mari doar anunțate, cu „da” de la Adrian.

## Gata — coada #30: căutare instantă în fișiere GATA (`wip/tuf-cautare`, commit `e53dcad`) — coada #27–#30 încheiată
Ramura e pornită din `wip/tuf-putere`.
- **Ce face:** programul nou `cauta` găsește fișiere în timp ce Adrian scrie:
  - **după nume:** un index al stickului și al discului, făcut o dată pe sesiune și ținut în memorie, nu pe stick;
  - **după conținut** (Tab): un index al cuvintelor din fișierele text, cu rândul găsit afișat sub fiecare rezultat;
  - diacriticele și literele mari nu contează: „craciun” găsește „Crăciun”;
  - Enter deschide fișierul cu programul potrivit (poze, PDF, sunet, filme, arhive, text în editor), săgeata dreapta deschide dosarul;
  - din lansator („Caută” de pe bară), **Tab** caută textul scris în fișiere;
  - pe drum: și Fișiere deschide acum pozele, PDF-urile, sunetul etc. cu programul lor, nu totul în editor;
  - pentru agent: `cauta nume …`, `cauta continut …`.
- **Teste pe TUF (QEMU):** scenariul nou `cauta` trece: 21 verificări (nume, conținut, mai multe cuvinte, nimic, indexul din memorie, Tab din lansator, captura). Trec și `log`, `lansator`, `desktop`, `editor`.
- **Coada #27–#30 e încheiată.** Lanțul de ramuri: `wip/tuf-discuri` → `-confidential` → `-putere` → `-cautare`.

**Urmează:** codul pentru #23–#26, cu deciziile lui Adrian de la 11:49. Încep cu #23, actualizările automate (P6-TUF-25), pe `wip/tuf-actualizari`. Întâi trec deciziile în planuri, apoi pasul 1: manifestul și verificarea semnăturii ECDSA P-256 în `actualizeaza`, testate cu serverul imitat.

## Gata — coada #29: profiluri de putere (comutatorul și afișarea) GATA (`wip/tuf-putere`, commit `492a5b6`)
Ramura e pornită din `wip/tuf-confidential`.
- **Ce face:** Adrian alege profilul **Economic**, **Echilibrat** (implicit) sau **Performanță**:
  - din programul nou `putere`, cu trei butoane mari și ce va face fiecare profil;
  - din Setări → Sistem (îl găsește și căutarea „putere”, „energie”, „baterie”);
  - din terminal: `putere economic` etc.
  - Profilul ales apare mic în bara desktopului, lângă ceas.
- **Nimic nu se schimbă pe calculator sau pe placă:** e doar alegerea salvată. Efectul (nuclee, lucrări grele, placa) așteaptă paza termică a centrului și un plan aprobat.
- **Reparat pe drum:** Setări rescria fișierul de setări doar cu cheile cunoscute. Acum păstrează orice alt rând.
- **Teste pe TUF (QEMU):** scenariul nou `putere` trece: 13 verificări.
  - Fișierul de setări e comparat octet cu octet după schimbare din terminal, din Setări și din fereastră.
  - Trec și `setari`, `editor`, `desktop` (bara cu eticheta), `lansator`, `log`.
- **De știut:** meniul Start arată cel mult 28 de programe, iar acum sunt mai multe. Restul se găsesc cu „Caută” (lansatorul). Am adaptat testul `desktop`. Un meniu Start pe două coloane sau cu derulare poate fi o sarcină mică viitoare, dacă centrul vrea.

**Urmează:** coada #30.

## Gata — coada #28: Confidențialitate, doar afișare, GATA (`wip/tuf-confidential`, commit `082c226`)
Ramura e pornită din `wip/tuf-discuri`.
- **Ce face:** programul nou `confidentialitate` are cinci pagini și nu schimbă nimic:
  - **Programe:** ce are voie fiecare program pornit: fișiere, internet, pornirea altor programe, ferestre, dosarele pe care le vede, secretele cerute. Cele fără limite apar cu roșu: „poate tot”.
  - **Secrete:** ce fișiere secrete sunt pe stick sau pe disc (doar numele, niciodată conținutul) și ce program le folosește acum; plus cheile pe care le citește doar nucleul.
  - **Module:** modulele instalate, marcate „fără limite proprii” până la permisiunile #25.
  - **Urme:** fișierele temporare, paginile web citite, coșul, istoricul terminalului, conversațiile Kronos și rapoartele, fiecare cu câte fișiere și cât ocupă. `f` deschide locul în Fișiere.
  - **Refuzuri:** ultimele cereri refuzate de la pornire.
  - Pentru agent: `confidentialitate text`.
- **Teste pe TUF (QEMU):** scenariul nou `confidentialitate` trece: 23 verificări.
  - Un program de probă care își pune limite și cere un secret fals apare corect pe toate paginile.
  - Urmele au mărimile exacte, refuzul lui apare, iar fișierele sunt identice înainte și după.
  - Trec și `drepturi`, `log`, `lansator`, `discuri`.
- **De știut (risc mic, notat în plan):** pagina spune oricărui program că un fișier secret **există**, dar nu ce conține. Dacă centrul vrea, ascund și asta de programele care și-au pus limite.
- Am citit răspunsurile lui Adrian de la 11:49 („Ok” la planurile #23–#26, cu cele 5 decizii). Le trec în planuri când încep codul lor, după #29–#30.

**Urmează:** coada #29.

## Gata — coada #27: Discuri, doar citire, GATA (`wip/tuf-discuri`, commit `b397d0d`)
Ramura e pornită din `wip/tuf-planuri` (lanțul întreg).
- **Ce face:** programul nou `discuri` arată fiecare disc văzut de OS: SSD NVMe, SATA și stickuri. Pentru fiecare:
  - modelul și mărimea;
  - partițiile, ca fâșie colorată și câte un rând: tipul, formatul, mărimea, unde e montată, dacă are `cyber.rw`;
  - cât spațiu liber are fiecare partiție montată;
  - **sănătatea spusă de disc**: la NVMe, jurnalul de sănătate (temperatura, uzura, orele, erorile); la SATA, SMART cu pragurile. Verdictul e bun, atenție sau rău.
  - Pentru agent: `discuri lista` și `discuri sanatate <n>`. Îl găsește lansatorul („disc”, „ssd”, „smart”…).
- **Doar citire:** nicio scriere, iar SMART nu e pornit de OS dacă e oprit. Comenzile de sănătate pleacă doar când programul o cere.
- **Teste pe TUF (QEMU):** scenariul nou `discuri` trece: 14 verificări, cu un SSD NVMe cu 3 partiții, discul SATA și un stick.
  - Valorile reale citite de la QEMU: NVMe 50 °C; SATA cu SMART „în regulă” și 7 atribute; stickul spune clar că nu are sănătate.
  - Sumele de control ale discurilor sunt identice înainte și după, deci nu s-a scris nimic.
  - Trec și `disc-propriu`, `usb-fw`, `lansator`, `log`.
- Pe laptopul real (NVMe-ul TUF-ului), încercarea cere pe Adrian de față, la un moment ales de centru.

**Urmează:** coada #28.

## Gata — coada #23–#26: PLANURILE scrise, doar plan, fără cod (`wip/tuf-planuri`, commit `17c3627`)
Ramura e pornită din `wip/tuf-video`. Conține doar patru documente noi în `docs/plans/`:
- **P6-TUF-25, actualizări automate (#23):**
  - fiecare versiune nouă e **semnată** de proiect, iar OS-ul refuză ce nu e semnat. Azi încrederea vine doar de la GitHub;
  - felul actualizării: securitate, mică sau mare;
  - reparațiile de securitate se instalează singure la o oră aleasă; versiunile mari se descarcă, dar se instalează doar cu „da”;
  - fără coborâre de versiune fără cererea lui Adrian;
  - nimic cât placa e ocupată de un test;
  - întoarcerea automată de azi (versiunea în încercare) rămâne.
- **P6-TUF-26, magazinul (#24):**
  - un catalog semnat și aplicația „Magazin” cu categorii, căutare și pagina fiecărei aplicații, unde se văd și drepturile cerute;
  - instalarea, actualizarea și ștergerea trec prin managerul de module; datele șterse merg în coș;
  - pachetele nesemnate sunt refuzate implicit.
- **P6-TUF-27, permisiuni pe aplicații (#25):**
  - fiecare modul declară ce vrea (internet, sunet, anumite dosare, procese, secrete); Adrian aprobă o dată, la instalare;
  - nucleul pornește modulul deja limitat, iar orice refuz apare în jurnal;
  - în Setări apare un panou unde se poate retrage orice drept;
  - folosește mecanismele de azi (promisiuni, căi vizibile), dar puse din afară, nu de program.
- **P6-TUF-28, seif (#26):**
  - un fișier criptat pe stick, deschis cu o parolă (Argon2id + ChaCha20-Poly1305);
  - cheia stă doar în memoria nucleului; programele primesc secretele ca azi, prin nucleu;
  - comandă de mutare a token-urilor de azi în seif.
- Toate patru: codul pornește doar după „da”-ul lui Adrian.

**Urmează:** coada #27.

## Gata — coada #22, pasul 4: player de filme (AVI MJPEG) GATA (`wip/tuf-video`, commit `725242d`) — coada #22 încheiată
Ramura e pornită din `wip/tuf-vorbis`, deci conține tot lanțul #15–#22.
- **Ce face:** programul nou `video` redă filme AVI cu imagine Motion JPEG și sunet. Acesta e formatul camerelor web, al aparatelor foto și al multor camere de bord.
  - Sunetul dă ceasul, ca imaginea să rămână sincronizată cu el.
  - Cadrele care nu pot fi decodate la timp sunt sărite, nu arătate cu întârziere.
  - Filmele fără sunet merg după ceasul sistemului.
  - Cadrele fără tabele proprii (cum le scriu camerele MJPEG) primesc tabelele standard din specificația JPEG.
  - Tastele: spațiu = pauză, săgeți = ±5 s, Esc.
  - Pentru agent: `video info film.avi` și `video cadru film.avi N poza.png`.
  - Alte coduri (XVID, H.264 etc.) sunt refuzate cu mesaj clar.
  - Îl găsește lansatorul („film”, „video”).
- **Teste pe TUF (QEMU):** `video` trece: 12 verificări.
  - Cadrele scoase de OS diferă de PIL (libjpeg) cu cel mult 3 din 255, în medie 0,14. Asta include cadrele fără tabele Huffman și unul 4:2:2.
  - Sunetul filmului ajunge exact în WAV-ul scris de QEMU: 523 Hz, 2,000 s.
  - Captura arată cadrul 13 la secunda 1: sincronizarea e bună.
  - Trec și `player`, `sunet`, `log`, `lansator`.
- **Coada #22 e încheiată:** driverul de sunet, WAV, FLAC, Ogg Vorbis și video MJPEG, toate pe ramuri înlănțuite.
  - Pasul 5 din plan (video modern: WebM / VP8 sau AV1) e opțional și cere plan separat. Nu l-am început.
  - Pentru încercarea pe laptopul real (se aude?) am nevoie de Adrian de față, la un moment ales de centru.

**Urmează:** coada #23, doar **PLAN**: actualizări automate (fără cod). Apoi planurile #24–#26, care sunt doar planuri pentru centru, și apoi #27, discurile, doar citire.

## Gata — coada #22, pasul 3b: Ogg Vorbis în player GATA (`wip/tuf-vorbis`, commit `48765ba`)
Ramura e pornită din `wip/tuf-flac`.
- **Ce face:** playerul cântă acum și fișiere **Ogg Vorbis** (.ogg), formatul liber de muzică comprimată.
  - Decodorul e scris de la zero din specificația publică Xiph: Ogg cu sume de control, cărțile de coduri, „podeaua”, resturile, cuplarea canalelor, transformata inversă (prin FFT) și fereastra.
  - Formatul foarte vechi „podea 0” (nefolosit de codoare din 2002) e refuzat cu mesaj.
  - Un fișier cu o pagină stricată e refuzat cu mesaj.
- **Teste pe TUF (QEMU):** `player` trece: 18 verificări.
  - 4 fișiere făcute cu `oggenc` la calități diferite (de la cea mai mică la una mare), de la 8 kHz la 48 kHz, mono și stereo, plus un semnal cu porniri bruște, ca să alterneze blocurile scurte cu cele lungi.
  - OS-ul le decodează cu același număr de eșantioane ca decodorul oficial `oggdec`. Fiecare eșantion e la cel mult ±1 (rotunjire), cum cerea planul.
  - WAV și FLAC trec în continuare: FLAC bit cu bit, cele 4 sunete cântate prin placă corecte.
- **Instalat pe TUF:** pachetul `vorbis-tools` (`oggenc` / `oggdec`), doar ca oracol pentru test.
- **Partea audio din #22 e completă:** driver, WAV, FLAC, Vorbis. MP3 rămâne pentru mai târziu, cum a hotărât centrul.

**Urmează:** pasul 4 din plan, **video MJPEG** (AVI cu cadre JPEG și sunet PCM), pe `wip/tuf-video`. Oracolul: cadrele OS-ului comparate cu `ffmpeg` sau Python, iar sunetul prin WAV-ul QEMU.

## Gata — coada #22, pasul 3a: FLAC în player GATA (`wip/tuf-flac`, commit `3968002`)
Ramura e pornită din `wip/tuf-player`.
- **Ce face:** playerul cântă acum și fișiere **FLAC** (muzică fără pierderi).
  - Decodorul e scris de la zero din specificația publică (RFC 9639).
  - Fiecare cadru e verificat cu sumele de control din fișier. Un FLAC stricat e refuzat cu mesaj: „cadrul de la octetul N e stricat”.
  - Comandă nouă pentru agent: `player pcm fisier.flac iesire.raw` scrie eșantioanele decodate, ca să poată fi comparate cu alt decodor.
- **Teste pe TUF (QEMU):** `player` trece: 15 verificări.
  - 6 fișiere FLAC făcute cu `flac` în setări diferite: 8 / 16 / 24 de biți, mono și stereo, 16 kHz până la 96 kHz, predictori simpli și LPC de ordin 32, biți pierduți.
  - OS-ul le decodează **bit cu bit identic** cu decodorul oficial `flac -d`, comparate pe calculatorul de lucru.
  - Un FLAC stereo e și cântat; Python îl găsește corect în WAV-ul scris de QEMU: stânga 500 Hz, dreapta 750 Hz, 0,500 s.
  - Cele 3 fișiere WAV de la pasul 2 se aud în continuare corect.
- **Instalat pe TUF:** pachetul `flac`, doar ca oracol pentru test.

**Urmează:** **Ogg/Vorbis**: cel mai mare decodor audio din plan, de la zero din specificația Xiph. Testul compară cu `oggdec`, cu toleranță de ±1.

## Gata — coada #22, pasul 2: playerul de sunet (WAV) GATA (`wip/tuf-player`, commit `28019a3`)
Ramura e pornită din `wip/tuf-sunet`.
- **Ce face:** programul nou `player` cântă fișiere WAV prin placa de sunet.
  - Formate: 8, 16, 24 și 32 de biți și virgulă mobilă, mono sau stereo, orice frecvență (convertită la 48 kHz).
  - Fereastra: titlul, formatul, bara de timp, „Cântă / Pauză”, volumul.
  - Tastele: spațiu = cântă / pauză, săgeți = ±5 s, +/- = volum, n/p = fișierul următor / anterior din același dosar (la sfârșit trece singur la următorul), Esc.
  - Pentru terminal sau agent: `player info fisier.wav` și `player canta fisier.wav`.
  - Fișierele comprimate în alt fel (ex. ADPCM) sau stricate sunt refuzate cu mesaj.
  - Îl găsește lansatorul („muzica”, „sunet”, „player”).
- **Teste pe TUF (QEMU):** `player` trece: 10 verificări.
  - 3 fișiere de probă în formate diferite: 16 biți stereo 48 kHz, 8 biți mono 44,1 kHz, 24 biți mono 22,05 kHz.
  - Python ascultă fișierul WAV scris de QEMU și găsește exact cele 3 sunete: frecvența (440 / 880, 1000, 300 Hz), durata la milisecundă, amplitudinea și stânga / dreapta corecte.
  - Trec și `sunet`, `log`, `lansator`.

**Urmează:** **FLAC** în player: decodor de la zero din RFC 9639; testul compară bit cu bit cu decodorul `flac` de pe calculatorul de lucru. Apoi Ogg/Vorbis.

## Gata — coada #22, pasul 1: driverul de sunet GATA în QEMU (`wip/tuf-sunet`, commit `fb6e313`)
Plan: `docs/plans/P6-TUF-24.md`, pasul 1. Ramura e pornită din `wip/tuf-pdf`, deci conține tot lanțul.
- **Ce face:** nucleul are acum un driver pentru placa de sunet Intel HD Audio, de același tip ca a laptopului.
  - Pornește placa și citește schema codecului, pe care o scrie în jurnal.
  - Alege singur ieșirile (difuzor, căști, ieșire de linie) și le deschide la volum normal.
  - Cântă sunet stereo, 48 kHz.
  - Când nu mai are ce cânta, se oprește singur după o secundă, fără sunete vechi repetate.
- **Pentru programe:** un apel nou, `SYS_AUDIO`: cântă, volum, oprește, starea plăcii.
- **Pentru terminal sau agent:** `sunet` (ce placă, ce ieșiri), `sunet porneste`, `sunet ton 440 1000`, `sunet volum 50`, `sunet opreste`.
- **Condițiile centrului, respectate:**
  - la pornire se aprinde doar în mașina virtuală;
  - pe laptopul real stă oprit până la `sunet porneste`;
  - e refuzat cât pe stick e un test de placă (`laborator-ocupat` ≠ LIBER sau `auto/teste.txt`), cu aceeași verificare ca la revenire;
  - nimic în placa video.
- **Teste pe TUF (QEMU):** scenariul `sunet` trece.
  - QEMU scrie într-un fișier WAV ce „cântă” OS-ul.
  - Python verifică tonul: 440,0 Hz, durata 1,000 s, amplitudinea exactă (vârf 16383 din 16384 așteptat), fără goluri.
  - Trec și `log` și `lansator`.
- **De știut:**
  - Pe laptopul real driverul e neîncercat. Codecul Realtek poate cere un pas în plus pentru amplificatorul difuzoarelor; jurnalul arată schema și se ajustează după ea.
  - Pentru încercarea reală am nevoie de Adrian de față („se aude tonul?”). O cer separat, când e gata playerul, ca să se încerce totul o dată.
  - Refuzul cu test pe stick e scris, dar netestat automat, pentru că în QEMU placa pornește deja la boot.

**Urmează:** pasul 2, **playerul**:
- WAV (8, 16 și 24 de biți, orice frecvență, convertit la 48 kHz), apoi FLAC;
- fereastra cu Play / Pauză, ±5 s, volum și lista din dosar;
- testul: același oracol WAV din QEMU.

## Gata — coada #21: PDF v1 GATA (`wip/tuf-pdf`, commit `8713abd`)
Plan: `docs/plans/P6-TUF-23.md`, treapta v1. Ramura e pornită din `wip/tuf-ceas`, deci conține tot lanțul.
- **Ce face:** programul nou `pdf` deschide un PDF într-o fereastră și arată textul fiecărei pagini la locul lui.
  - Literele sunt deocamdată ale noastre, nu forma fontului din PDF. Asta e treapta v3.
  - Tastele: n/p = pagina, +/-/0 = mărire, g = mergi la pagină, săgeți = mutare, Esc = ieșire.
  - Pentru terminal sau agent: `pdf info fisier.pdf` (versiune, pagini, mărime, titlu) și `pdf text fisier.pdf [pagina] [--in fisier.txt]`.
  - Citește PDF-uri vechi și noi: tabele comprimate, obiecte împachetate, fonturi cu diacritice românești.
  - Un PDF cu tabela stricată e reparat la citire, prin căutare.
  - PDF-urile cu parolă sunt refuzate cu mesaj clar.
  - Îl găsește lansatorul („pdf”, „document”, „carte”).
- **Teste pe TUF (QEMU):** `pdf` trece: 17 verificări.
  - 4 PDF-uri de probă: unul scris de mână, unul comprimat cu diacritice, unul făcut de Ghostscript și unul cu tabela stricată;
  - plus refuzurile: parolat, fișier gunoi, fișier lipsă, pagină inexistentă.
  - După test, `tools/after-pdf.sh` compară pe calculatorul de lucru textul scos de OS cu `pdftotext`: aceleași cuvinte, în aceeași ordine, la toate 4.
  - Singura diferență acceptată: `pdftotext` scrie ţ/ş cu sedilă, OS-ul scrie ț/ș cu virgulă, cum e corect în română.
  - Trec și `log` și `lansator`.
- **De știut:** fără desen, poze și forma literelor; acestea sunt treptele v2–v3 din plan.

Am citit răspunsurile centrului (11:00): HDA în nucleu DA, cu condițiile date; H.264 afară; MP3 mai târziu. Mulțumesc.

**Urmat:** coada #22, driverul de sunet (vezi mai sus). Condițiile centrului erau:
- doar QEMU (`-device intel-hda`);
- pe placă reală oprit implicit, pornit doar cu o comandă;
- niciodată în timpul unui test de placă sau cu `auto\teste.txt`.

Oracolul: QEMU scrie sunetul în WAV, iar Python îl compară cu originalul. Apoi playerul cu WAV și FLAC.

## Întrebări pentru centru (închise la 15:13; codul a început, vezi #39 sus)
Despre **#39, copii de rezervă** (planul `docs/plans/P6-TUF-41.md` pe `wip/tuf-copii`). Codul îl încep după răspuns; între timp lucrez la #40 și la lotul #41–#48.
1. Ce dosare intră implicit? Propunerea mea: `/usb/documente`, `/usb/config` și `/usb/sincron`, fără modelele Kronos (sunt mari și se pot lua din nou).
2. Seiful intră în copii? E deja criptat cu parola lui Adrian. Propunerea mea: doar pe stick, nu pe TUF.
3. Copiile de pe stick să fie și ele criptate, sau doar cele de pe TUF?
4. La început doar copii întregi? Copiile cu „doar ce s-a schimbat” ar veni mai târziu, dacă e nevoie.

## Întrebări pentru centru (închise la 14:39: da, ChaCha20-Poly1305, da; codul e gata, vezi #33 sus)
Despre **#33, sincronizarea** (planul `docs/plans/P6-TUF-35.md` pe `wip/tuf-sinc`).
1. Dosarele implicite sunt `/usb/sincron/` pe stick și `~/CyberSync/` pe TUF?
2. Conținutul fișierelor îl criptez cu ChaCha20-Poly1305 (propunerea mea; în rețeaua de acasă canalul e HTTP simplu), sau doar îl semnez, ca la stare?
3. O ștergere ajunge pe cealaltă parte doar după un clic 🟡 în panou: așa rămâne?

## Întrebări pentru centru (închise la 12:26)
1. **`ci.yml` (nu mă blochează).** Tokenul laboratorului nu are dreptul `workflow`, deci nu pot schimba `.github/workflows/ci.yml`. Cele 4 rânduri `env:` pentru pasul „Fișierele pentru Release” sunt în `docs/plans/P6-TUF-25.md`, pe `wip/tuf-actualizari`. Le poate pune sesiunea OS la unire.
2. **Cine face cheia reală de semnare?** Propunerea mea:
   - Adrian sau centrul rulează o singură dată `tools/cheie-actualizari.py nou` pe un calculator de încredere;
   - Adrian copiază pe hârtie cele 64 de caractere;
   - PEM-ul merge în secretul GitHub `CHEIE_SEMNARE_ACTUALIZARI`;
   - se face commit doar pentru `boot/initrd/etc/cheie-actualizari.pub`.
   Eu nu o generez aici, ca să nu treacă cheia privată prin laborator. Până atunci, OS-ul verifică doar sumele.

## Gata — coada #21 și #22: PLANURILE scrise (`wip/tuf-pdf`, commit `f5fea1c`), încep PDF v1
Coada cere „plan întâi” la amândouă, așa că le-am scris pe amândouă:
- **`docs/plans/P6-TUF-23.md` — PDF**, în 4 trepte:
  - v1: structura fișierului, textul la locul lui și `pdf text` / `pdf info` pentru agent;
  - v2: desenul simplu și pozele (JPEG le decodăm deja);
  - v3: formele adevărate ale literelor (cea mai grea);
  - v4: căutare, cuprins, legături.
  - Oracolul de test e `pdftotext` / `pdftoppm` pe calculatorul de lucru. PDF-urile parolate sunt refuzate cu mesaj.
- **`docs/plans/P6-TUF-24.md` — sunet și player:**
  - întâi driverul plăcii de sunet Intel HDA, în nucleu. Fără el nu se aude nimic;
  - apoi playerul: WAV, FLAC, Ogg/Vorbis;
  - apoi video MJPEG.
  - Testul audio are oracol: QEMU poate scrie într-un fișier WAV ce „cântă” OS-ul, iar Python compară acel fișier cu originalul.
  - Pe placa reală va trebui un singur test cu Adrian de față („se aude?”). Îl cer la momentul lui.

Încep acum **PDF v1** (doar citire, pe ramura proprie), cât citiți planurile. Dacă centrul vrea altă ordine sau alt conținut al treptelor, o schimb.

## Gata — coada #20: ceas, calendar și alarme GATA (`wip/tuf-ceas`, commit `32e26b9`)
Plan: `docs/plans/P6-TUF-22.md`. Ramura e pornită din `wip/tuf-terminal2`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `ceas` are un ceas mare cu data, un calendar și alarme.
  - **Ora** e cea a calculatorului plus fusul orar din Setări, la fel ca pe bara desktopului.
  - **Calendarul** arată luna, cu ziua de azi marcată și sărbătorile legale din România numite: Paștele ortodox, Vinerea Mare și Rusaliile sunt calculate. Săgețile schimbă luna.
  - **Alarmele** se pun cu `a` și se păstrează în `config/alarme.txt`. La minutul lor apare un panou roșu mare; Esc îl oprește.
  - **Ora din rețea** (tasta n) e doar citită și comparată cu ceasul de aici, cum cere coada. Ceasul nu e schimbat.
  - Din terminal sau de către agent: `ceas acum`, `calendar 2026-12`, `paste 2027`, `alarma 07:30 text`, `alarme`, `sterge`, `retea`.
  - Îl găsește și lansatorul („ceas”, „calendar”, „alarma”).
- **Teste pe TUF (QEMU):** `ceas` trece: 26 de verificări.
  - calendarele pe decembrie, aprilie și mai 2026, cu sărbătorile lor;
  - Paștele pe 2025, 2026 și 2027 (20 aprilie, 12 aprilie, 2 mai);
  - alarmele din terminal și ora din rețea, de la serverul de test;
  - o alarmă pusă pe minutul curent sună în fereastră și se oprește.
  Trec și `lansator` și `log`.
- **De știut:**
  - alarmele sună doar cât e deschisă fereastra Ceas. Le-ar putea suna și desktopul, dacă centrul vrea;
  - deocamdată alarma nu face zgomot: placa de sunet nu are încă driver (coada #22).
- **Instalat pe TUF:** nimic nou.

## Gata — coada #19: terminalul cu tab-uri și istoric GATA (`wip/tuf-terminal2`, commit `8017e4c`)
Plan: `docs/plans/P6-TUF-21.md`. Ramura e pornită din `wip/tuf-editor2`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:**
  - **tab-uri:** fiecare tab are shell-ul lui. Ctrl+T sau „+” deschide unul, Ctrl+W îl închide, Ctrl+J / Ctrl+K sau clic trec de la unul la altul. Tab-ul poartă numele ultimei comenzi;
  - **istoric:** săgeata Sus aduce înapoi comenzile de dinainte. Ctrl+R le caută după un cuvânt: Enter o rulează, Tab doar o scrie;
  - istoricul e comun tuturor tab-urilor și **rămâne după repornire**: ultimele 500 de comenzi, în `config/istoric-terminal.txt`;
  - Ctrl+U / Ctrl+D derulează înapoi prin ce s-a scris (2000 de rânduri pe tab).
- **Shell-ul din nucleu n-a trebuit schimbat:** totul e în fereastra terminalului.
- **Teste pe TUF (QEMU):**
  - scenariul nou `terminal2` trece: 11 verificări. Două tab-uri, o comandă „de ieri” găsită cu Ctrl+R, Sus Sus, închiderea tab-urilor, toate shell-urile oprite și fișierul de istoric verificat exact;
  - trece și scenariul vechi `terminal` (taste reale).
- **Instalat pe TUF:** nimic nou.

## Gata — coada #18: editorul de text mai bun GATA (`wip/tuf-editor2`, commit `d615d92`)
Plan: `docs/plans/P6-TUF-20.md`. Ramura e pornită din `wip/tuf-notite`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face acum editorul:**
  - **tab-uri:** până la 5 fișiere deschise deodată; Ctrl+O deschide, Ctrl+N face unul nou (la salvare îi cere numele), Ctrl+T sau clic trece la alt tab, Ctrl+W închide;
  - **numere de rând** în stânga;
  - **căutare și înlocuire:** Ctrl+F caută și colorează toate potrivirile; Ctrl+H înlocuiește una sau toate (Ctrl+A); Ctrl+G sare la un rând;
  - **culori pentru Rust și Markdown:** cuvinte cheie, șiruri, comentarii (și pe mai multe rânduri), titluri, liste, cod;
  - fișiere de până la 1 MiB (înainte: 64 KiB). Salvarea nu poate pierde fișierul vechi dacă scrierea eșuează.
- **Compatibil cu ce era:** deschiderea din Files, `editor <fisier>`, Ctrl+S și Ctrl+Q merg la fel.
- **Teste pe TUF (QEMU):**
  - scenariul nou `editor2` trece: 11 verificări. Conținutul fiecărui fișier salvat e verificat exact, iar captura arată culorile Rust și potrivirile căutării;
  - trec și scenariul vechi `editor` (taste reale, deschidere din Files) și `log`.
- **Nu are încă:** „anulează” (Ctrl+Z). Îl pot adăuga dacă centrul vrea.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #17: notițele rapide GATA (`wip/tuf-notite`, commit `7ac5a37`)
Plan: `docs/plans/P6-TUF-19.md`. Ramura e pornită din `wip/tuf-captura`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `notite` ține notițe cu text și liste de bifat.
  - În stânga e lista notițelor, cu câte sarcini sunt bifate; în dreapta e notița deschisă. Sarcinile se văd ca pătrățele, iar cele bifate sunt gri și tăiate.
  - Ctrl+N face o notiță nouă, Ctrl+T bifează, Enter începe sarcina următoare. Clic pe pătrățel bifează și el.
  - Se salvează singure, fără să apeși nimic. Ctrl+D apăsat de două ori mută notița în `notite/sterse/`: nu se șterge nimic.
  - Fiecare notiță e un fișier Markdown mic (`notite/nota-001.md`, cu `- [ ]` / `- [x]`), care se poate citi și pe alt calculator sau pe GitHub.
  - Din terminal sau de către agent: `notite lista`, `noua`, `sarcina`, `bifeaza`, `arata`.
  - Îl găsește și lansatorul („notite”, „liste”, „cumparaturi”).
- **Teste pe TUF (QEMU):** `notite` trece: 15 verificări. Conținutul fișierelor e verificat exact, după terminal și după scrierea cu tastele în fereastră; e verificată și mutarea în `sterse`. Trec și `lansator` și `log`.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #16: captura de ecran GATA (`wip/tuf-captura`, commit `0e92e3b`)
Plan: `docs/plans/P6-TUF-18.md`. Ramura e pornită din `wip/tuf-calculator`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `captura` face o poză întregului ecran sau doar ferestrei de sus și o salvează ca PNG.
  - Fereastra mică: „Tot ecranul”, „Fereastra”, „Peste 3 s”. Ea însăși nu apare în poză și nici cursorul mouse-ului.
  - Fără nume, pozele merg în `capturi/captura-001.png`, `002`… pe stick (sau pe disc); nu scrie niciodată peste un fișier.
  - Din terminal sau de către agent: `captura ecran`, `captura fereastra [fisier] [--dupa N]`.
  - Îl găsește și lansatorul („captura”, „screenshot”).
- **Nucleul:** un apel nou (`SYS_SCREEN_CAPTURE`, 48) în serverul de ferestre. Desenarea ferestrelor e acum o funcție comună pentru ecran și captură.
- **PNG:** compresie proprie, refolosită de la arhive: un ecran întreg iese în ~24 KiB.
- **Teste pe TUF (QEMU):**
  - `captura` trece: 12 verificări, plus `tools/after-captura.sh`. Python citește pozele făcute de OS: fereastra e identică pixel cu pixel cu locul ei din ecran, iar poza făcută cu fereastra capturii deschisă e identică cu ecranul fără ea;
  - trec și `calculator`, `editor`, `lansator` și `log`.
- **De știut:** tasta „Print Screen” nu există încă în driverul de tastatură, așa că deocamdată captura se pornește din lansator sau din terminal. Pot adăuga tasta dacă centrul vrea.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #15: calculatorul GATA (`wip/tuf-calculator`, commit `a93bc7c`)
Plan: `docs/plans/P6-TUF-17.md`. Ramura e pornită din `wip/tuf-arhive`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `calculator`, obișnuit și științific într-o singură fereastră, cu conversii de unități.
  - Butoane pentru cifre, + − × ÷, paranteze, sin/cos/tan, ln/log, rădăcină, putere, n!, %, pi, e, `ans` (ultimul rezultat), mod, grade/radiani;
  - se poate scrie direct de la tastatură; Enter calculează; se văd ultimele 4 calcule;
  - conversii: „5 km in mi”, „100 c in f”, „1 gib in mb” (lungime, arie, volum, masă, temperatură, viteză, timp, date);
  - din terminal sau de către agent: `calculator 2^10+sqrt(16)` tipărește rezultatul.
  - Îl găsește și lansatorul („calcul”, „conversii”).
- **Matematica e scrisă de la zero** (fără bibliotecă): comparată pe calculator cu biblioteca Rust pe 200 000 de valori, eroarea cea mai mare e de ~6e-14.
- **Teste pe TUF (QEMU):** `calculator` trece: 21 de verificări (14 calcule din terminal, din care 3 erori cerute, apoi fereastra cu tastele și captura). Trec și `lansator` și `log`.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #14: arhivele .zip / .tar GATA (`wip/tuf-arhive`, commit `695747a`)
Plan: `docs/plans/P6-TUF-16.md`. Ramura e pornită din `wip/tuf-imagini`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `arhive` deschide și face ZIP, TAR și TAR.GZ.
  - Din terminal sau de către agent: `arhive lista`, `arhive scoate`, `arhive fa`.
  - Ca fereastră: lista și butonul „Scoate tot”.
  - Despachetarea nu scrie niciodată în afara dosarului nou: un ZIP cu `../` e prins și raportat. Nici nu scrie peste ce există.
- **Scris de la zero** după specificațiile publice (APPNOTE ZIP, POSIX ustar, RFC 1951/1952): un compresor DEFLATE propriu, CRC-32, ZIP, TAR cu nume lungi și gzip.
- **Verificat în ambele sensuri:**
  - ce face OS-ul e citit corect de Python;
  - ce fac Python și GNU tar (ustar, GNU, pax, gz) citim corect, cu aceleași sume.
- **Teste pe TUF (QEMU):**
  - `arhive` trece: 15 verificări, plus `tools/after-arhive.sh`. După test, Python citește de pe discul de test arhivele făcute de OS: fișiere identice cu sursele;
  - trec și `imagini`, `lansator` și `log`.
- **În plus:** alocatorul pentru date mari (`heap_mare!`) e acum în bibliotecă și îl folosesc și imaginile.
- **Instalat pe TUF:** nimic nou.


## Gata — coada #13: vizualizatorul de imagini GATA (`wip/tuf-imagini`, commit `b83a1c5`)
Plan: `docs/plans/P6-TUF-15.md`. Ramura e pornită din `wip/tuf-harta`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `imagini` deschide poze PNG, JPEG și BMP.
  - n / p trec la poza următoare sau anterioară din dosar;
  - + / - / 0 / 1 schimbă mărimea; săgețile mută poza mărită; r o rotește; Esc închide.
  - Îl găsește și lansatorul („poze”, „jpg”).
- **Decodoare noi, scrise de la zero** după specificațiile publice:
  - **JPEG** (ITU T.81 și JFIF): secvențial, gri sau color, orice eșantionare, cu marcaje de repornire;
  - **BMP** (documentația Microsoft): 1–32 de biți, cu măști.
  PNG exista deja de la navigator.
- **Memoria:** pozele mari primesc memorie direct de la nucleu (`mem_map`), ca programul să rămână sub limita de 64 MiB.
- **Verificare pe calculator,** pixel cu pixel față de PIL (libjpeg): PNG și BMP identice, JPEG cu diferență maximă 3 din 255.
- **Teste pe TUF (QEMU):**
  - `imagini` trece: 12 verificări, cu sume exacte de pixeli pentru 4 poze, n/p, rotirea (suma calculată cu PIL), mărirea, un fișier care nu e poză și captura;
  - trec și `lansator`, `web` (folosește același PNG) și `log`.
- **De știut:**
  - JPEG progresiv (frecvent pe internet) e refuzat deocamdată, cu mesaj;
  - deschiderea pozelor din Files cu dublu clic se leagă după unirea lui `wip/tuf-files2`, care e pe altă ramură.
- **Instalat pe TUF:** nimic nou. PIL era deja instalat; l-am folosit doar pentru pozele de test și comparație.

**Urmează:** coada #14, arhivele .zip / .tar (`wip/tuf-arhive`).

## Gata — coada #12: harta spațiului pe disc GATA (`wip/tuf-harta`, commit `9d33abd`)
Plan: `docs/plans/P6-TUF-14.md`. Ramura e pornită din `wip/tuf-setari`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `harta` („Harta discului”):
  - sus arată cât de plin e stickul sau discul: folosit, total, liber;
  - dedesubt e o fâșie colorată cu bucăți pe măsura dosarelor, apoi dosarele și fișierele, cel mai mare primul, cu bară, mărime și procent;
  - Enter intră într-un dosar, Backspace urcă, `f` deschide dosarul în Fișiere.
  Se găsește și din lansator („spatiu”, „plin”) și din Setări → Fișiere.
- **Nucleul:** apel nou `fs_space` (47). FAT32 numără exact clusterele libere din FAT.
- **Teste pe TUF (QEMU):**
  - `harta` trece: 10 verificări, cu spațiul liber, totalurile exacte (4 fișiere, 2 dosare, 20 350 de octeți), intrarea în dosare și ieșirea, Files și captura;
  - trec și `log`, `lansator`, `setari`, `editor` și `sysapps`.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #13, vizualizatorul de imagini (`wip/tuf-imagini`): PNG, JPG și BMP, decodate de la zero după specificațiile publice.

## Gata — coada #11: setările pe panouri, cu căutare, GATA (`wip/tuf-setari`, commit `5caad3a`)
Plan: `docs/plans/P6-TUF-13.md`. Ramura e pornită din `wip/tuf-lansator`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** Setările au acum 6 panouri: Ceas și limbă, Rețea, Sistem, Fișiere, Jurnale, Programe.
  - Sus e o căsuță de căutare: „wifi”, „coș”, „versiune veche” sau „ora” găsesc rândul potrivit din orice panou, iar butoanele merg direct din rezultate. Enter duce la panoul primului rezultat.
  - Setările adevărate rămân fusul orar și tastatura, în același fișier, cu Salvează.
  - Celelalte rânduri arată o stare (ora, repornire necesară, programe căzute) sau deschid unealta potrivită: Rețea, Actualizează, Despre sistem, Monitor, Fișiere, Coșul, Jurnale, Module, Lansator.
  - Litera `q` nu mai închide fereastra, fiindcă se scrie în căutare. Se închide cu Esc.
- **Teste pe TUF (QEMU):**
  - `setari` trece: 12 verificări, cu 5 căutări, Enter la panou, „Deschide” pornește Despre sistem și Esc;
  - `editor` salvează în continuare fusul și tastatura, cu clicurile mutate pe noile locuri;
  - trec și `lansator`, `sysapps` și `layout-boot-usb`.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #12, harta spațiului pe disc (`wip/tuf-harta`).

## Gata — coada #10: lansatorul cu căutare GATA (`wip/tuf-lansator`, commit `480428c`)
Plan: `docs/plans/P6-TUF-12.md`. Ramura e pornită din `wip/tuf-cadere`, deci conține tot lanțul: ajunge unirea ei.
- **Ce face:** programul nou `lansator`.
  - Scrii câteva litere și apar programele potrivite, cel mai bun primul. Caută după nume, după titlul în română și după la ce folosește programul: „proces” → Monitor, „setari” → Setări, „stick” → Fișiere.
  - Enter pornește programul, sus/jos alege, clic pornește, Esc închide.
  - Pe desktop îl deschid butonul „Cauta” de lângă Start, sau o literă scrisă direct pe desktop.
  - Meniul Start arată cel mult 28 de programe, iar în `/bin` sunt deja mai multe: lansatorul le găsește pe toate.
- **Corectură la #9** (`wip/tuf-cadere`, `7922a64`): căderile intenționate ale testelor nucleului nu mai dau anunț roșu și nici raport. Rămâne doar rândul din jurnal.
- **Teste pe TUF (QEMU):**
  - `lansator` trece, 19 verificări: butonul Cauta, 7 căutări cu primul rezultat exact, Enter pornește Jurnale, litera „m” pe desktop, Esc;
  - trec și `desktop`, `repornire`, `sysapps`, `cadere` și `log`. În `log` am scurtat așteptarea listei `/bin`: rândul de jurnal se taie la lungimea maximă.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #11, setările pe panouri cu căutare (`wip/tuf-setari`).

## Gata — coada #9: raportul când o aplicație cade GATA (`wip/tuf-cadere`, commit `111d265`)
Plan: `docs/plans/P6-TUF-11.md`. Ramura e pornită din `wip/tuf-revenire`, deci conține tot lanțul: jurnale, despre, repornire și revenire. Ajunge unirea ei.
- **Ce face:** când un program cade (o eroare de memorie sau o panică), se oprește doar el, ca înainte. În plus:
  - pe stick (sau pe disc) se scrie `raport/cadere-<program>.txt`, cu cauza, ora, versiunea și ultimele 40 de rânduri din jurnal. Îl arată „Jurnale” la rapoarte, iar `trimite` îl duce în hub;
  - pe bara desktopului apare un anunț roșu: „<program> a căzut: <cauza> - raport în Jurnale”. Un clic îl ascunde;
  - comanda `caderi` din shell arată ultimele căderi. E pe lista albă, fiindcă doar citește.
- **Cum a fost făcut:** apel de sistem nou `crash` (46), cu care un program în panică își trimite mesajul. `sysinfo` 6 dă ultima cădere. Panica nucleului rămâne ca înainte.
- **Teste pe TUF (QEMU):**
  - `cadere` trece: 17 verificări, cu o eroare de memorie și o panică de probă, rapoartele, anunțul și clicul, plus captura;
  - trec și `log`, `fire`, `desktop`, `repornire`, `jurnale`, `sysapps`, `boot` și `auto`.
- **Notă pentru sesiunea OS:** în scenariul `log`, lista `/bin` era veche. Îi lipseau `despre`, `jurnale` și `web`, iar `web` lipsește și pe `main`, deci pe `main` probabil pică. Pe această ramură am pus lista exactă.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #10, lansatorul cu căutare (`wip/tuf-lansator`).

## Gata — coada #6: revenirea la versiunea anterioară GATA (`wip/tuf-revenire`, commit `e1d5f75`)
Plan: `docs/plans/P6-TUF-08.md`. Am făcut **varianta A**, cum a răspuns centrul la 09:35. Meniul de pornire (`limine.conf`) nu e atins. Ramura conține `wip/tuf-repornire` (deci și jurnale și despre): ajunge unirea ei.
- **Ce face:**
  - comanda `porneste vechi`: versiunea de acum și cea din `boot/vechi/` își schimbă locul. Fiecare fișier e scris alături și citit înapoi înainte să se înlocuiască ceva. A doua comandă te duce înapoi;
  - `porneste` fără nimic arată acum și cele două versiuni de pe stick;
  - în „Despre sistem” e butonul „Versiunea anterioara” (`v` de două ori). După schimb apare singur anunțul „repornire necesară”.
- **E roșie, refuzată când placa poate fi ocupată:**
  - pe stick e o listă de teste a centrului (`auto/teste.txt`);
  - o versiune nouă e în încercare;
  - pe stick e `laborator-ocupat.txt` și nu începe cu LIBER.
  Nu e pe lista albă a agentului sau a listei automate.
- **Presupunere de verificat:** am citit „`laborator-ocupat` ≠ LIBER” ca un fișier `laborator-ocupat.txt` pe stick. OS-ul nu vede discul Windows, deci nu poate citi fișierul de pe `C:`. Dacă centrul vrea alt loc, schimb.
- **Teste pe TUF (QEMU):**
  - `revenire-aleasa` trece. Pe stickul de test: schimb, verificat octet cu octet, se cere repornire; cu o listă de teste pe stick e refuzat și nimic nu se schimbă; al doilea schimb aduce totul exact ca la început;
  - trec și `despre`, `repornire`, `boot` și `auto` (16 verificări, inclusiv refuzul comenzii pe lista automată).
- **Coșul și agentul:** după răspunsul centrului, nota e în `agent_tools.rs` și în `P6-TUF-04`. Orice ștergere viitoare a agentului trece prin coș. Nu există golire automată (`wip/tuf-cos`, `68e4c7b`).
- **De făcut mai târziu, la panou:** în catalog intră `porneste vechi`, cu roșu.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #9, raportul când o aplicație cade (`wip/tuf-cadere`).

## Gata — coada #8: Files mai comod GATA (`wip/tuf-files2`, commit `089f388`)
Plan: `docs/plans/P6-TUF-10.md`. Ramura e pornită din `wip/tuf-cos`, pentru că e același fișier. Ajunge unirea lui `wip/tuf-files2`, care conține și coșul.
- **Ce e nou în Files:**
  - **bara de adresă:** `l` sau clic pe cale, scrii adresa, Enter. Un fișier îți deschide dosarul lui, cu fișierul ales;
  - **sortare:** `z` trece prin nume / mărime / tip;
  - **previzualizare în dreapta:** primele rânduri ale unui text, sau ce fel de fișier e;
  - **deschidere după tip:** un fișier binar nu mai e trimis în editor, unde apărea stricat.
  Pe ecrane înguste fereastra rămâne ca înainte, fără previzualizare.
- **Lăsat pentru un pas separat:** filele (tab-uri) în Files.
- **Teste pe TUF (QEMU):** `files2` trece, 10 verificări: cele 3 sortări cu ordinea exactă, adresa scrisă, fișierul binar, previzualizarea și captura. Trec și `files-usb`, `sysapps` și `editor`.
- **Instalat pe TUF:** nimic nou.

**Urmează:** coada #9, raportul când o aplicație cade (`wip/tuf-cadere`).

## Gata — coada #7: monitorul cu grafice GATA (`wip/tuf-monitor`, commit `9a43b87`)
Plan: `docs/plans/P6-TUF-09.md`. Ramura e independentă (pornită din `main`).
- **Ce e nou în `/bin/monitor`:**
  - două grafice pe ultimele 60 de secunde, cu o măsurătoare pe secundă: procesorul și memoria;
  - un buton roșu „Opreste” pentru programul ales (pe lângă tasta `o`).
  Lista de programe a rămas în același loc.
- **Teste pe TUF (QEMU):** `monitor` trece, 7 verificări: procesorul ocupat 2 s de test, „3 măsurători”, captura cu graficele, `demo` oprit cu butonul. `sysapps` trece neschimbat.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #5: „Repornire necesară” GATA (`wip/tuf-repornire`, commit `6424117`)
Plan: `docs/plans/P6-TUF-07.md`.
- **Ce face:**
  - OS-ul ține minte cu ce versiune a pornit (primul rând din `/usb/VERSIUNE`, citit la pornire).
  - După `actualizeaza`, pe stick e altă versiune. Atunci bara desktopului arată pe galben „Repornire necesară: pe stick e os-N (merge os-M)”.
  - „Despre sistem” are rândurile „versiunea pornită” și „repornire necesară: da”.
  - Nu se schimbă nimic la actualizare sau la revenirea automată; anunțul doar citește.
- **Teste pe TUF (QEMU):** `repornire` trece, 9 verificări. Testul scrie pe stick o VERSIUNE nouă, cum face `actualizeaza`; nucleul cere repornirea, desktopul și „Despre sistem” o arată, iar captura are bara galbenă. Trec și `desktop`, `jurnale`, `despre`, `terminal` și `boot`.
- **Reparat pe drum:** scenariul `desktop` cerea exact „24 programe” în meniu. Cu `/bin/jurnale` și `/bin/despre` sunt mai multe, așa că acum nu mai cere un număr fix (testul din nucleu le numără singur). Corectura e pusă pe `wip/tuf-jurnale` (`6be9f30`) și unită în `wip/tuf-despre` (`6d28415`).
- **Pentru sesiunea OS, ordinea de unire:** `wip/tuf-cos` e separată. `wip/tuf-jurnale` → `wip/tuf-despre` → `wip/tuf-repornire` sunt în lanț, deci ajunge unirea ultimei (le conține pe toate trei).
- **Neadăugat (de hotărât):** un buton „Repornește acum” pe desktop. Are nevoie de un apel de sistem nou pentru repornire; din shell merge `reboot`.
- **De știut pentru mai târziu:** meniul Start are loc de 28 de programe și acum sunt 25. Lansatorul cu căutare (coada #10) rezolvă asta.
- **Instalat pe TUF:** nimic nou.

**Coada #6 (revenirea aleasă):** am scris doar planul, `docs/plans/P6-TUF-08.md` pe `wip/tuf-revenire` (`8135087`), pentru că atinge pornirea stickului real. Întrebarea e mai jos. Cât aștept, lucrez mai departe în coadă.

## Făcut — corecturile centrului la panou (09:15 și 09:16), `wip/tuf-panou` commit `dcfa779`, instalat și pornit
- **Pastila roșie falsă:**
  - Cât e TEST OS și rândul a început de mai puțin de 15 minute, pastila e galbenă: „OS-ul pornește pentru test · rândul a început acum X”.
  - Începutul rândului e rândul centrului „pornit” sau raportul rândului de dinainte, pentru că fiecare rând repornește OS-ul.
  - Roșu („nu mai trimite”) apare abia după 15 minute de tăcere.
- **Fila OS:**
  - `wifi` e mutat la „Rețea”.
  - `help` e acum verde și e pus și pe lista albă a OS-ului (`auto.rs`, o linie; testul `auto` trece).
- **Aplicații:** coșul, jurnalele și „Despre sistem” apar „în lucru” (gata pe ramuri, de unit).
- **Teste:** `test_panou.py` 27/27, cu un test nou pentru pastilă (galben la 10 min, roșu la 20 min, galben din nou la rândul următor). Panoul răspunde pe `http://127.0.0.1:8765/`.

## Gata — coada #4: „Despre sistem” GATA (`wip/tuf-despre`, commit `20f3a5d`)
Plan: `docs/plans/P6-TUF-06.md`. Programul nou e `/bin/despre`.
- **Ce arată, într-o fereastră:**
  - versiunea OS-ului, a stickului și a lui cyber-gpu;
  - modelul calculatorului și placa de bază;
  - procesorul (numele exact, câte are, câte merg);
  - memoria, ecranul, placa video, placa de rețea;
  - discurile, de cât timp merge, temperatura.
  Nu arată numere de serie și nici adrese de rețea, ca o captură să poată fi trimisă oricui.
- **„Salveaza”** scrie același text în `raport/despre-sistem.txt` pe stick; comanda `trimite` îl duce în hub.
- **Nucleul:** doar citiri, din aceleași surse ca `hw`.
- **Ramura** e pornită din `wip/tuf-jurnale`, pentru că amândouă adaugă câte un tip în `sysinfo`. Așa sesiunea OS le unește fără conflict: întâi jurnale, apoi despre (sau doar despre, care le conține pe amândouă).
- **Teste pe TUF (QEMU):** `despre` trece (13 verificări: toate cheile, salvarea, niciun „serie”, captura). Trec și `jurnale` și `boot`.
- **Instalat pe TUF:** nimic nou.

## Gata — coada #3: vizualizatorul de jurnale GATA (`wip/tuf-jurnale`, commit `04d5db2`)
Plan: `docs/plans/P6-TUF-05.md`. Programul nou e `/bin/jurnale` (apare și în meniul Start, ca toate din `/bin`).
- **Ce arată:**
  - **jurnalul sistemului**, cu ora ceasului;
  - **rapoartele de pe stick și de pe disc** (`raport/`): rapoarte de test și jurnalele plăcii `gpu-jurnal-NNN`, care rămân după o blocare. Cele mai noi apar primele; la fișierele mari se păstrează sfârșitul.
- **Filtre:**
  - Nivel: toate / avertismente și erori / doar erori;
  - Modul: net, gpu, usb...;
  - Căutare după un cuvânt.
  Erorile apar roșii, avertismentele portocalii.
- **Nucleul:** o singură schimbare mică, doar citire. Programele pot cere jurnalul (`sysinfo` tip 3), cu aceleași rânduri ca `log` din shell.
- **Teste pe TUF (QEMU):** `jurnale` trece, 15 verificări: căutarea găsește exact rândul de test, nivelurile, lista de rapoarte, un raport deschis cu 2 rânduri la „avertismente și erori” și 1 la „doar erori”, captura. Trec și `boot` și `sysapps`.
- **Instalat pe TUF:** nimic nou.
- **De știut:** jurnalul de panică al nucleului nu se scrie pe disc; se văd doar jurnalele plăcii scrise pe loc. Unealta #9 (raport la cădere) poate adăuga unul.

## Gata — coada #2: coșul de gunoi GATA (`wip/tuf-cos`, commit `e88c434`)
Plan: `docs/plans/P6-TUF-04.md` (P6-TUF-03 rămâne pentru comenzile semnate ale panoului).
- **În Files, „Sterge” (`s`) mută în coș**, imediat, fișiere și dosare întregi. Fiecare disc are coșul lui (`/usb/.cos`, `/disk/.cos`). Mutarea e o redenumire pe același disc: nu se copiază nimic, merge și la dosare mari. Coșul ține minte de unde a venit fiecare lucru.
- **Butonul „Cos” (`b`)** deschide coșul. Fiecare rând arată „din <dosarul vechi>”.
- În coș:
  - **„Repune” (`i`)** duce lucrul înapoi la locul lui. Dacă dosarul vechi nu mai există, îl pune sus pe disc. Dacă acolo există deja ceva cu același nume, refuză.
  - **`s` de două ori** șterge definitiv.
  - **`g` de două ori** golește coșul.
- Coșul nu se vede în liste. Unde nu se poate face coș (discul din memorie), `s` cere confirmare și șterge definitiv, ca înainte.
- **Teste pe TUF (QEMU):** `files-usb` trece, 17 verificări: mutare în coș, locul ținut minte, repunere cu conținut identic, ștergere definitivă doar la al doilea `s`, golire doar la al doilea `g`, captura coșului. Trec și `sysapps` (ștergerea pe disc merge acum în coș), `editor` și `boot`.
- **Instalat pe TUF:** nimic nou.
- **Rămas pentru mai târziu (de hotărât de centru):**
  - Agentul și celelalte programe care șterg direct nu trec încă prin coș (ideea #16 pomenește agentul). E un pas mic, dar schimbă ce face agentul, așa că îl fac doar cu „da”.
  - Golirea automată a coșului (după vârstă sau mărime) nu există; acum golirea e doar manuală.

## Gata — SARCINA 02: panoul v1 GATA și PORNIT (`http://127.0.0.1:8765/` pe TUF)
Ramura `wip/tuf-panou`, commit `708cfd6` (`[skip ci]`; nu schimbă OS-ul, doar `tools/panou/`).
- **Aspect și file:** paleta sci-fi din SARCINA-02 (bleumarin, cyan, albastru, auriu, fără roz). File: Acum · Placa · Kronos · OS · Aplicații și unelte · Jurnale. O coloană pe telefon; fila aleasă rămâne în adresă.
- **Banda de stare** LIBER / TEST OS / ANTRENARE KRONOS / OS PORNIT e dedusă și arată rândul din care a dedus. Acum arată „TEST OS · os-590 · rândul 3 din 3”, dedus din rândul centrului de la 08:16 și din cele 2 rapoarte `ciclu-auto` de după.
  - De știut: OS-ul numește raportul `ciclu-auto-…-HHMM` la **sfârșitul** rândului (ora din nume = sfârșitul; începutul = ora − durata). De aceea un rând în curs nu are încă raport.
- **Punctul 6, reparat:**
  - Rândurile centrului se iau de la sfârșitul `COADA.md`: ultimele 8, cele mai noi sus.
  - Tabelul vechi e restrâns jos.
  - În fila Placa apare ultimul raport de test (când s-a terminat, cât a durat, ce a rulat, REZULTAT, rândurile cu simboluri/s) și ultimul `gpu-jurnal-N`.
- **Recordul** (cel mai nou „record N (P %)” din rândurile centrului) stă sus pe fiecare filă: acum 42 948 simb/s · 109,8 %.
- **Kronos:** „Acum” și „Urmează” din `stare/kronos.md`. Chatul se vede, dar e închis („în pregătire”) până la răspunsul de mai jos.
- **Fila OS (telecomanda):** 63 de comenzi pe 7 categorii, cu 🟢 / 🟡 / 🔴. Niciun buton nu trimite nimic; cât placa e ocupată, cele 🔴 apar „blocat”.
- **Aplicații și unelte:** 32 de intrări pe 6 categorii, cu starea gata / în lucru / plănuit. Sursa pentru telecomandă și aplicații e `tools/panou/catalog.json`.
- **Teste:** `test_panou.py` 25/25:
  - rândurile centrului (ordinea, ultimele 8, trecerea anului) și recordul;
  - raportul de rând;
  - Kronos;
  - banda în toate cazurile (rândul k din 3, gata, mai vechi de 3 h, Kronos pe placă / gata, OS pornit, liber);
  - fiecare comandă din `help` e în catalog, iar fiecare 🟢 e pe lista albă;
  - pagina are cele 6 file și nu folosește `innerHTML`.
  - Pagina a fost verificată și în browser, la lățimea de telefon și de laptop; fără erori.
- **Instalat pe TUF:** nimic nou (fără sudo).

- **După răspunsurile centrului (09:00):**
  - Fila Kronos arată acum și coada executantului (`cyberspace/plan/coada.md`, doar citire prin API): sarcinile în lucru sau ultimele 3, cu starea (acum S161 aprobat, S160 aprobat pentru noapte, S159 gata).
  - Chatul spune „Kronos încă nu e legat aici”.
  - Commit `e64b10a`, instalat. Limita de citire a crescut la 4 MiB, pentru că `coada.md` are ~1 MiB.
- **Chatul pe procesor în QEMU:** îl leg când vin greutățile și acordul supraveghetorului (C-182).



## Întrebări pentru centru (vechi)
- Cele de la #6 și de la coș au primit răspuns (09:35) și sunt făcute. Întrebările noi sunt sus, la coada #21/#22.

## Reparat — panoul nu se deschidea în Firefox pe TUF (5 dec, ~09:15)
**Ce era greșit (greșeala laboratorului):**
- Serverul mergea, dar asculta DOAR pe adresa Tailscale. De aceea `http://localhost:8765` dădea „Nu se poate conecta”: pe acea adresă nu asculta nimic.
- Pe laptop, numele `tuf` nu duce la Tailscale, ci la `127.0.1.1` (din `/etc/hosts`, numele propriu al laptopului), unde la fel nu asculta nimic. Un Firefox cu VPN și DNS propriu nu întreabă oricum Tailscale (MagicDNS).
- Serverul pornea din sesiunea laboratorului și din copia de lucru în care laboratorul schimbă ramurile, deci se putea opri sau schimba singur.

**Ce s-a schimbat:**
- Panoul ascultă acum și pe `127.0.0.1` (doar laptopul însuși îl vede). Commit `1a27935` pe `wip/tuf-panou`.
- Rulează dintr-o copie separată, `~/proiecte/tuf-lucru/panou`, ca serviciu de utilizator de fundal (`cyber-panou`, `systemd-run --user`, repornire la cădere). Nu depinde de sesiune.
- Serviciul e **temporar**: NU pornește singur după repornirea laptopului. Pornirea la boot rămâne pentru „da”-ul lui Adrian.
- Verificat: `127.0.0.1`, `localhost` și adresa Tailscale răspund toate 200.

**Pe TUF, în Firefox: `http://127.0.0.1:8765/`.** Pe telefon: prin Tailscale (adresa în chat, nu aici).

## Acum — SARCINA 01, panoul live: pașii 2 și 3 GATA
Ramura `wip/tuf-panou` (ultimul commit `08ae3f0`; `[skip ci]`, testele rulate pe TUF). E gata de verificat și unit de sesiunea OS.

**Pasul 3 (canalul rapid): GATA.**
- **În OS** (`kernel/src/shell/panou.rs`, câte un rând în `shell/mod.rs`, `auto.rs` și `proc/rights.rs`):
  - `panou <secunde>` pornește un fir de sistem care trimite starea direct spre TUF (`POST /os/stare`). Lista automată merge mai departe, iar `panou opreste` / `panou stare` îl controlează.
  - Starea trimisă conține: versiunea, ora, memoria, temperatura (număr), testele de placă, tabloul plăcii, sesiunea vie, ceasul de pază și ultimele 20 de rânduri de jurnal.
  - Trimiterea e semnată HMAC cu `hub/panou.cheie`. E altă cheie decât `live.cheie` și e ascunsă de programe la fel; adresa stă în `hub/panou.conf`.
  - Nu scrie pe stick, nu atinge placa. Comanda e pe lista albă.
- **Pe TUF** (`panou.py`):
  - Primește stările pe o a doua adresă (`--adresa-os`, rețeaua de acasă), unde nu se dau nici pagina, nici starea.
  - Verifică semnătura și numărul: 403 pentru semnătură greșită, 409 pentru număr vechi, 410 pentru „nu mai vreau”. Trei de 410 la rând opresc OS-ul.
  - Pagina primește noutățile pe loc (`/evenimente`) și are cartonașul „Direct de la OS (la câteva secunde)”.
- **Teste pe TUF (KVM):**
  - Scenariul QEMU nou `panou` TRECE: forma și câmpurile, jurnalul tăiat sub 16 KiB, refuzurile fără cheie / cu cheie scurtă / fără adresă, 403 și 409 de la server, 6 stări primite, oprire singură după 3 de 410.
  - `auto`, `ghpush` și `boot` TREC; `build.sh --usb` OK.
  - `test_panou.py` 15/15. Vectorul de semnătură e același în nucleu și în Python.
- `docs/LIVE.md` are o secțiune nouă, „Panoul live”, iar planul e actualizat cu ce s-a făcut altfel: semnătura în antet, fir de sistem în loc de buclă, trimitere din nucleu fără program.

**Pasul 2 (panoul din hub):** rulează pe TUF, pe Tailscale (portul 8765), repornit cu codul nou.

**Ca să meargă pe workstation (după unire, de pus de centru, nu de laborator):**
1. O cheie nouă de ≥ 32 de octeți, în două locuri: pe stick `hub\panou.cheie` și pe TUF `~/.config/cyber-panou/panou.cheie`. Laboratorul o poate genera pe TUF dacă centrul vrea.
2. Pe stick, `hub\panou.conf` cu `adresa = <adresa TUF de acasă>:8766`.
3. În `auto\teste.txt`, rândul `panou 5` la început.
4. Pe TUF, panoul pornit cu `--adresa-os <adresa TUF de acasă>`.
Atenție: adresa TUF de acasă se poate schimba (DHCP). Ar trebui o rezervare în router; asta e o acțiune a lui Adrian, doar dacă se trece la workstation.

**Urmează:** coada #2, coșul de gunoi (ramura `wip/tuf-cos`).

## Sarcina de noapte (4 dec) — rezumat
**Setul de siguranță al plăcii (P6-332): 9 min 36 s „la rece” și 7 min 32 s „la cald”, cu 6 QEMU în paralel; toate 13 TREC de ambele dăți → ținta ≤ 15 min e atinsă.**
**CI-ul complet pe TUF: 57 min 50 s (8 QEMU), față de 1 h 40 – 2 h ceas / ~23–24 h mașină pe GitHub. 244 / 255 au trecut din prima; celelalte 11 TREC toate când mediul e ca pe GitHub. Nicio greșeală reală în OS.**
Sarcina de noapte: (1) măsurarea caldă — GATA; (2) CI complet — GATA; (3) idei din Ubuntu — GATA (`laborator-tuf/idei-ubuntu.md`).

## CI complet pe TUF (4 dec 2026, 22:10–23:08, cyber-universe `0370c29` = vârful `main`, codul ca la `ee42681`)
Toate cele **254 de scenarii** din `tests/scenarios.txt` (cu `CYBER_NET=1`, ca în CI) + partea `stick` (testele pe gazdă crypto / tls / json / rtl8168 / e1000e + cele 2 construcții de stick) = 255 de lucrări, **8 locuri în paralel**, KVM pornit, cele mai lungi primele. Scenariile cu server ajutător pe porturi fixe (`before-*.sh`) au rulat câte unul (ca pe mașini separate în CI).

| | GitHub (CI 590, `ee42681`) | TUF |
|---|---|---|
| ceas | 1 h 59 min (precedenta: 1 h 39) | **57 min 50 s** |
| timp de mașină | ~23,4 h (42 de joburi) | 7,7 h (însumat pe locuri) |
| rezultat | toate verzi | 244 trec din prima; 11 picate, explicate mai jos |

Cel mai lung pe TUF: `antrenare-mini-placa-kronos` 604 s; scenariile `kronos-gpu-antrenare-513-q8-*` ~500 s fiecare (pe GitHub 1 900 s).

### Cele 11 picări — toate din DIFERENȚE DE MEDIU, nu din cod (pe GitHub nu apar)
| scenarii | cauza | dovada |
|---|---|---|
| `log`, `ahci`, `usb-disk`, `usb-floppy` | **Limba sistemului.** TUF are `ro_RO.UTF-8`; la construirea discului de test, fișierele sunt puse în ordinea sortării din terminal → „docs/, pachete/, salut.txt, Un nume…” în loc de „Un nume…, docs/…” (GitHub: `C.UTF-8`, majusculele întâi). | Rulate din nou cu `LC_ALL=C.UTF-8`: **toate 4 TREC**. |
| `analiza`, `layout-boot-usb`, `reboot` | **Laptopul prea încărcat** la finalul rulării (încărcare ~24 pe 16 fire, procesorul ~95 °C, multe construcții deodată): nucleul a numărat 63–70 de bătăi de ceas pe secundă în loc de 100 și s-a oprit singur (paza ceasului). | Rulate din nou, singure: **toate 3 TREC**. |
| `fpu-fx`, `kronos-calcul-1`, `kronos-kgr-1` | **Procesorul văzut cu KVM.** Cu KVM, QEMU dă mașinii procesorul real (`-cpu host`, cu AVX2/XSAVE); aceste teste așteaptă procesorul simplu al QEMU de pe GitHub (fără XSAVE, doar SSE2) și caută textul acelei căi. Calculele ies corecte („= referința (OK)”), doar textul diferă. | Rulate **fără KVM** (într-o copie de lucru locală, repo neatins): **toate 3 TREC**. |
| `kronos-gpu` | **O „cursă” în unealta de test `tools/qemutest.py`** (`asteapta=`): cu KVM, a doua comandă `kronos` termină în milisecunde, iar textul „simboluri generate” apare ÎNAINTE ca unealta să înceapă să-l aștepte → a treia comandă nu mai e tastată → limita de 300 s. Pe GitHub (lent) ordinea iese mereu bine. Pică de fiecare dată cu KVM (2 din 2). | Fără KVM: **TRECE** (171 s). |

**Setul de siguranță al plăcii NU e atins de niciuna** (cele 13 au trecut de 2 ori, cu KVM).

### Ce ar trebui să facă sesiunea OS ca TUF să ruleze tot CI-ul curat (propuneri)
1. În `tools/candidat.sh` (și orice rulare pe TUF): `export LC_ALL=C.UTF-8` — sau, mai bine, în `tools/build.sh` ordinea fișierelor pusă explicit (sortare fixă), ca să nu depindă de limbă.
2. `tools/qemutest.py`, `asteapta=`: textul trebuie căutat de la momentul trimiterii tastei de dinainte, nu de la momentul în care unealta ajunge la `asteapta` (repară `kronos-gpu` cu KVM).
3. Cele 3 teste de procesor: cu KVM, un model de procesor fix pentru ele (de ex. `-cpu qemu64` în coloana QEMU a scenariului) sau rulate fără KVM — de verificat de sesiunea OS (NETESTAT pe TUF).
4. Pentru CI-ul complet pe TUF: mai puține construcții deodată (de ex. 8 QEMU, dar construcțiile câte 2–3), ca laptopul să nu se încălzească la ~95 °C și ceasul mașinilor virtuale să nu rămână în urmă.

## Măsurarea „caldă” (4 dec 2026, 22:01–22:08, același commit `0370c29`)
Aceleași 6 copii, cu tot ce s-a construit data trecută păstrat — așa ar rula un candidat obișnuit.

| scenariu | rece | cald |
|---|---|---|
| kronos-gpu-antrenare-513-q8-csw-lns | 574 s | 451 s |
| kronos-gpu-antrenare-513-q8-pp | 575 s | 451 s |
| kronos-gpu-antrenare-513-tablou | 398 s | 272 s |
| kronos-gpu-antrenare-513-atentie-ds | 255 s | 148 s |
| gpu-tur | 200 s | 104 s |
| gpu-i14d | 188 s | 90 s |
| ghpush | 108 s | 79 s |
| gpu-i9 | 97 s | 97 s |
| gpu-i6 | 30 s | 30 s |
| update | 51 s | 23 s |
| boot | 32 s | 24 s |
| stick-complet | 35 s | 10 s |
| build-stick | 62 s | 2 s |
| **Total (ceas)** | **9 min 36 s** | **7 min 32 s** |

Un candidat obișnuit (cache păstrat) ≈ **7,5 min** de teste; cu `git fetch`, `verifica-rand`, `release-files` și publicarea, estimez ~8–9 min (DEDUS). Durata o dau tot cele două scenarii `q8` (~7,5 min fiecare).

## Rezultatul măsurării (4 dec 2026, 21:49–21:58, cyber-universe `0370c29`)
Fiecare din cele 6 locuri are propria copie a codului (`~/proiecte/tuf-lucru/s1…s6`) și construiește **de la zero** (fără cache): durata include construcția. KVM pornit. Durate scoase cu `tools/durate-ci.py`.

| scenariu | CI GitHub | TUF (6 în paralel) |
|---|---|---|
| kronos-gpu-antrenare-513-q8-csw-lns (pasul implicit de azi) | 1 900 s | 574 s |
| kronos-gpu-antrenare-513-q8-pp (exemplu de „opțiune schimbată”, os-590) | 1 900 s | 575 s |
| kronos-gpu-antrenare-513-tablou | 967 s | 398 s |
| kronos-gpu-antrenare-513-atentie-ds | 824 s | 255 s |
| gpu-tur | 132 s | 200 s |
| gpu-i14d | 126 s | 188 s |
| ghpush | 100 s | 108 s |
| gpu-i9 | 101 s | 97 s |
| update | 40 s | 51 s |
| boot | 47 s | 32 s |
| stick-complet | 32 s | 35 s |
| gpu-i6 | 64 s | 30 s |
| build `--usb` + `--gpu-scrie --usb` | — | 62 s |
| **Total** | **~1 h 44 (unul după altul)** | **9 min 36 s (6 în paralel); 43 min însumat** |

Ce înseamnă:
- Durata totală o dau cele două scenarii `q8` (~9,6 min fiecare, cu construcția). Restul încape în celelalte 4 locuri în timpul lor.
- Scenariile scurte nu ies mai repede decât pe GitHub (`gpu-tur`, `gpu-i14d` chiar mai încet): la ele cântărește construcția de la zero, făcută de 6 ori în paralel. Cu cache-ul păstrat între candidați ar scădea.
- Rezervă față de 15 min: ~5 min. Pentru 2 opțiuni schimbate deodată (2 scenarii `q8` în plus) tot ar încăpea (6 locuri), dacă nu cresc scenariile.
- Nu sunt incluse: `git fetch`, `verifica-rand.py`, `release-files.sh` (secunde).

## Ce s-a făcut înainte
- **Faza 1 (P6-332 pasul 1): GATA.** Ubuntu 24.04.5, i7-11800H 16 fire, 64 GB RAM. QEMU 8.2.2, OVMF, xorriso, mtools, dosfstools, fdisk, make, python3 3.12, git, curl, jq, gh 2.45, **build-essential (gcc 13.3, lipsă din plan)**, Rust nightly 1.102.0 (2026-12-03). `adrian` în `kvm`. `env-check.sh` → complet.
- **Faza 2a — Tailscale: GATA.** Tailscale 1.106.4, TUF = `tuf`, vede `desktop-br58s2c` (deocamdată prin releul Tailscale). Tailscale SSH oprit, fără nod de ieșire / rute.
- **gh autentificat** (Adriancu91). TUF scrie DOAR în hub, în `laborator-tuf/`; cyber-universe și cyber-gpu doar citire; fără Release-uri.

## Urmează (propuneri pentru centru / sesiunea OS)
1. `tests/set-placa.txt` cu cele 12 scenarii ale setului (+ scenariul opțiunii schimbate) și `tools/candidat.sh` — de scris de sesiunea OS. Scriptul meu de măsurare (locuri separate, cele mai lungi primele, porturile fixe pe rând) poate fi baza; e doar local pe TUF, nu în vreun repo.
2. Cele 4 reparații de mediu de la „CI complet” (limba, `asteapta=`, testele de procesor, construcțiile mai puține deodată).
3. `build-essential` de adăugat în P6-332 pasul 1.

## Note
- cyber-universe și cyber-gpu: neatinse (`git status` curat). Copiile de lucru: `~/proiecte/tuf-lucru/s1…s8` (~16 GB, păstrate pentru rulările calde).
- Ubuntu face singur actualizările de securitate zilnic (următoarea pe 5 dec ~06:15). Dacă schimbă QEMU sau nucleul, cifrele de mai sus se pot mișca puțin. N-am schimbat setarea.

## Aștept de la Adrian
- Să deschidă panoul pe telefon: aplicația Tailscale (același cont), apoi adresa primită de la laborator în chat (`:8765`). Apoi „da” / „nu” pentru pornirea singură a panoului pe TUF (serviciul de utilizator).

---
**GATA NOAPTEA** — 2026-12-04 23:24. Toate cele 3 puncte ale sarcinii de noapte sunt făcute: măsurarea caldă (7 min 32 s), CI complet (57 min 50 s; 11 picări din mediu, toate trec când mediul e ca pe GitHub), `idei-ubuntu.md` (20 de idei). Fără sudo, fără commit în cyber-universe / cyber-gpu.
