# Protocolul telecomenzii, versiunea 1 (T0-b)

**Scris de:** sesiunea `telecomanda`, 24 dec 2026. Numerele de aici sunt fixe: o schimbare = versiunea 2.
**Pe ce stă:** pe plicul „CYBER-ECRAN 1” care există deja în OS, în releu și în pagina de telefon (`TEREN.md` §1): aceleași salut, criptare și lungimi. Versiunea 1 adaugă **un cadru nou (`CEC3`)**, **mouse și taste adevărate** și **frâna pentru legături lente**.
Confirmat de centru pe 24 dec, 03:01 (`COADA.md`).
**Ce e probat, în SIMULARE:** cadrul `CEC3` (§3) cu `codec/`; de la T0-d și salutul (§2), frâna (§5), semnul de viață, `MOD` și rândurile `m`, `k`, `t` cu pagina și OS-ul de probă (`simulator/`); de la T1 și reluarea (§6); de la T2 tot §4, cu `intrari/`; de la T4 §10, cu `schimb/`; de la T5 §11, cu `legari/`; de la T6 §12, cu `plafon/`; §13, **oprit** până la „da”-ul lui Adrian, cu `imperechere/`; de la T2-c §14, cu `avertizare/`; de la T2-d §15, **oprit și nelegat**, cu `cod/`; `NUT `, `dreapta` și limita textului copiat (**[T2-b]**: adăugate după răspunsurile integratorului din codul OS-ului) cu `simulator/proba_azi.py`. Rândurile marcate **[T0-d]**, **[T1]**, **[T2]**, **[T3]**, **[T4]**, **[T5]**, **[T6]** sunt lămuriri adăugate atunci; niciun număr nu s-a schimbat.

## 1. Plicul (neschimbat)
- OS → pagină: **mesaje** = 4 octeți lungime (little-endian) + corp. Primii 4 octeți ai corpului spun felul: `TXT `, `CEC2`, `HSH `, `CLP `, `FIS `, `FIB ` (de azi) și cele noi: `SAL `, `CEC3`, `MOD `, `VIU `, `CUR `, iar pentru §10 `COP `, `INC `, `BUC `, `SUM `, `PRI `, `GTA `, `NUA `, `LIS `, pentru §11 `LEG `, iar pentru §12 `PLC `; pentru §4 și `NUT ` (**[T2-b]**), pentru §13 `IMP `, iar pentru §14 `AVZ ` și `INT `.
- Pagină → OS: **rânduri** de text UTF-8 terminate cu `\n`, cel mult 512 octeți (în afară de `bucata`, ca azi, și de rândul `b` din §10: cel mult 4096).
- Toate numerele din cadre sunt little-endian. Culorile se scriu `R G B`, câte un octet.

## 2. Salutul cu versiune
1. Sesiunea se deschide ca azi; OS-ul trimite primul `TXT `.
2. Pagina trimite `salut 1 cec3` sau, când vrea doar să privească, `salut 1 cec3 doar-vedere`.
3. OS-ul răspunde `SAL 1 cec3 <ce știe, despărțit prin virgule>`, din: `mouse`, `dreapta` (**[T2-b]**), `rotita`, `taste`, `text`, `copiere`, `fisiere`, `cursor`, `legari`, `placa`, `termina` (**[T1-d]**, §7), `avertizare` (**[T2-c]**, §14). Primul cadru de după `SAL ` e un `CEC3` întreg.
4. Fără `SAL ` în 3 s, OS-ul e unul vechi: pagina rămâne pe `CEC2` și pe rândurile de azi (`atingere`, `text`, `tasta`).
5. O pagină veche nu trimite `salut`: OS-ul rămâne cu ea pe `CEC2`.
6. **[T0-d]** OS-ul așteaptă salutul cel mult 1 s după `TXT OK`, înainte de primul `CEC2` (altfel ar trimite degeaba un ecran întreg în formatul vechi). Un salut venit mai târziu e bun și el: OS-ul trece atunci pe `CEC3`, cu un cadru întreg.
7. **[T0-d]** Corpul e text: `SAL 1 cec3 mouse,text,taste`. Ce nu e în listă pagina trimite cu rândurile de azi (`atingere`, `text`, `tasta`), deci la T1 OS-ul poate răspunde doar `SAL 1 cec3`.

Cu `doar-vedere`, OS-ul nu dă controlul în acea sesiune, orice ar cere pagina.
**[T5]** Nici pagina nu mai trimite atunci altceva decât `salut`, `nume`, `legari`, `primit`, `ritm`, `viu`, `cadru-intreg`, `poza` (**[T6]**), `verifica`, `stare`, `gata`, oricare ar fi OS-ul. Ca să iasă din acest mod, închide sesiunea (`gata`) și se leagă din nou, fără `doar-vedere`.

## 3. Cadrul `CEC3`
Un cadru duce ecranul paginii de la cadrul dinainte la cel de acum. Ordinea: capul, mutările, plăcile.

