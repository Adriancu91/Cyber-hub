# Dispecerul — schiță (22 dec 2026, centrul, pe Fable)

**Stare: etapele 0 și 1 APROBATE (Adrian, 22 dec 18:08) — ordinul C-207. Etapele 2–5 neaprobate.**
Cerut de Adrian (22 dec 18:01): un program care leagă sesiunile, face în locul lor lucrurile simple, are butoane
(stare, trezire și altele) și scade consumul de tokeni. Scris ca sesiunile să-l poată duce pe Opus.

## 1. Ideea într-o frază
Tot ce e mecanic îl face un program, fără tokeni. O sesiune Claude e trezită doar când e ceva de gândit,
și primește exact mesajul ei, nu tot hub-ul.

## 2. Ce pierdem azi (din jurnalul 19–22 dec)
- Multe treziri ale centrului se termină cu „nimic nou, mă uit iar peste X”. Fiecare costă tokeni.
- O sesiune află de un mesaj abia la următoarea ei trezire (ore). 22 dec: lista antrenării de conversație n-a fost gata la 17:15, o noapte pierdută.
- Pași pur mecanici făcuți de Claude cu multe apeluri: descarcă versiunea, verifică sumele, pune pe stick, compară, scrie fișierul de pornire, citește nota și o compară cu pragul.
- Adrian duce uneori mesaje de mână între sesiuni.

## 3. Piesele
### 3.1 Registrul de sesiuni (un fișier)
Pentru fiecare sesiune: numele, unde rulează (TUF / workstation / cloud), cum se trezește, ce ține (placa, un repo), ultima activitate.
Sesiuni: centrul (chat), Kronos supraveghetor, Kronos executant (workstation), Cyber Universe OS, Laborator TUF, Navigator, Cyber-GPU.

### 3.2 Poșta (în hub, git rămâne sursa și istoria)
- `posta/<sesiune>.md` — cutia fiecărei sesiuni: de la cine, ce, cât de urgent, stare (nou / citit / făcut).
- `posta/grup.md` — ce privește pe toți: cine are placa, decizii, schimbări.
- Regulă: o sesiune trezită citește doar cutia ei + grupul. Restul hub-ului doar dacă mesajul o cere.

### 3.3 Curierul (trezirea)
- Sesiuni Claude Code de pe același calculator: mesaj direct în sesiune (funcția „mesaje între sesiuni” din Claude Code; un script poate scrie în cutia sesiunii). Cere Claude Code ≥ 2.1.224 (Linux) / 2.1.234 (Windows). **De probat.**
- Sesiuni de pe alt calculator: prin Remote Control. **De probat.**
- Sesiuni programate din cloud: pornite pe loc de centru (are unealta). Dacă Dispecerul le poate porni singur — **de aflat**.
- Dacă trezirea nu merge la o sesiune: aceea rămâne pe trezirile ei de azi. Nimic nu se strică.

### 3.4 Automatele (fără tokeni) — doar din liste aprobate
| Automat | Ce face | Azi cine face |
|---|---|---|
| Starea | citește hub-ul, `laborator-ocupat`, `coada-os-stare`, puntea; arată activ / inactiv / blocat | centrul, la fiecare trezire |
| Placa | cine o are, de când, până când; rezervarea cade singură dacă proba n-a pornit | centrul, în COADA |
| Versiunea pe stick | descarcă versiunea cerută, verifică sumele, pune pe stick, compară octet cu octet | centrul, ~10 apeluri |
| Pornirea probei | scrie lista de probe (doar una aprobată) și fișierul de pornire; verifică discul de pornire | centrul |
| Verdictul | citește notele, le compară cu pragurile scrise dinainte, scrie TRECE / NU TRECE | centrul + Kronos |
| Lanțul | „când pasul N e GATA și TRECE, pornește pasul N+1” (din listă aprobată) | centrul, cu treziri |
| Alarmele | sesiune tăcută > X ore, placa liberă > 30 min, TUF căzut, temperatură mare | nimeni, sistematic |
| Jurnalul zilei | adună rândurile zilei într-un rezumat | sesiunile |

### 3.5 O singură intrare: Adrian → centrul → Dispecerul → sesiunile (corectat de Adrian, 22 dec 18:05)
**Adrian scrie doar centrului, în chat. Nu există buton prin care Adrian scrie unei sesiuni** — altfel ordinele lui și planul centrului s-ar călca.
- **Butoanele sunt ale centrului**: unelte ale Dispecerului, chemate de centru printr-un conector (ca puntea OS-ului), un apel scurt în loc de zece:
  `stare` (toate sesiunile: activ / inactiv / blocat, de când, la ce lucrează) · `trezeste <sesiune>` · `trimite <sesiune> <mesaj>` ·
  `placa` (cine o are; rezervă / eliberează) · `pune-versiunea <candidat>` · `porneste-proba <listă aprobată>` · `verdict <probă>` ·
  `reporneste` / `opreste-urgent` (prin punte, C-206) · `rezultate`.
