# Formatul Notițe: `.snotes` (caietul) și `.snote` (o notiță)

Scris de agentul `suita-os`, 23 dec 2026 (pasul 2 din `suita-os/COADA.md`). Sursa: depozitul suitei, citit la commitul `56cb20f` (11 nov 2026).
Descriere scrisă de noi, din citirea modulului Notițe; niciun rând de cod din suită. Fișierele de probă din `suita-os/formate/probe/notite/` sunt inventate de noi și au fost trecute prin cititorul suitei (rezultatele mai jos, §8).

## 1. Pe scurt
- Două feluri de fișiere, amândouă **text JSON în UTF-8**:
  - **`.snotes`** (`format: "suite-notes"`) = **caietul întreg**. E fișierul de lucru de azi: toate notițele, secțiunile, caietele, coșul. Stă în dosarul utilizatorului `Documente/Suite/Notițe.snotes` și se salvează singur, la scurt timp după fiecare schimbare.
  - **`.snote`** (`format: "suite-note"`) = **o singură notiță**, din prima variantă a modulului. Azi suita doar o **citește** (o aduce în caiet o singură dată); nu mai scrie fișiere `.snote` noi.
- Atașamentele (PDF, sunet, alte fișiere) **nu** stau în caiet, ci în dosarul vecin `Notițe-atașamente/`. Pozele, desenele și casetele stau în caiet.
- `version` e **1** peste tot. Atenție: cititorul suitei **nu verifică** numărul versiunii (vezi §6).
- Formatarea textului (aldin, titluri, culori, tabele, liste de bifat) **nu** e în câmpuri separate: e scrisă cu semne simple **chiar în textul notiței** (§4). Cine citește doar `title` și `body` are deja tot textul.

## 2. Caietul `.snotes` — câmpurile de sus
| Câmp | Tip | Obligatoriu | Ce ține |
|---|---|---|---|
| `format` | text | **da**, exact `"suite-notes"` | numele formatului; altceva → fișierul e refuzat |
| `version` | număr | se scrie mereu `1` | vezi §6 |
| `notes` | listă de notițe (§3) | **da**, trebuie să fie listă | notițele vii (inclusiv cele arhivate) |
| `sections` | listă de texte | nu | secțiunile, în ordinea din listă; poate avea și secțiuni goale |
| `sectionColors` | obiect secțiune → cheie de culoare | nu | culoarea filei secțiunii (cheile din §5.1) |
| `sectionGroups` | obiect secțiune → nume de grup | nu | grupul în care stă secțiunea (ex. „Anul 1” / „Matematică”) |
| `trash` | listă de notițe, fiecare cu `deleted` | nu | coșul; o notiță stă acolo **30 de zile** de la `deleted`, apoi se șterge la citire |
| `books` | listă de texte | nu | celelalte caiete, în ordine; **caietul principal nu apare** (el se numește „Caietul meu” pe ecran) |
| `bookColors` | obiect caiet → cheie de culoare | nu | culoarea caietului; cheia `""` (text gol) = caietul principal |

Câmpurile opționale **lipsesc** când sunt goale (nu se scriu liste sau obiecte goale).
Numele de secțiune, de grup și de caiet: spațiile repetate devin unul, fără spații la capete, **cel mult 40 de caractere**; un nume gol nu contează. Două nume care diferă doar prin litere mari sau diacritice („Ședință” / „sedinta”) sunt tratate ca **același** nume când omul adaugă sau redenumește.
O secțiune sau un caiet folosit de o notiță, dar lipsă din `sections` / `books`, se adaugă la capătul listei la citire.

## 3. O notiță (un element din `notes` sau din `trash`)
Doar 5 câmpuri sunt mereu prezente; restul apar doar când au ceva.