### 3.1 Capul (20 de octeți)
| Octet | Mărime | Ce |
|---|---|---|
| 0 | 4 | `CEC3` |
| 4 | u32 | numărul cadrului: cel dinainte + 1 |
| 8 | u32 | numărul ultimului rând de mouse / taste (§4) făcut **înainte** să fie luată imaginea; 0 = niciunul |
| 12 | u16 | lățimea ecranului, 1–8192 |
| 14 | u16 | înălțimea ecranului, 1–8192 |
| 16 | u8 | semne: 1 = **cadru întreg** (pagina pornește de la un ecran negru); 2 = **mai urmează** (bugetul s-a terminat, restul vine în cadrele următoare) |
| 17 | u8 | câte mutări, 0–16 (0 la un cadru întreg) |
| 18 | u16 | câte plăci |

Un cadru care nu e întreg și nu are numărul așteptat sau mărimea ecranului se refuză; pagina cere `cadru-intreg`.
Câmpul de la octetul 8 dă **întârzierea de la clic la imagine** pe ceasul paginii, fără să potrivim ceasurile.

### 3.2 Mutările (12 octeți fiecare)
Șase u16: `sx sy dx dy w h` = dreptunghiul `w × h` de la (`sx`, `sy`) e acum la (`dx`, `dy`). Toate sursele se citesc din ecranul **de dinaintea** cadrului, apoi se scriu în ordine. Folosite la text derulat și la ferestre trase.

### 3.3 Plăcile
Ecranul e tăiat în plăci de 64 × 64, numerotate pe rânduri de la 0; cele din margine pot fi mai mici. Fiecare placă din cadru:
- u16 = numărul plăcii;
- u8 = felul (mai jos), plus `0x80` dacă se trimite doar un dreptunghi din ea;
- la `0x80`: 4 octeți `x y w-1 h-1`, în interiorul plăcii;
- pixelii dreptunghiului, rând după rând, în forma felului:

| Fel | Nume | Octeții |
|---|---|---|
| 0 | o culoare | `R G B` |
| 1 | paletă | u8 câte culori (2–16), culorile, apoi indicii pe 1 bit (2 culori), 2 biți (3–4) sau 4 biți (5–16); primul pixel în biții de sus; fiecare rând începe la octet nou |
| 2 | jetoane | până se umple dreptunghiul, vezi mai jos |
| 3 | crud | `R G B` pentru fiecare pixel |

Codorul alege felul cel mai scurt.

### 3.4 Jetoanele (felul 2)
„Stânga” = pixelul scris chiar înainte (negru la început; trece de la un rând la altul). „Sus” = pixelul de pe rândul dinainte al dreptunghiului. Tabela are 64 de culori, toate negre la începutul plăcii; locul unei culori `c` = `0x00RRGGBB` este `(c × 0x9E3779B1 mod 2^32) >> 26`.

| Octet | Ce face |
|---|---|
| `00nnnnnn` | repetă pixelul din stânga de n + 1 ori |
| `01nnnnnn` | copiază n + 1 pixeli de sus (nu pe primul rând) |
| `10iiiiii` | un pixel cu culoarea i din tabelă |
| `C0` + `R G B` | un pixel de culoare nouă, pusă și în tabelă la locul ei |
| `C1` + u16 n | repetă stânga de n ori |
| `C2` + u16 n | copiază n pixeli de sus |
| altul | cadru stricat |

### 3.5 Exemple (ecran de 128 × 64; proba `the_examples_in_the_document` le compară cu codorul)
**A.** Primul cadru: tot ecranul `182838`. Cadru întreg, 2 plăci de o culoare:
```
43 45 43 33 01 00 00 00 00 00 00 00 80 00 40 00 01 00 02 00
00 00 00 18 28 38
01 00 00 18 28 38
```
**B.** După rândul nr. 41 apar 4 puncte albe la (70, 10) și unul sub primul. Placa 1, dreptunghi `6 10`, 4 × 2, paletă de 2 culori:
```
43 45 43 33 02 00 00 00 29 00 00 00 80 00 40 00 00 00 01 00
01 00 81 06 0a 03 01 02 ff ff ff 18 28 38 00 70
```
**C.** După rândul nr. 42 punctele s-au mutat la (20, 30). O mutare, apoi locul vechi colorat la loc:
```
43 45 43 33 03 00 00 00 2a 00 00 00 80 00 40 00 00 01 01 00
46 00 0a 00 14 00 1e 00 04 00 02 00
01 00 80 06 0a 03 01 18 28 38
```

## 4. Mouse, taste, text (de la T2)
Fiecare rând are un număr `n`, din 1 în 1, același șir pentru toate felurile.
| Rândul | Ce |
|---|---|
| `m <n> <x> <y> <butoane>` | mouse-ul e la (x, y) în pixelii OS-ului; butoanele apăsate acum: 1 stânga, 2 dreapta, 4 mijloc. Clic = apăsat, apoi ridicat; tras = mai multe `m` cu butonul apăsat; dublu clic = două clicuri, îl judecă OS-ul |
| `r <n> <x> <y> <dx> <dy>` | rotița; 120 = o treaptă; `dy` pozitiv = în jos |
| `k <n> <1 sau 0> <cod> <modificatori>` | tastă apăsată / ridicată; codul = numele tastei din standardul W3C „UI Events code” (`KeyA`, `Enter`, `ArrowLeft`, `F5`); modificatori: 1 Shift, 2 Ctrl, 4 Alt, 8 Meta, 16 AltGr |
| `t <n> <text>` | text gata compus (tastatura telefonului, diacritice), cel mult 200 de caractere, fără caractere de control |
| `sus <n>` | ridică tot ce e apăsat. Pagina îl trimite când își pierde fereastra; OS-ul îl face singur la capătul sesiunii |