- **Sesiunile primesc ordine doar de la centru.** Curierul livrează doar ce a scris centrul. O sesiune care are nevoie de altă sesiune
  scrie cererea în cutia centrului; centrul hotărăște ordinea și o trimite mai departe. O singură coadă de ordine.
- **Aprobările lui Adrian rămân în chat**, la centru; centrul le scrie în DECIZII.
- **Pentru Adrian: o pagină în Tailscale cu butoane care nu ating sesiunile** (cerut 22 dec 18:08): Stare, Placa, Rezultate, Jurnalul zilei, Alarme, Cheamă centrul. Niciun buton nu scrie unei sesiuni de proiect și nu pornește nimic pe placă.

### 3.6 Rubrica „Context” (cerută de Adrian, 22 dec 18:12) — context mare, citit ieftin
Scop: nicio sesiune să nu mai recitească tot hub-ul; centrul să-și revină într-o pagină când i se umple contextul.
- **Fișe pe categorii**, fiecare de cel mult o pagină: Kronos · OS · Cyber-GPU · Placa și probele · Puntea · Dispecerul · Regulile lui Adrian · Aprobări deschise.
  Fiecare fișă are aceleași rubrici: **Acum** · **Urmează** · **Decizii în vigoare** · **Ultimii pași** (5 rânduri) · **Chei de lucru** (căi, nume, numere).
- **Partea mecanică o scrie programul** (ultimele rezultate, cine are placa, ordine deschise, ultimele decizii), cu dată și sursă pe fiecare rând.
  Sesiunile adaugă doar rânduri scurte de „ce s-a schimbat”. Istoria rămâne în git; fișa ține doar starea.
- **Fișa centrului** (`centru/PREDARE.md`, există din 22 dec): prima citită după orice pierdere de context. Centrul o ține la zi la fiecare eveniment important.
- Unealta `context <categorie>` (pentru centru și sesiuni) întoarce doar fișa cerută. Pe pagina lui Adrian: butonul **Context**, doar de citit.
- Pază: o fișă veche e mai rea decât niciuna — programul marchează cu roșu orice rând mai vechi de 48 h neconfirmat.

### 3.7 Butoane rapide și prompturi gata făcute (cerut de Adrian, 22 dec 18:16)
Orice comandă sau text scris a treia oară devine buton (script) sau șablon, chemat prin nume. Primele, ale centrului, există din 22 dec:
`centru/unelte/` și `centru/SABLOANE.md`. Fiecare sesiune își ține la fel propriile butoane și șabloane; Dispecerul le va arăta într-un singur loc.

## 4. Ce rămâne la sesiuni (cu tokeni)
Cod, planuri, cauza unei probe picate, orice hotărâre care nu e într-o regulă scrisă. Centrul rămâne locul unde Adrian vorbește;
se trezește la evenimente (verdict, eșec, întrebare), nu din 2 în 2 ore.

## 5. Unde rulează
- **Acum: pe TUF**, lângă releu (singurul calculator mereu pornit, cu Linux). Slăbiciune cunoscută: încărcătorul TUF cade la ~2 zile.
  Când Dispecerul tace, centrul revine singur la trezirile de azi (plasă de siguranță).
- **O bucată mică pe workstation, în Windows** (lângă `paznic-test.ps1`): stick-ul și fișierul de pornire.
- **Mai târziu: în Cyber Universe OS**, ca aplicație proprie, când OS-ul poate găzdui un serviciu permanent.

## 6. Siguranță (neschimbat față de azi)
- Dispecerul face doar acțiuni dintr-o listă fixă; nu rulează comenzi libere.
- Disc, ștergeri, BIOS, firmware nou: doar cu „da” al lui Adrian (butonul Aprobări sau chat).
- Niciodată peste o rulare Kronos în curs. Totul în jurnal. Secretele nu intră în hub. Panoul doar în Tailscale.
- Un mesaj între sesiuni nu poate aproba nimic în locul lui Adrian.

## 7. Etape (fiecare mică, probată, apoi următoarea)
0. **Proba de trezire** — versiunile Claude Code pe TUF și workstation; un mesaj de probă TUF → Kronos.
1. **Starea, doar de citire** — unealta `stare` pentru centru + pagina de privit pentru Adrian. Risc zero: nu schimbă nimic.
2. **Poșta + Curierul + uneltele centrului `trezeste` și `trimite`.**
3. **Automatele mecanice** — versiunea pe stick, pornirea probei, verdictul, lanțul.
4. **Alarme către centru** (sesiune tăcută, placa liberă, TUF căzut) — centrul îi scrie lui Adrian doar ce contează.
5. **Mutarea în Cyber Universe OS.**