| Câmp | Tip | Ce ține și regulile lui |
|---|---|---|
| `id` | text | **obligatoriu în practică**; unic în caiet. Cele noi arată ca `n` + litere și cifre mici. Lipsă → la citire primește unul nou, oarecare. |
| `title` | text | titlul scris de om; poate fi gol. Pe ecran, un titlu gol se înlocuiește cu primul rând din text (cel mult 80 de caractere) sau „Notiță fără titlu”. |
| `body` | text | tot textul notiței, cu rândurile despărțite de `\n` și semnele de formatare din §4 |
| `created` | text, dată ISO 8601 (UTC, cu `Z`) | când a fost făcută; lipsă → se ia `updated` |
| `updated` | text, dată ISO 8601 | ultima schimbare; după ea se ordonează lista |
| `pinned` | `true` | fixată sus în listă |
| `color` | cheie de culoare (§5.1) | culoarea cardului |
| `bg` | cheie de fundal (§5.2) | fundal ilustrat; se desenează din semne, nu e poză |
| `pos` | număr | locul în ordinea aleasă de om (mai mic = mai sus); fără `pos` = deasupra celor așezate |
| `section` | text (≤ 40) | secțiunea; lipsă = fără secțiune |
| `book` | text (≤ 40) | caietul; lipsă = caietul principal |
| `parent` | text = `id`-ul altei notițe | subpagină sub acea notiță; pe ecran cel mult **2 niveluri**; nu poate fi propriul `id` |
| `archived` | `true` | arhivată: nu apare în listă, dar apare la căutare |
| `remind` | dată ISO 8601 | mementoul (notificare la acea oră) |
| `repeat` | `"zilnic"`, `"saptamanal"`, `"lunar"`, `"anual"` | repetarea mementoului; are sens **doar** cu `remind` |
| `images` | listă de texte `data:image/…;base64,…` | pozele, cel mult **20**; suita le micșorează la cel mult 1600 px și le scrie JPEG |
| `imageText` | listă, aceeași ordine ca `images` | textul citit din fiecare poză (OCR): text = citit, `""` = poza n-are text, `null` = încă necitită |
| `imageInk` | listă, aceeași ordine ca `images` | pentru pozele care sunt desene de mână: liniile desenului, ca text JSON (§5.4); `null` = poză obișnuită |
| `imageDiagram` | listă, aceeași ordine ca `images` | pentru pozele care sunt scheme sau modele 3D: datele lor ca text JSON (formatul schemei vine la Docs, pasul 3); `null` = altă poză |
| `imageSize` | `"s"` sau `"l"` | poze mici / mari; lipsă = mijlocii |
| `paper` | `"lines"` sau `"grid"` | foaia de sub text: cu linii / cu pătrățele; lipsă = simplă |
| `font` | numele unui font din §5.3 | fontul întregii notițe |
| `files` | listă de atașamente (§5.5) | fișierele atașate, păstrate în `Notițe-atașamente/` |
| `previews` | listă de fișe de legături (§5.6) | titlul, descrierea și poza mică a paginilor web din text, cel mult 50 |
| `sheetLinks` | listă (§5.7) | tabelele aduse dintr-o foaie de calcul, cu calea foii, ca să se poată reîmprospăta; cel mult 20 |
| `boxes` | listă de casete (§5.8) | casetele puse oriunde pe „pânza liberă” a notiței |
| `secret` | obiect (§5.9) | notiță **blocată cu parolă**: textul, pozele, atașamentele și casetele sunt criptate aici, iar `body` e gol |
| `source` | text (o cale de fișier) | doar la notițele aduse dintr-un `.snote` sau dintr-un import: de unde au venit, ca să nu fie aduse de două ori |
| `deleted` | dată ISO 8601 | **doar în `trash`**: când a fost ștearsă |

Regula de aur a listelor paralele: `imageText[i]`, `imageInk[i]`, `imageDiagram[i]` privesc **aceeași** poză `images[i]`. Listele pot fi mai scurte decât `images` (restul = `null`), niciodată mai lungi.
Pentru un cititor simplu, **poza din `images[i]` e mereu desenul gata făcut**: un desen sau o schemă se poate arăta fără să înțelegi `imageInk` / `imageDiagram`.

## 4. Textul notiței (`body`): semnele de formatare
Textul se citește pe rânduri (`\n`). Semnele sunt alese să semene cu felul obișnuit de a scrie text simplu cu formatare, așa că exportul `.md` le păstrează. Un semn fără pereche rămâne text („2 * 3”).