Exemplu, un clic la (300, 200): `m 7 300 200 1`, apoi `m 8 300 200 0`.
Pagina trimite cel mult 60 de mișcări pe secundă; schimbările de butoane pleacă toate.
**Atingerea** (T3) nu are rânduri ale ei: pagina o preface în `m` și `r`.

**[T2] Lămuriri** (cititorul gata scris: `intrari/`, Rust `no_std + alloc`):
- **`m`:** dacă rândul are și alt loc, și alte butoane, OS-ul mută întâi, apoi apasă sau ridică. Un loc în afara ecranului se aduce la margine. Cât un buton e apăsat, pagina trimite mișcările și din afara imaginii.
- **`r`:** `dx` pozitiv = la dreapta. Mai multe trepte pot veni adunate într-un rând.
- **Dublul clic** îl judecă OS-ul după ora la care primește rândurile. Propunem 500 ms și 4 pixeli: așa a fost probat pe o legătură care tremură cu 0–80 ms.
- **`k`, codul:** OS-ul îl citește **ca pe o tastatură americană** (`KeyA` + Shift = `A`), oricare ar fi tastatura din fața paginii. Un semn pe care locul acela nu l-ar da pe tastatura americană (ă, ș, alt loc pentru Y / Z, Caps Lock, AltGr, cifrele din dreapta) vine ca `t`. Cu Ctrl, Alt sau Meta, pagina trimite litera scrisă pe tastă (Ctrl + tasta pe care scrie Z = `KeyZ`).
- **`k`, ținut apăsat:** repetarea o face pagina: `k <n> 1 …` din nou pentru o tastă deja apăsată. OS-ul **nu** repetă singur tastele telecomenzii (altfel, la o legătură care se oprește, ar scrie la nesfârșit).
- **`k`, modificatorii** = cum sunt în clipa aceea, cu tasta de acum cu tot. Shift, Ctrl, Alt și Meta vin și ca taste (`ShiftLeft`, `ControlLeft`, `AltLeft`, `MetaLeft`; dreapta: `…Right`).
- **`t`** se scrie așa cum e, orice modificator ar fi apăsat.
- **Nu se trimit:** Caps Lock, Num Lock, Scroll Lock, tastele de volum. Efectul lor se vede în semnele venite ca `t`.
- **Un rând greșit** (câmp lipsă sau în plus, număr care nu crește, peste 16 taste ținute) nu schimbă nimic: `TXT REFUZAT: …`.
- **Ce era apăsat se ridică** la `sus`, la orice ieșire din `MOD control` și la capătul sesiunii, oricum s-ar termina.
- Pagina se uită separat la fiecare cuvânt din `SAL `: `mouse` (altfel `atingere`), `rotita`, `taste` (altfel `tasta`), `text`.

- **[T1-b] Un text mai lung de 200 de semne** pleacă bucată cu bucată: după fiecare `t`, pagina trimite `viu <n>` și așteaptă `VIU <n>` înainte de bucata următoare; ce se apasă între timp așteaptă la rând. Merge fiindcă OS-ul face rândurile în ordine și răspunde la `viu` abia după ele.
- **[T1-b] `TXT REFUZAT: coada tastaturii e plina`** (forma e fixă) = programul din OS nu mai ia taste; din rândul acela a intrat doar începutul. Pagina se oprește: nu mai trimite nici restul textului, nici tastele apăsate după el (un `Enter` ar porni o comandă scrisă pe jumătate), și spune câte semne au intrat.

**[T2-b] Un OS care știe mai puțin** (nimic nu se pierde pe tăcute; toate sunt adaosuri, o pagină sau un OS fără ele merg ca înainte):
- **`NUT <n> <cod> <modificatori>`** (OS → pagină): pentru tasta din rândul `k` cu numărul `n` OS-ul nu are nimic. Se trimite la apăsare, nu la repetare și nu la ridicare. Pagina o spune o dată pe sesiune pentru fiecare tastă și stinge butonul ei; o tastă învățată mai târziu de OS nu cere nimic nou în pagină. `Shift` și `Ctrl` singure nu primesc `NUT `.
- **`dreapta`** în `SAL ` = programele din OS primesc și clicul din dreapta și din mijloc. Fără el, pagina trimite rândurile `m` la fel, dar spune o dată că doar clicul din stânga face ceva. Fără `rotita` nu pleacă niciun `r`, iar pagina o spune.

**[T3] Degetele și tastatura telefonului** (nimic nou pentru OS: aceleași rânduri):
- O atingere = `m … 1`, `m … 0`; ținut apăsat 0,5 s și ridicat = `m … 2`, `m … 0`; ținut și mișcat = tras cu butonul 1. A doua atingere, dacă vine în 450 ms și la cel mult 24 de pixeli ai paginii, ia locul primei: OS-ul vede un dublu clic în același punct.
- Două degete împreună = `r`, doar în trepte întregi (120), cu mouse-ul la locul dintre degete; textul merge după degete. Mărirea și plimbarea sunt numai ale paginii: nu pleacă nimic la OS.
- Tastatura telefonului nu spune taste, ci schimbă un text. Pagina trimite ce s-a schimbat: ce a dispărut ca `k` `Backspace`, câte unul pe semn, ce a apărut ca `t`, rândul nou ca `k` `Enter`. Un cuvânt corectat vine deci ca mai multe `Backspace`, apoi `t`: într-un program în care `Backspace` nu șterge semnul dinainte, corectura iese greșit.