## 8. Cum măsurăm câștigul
Înainte și după, pe o săptămână: câte treziri „nimic nou” are centrul; cât stă un mesaj până e citit; cât stă placa liberă;
de câte ori a trebuit Adrian să intervină. Dacă o etapă nu aduce câștig măsurat, nu trecem la următoarea.

## 9. De hotărât de Adrian
- „Da” pentru etapele 0 și 1.
- Gazda pe TUF acum (cu slăbiciunea încărcătorului) — da / altă idee.

## 10. Ce ne poate încurca — și paza fiecăruia (gândit 22 dec seara, la cererea lui Adrian)
| # | Ce ne poate încurca | Cum s-a văzut / de ce | Paza |
|---|---|---|---|
| 1 | **Eșec tăcut** — ceva nu ajunge și nimeni nu află | 22 dec: 15 rânduri ale centrului neîmpinse 11 ore | nicio eroare ascunsă; după fiecare scriere, verificarea că a ajuns; `sanatate` arată sesiunile care tac peste orarul lor |
| 2 | **Istoric prea mare** — fiecare sesiune citește zeci de pagini la pornire | `COMENZI.md` ajunsese la 190.000 de caractere (limita: 15 rânduri pe comandă) | arhivat 22 dec (acum 55.000); `sanatate` strigă la fiecare limită depășită; arhivarea săptămânal, mereu cu copia întreagă înainte |
| 3 | **Centrul își uită datoriile după ce i se umple contextul** | `ACUM.md` și „În vigoare acum” stăteau neatinse din 8 dec | `centru/PREDARE.md` cu lista datoriilor, citită prima; fișa `context centru` |
| 4 | **TUF e un singur punct de cădere** (releul, puntea, Dispecerul) | încărcătorul cade la ~2 zile | nimeni nu-și scoate trezirile proprii; cu TUF căzut totul merge prin hub; alarmă „TUF tace”; mai târziu Dispecerul și în OS |
| 5 | **Bucle și furtuni de mesaje** — sesiuni care se trezesc una pe alta și ard tokeni | fiecare mesaj livrat costă cât un prompt | doar centrul trimite; limită pe oră și pe zi; niciun răspuns automat prin mesaj; același mesaj nu se livrează de două ori |
| 6 | **Mesaj care întrerupe o sesiune în mijlocul lucrului** | ar strica o sarcină începută | mesajul obișnuit așteaptă până sesiunea e liberă; doar `urgent` trece |
| 7 | **Ordine care se calcă** | Adrian + centrul + o sesiune cer lucruri diferite | o singură intrare (Adrian → centru → sesiuni); o singură coadă; mesajul nou spune ce înlocuiește |
| 8 | **Fișă de context veche, luată drept adevăr** | programul copiază ce găsește | fiecare rând cu dată și sursă; roșu peste 48 h; la conflict câștigă `REGULI.md` §2, nu fișa |
| 9 | **Un mesaj luat drept aprobare** | cineva (sau ceva) scrie „Adrian a zis da” | aprobările stau doar în `DECIZII.md`, scrise de centru; mesajele nu aprobă nimic |
| 10 | **Unelte de scris pe o adresă publică** | releul e văzut din internet | conector separat pentru comenzi; listă fixă de sesiuni și de acțiuni; fără comenzi libere; jurnal pentru fiecare chemare |
| 11 | **Workstation-ul înghețat sau stins, fără nimeni acolo** | ceasul de pază hardware nu e pornit; după o pană de curent PC-ul rămâne stins | ceasul de pază în OS (cerut la C-206); în BIOS, pornirea singură după pană (o face Adrian la următoarea vizită); puntea pornită singură |
| 12 | **Placa rezervată de doi deodată sau lăsată liberă** | s-a întâmplat pe 14 și 22 dec | rezervarea într-un singur loc, cu termen care cade singur; alarma „placa liberă peste 30 min” |
| 13 | **Planul Claude se termină în mijlocul lucrului** | multe sesiuni + Fable | măsurătorile de treziri pe sesiune; lista „ce oprim întâi” (Navigatorul, apoi probele de zi), hotărâtă de Adrian |
| 14 | **Programul face ceva ce n-ar trebui** | automatele din etapa 3 | fiecare automat doar din liste aprobate; etapă cu etapă, fiecare cu „da” separat și cu măsurătoare de câștig |

## 11. Unelte și categorii adăugate la etapa 2 (C-208)
- Citire: `ce-e-nou` (doar schimbările de la ultima chemare — trezirea cea mai ieftină), `cauta`, `fisier`, `sanatate`, `verdict`.
- Comenzi (conector separat): `trimite`, `trezeste`, `posta`.
- Categorii noi de context: `centru`, `adrian`, `invatare` (toate notele Kronos, în timp — ca să se vadă când învățarea încetinește), `siguranta`.