**Pe tot rândul (la începutul lui):**
| Semn | Înseamnă |
|---|---|
| `# `, `## ` … `###### ` | titlu de nivel 1–6 |
| `☐ ` / `☑ ` (cu sau fără spații în față) | rând de bifat: nebifat / bifat; spațiile din față = sub-element |
| `• `, `- `, `* ` | listă cu buline |
| `1. ` sau `1) ` | listă numerotată |
| spații în față la un paragraf obișnuit | retragere, în trepte de 4 spații, cel mult 32 |
| `⭐ `, `❓ `, `💡 `, `📞 `, `📌 ` | semne pe rând: Important, Întrebare, Idee, De sunat, De ținut minte (apar în rezumat) |
| rând care începe cu `|` | rând de tabel; celulele se despart cu `|`; dacă al doilea rând are doar `-` și `:` în celule, primul rând e capul tabelului |
| `{la centru:…}`, `{la dreapta:…}`, `{stânga-dreapta:…}` pe tot rândul | aliniere (la mijloc, la dreapta, la ambele margini) |
| rând gol | desparte paragrafele |

**În interiorul rândului (se pot pune unele în altele, dar nu trec peste capătul rândului):**
| Semn | Înseamnă |
|---|---|
| `**text**` | aldin |
| `*text*` | cursiv |
| `***text***` | aldin și cursiv |
| `~~text~~` | tăiat |
| `==text==` | evidențiat (galben) |
| `++text++` | subliniat |
| `{roșu:text}` | culoarea textului; numele din §5.3 |
| `{fundal verde:text}` | culoarea evidențierii |
| `{mare:text}` | mărimea: `foarte mic` (0,75), `mic` (0,85), `mare` (1,3), `foarte mare` (1,7), `uriaș` (2,2) — față de textul obișnuit |
| `{font Georgia:text}` | fontul bucății; numele din §5.3 |
| `{ecuație:a/b + x^2}` (sau `{ecuatie:…}`) | o ecuație scrisă pe un rând (`a/b`, `x^2`, `sqrt(x)`, `sum_(i=1)^n` …); `\{` și `\}` sunt acolade din ecuație, nu închid semnul |

Reguli de potrivire: după semnul de deschidere nu vine spațiu, înaintea celui de închidere nu e spațiu, perechea e pe același rând. Acolada se închide la prima `}` care nu are pereche înăuntru.
Stilurile de paragraf sunt doar combinații de semne: **Citat** = `{gri:*…*}`, **Sursă** = `{mic:{gri:…}}`, **Cod** = `{font Consolas:…}`.

**Alte lucruri recunoscute în text:**
- **Etichete:** `#cuvânt` la început de rând sau după spațiu, `(`, `,`, `;` — litere, cifre, `_`, `-`, 1–40 de caractere. Se compară fără diacritice și fără litere mari (`#Ședință` = `#sedinta`). Se caută și în titlu.
- **Legături între notițe:** `[[Titlul altei notițe]]` (1–80 de caractere, fără paranteze drepte și fără rând nou). Se potrivesc cu titlul arătat al notiței, fără diacritice și litere mari.
- **Adrese web:** ce începe cu `http://`, `https://` sau `www.`; punctuația de la capăt nu intră, o `)` rămâne doar dacă are pereche în adresă.

## 5. Valorile și structurile mici
**5.1 Culorile notițelor, secțiunilor și caietelor** (cheie → nume, fundal luminos, fundal întunecat):
`rosu` Roșu #fde2e1 / #4a2427 · `portocaliu` Portocaliu #feead0 / #4a3420 · `galben` Galben #fdf6c3 / #45401c · `verde` Verde #dcf5dc / #1f3d27 · `albastru` Albastru #dbeafe / #1f2f4d · `mov` Mov #ede4fd / #33264f · `gri` Gri #e9e9ee / #33333d.

**5.2 Fundalurile ilustrate** (cheie → nume): `cumparaturi` Cumpărături · `mancare` Mâncare · `muzica` Muzică · `calatorie` Călătorie · `petrecere` Petrecere · `locuri` Locuri · `idei` Idei · `natura` Natură. Se desenează ca un model discret din două semne (emoji) care se repetă; în fișier stă doar cheia.