## 5. Ritmul și frâna
- **[T4]** Pagina cere singură `ritm 15 <octeți>` după legătură, între 8192 și 65536: vrea ca un mesaj să nu stea la rând mai mult de ~60 ms. Află cât stă din `viu` (§6), trimis atunci de cel mult 4 ori pe secundă. Un plafon pus de OS nu lungește rândul, deci nu micșorează cadrele. Pentru OS nu e nimic nou de făcut: `ritm` și `viu` erau deja.
- **[T4]** Când bugetul taie un cadru, OS-ul trimite întâi bucățile de lângă locul unde omul tocmai a apăsat sau a scris (`Encoder::look_at`, 300 ms după faptă). Forma cadrului nu se schimbă.
- `primit <numărul cadrului>` — pagina îl trimite după ce a desenat cadrul. OS-ul ține **cel mult 2 cadre neconfirmate**; cât așteaptă, nu face altele, deci pagina primește mereu imaginea cea mai nouă, nu un șir vechi.
  - **[T0-d]** `primit N` confirmă toate cadrele până la N. Un cadru pe care pagina nu l-a putut folosi e confirmat și el, după `cadru-intreg`, ca OS-ul să nu rămână pe loc.
  - **[T0-d]** O pagină ascunsă (alt tab, telefon blocat) nu desenează, deci nu confirmă: OS-ul se oprește singur după 2 cadre.
- `ritm <cadre pe secundă> <octeți pe cadru>` — cât cere pagina. Implicit `ritm 15 65536`; `0` la octeți = fără limită. Un cadru trece peste limită cu cel mult o placă (12 295 de octeți).
- Plafonul OS-ului cât lucrează placa e mereu mai tare decât cererea paginii (**[T6]** regula întreagă: §12).
- **[T1-b]** Dacă ecranul își schimbă mărimea în mijlocul sesiunii: codor nou, cadru întreg, numerele de la 1. Un `primit` pentru un cadru de dinainte poate veni după aceea: OS-ul ia cel mult numărul ultimului cadru trimis, altfel frâna s-ar bloca. Și `Input` se face din nou, cu mărimea nouă, după `release()`.
- `cadru-intreg` — pagina și-a pierdut copia. `verifica` și răspunsul `HSH ` rămân ca azi. **[T0-d]** Cu `CEC3`, `HSH ` duce numărul ultimului cadru trimis și suma ecranului pe care pagina trebuie să-l aibă după el, și când bugetul l-a tăiat (`Encoder::sent`).

## 6. Semnul de viață și reluarea
- Pagina trimite `viu <n>` la 10 s (**[T4]** mai des cât trimite sau primește mult, §5); OS-ul răspunde `VIU <n>` pe loc.
- Pagina fără niciun mesaj de 25 s socotește legătura căzută și o reia după 1, 2, 4, 8, apoi din 15 în 15 s.
- OS-ul fără niciun rând de 30 s închide sesiunea și ridică tot ce era apăsat.
- După reluare: salutul din nou, apoi cadru întreg.
- **[T1]** Pagina **nu** reia singură după o cheie greșită, un `REFUZAT` la salut, un record stricat sau „Închide”: acolo hotărăște omul. Controlul nu se reia niciodată singur: orice sesiune nouă începe cu `MOD vedere`.
- **[T5]** `TXT OPRIT: <de ce>`, apoi sesiunea închisă = cineva a oprit legătura de la calculator. Pagina arată de ce și **nu** mai reia singură. Orice alt sfârșit e o legătură căzută, pe care pagina o reia.
- **[T1-b]** Navigatoarele trezesc o filă ascunsă o dată pe minut, deci semnul de viață ar lipsi și OS-ul ar închide. Pagina îl bate atunci de pe un fir separat, cel mult 10 minute; apoi trimite `gata` și închide ea. (Cu un fișier în drum: **[T1-d]**, §7.)
- **[T1-c]** O pagină ascunsă nu trimite nicio intrare. În clipa ascunderii pleacă un `sus`; ce era în coadă (text lung, lipire, taste) se aruncă. Cât e ascunsă trec doar rândurile care țin sesiunea și cele ale fișierelor deja începute (**[T1-d]** `b`, `capat`, `pana`, `lasa`; un fișier care stă la rând așteaptă întoarcerea și, **[T1-e]**, pornește doar când omul apasă; pentru OS nu se schimbă nimic). După întoarcere, prima intrare pleacă abia după ce pagina a arătat că a stat ascunsă și cât. **[T2-e]** Dacă atunci e deschisă o întrebare (§14), o spune în fereastra ei. `stiu`, `da` și `nu` nu pleacă nici ele cât e ascunsă; ce a rămas fără răspuns se închide la timpul lui. Pentru OS nu se schimbă nimic.
- **[T1]** Cele 30 s ale OS-ului contează: cât el ține sesiunea unui telefon dispărut, releul refuză telefonul care revine.

## 7. Modul și locul cheii
- `MOD vedere`, `MOD control` sau `MOD ascuns` (ecranul nu se trimite), la început și la fiecare schimbare.
- Orice sesiune începe cu `MOD vedere`. Rândurile din §4 sunt primite doar în `MOD control`; altfel, răspuns `TXT REFUZAT: …`.
- **Locul gol pentru cheie:** rândul `dovada …` și mesajul `CER ` sunt păstrate pentru trecerea la control. Forma lor o hotărăște centrul la T2.
- Ce cere azi „DA” de la tastatura adevărată rămâne așa.
- **[T1-d]** `vedere termina`: pagina dă controlul înapoi, dar **fișierele deja începute se termină**. Doar dacă OS-ul a spus `termina` la salut; altfel pagina închide totul, cu `gata`. OS-ul ridică ce era apăsat, oprește textele, răspunde `TXT VEDERE: …` și `MOD vedere`. De atunci, fără control, primește din §10 doar `b`, `capat`, `pana` și `lasa`; `pune`, `ia` și `lista` sunt refuzate ca orice rând fără control. Fișierele se opresc la `vedere` simplu, la capătul sesiunii și **când placa primește de lucru**: atunci OS-ul spune `TXT CONTROL OPRIT: <de ce>`, ca și cum ar lua controlul înapoi.
- **[T1-d]** Pagina ascunsă îl trimite la 10 minute, dacă merge un fișier. Când s-a terminat ultimul, sau la 60 de minute de la ascundere, trimite `gata`.

- **[T5-b]** Când OS-ul ia singur controlul înapoi, spune întâi `TXT CONTROLUL SE INCHEIE in <secunde> s: <de ce>` (dacă știe dinainte), apoi `TXT CONTROL OPRIT: <de ce>` și `MOD vedere`. Pagina le arată pe amândouă peste imagine.

## 8. Cursorul (dacă OS-ul îl poate da separat)
`CUR ` + u16 x + u16 y + u8 (1 = se vede). Atunci cadrele nu mai au săgeata, iar pagina o desenează singură, fără să aștepte rețeaua.

## 9. Ce nu intră în versiunea 1
Sunetul, mai multe ecrane, DEFLATE (nu e nevoie: `codec/README.md`), poze cu pierderi (**[T4]** nu e nevoie: proba C10, `simulator/README.md`), reluarea unui fișier de la mijloc.

## 10. Text copiat și fișiere [T4]
Doar dacă OS-ul a spus la salut `copiere` (textul) sau `fisiere`, și doar în `MOD control`; altfel `TXT REFUZAT: …`. Partea OS-ului e gata scrisă: `schimb/` (Rust, `no_std + alloc`). Rândurile au nume noi, ca să nu se încurce cu cele de azi (`copiaza`, `lipeste`, `primeste`, `trimite`, `bucata`).

### 10.1 Regulile
- **Numărul** (`<id>`, u32) îl alege pagina și crește la fiecare lucru nou, în orice sens. Un număr care nu crește = rând greșit.
- În fiecare sens merg deodată cel mult **un text și un fișier**; restul așteaptă în pagină.
- **[T2-b]** Un OS care ține mai puțin în memoria de copiere refuză de la început, întreg: `NUA <id> prea mare, cel mult <octeți>` (`Store::clipboard_limit`). Pagina ține minte limita și nu mai trimite degeaba. Un text nu se taie niciodată.
- **Mărimi:** text ≤ 262 144 de octeți UTF-8, cu `\n` și tab, fără alte semne de control; fișier ≤ 67 108 864 de octeți.
- **Fișierele stau într-un singur dosar al OS-ului**, al telecomenzii. Un nume e doar un nume, niciodată o cale: 1–120 de octeți, fără `/ \ : * ? " < > |` și fără semne de control, nu începe cu punct sau spațiu, nu se termină cu ele.
- **Nimic nu se scrie peste un fișier vechi:** OS-ul pune `nume (2).txt` și spune numele ales. Un fișier apare în dosar abia când e întreg.
- **Suma** = FNV-1a pe 64 de biți peste toți octeții, 16 cifre hexazecimale mici. Păzește de greșeli; de schimbări pe drum păzește criptarea.
- La `lasa`, la ieșirea din control și la capătul sesiunii, ce era pe drum se oprește și fișierul început se șterge, fără răspuns. Singura excepție: `vedere termina` (**[T1-d]**, §7).
- Un rând pentru un număr care s-a încheiat se trece cu vederea: era deja pe drum.

### 10.2 Rândurile paginii
| Rândul | Ce | Răspunsul |
|---|---|---|
| `pune <id> text <octeți>` | vine un text pentru memoria de copiere | `PRI <id> 0` |
| `pune <id> fisier <octeți> <nume>` | vine un fișier | `PRI <id> 0` |
| `b <id> <loc> <base64>` | octeții de la `loc`, cel mult 3000 (RFC 4648 §4, cu `=`) | `PRI <id> <câți are>` |
| `capat <id> <suma>` | atât a fost | `GTA <id>` la text, `GTA <id> <nume>` la fișier |
| `ia <id> text` / `ia <id> fisier <nume>` | cere textul copiat în OS / un fișier | `INC <id> <octeți>` |
| `pana <id> <loc>` | pagina are loc până la octetul `loc` | `BUC …`, apoi `SUM …` |
| `lasa <id>` | oprește | — |
| `lista` | ce e în dosar | `LIS ` |