**5.3 Numele din text** (scrise exact așa, cu diacritice):
- culori de text / evidențiere (text, fundal): `roșu` #d32f2f / #ffcdd2 · `portocaliu` #e65100 / #ffe0b2 · `galben` #b08900 / #fff176 · `verde` #2e7d32 / #c8e6c9 · `albastru` #1565c0 / #bbdefb · `mov` #7b1fa2 / #e1bee7 · `roz` #c2185b / #f8bbd0 · `gri` #616161 / #e0e0e0. (Atenție: aici `roșu` are diacritice; cheia de culoare a notiței din 5.1 e `rosu`, fără.)
- fonturi (pentru `font` și `{font …:}`): Arial, Calibri, Cambria, Comic Sans MS, Consolas, Courier New, Georgia, Ink Free, Segoe Print, Segoe UI, Tahoma, Times New Roman, Trebuchet MS, Verdana. Sunt fonturile obișnuite ale sistemului pe care rulează suita; un OS fără ele alege cel mai apropiat font (cu sau fără serife, cu lățime fixă, de mână).

**5.4 Desenul de mână** (text JSON în `imageInk[i]` sau în `boxes[].ink`): `{"v":1, "paper":"blank"|"lines"|"grid", "h":<înălțimea foii, 150–2400, opțional>, "strokes":[…]}`. Foaia are lățimea **1200** de puncte și înălțimea `h` (lipsă = 800). Fiecare linie: `tool` (`pen` creion, `marker` evidențiator, `line`, `rect`, `ellipse`, `erase` radieră), `color` (`#` + 3–8 cifre hexa), `size` (0–200), `pts` = listă de `[x, y, apăsare]` (apăsarea 0–1), `round: true` opțional. Liniile se desenează **în ordine**; `erase` șterge ce e dedesubt. Un desen mai mare de ~600.000 de caractere rămâne doar poză.

**5.5 Atașamentul** (`files[]`): `id` = numele fișierului din `Notițe-atașamente/`, doar litere mici și cifre + `.pdf`, `.webm` (sunet sau film înregistrat) sau `.bin` (orice alt fișier); `name` = numele original (≤ 200); `size` = octeți; `text` = textul primelor pagini ale PDF-ului, pentru căutare (≤ 20.000); `enc` = doar la notițele blocate (§5.9). Un atașament are cel mult 100 MB. Fișierele din dosar **nu se șterg singure** (o notiță readusă dintr-o versiune veche își regăsește atașamentele).

**5.6 Fișa unei legături** (`previews[]`): `url` (≤ 2000), `title` (≤ 300), `desc` (≤ 600), `site` (≤ 100), `thumb` (poză mică `data:image/jpeg|png|webp;base64,…`, sub 200.000 de caractere), `video: true` (pagina e un clip).

**5.7 Tabel adus dintr-o foaie** (`sheetLinks[]`): `path` = calea foii pe disc (≤ 1000), `sheet` = numele foii, `text` = tabelul pus în notiță, în forma `| a | b |`. În OS, calea poate să nu existe: tabelul rămâne oricum în `body`.

**5.8 Caseta de pe pânza liberă** (`boxes[]`, cel mult 200): `id` (litere mici și cifre, ≤ 24), `x`, `y` (colțul din stânga-sus, în pixeli, 0–6000, întregi), `w` (lățimea, 120–900), `text` (≤ 20.000), `img` (poză `data:image/jpeg|png|webp`, cel mult 30 de casete cu poză), `ink` (desenul din care e făcută poza, §5.4; doar cu `img`), `group` (casetele cu același grup se mută împreună; un grup cu o singură casetă nu există). **Ordinea de citire** (pentru căutare și export): casetele care încep la cel mult 24 de pixeli una de alta pe verticală sunt pe același rând; rândurile de sus în jos, apoi de la stânga la dreapta.