### 10.3 Mesajele OS-ului
| Mesajul | Ce |
|---|---|
| `BUC ` + u32 id + u32 loc + octeții | o bucată, cel mult 4080 de octeți; niciodată peste ultimul `pana` |
| `SUM <id> <suma>` | s-a trimis tot |
| `NUA <id> <de ce>` | nu se poate; lucrul s-a încheiat |
| `LIS ` + rânduri `<octeți> <nume>\n` | cel mult 500 de fișiere, cele mai noi sus |
| `COP ` | un program din OS a copiat ceva nou. Nu spune ce: pagina cere textul doar dacă omul a apăsat aici Ctrl + C sau X, ori „Ia din OS” |

Pagina nu așteaptă `PRI <id> 0` ca să trimită. **Ritmul îl ține pagina în ambele sensuri:** la trimis, după `PRI`; la luat, prin `pana`. OS-ul trimite câte **o** bucată între două cadre, deci imaginea nu stă după fișier.

### 10.4 Lipirea
La Ctrl + V, pagina trimite întâi textul de aici, așteaptă `GTA`, apoi trimite tasta; ce se tastează între timp vine după. Dacă textul n-a ajuns, tasta nu mai pleacă. Dacă ultimul a copiat OS-ul, pleacă doar tasta.

### 10.5 Exemplu (proba `the_examples_in_the_document`)
Un fișier de 5 octeți trimis, apoi luat înapoi:
```
pune 1 fisier 5 notă.txt      →  PRI 1 0
b 1 0 c2FsdXQ=                →  PRI 1 5
capat 1 bb1c3a0d8ee1950e      →  GTA 1 notă.txt
ia 2 fisier notă.txt          →  INC 2 5
pana 2 5                      →  BUC  02 00 00 00  00 00 00 00  "salut"
                                 SUM 2 bb1c3a0d8ee1950e
```

## 11. Lista legărilor și semnul [T5]
Doar dacă OS-ul a spus la salut `legari`. Partea OS-ului e gata scrisă: `legari/` (Rust, `no_std + alloc`). Merge și fără control, și în `doar-vedere`: nu schimbă nimic.

| Rândul paginii | Ce | Răspunsul |
|---|---|---|
| `nume <text>` | cum se cheamă aparatul, o dată, imediat după `SAL ` | — |
| `legari` | cere lista | `LEG ` |

**Numele** îl scrie omul în pagină (la început „telefon” sau „calculator”). OS-ul păstrează cel mult 40 de semne, fără semne ascunse și fără cele care întorc textul. Numai primul din sesiune contează. Numele e o vorbă a paginii, nu o dovadă: dovada e cheia.

**`LEG ` + text:** pe primul rând ora OS-ului; apoi, cele mai noi sus, cel mult 80 de legări și 20 de grupuri de chei greșite. Orele sunt secunde de la 1970, UTC; duratele sunt în secunde.
| Rândul | Ce |
|---|---|
| `s <de la> <cât> <cât cu control> <cum> <nume>` | o legare; `cum`: `acum` (merge încă), `om` (închisă din pagină), `cazut`, `oprit` (de la calculator), `pana` (OS-ul s-a oprit brusc: durata e cel puțin atât) |
| `x <de la> <până la> <câte>` | încercări cu o cheie greșită, la mai puțin de o oră una de alta |

Pagina **nu** poate șterge sau schimba lista. Cine încearcă multe chei nu poate scoate legările din listă și nu umple discul.

**Semnul de pe ecranul OS-ului:** cât timp e cineva legat, `Log::sign` dă textul („telefon privește de 3 min”, „telefon are controlul”) și dacă e control. Se vede peste toate ferestrele, și de cine privește de departe.

Exemplu (proba `the_example_in_the_document`):
```
LEG 3030
s 3000 30 0 acum calculator
x 2000 2009 3
s 1000 300 120 om telefon
```

## 12. Cât lucrează placa [T6]
Partea OS-ului e gata scrisă: `plafon/` (Rust, `no_std + alloc`). Regula merge și cu o pagină veche; mesajele doar dacă OS-ul a spus la salut `placa`.

### 12.1 Regula
- Placa liberă: niciun plafon de aici.
- Placa lucrează: cel mult **10 cadre / s**, iar cadrele iau cel mult **o jumătate de nucleu** (după un cadru de 80 ms, următorul începe la 160 ms de la începutul lui).
- **OS-ul măsoară singur** cât costă cadrele antrenarea. Un pas e de unul din trei feluri: a prins un cadru; a venit la mai puțin de 200 ms după unul; liniștit. Costul = cât sunt mai lungi primele două feluri (mediane) față de pașii liniștiți, fiecare după cât de des vine.
- Judecata: după 50 de pași cu cadre (sau 400 de pași, cu cel puțin 10), față de ultimii 25 liniștiți. Dacă nu sunt destui, **o pauză** până se strâng 25 (~2–7 s). Peste **0,8 %** de două ori la rând, a doua oară față de alți pași liniștiți: o treaptă mai jos, **10 → 5 → 2 → oprit**. (`PLAN.md` cere cel mult 1 %; 0,2 sunt rezerva.)
- **Oprit:** niciun cadru de la sine. La `poza` și la o legare nouă pleacă un singur ecran întreg, cel mult unul la 10 s.
- După 30 de minute, o încercare cu o treaptă mai sus. În zadar = data viitoare așteaptă dublu, cel mult 8 ore.
- Placa liberă mai mult de 10 minute: lucrul următor pornește de la prima treaptă. O pauză mai scurtă păstrează treapta.
- Fără pași de măsurat (alt lucru pe placă decât o antrenare): rămâne plafonul de 10.

### 12.2 Mesajul și rândul
`PLC <ce> <cadre pe secundă>`, după `SAL ` și la fiecare schimbare:
| Mesajul | Ce |
|---|---|
| `PLC liber 0` | placa nu lucrează |
| `PLC lucreaza 10` | cel mult atâtea cadre pe secundă (10, 5 sau 2) |
| `PLC masoara 0` | pauza scurtă |
| `PLC oprit 0` | ecranul e oprit |

`poza` — pagina cere un ecran întreg acum. OS-ul trimite un cadru întreg (`cadru-intreg` e cuprins). Cerut prea devreme, vine când îi vine rândul. Merge și în `doar-vedere`.

Pagina nu arată niciodată imaginea oprită ca și cum ar fi vie: o stinge, sau scrie lângă ea ora pozei. Când se iese din `oprit`, cere `cadru-intreg`.

## 13. Împerecherea unui aparat [T5-b] — **oprită**, așteaptă hotărârea lui Adrian
Ce și de ce: `IMPERECHERE.md`. Partea OS-ului e gata scrisă: `imperechere/` (Rust, `no_std + alloc`); în pagină e scrisă și ea, dar stinsă (`IMPERECHERE = false`). Salutul, criptarea și plicul din §1 nu se schimbă cu niciun octet: se schimbă doar **ce cheie** se pune în ele.

### 13.1 Codul și cheile
- **Codul:** 12 semne din `0123456789ABCDEFGHJKMNPQRSTVWXYZ`, câte 5 biți din câte un octet întâmplător. La citit: litere mici, spații și liniuțe oriunde; O = 0; I și L = 1.
- **Cheia de împerechere** = PBKDF2-HMAC-SHA256 (RFC 8018), parola = cele 12 semne, sarea = `cyber-ecran imperechere 1`, 10 000 de treceri, 32 de octeți.
- **Cheia aparatului** și cele 4 cifre: HKDF (RFC 5869) din cheile celor două sensuri ale sesiunii de împerechere: `prk = HMAC(„cyber-ecran aparat”, cheia c2s ‖ cheia s2c)`; cheia = `Expand(prk, „cheia aparatului”, 32)`; cifrele = `Expand(prk, „cele patru cifre”, 4)`, număr big-endian, modulo 10 000, scris cu 4 cifre.
- O cheie de aici intră în salut ca text: cele 64 de cifre hexazecimale mici, exact unde stă azi textul din fișierul cheii.
- **Pătratul de scanat** (ISO/IEC 18004, nivelul M) ține `<adresa paginii>#cod=<cele 12 semne>`. Ce e după `#` nu pleacă din navigator; pagina îl scoate imediat din adresă.

### 13.2 Sesiunea de împerechere
Se deschide ca oricare alta, cu cheia de împerechere. OS-ul nu trimite niciun cadru și nu ascultă alt rând decât cel de aici.
| Cine | Ce | |
|---|---|---|
| OS | `TXT IMPERECHERE` | primul mesaj, în locul lui `TXT OK` |
| pagina | `impereche 1 <numele aparatului>` | o singură dată; apoi arată cele 4 cifre |
| OS | `IMP asteapta` | numele și cifrele sunt pe monitor |
| OS | `IMP gata <numărul aparatului> <1 = și control, 0 = doar vedere>` | după Enter sau C **și** după ce lista e scrisă pe disc. Abia acum pagina ține minte cheia, trimite `gata` și se leagă din nou, cu ea |
| OS | `IMP nu <de ce>` | expirat, refuzat, nu s-a putut scrie; sesiunea se închide |

Un cod mort nu mai e încercat la salut, deci răspunsul e cel de la o cheie greșită (`GRESIT`).

### 13.3 După împerechere
- OS-ul încearcă la salut, pe rând: cheia din fișier, cheile aparatelor (cel mult 8), cheia de împerechere cât codul e bun. Prima care deschide `AUTH` spune cine e.
- Numele din lista legărilor (§11) e cel de la împerechere; rândul `nume` al paginii nu-l mai schimbă.
- Un aparat scos cât e legat: `TXT OPRIT: aparatul a fost scos`, apoi sesiunea închisă (§6).
- Controlul: `imperechere/src/control.rs`, după tabelul din `IMPERECHERE.md` §4; refuzul vine ca `TXT CONTROL REFUZAT: <de ce>`.

## 14. Controlul cât lucrează placa, cu avertizare [T2-c] — „da” de la centru (24 dec, 22:39), așteaptă sesiunea OS
Ce și de ce: `CONTROL-CU-AVERTIZARE.md`. Partea OS-ului e gata scrisă: `avertizare/` (Rust, `no_std + alloc`); în pagină e aprinsă de la T2-d. Se vede doar dacă OS-ul a spus la salut `avertizare`; atunci spune și `mouse`, `taste`, `text`.