**5.9 Notița blocată** (`secret`): `{"v":1, "salt":…, "iv":…, "data":…}`, toate trei în base64.
- Cheia se face din parolă: parola în forma Unicode NFC, în UTF-8 → **PBKDF2 cu SHA-256, 310.000 de pași**, sarea de 16 octeți din `salt` → cheie **AES-256-GCM**. `iv` are 12 octeți și e nou la fiecare salvare. `data` = textul criptat urmat de eticheta de verificare de 16 octeți.
- Decriptat, `data` e un text JSON cu: `body` și, dacă au fost, `images`, `imageText`, `imageInk`, `imageDiagram`, `files`, `boxes`.
- Rămân la vedere: `title`, culoarea, secțiunea, datele, mementoul. Parola nu e păstrată nicăieri; o parolă greșită se vede pentru că verificarea AES-GCM pică.
- Atașamentele unei notițe blocate sunt și ele criptate pe disc, cu aceeași cheie; `iv`-ul fiecăruia stă în `enc`, iar lista `files` stă în partea criptată.

**5.10 Mementoul care se repetă:** repetarea *k* = data din `remind` + *k* zile (`zilnic`), + 7*k* zile (`saptamanal`), + *k* luni (`lunar`) sau + *k* ani (`anual`), socotit în **ora locală**. Dacă ziua nu există în luna aceea (31 → februarie), cade pe **ultima zi** a lunii.

## 6. Ce face cititorul suitei cu ce nu cunoaște (important pentru OS)
- `format` greșit sau `notes` care nu e listă → **refuz**, cu mesajul că fișierul nu e un caiet de notițe.
- `version` **nu se verifică**: un `version: 2` e citit ca 1 și scris înapoi ca 1.
- **Câmpurile necunoscute se pierd**, sus și în notițe: cititorul reface fiecare notiță doar din câmpurile cunoscute, iar caietul se salvează singur, deci la prima salvare dispar.
- **Valorile greșite se scot fără mesaj**: o culoare, un fundal sau un font necunoscut, `pinned` / `archived` care nu sunt exact `true`, o dată care nu se poate citi, `repeat` fără `remind`, `parent` egal cu propriul `id`, poze care nu sunt `data:image/…`, atașamente cu nume nepermis.
- Ce se poate repara se repară: titlul număr → text; numele de secțiuni curățate și tăiate la 40; casetele duse în limite (`x`, `y` între 0 și 6000, `w` între 120 și 900, numere rotunjite), casetele fără câmpul `text` scoase, casetele cu `id` nepermis primesc `b<poziție>`; `size` nepermis → 0.
- Elementele din `notes` care nu sunt obiecte se sar. Notițele din coș mai vechi de 30 de zile se șterg la citire.
- Capcană văzută la probă: dacă o poză din `images` e scoasă (nu e `data:`), textele din `imageText` **nu** se mută cu ea, deci rămân lipite de poza greșită. Un scriitor din OS nu trebuie să scrie niciodată altceva decât `data:image/…` în `images`.
- Atenție la ID-uri: caseta fără `id` primește `b0`, `b1`… după poziție, care se poate ciocni cu un `id` existent.

Pentru OS: un cititor care vrea să **nu strice** fișierele suitei trebuie să păstreze tot ce nu înțelege (câmpurile necunoscute, `imageDiagram`, `secret`), chiar dacă nu le arată.

## 7. `.snote` — notița singură (varianta veche)
| Câmp | Tip | Ce ține |
|---|---|---|
| `format` | `"suite-note"` | obligatoriu; altceva → refuz |
| `version` | `1` | nu se verifică |
| `title` | text | titlul |
| `body` | text | textul, cu aceleași semne ca în §4 |
| `updatedAt` | dată ISO 8601 | ultima schimbare |

Exemplu minim: `{"format":"suite-note","version":1,"title":"O notiță","body":"Text.","updatedAt":"2026-12-01T09:00:00.000Z"}`.
La deschidere, suita face din el o notiță nouă în caiet (`created` = `updated` = `updatedAt`, `source` = calea fișierului); dacă aceeași cale a fost deja adusă, doar o arată. Orice alt câmp se pierde.

## 8. Fișierele de probă (`suita-os/formate/probe/notite/`, inventate de noi)
Toate au fost citite cu cititorul suitei (commitul `56cb20f`) pe 23 dec 2026; rezultatul e scris lângă fiecare.