### 14.1 Rândurile paginii
| Rândul | Ce |
|---|---|
| `control avertizare` | în loc de `control`: pagina știe să arate avertizarea. La `control` simplu OS-ul refuză cât lucrează placa, ca azi |
| `stiu <nr>` | omul a citit avertizarea `<nr>` și vrea controlul |
| `da <nr>` | fă ce ai întrebat cu `INT <nr>` |
| `nu <nr>` | renunț. La o avertizare venită în timpul controlului: controlul se încheie |

### 14.2 Mesajele OS-ului
- **`AVZ <nr> <secunde>`** + rânduri `<nume> <valoare>`: ce rulează acum; se așteaptă `stiu <nr>` cel mult atâtea secunde (60). Duratele sunt în secunde.

| Numele | Valoarea |
|---|---|
| `fel` | `antrenare`, `masuratoare`, `altceva`, `pauza` (între două rânduri ale listei) |
| `rand` | al câtelea și din câte |
| `de` | de cât timp lucrează |
| `reia` | 1 = lista cere reluarea după o tăiere |
| `punct` | de când e ultimul punct salvat; lipsește = nu are |
| `ceas` | cât mai are ceasul listei; lipsește = nu are |
| `raman` | la `pauza`: câte rânduri mai sunt |
| `ce` | numele, cel mult 120 de semne, mereu ultimul |

- **`AVZ 0 …`** = nimic de răspuns, doar ce rulează acum. `AVZ 0` singur = placa e liberă.
- **`INT <nr> <secunde> tasta <cod> <modificatori>`** sau **`INT <nr> <secunde> comanda <textul>`**: tasta sau comanda e ținută pe loc și așteaptă `da <nr>`, cel mult 30 s.

### 14.3 Regulile
- `stiu` e bun pentru rândul listei despre care a fost avertizarea, și cel mult 3 minute până la parola bună. Dacă între timp a început altul: `AVZ` nou.
- **Alt rând al listei în timpul controlului:** OS-ul ridică tot ce e apăsat și trimite `AVZ`. Până la `stiu` nu trece nimic în afară de ridicări și mișcări. Fără răspuns în 60 s, controlul se încheie.
- **Ținute pe loc:** `Escape` cu orice modificator, `KeyC` cu Ctrl, comenzile de oprire și repornire. După `da`, OS-ul apasă și ridică tasta o singură dată. Cât așteaptă, tastele, textul și clicurile noi se aruncă.
- `reporneste` cât lucrează placa: refuzat, ca azi.
- Rândurile vechi (`tasta`, `text`, `mouse`, `clic`, `atingere`) sunt refuzate cât lucrează placa.
- Fișierele (§10): `NUA <id> placa lucreaza: fisierele asteapta`. Textul copiat merge.
- 5 minute fără tastă, text, clic sau rotiță: `TXT CONTROL OPRIT: …`, anunțat cu 30 s înainte (`TXT CONTROLUL SE INCHEIE in 30 s: …`).

### 14.4 Exemplu (proba `the_example_in_the_document`)
```
control avertizare        →  AVZ 1 60
                             fel antrenare
                             rand 3 6
                             de 5040
                             reia 1
                             punct 340
                             ceas 2240
                             ce antrenare model-513
stiu 1                    →  TXT CONTROL: … (parola, ca azi)
k 9 1 Escape 0            →  INT 2 30 tasta Escape 0
da 2                      →  (Esc, o dată)
```

## 15. Codul de control [T2-d] — **oprit și nelegat**, hotărârea e a lui Adrian
Un cod pus de Adrian la tastatura calculatorului, cerut **în plus** față de tot ce cere azi controlul. Biblioteca: `cod/`; în pagină e stins (`COD_CONTROL = false`). Doar dacă OS-ul a spus la salut `cod`. Salutul, cheia și privitul nu se schimbă cu niciun octet.

| Rândul / mesajul | Ce |
|---|---|
| pagina: `control cod`, `control avertizare cod` | pagina știe să ceară codul. Fără cuvântul `cod`, un OS care are un cod pus refuză, cu motivul |
| OS: `COD <n>` | scrie codul; mai sunt `n` încercări (1–5). Vine după avertizare și înainte de parolă; din nou după un cod greșit, cu `n` mai mic |
| pagina: `cod <textul>` | codul, așa cum l-a scris omul: 6–32 de litere și cifre; majusculele, spațiile și liniuțele nu contează |

- Cod bun: urmează parola, ca azi (`TXT CONTROL: …`). E bun 3 minute și pentru un singur control; la următorul se cere din nou.
- `n` greșeli la rând = 5: `TXT CONTROL REFUZAT: codul de control e inchis; se deschide de la tastatura calculatorului`. Rămâne așa și după o repornire. Privitul merge.
- Ce nu poate fi un cod (prea scurt, alte semne) nu se numără. 3 minute fără răspuns: `cere din nou controlul`.
- Pagina nu ține minte codul și nu-l scrie în mesaje; OS-ul nu-l scrie în niciun jurnal.

Exemplu (proba `the_example_in_the_document`):
```
control avertizare cod    →  COD 5            (placa e liberă: fără avertizare)
cod casa42 galben         →  COD 4
cod casa42 verde          →  TXT CONTROL: …   (parola, ca azi)
```