| Fișier | Ce probează | Ce face suita |
|---|---|---|
| `minim.snotes` | o notiță, doar cele 5 câmpuri | citește identic |
| `gol.snotes` | caiet fără notițe | citește identic |
| `bogat.snotes` + `Notițe-atașamente/mk7an3x01.pdf` | aproape tot: fixată, culoare, fundal, memento săptămânal, listă de bifat cu sub-element, titluri, tabel, aliniere, culori, mărimi, font, ecuație, citat, etichete, `[[legătură]]`, adresă web cu fișă, subpagină, PDF atașat, poză cu text și desen, pânză cu 3 casete (2 în grup, una cu poză și desen), arhivată, **notiță blocată**, tabel din foaie, secțiuni (una goală), grup de secțiuni, al doilea caiet, culori de caiete, coș | citește **același conținut** (ordinea cheilor poate diferi — comparați ca JSON, nu octet cu octet). Notița din coș are `deleted` = 22 dec 2026, deci după **21 ian 2027** dispare la citire |
| — notița blocată din `bogat.snotes` | parola de probă, **inventată**: `parola-de-proba` | se deschide; textul ascuns: „Text ascuns de probă.” + un rând de bifat + o poză. Altă parolă → „Parola nu e bună.” |
| `ciudat.snotes` | valori greșite peste tot, câmpuri necunoscute, `version: 2`, elemente care nu sunt notițe, coș vechi | dă exact `ciudat.asteptat.snotes` (care, citit din nou, rămâne la fel) |
| `refuzat-alt-format.snotes` | `format: "suite-doc"` | refuz |
| `refuzat-fara-lista.snotes` | `notes` e text, nu listă | refuz |
| `minim.snote` | notița singură, veche | citește titlul, textul și data |

## 9. Lista de verificare pentru cine scrie cititorul din OS
1. ☐ Refuză fișierul dacă `format` nu e `suite-notes` (sau `suite-note`) ori dacă `notes` nu e listă; nu cere `version`.
2. ☐ Arată fiecare notiță din `notes` cu `title` și `body`; titlul gol → primul rând din text.
3. ☐ Ascunde notițele cu `archived: true` din listă, dar găsește-le la căutare; nu arăta `trash` decât în „Coș”.
4. ☐ Ordinea: întâi cele `pinned`, apoi după `updated` (cea mai nouă sus).
5. ☐ Rândurile `☐` / `☑` ca listă de bifat; bifarea schimbă doar semnul din `body`.
6. ☐ Semnele din §4: măcar titlurile, aldin, cursiv, tabelele; restul se poate arăta ca text, fără să se piardă.
7. ☐ Pozele din `images` (sunt `data:` — PNG sau JPEG în base64); desenele și schemele se arată tot din `images`.
8. ☐ Casetele din `boxes`, la `x`, `y`, cu lățimea `w`; textul lor intră la căutare.
9. ☐ Atașamentele: caută `Notițe-atașamente/<id>` lângă caiet; dacă lipsește, arată numele (`name`), nu cădea.
10. ☐ Notița cu `secret`: arată titlul și un lacăt; deschide-o doar cu parola (§5.9). Proba: `bogat.snotes` + `parola-de-proba`.
11. ☐ Căutarea fără diacritice și fără litere mari, în titlu, text, casete, textul pozelor, numele și textul atașamentelor, fișele legăturilor.
12. ☐ La scriere: păstrează **tot** ce n-ai schimbat, inclusiv câmpurile pe care nu le înțelegi; scrie date ISO cu `Z`; nu scrie liste sau obiecte goale; `version: 1`.
13. ☐ Proba de nestricare: citește și scrie înapoi `bogat.snotes` fără schimbări → același conținut JSON.
14. ☐ Mementourile: următoarea dată după §5.10; o notificare la ora din `remind`, în ora locală.

## 10. Observații pentru suită (nu le reparăm noi; centrul decide dacă le duce sesiunii suitei)
- La deschiderea unei notițe blocate, partea decriptată nu pare să readucă și casetele (`boxes`), deși ele se criptează la blocare: de verificat în suită dacă o notiță blocată cu casete le pierde după deblocare.
- Textele din `imageText` nu se aliniază din nou când o poză stricată e scoasă la citire (§6).
