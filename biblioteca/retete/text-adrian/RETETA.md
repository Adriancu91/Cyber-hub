# Rețeta „textul lui Adrian” (rafturile `adrian`, `prieteni`, `adrian-carti` și `prieteni-whatsapp`) v0.6 — v0.2 aprobată de centru (Î56, 27 dec 07:06); v0.3 adaugă raftul `adrian-carti` (nota centrului 28 dec 18:38); v0.5 forma reală a pachetului WhatsApp (nota centrului 30 dec 00:24); v0.6 a doua rulare WhatsApp, cu `--fara-titlu` (Î81, nota centrului 30 dec 17:36)

De ce: nota centrului din 27 dec 02:11 și 02:17 (direcția lui Adrian din 27 dec 02:10 și 02:16, `DECIZII.md`): Adrian
scrie el text pentru un Kronos pornit de la zero — întâi și cel mai mult textul lui, apoi al testerilor și prietenilor,
apoi cărți. Forma textului: `biblioteca/FORMAT-TEXT-ADRIAN.md`. Unealta: `biblioteca/unelte/primire_text` 0.1.0 (8 teste
pe texte inventate). Fișa raftului: `biblioteca/rafturi/adrian.md`. Hotărârile: **Î56** (`HOTARARI.md`, 27 dec 07:06).
**Nimic de rulat încă:** nu există text; Laboratorul pornește rețeta când Adrian a pus primele fișiere în
`<biblioteca>/primire/adrian/` pe TUF (centrul i-a spus unde și că Laboratorul rulează programul fără să citească textul).
- **v0.6 (30 dec, ~21:00, nota centrului 30 dec 17:36, Î81):** §8: (1) **b** — a doua rulare, cu `--fara-titlu`, într-un dosar nou
  (`<data>-fara-titlu`); **aceea devine raftul**, prima rămâne dovada că pachetul e al centrului; (2) **a** — validarea nu se
  schimbă; (3) vorbele oamenilor = **1.822** (centrul, `wc -w`). Comanda și predicția: §8, „A doua rulare”. Restul neschimbat.
- **v0.5 (30 dec, ~01:00, nota centrului 30 dec 00:24; `DECIZII.md` 30 dec 00:24, Adrian 00:19):** §8 după pachetul primit de
  centru: forma `A: ` / `B: ` (nu `Întrebare:` / `Răspuns:`), titlul „Conversație” pus de centru, un fișier pe conversație cu o
  linie goală la pauza de peste 6 ore; cifrele de așteptat (M-87); `primire_text` 0.2.1 cu opțiunea `--fara-titlu`
  (implicit oprită; ieșirea fără ea = 0.2.0 la octet), folosită doar după Î81. Familia „datele noastre”. Restul neschimbat.
- **v0.4 (29 dec, notele centrului la C-218, 13:25 și 13:27):** raftul `prieteni` primește și conversațiile WhatsApp
  curățate de centru (§8), cu eticheta lor și listă de validare proprie; restul neschimbat.
- **v0.3 (28 dec, ~20:00, nota centrului 18:38; `DECIZII.md` 18:38, Adrian 18:33 / 18:35):** raftul nou **`adrian-carti`** — capitole
  din cărțile scurte ale lui Adrian, **trecute printr-un AI pentru împărțirea pe capitole și gramatică (spus de autor)**; excepție
  hotărâtă de Adrian la regula „niciun text rescris de un AI”, doar pentru aceste cărți. Aceeași unealtă, alt dosar, **listă de
  validare proprie**, eticheta în fișă și în `GATA-PENTRU-KRONOS.md`. §7. Rafturile `adrian` și `prieteni` rămân ca în v0.2.
- **v0.2 (27 dec, după Î56):** (1) raftul `adrian` nu are probă citită — autorul hotărăște, programul face verificările
  scrise, Adrian își citește raportul; raftul `prieteni` are proba de 30 a unui cititor pe TUF, care pornește **doar cu
  „da”-ul lui Adrian**, cerut de centru când vine primul text al unui prieten (până atunci textele prietenilor stau în
  primire, numărate, nefolosite); (2) `NUME_OAMENI` oprește fișierul pe ambele rafturi (Adrian îl ridică cu „lasă”);
  (3) setul de validare: V1–V4 din §4, neschimbate. Restul rețetei e ca în v0.1.

## 0. Legea, pe scurt
- Textul lui Adrian și al prietenilor **nu intră niciodată în hub sau în vreun depozit** (sunt publice). Stă doar pe
  calculatoarele lui (TUF). În hub vin doar: această rețetă, programul, `numaratori.json` (doar numere și sume SHA-256).
- Doar text scris de oameni (de el sau dictat de el), niciun text făcut sau rescris de un AI. Programul nu schimbă niciun
  cuvânt; nici eu, nici Laboratorul nu corectăm textul lui (greșelile le vede el în raport și le îndreaptă singur).
- Textul prietenilor intră **doar cu voia fiecăruia, trecută de Adrian** în lista voilor (`voie.tsv`, pe TUF, nu în hub).
  Prietenii au **coduri** (`p01`, `p02` …), nu nume: numele lor nu apar nici în numele fișierelor, nici în hub.
- Validarea (§4) nu se dă niciodată la învățare. Examenele lui Kronos rămân separate: filtrul lui Kronos (scurgeri) trece
  și peste textul lui Adrian înainte de orice antrenare.

## 1. Dosarele (pe TUF, în dosarul bibliotecii, în afara hub-ului)
```text
<biblioteca>/primire/adrian/       ← aici pune Adrian fișierele lui .txt (de pe telefon sau laptop, cu cablul/stick-ul)
<biblioteca>/primire/prieteni/     ← fișierele prietenilor, cu numele `<cod>-<tema>-<număr>.txt`
<biblioteca>/primire/voie.tsv      ← scris de Adrian: `cod⇥data voii⇥cum și-a dat-o` (un prieten pe rând)
<biblioteca>/primire/lasa.txt      ← scris de Adrian: rândurile „lasă așa” copiate din raport (§3)
<biblioteca>/primire/cuvinte.txt   ← scris de Adrian (dacă vrea): cuvinte cu literă mare care nu sunt nume de oameni
<biblioteca>/adrian/AAAA-LL-ZZ/    ← ieșirea unei rulări (o rulare = un dosar nou, nimic nu se scrie peste)
<biblioteca>/adrian/validare.txt   ← lista de validare de până acum (doar crește; §4)
```
Drumul fișierelor până la TUF îl alege Adrian (cablu, stick, chiar pe laptop). **Nu prin GitHub, hub, e-mail sau vreun
nor**: acolo ar deveni publice sau ar ieși de pe calculatoarele lui.

## 2. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta asta)
```sh
B=<dosarul bibliotecii>; Z=$(date +%F); D=$B/adrian/$Z; mkdir -p $D      # dosar nou, gol
(cd $H/biblioteca/unelte/primire_text && cargo test --release --offline)  # toate verzi (0.2.1: 11; altfel oprire)
P=$H/biblioteca/unelte/primire_text/target/release/primire_text
(cd $H/biblioteca/unelte/primire_text && cargo build --release --offline)
$P --raft adrian --dosar $B/primire/adrian --iesire $D \
   --lasa $B/primire/lasa.txt --cuvinte-lasate $B/primire/cuvinte.txt \
   --validare-veche $B/adrian/validare.txt --tokenizer $H/integrare/kronos/vectori/mic_f32.kgr
cp $D/validare.txt $B/adrian/validare.txt                                # lista nouă = cea veche + cele noi
# la fel pentru prieteni, cu --raft prieteni --voie $B/primire/voie.tsv, ieșirea în $B/prieteni/$Z, lista în $B/prieteni/
```
- În hub urcă **doar** `$D/numaratori.json` → `biblioteca/manifeste/adrian-<data>.json` (și `prieteni-<data>.json`).
  `raport.txt` rămâne lângă date: e pentru Adrian (îl deschide pe TUF, ori i-l arată Laboratorul pe ecran).
- Laboratorul **nu citește și nu copiază textul**: rulează programul și copiază numerele. Dacă un pas dă eroare, se
  oprește și scrie în hub doar mesajul programului (care nu conține text).
- Un fișier care nu e `.txt` (Word, PDF) se numără la `alte_fisiere` și nu se atinge: raportul îi spune lui Adrian să-l
  salveze ca text simplu.

## 3. Regulile programului (aceleași la fiecare rulare; pe larg în `unelte/primire_text/src/lib.rs`)
**Îndreptări prin program (nu ating cuvintele, se numără):** N1 semnul BOM; N2 `\r\n` → `\n`; N3 ş ţ cu sedilă → ș ț cu
virgulă, și literele compuse din semne separate (a + ˘ → ă); N4 tab și spațiu neîntrerupt → spațiu, spațiile de la
capetele rândurilor, rândurile goale în plus (rămâne una între paragrafe); N5 caractere nevăzute; N6 semnele de aranjare
de la început de rând (`#`, `- `, `* `, `• `, `> `) și `**`, `__`; N7 emoji. Linia de dialog din cărți („— ”) rămâne.

**Opriri** (fișierul nu intră; raportul spune de ce, cu rândul; primul motiv câștigă):
| motiv | când | cum se ridică |
|---|---|---|
| `NUME` | numele nu e `<cod>-<tema>-<număr>.txt`, sau pe raftul `adrian` nu începe cu `adrian-` | Adrian redenumește |
| `FARA_VOIE` | raftul `prieteni`: codul nu e în `voie.tsv` | Adrian trece voia |
| `CODARE` | nu e UTF-8 sau are caractere de control | salvat din nou ca text UTF-8 |
| `FARA_TITLU` | fără titlu, sau fără linie goală după el | Adrian îndreaptă |
| `SCURT` | sub 10 cuvinte sub titlu | — |
| `DUBLURA` | același text (după îndreptări) ca alt fișier | rămâne primul, după nume |
| `LEGATURA` | o adresă de internet (poate fi text copiat) | Adrian scoate legătura, sau rândul „lasă” |
| `DATE_OAMENI` | e-mail, adresă IP, 9+ cifre la rând (telefon, CNP), IBAN, „str./nr./bl./ap.” urmat de număr | la fel |
| `NUME_OAMENI` | două cuvinte cu literă mare la rând, în afara titlului (nu după „La”, „În”, „Apoi”… — lista din program), dacă nu sunt amândouă în `cuvinte.txt` | la fel (**Î56 (2)**: oprire sau doar notă?) |

Rândul „lasă” e `<nume fișier> <amprentă>`, scris gata în raport; amprenta e a textului de acum, deci un text schimbat
după „lasă” se verifică din nou. **Note** (fișierul intră, raportul i le arată): `DIALOG_STRAMB` („Întrebare:” fără
„Răspuns:” pe rândul următor), `FARA_DIACRITICE` (de la 100 de cuvinte, sub 10 litere ă â î ș ț la mia de litere),
`PRESCURTARI` („pt”, „dc” …).

**Numărătorile** (în `numaratori.json`, separat pentru învățare și validare): fișiere, caractere, cuvinte, paragrafe,
perechi de dialog, **simboluri Kronos** (tokenizerul W2 de azi, `mic_f32.kgr`, cu suma lui scrisă lângă; un Kronos de la
zero poate avea alt tokenizer, deci simbolurile sunt SOCOTITE pentru azi, caracterele și cuvintele rămân), opririle și
notele pe motiv, îndreptările pe fel, sumele SHA-256 ale celor două fișiere JSONL și ale listei de validare.

## 4. Setul de validare (regula scrisă înainte de orice text; **Î56 (3)**)
- **V1 — fișiere întregi, după nume:** un fișier merge la validare dacă primii 8 octeți ai SHA-256 al numelui lui, ca
  număr, se împart exact la 10 (≈ 1 din 10). Nu după conținut, nu după lungime, nu „după gust”; nu bucăți de fișier
  (jumătatea unui text ar învăța cealaltă jumătate).
- **V2 — lista doar crește:** un fișier ajuns la validare rămâne acolo la toate rulările următoare (`validare.txt`),
  chiar dacă Adrian îl schimbă. Nimic nu se mută înapoi la învățare.
- **V3 — textele apropiate merg și ele:** un fișier care are peste 20 % din „șindrilele” lui (8 cuvinte la rând) în
  textele de validare merge și el la validare (o a doua variantă a aceluiași text nu are voie să-l „învețe” pe primul).
- **V4 — cel puțin unul:** de la 10 fișiere primite, dacă V1 n-a ales niciunul, merge cel cu cheia cea mai mică.
- Raftul `prieteni` are lista lui, după aceleași reguli. Validarea stă în `DOAR-PENTRU-MASURARE/` și nu se dă la învățare.
- Ce se măsoară cu ea (pierderea pe textul lui, nevăzut) o hotărăște Kronos în planul lui de antrenare.

## 5. Cărțile (punctul 4 al notei): doar de pe rafturile cu licența citită
Propunerea pentru partea „apoi multe cărți”, din ce e azi în hub (`seturi/README.md`, a doua trecere; mărimi MĂSURATE pe TUF):
| raftul | mărimea | starea |
|---|---|---|
| literatură veche RO (Wikisource; autori morți de peste 70 de ani) | 8.902 texte, 15.510.960 cuvinte | **gata → kronos** (Î47) |
| folclorul lui Alecsandri (1866) | 189 de texte, 38.902 cuvinte (MĂSURAT în sesiune) | așteaptă **Î53** |
| Wikivoyage RO (ghiduri, nu cărți) | 241 de pagini, 107.382 cuvinte | **gata → kronos** (Î46) |
| Biblia de la București (1688) | 86 de texte, 846.082 cuvinte (MĂSURAT în sesiune) | așteaptă Adrian (Î51) |
| cărți vechi în engleză (Gutenberg: logică, raționament) | `manifeste/gutenberg-*.json` | rețete gata; engleza e a doua limbă |
Nimic nou de adus pentru asta; nicio carte modernă cu drepturi (`NU-SE-POATE.md`).

**De știut pentru planul lui Kronos (SOCOTIT, nu măsurat):** dacă Adrian scrie ~2.000 de cuvinte pe zi, într-un an are
~730.000 de cuvinte, adică ~4,7 % din raftul de literatură veche de mai sus. „Cea mai mare parte” din textul lui **ca
număr de cuvinte** nu se poate atinge lângă cărți; se poate doar ca **greutate** (de câte ori trece Kronos prin textul lui
față de cărți, și în ce ordine). Asta e o hotărâre a planului de antrenare (Kronos + „da”-ul lui Adrian), nu a bibliotecii.

## 6. Predicția și proba
- Pe fișierele inventate de mine (în afara hub-ului, 8 fișiere + 1 `.docx`): 3 primite, 1 `DATE_OAMENI`, 1 `NUME_OAMENI`,
  1 `FARA_TITLU`, 1 `DUBLURA`, 1 „alt fișier”; cu rândurile „lasă” și o listă veche, V2 + V3 au dus 2 la validare;
  raftul `prieteni` fără voie → `FARA_VOIE`. MĂSURAT aici azi.
- **Proba de 30 citită (Î56 (1)):** `adrian` — fără probă citită (hotărârea (a)); `prieteni` — un cititor pe TUF,
  doar după „da”-ul lui Adrian, scrie în hub doar numărătoarea (curate / cu resturi / date despre alții / altele).

## 7. Raftul `adrian-carti` (v0.3; nota centrului 28 dec 18:38)
- **Ce e:** cele 20 de capitole alese de centru din cele șase cărți scurte trimise de Adrian în chat (dialog între oameni, o lecție,
  viață de zi cu zi; fără capitolele cu violență), cuvânt cu cuvânt; doar semnele de aranjare scoase prin program (N6).
  **Eticheta (din `DECIZII.md` 18:38):** „scris de Adrian, trecut printr-un AI pentru capitole și gramatică (spus de el)”.
  În orice sumă a bibliotecii stă pe rând separat, cu eticheta, **nu** la „scris de oameni, neatins de AI”.
- **Alegerea capitolelor** a făcut-o centrul, la cererea lui Adrian (18:35: „să extragi ce are valoare mai mare”); biblioteca nu
  alege și nu adaugă capitole. Un capitol nou intră doar cu o notă nouă a centrului.
- **Pașii** (Laboratorul; ca §2, alt dosar și altă listă de validare — cele două liste nu se amestecă niciodată):
```sh
B=<dosarul bibliotecii>; Z=$(date +%F); D=$B/adrian-carti/$Z; test ! -e $D && mkdir -p $D
P=$H/biblioteca/unelte/primire_text/target/release/primire_text          # după cargo test (toate verzi) și cargo build, ca la §2
V=$B/adrian-carti/validare.txt; test -e $V || : > $V                     # lista proprie a raftului (la prima rulare: goală)
$P --raft adrian --dosar $B/primire/adrian-carti --iesire $D --lasa $B/primire/lasa-carti.txt \
   --validare-veche $V --tokenizer $H/integrare/kronos/vectori/mic_f32.kgr
cp $D/validare.txt $V
```
  `--raft adrian` e cerut de unealtă (regula numelui `adrian-…`); de aceea `numaratori.json` scrie `"raft": "adrian"`. Raftul e
  cel din dosarul de ieșire și din numele manifestului: `manifeste/adrian-carti-<data>.json`.
- **Proba:** ca la `adrian` (Î56 (1)): fără probă citită de noi; autorul a spus că „a trecut prin toate” (18:35). Opririle
  `NUME_OAMENI` pe nume de personaje inventate se ridică prin `lasa-carti.txt`, scris pe TUF (la rularea centrului: 3 rânduri).
- **MĂSURAT (Laboratorul, M-81, 28 dec 18:44, `manifeste/adrian-carti-2026-12-28.json`), la fel ca rularea centrului:** 20 primite,
  0 oprite; învățare **18 fișiere, 8.734 de cuvinte, 15.299 de simboluri** (tokenizerul W2); validare **2 fișiere, 1.370 de
  cuvinte** (`V1_CHEIE` 2); `invatare_jsonl` `0b1f462c…a4cc516`, `validare_jsonl` `b39e79e6…46c6030`.

## 8. Raftul `prieteni-whatsapp` (conversațiile WhatsApp; v0.4, la zi în v0.5 — notele centrului la C-218, 29 dec 13:25 și 13:27, și nota din 30 dec 00:24)
- **Ce e:** conversații ale lui Adrian cu prieteni care **și-au dat acordul spus lui** (`DECIZII.md` 29 dec 13:25, 13:27 și
  30 dec 00:24). **Le curăță centrul** (scoate datele personale, pune litere în locul numelor; doar scoateri, nimic rescris) și îi
  dă lui Adrian pachetul, pe care îl duce el pe TUF, în `<biblioteca>/primire/prieteni-whatsapp/` — ca la `adrian-carti`.
  Biblioteca nu citește exportul WhatsApp și nici textul curățat. Fișa: `rafturi/prieteni-whatsapp.md`.
- **Eticheta** (în fișă și în orice sumă, pe rând separat): „conversații ale lui Adrian cu prieteni, cu acordul lor; datele
  personale scoase de centru (doar scoateri)”. Face parte din familia **„datele noastre”** (`GATA-PENTRU-KRONOS.md` §1c).
- **Forma pachetului (primul pachet, 30 dec):** un fișier `.txt` pe conversație, numele `<cod>-<tema>-<număr>.txt` (codul
  `w01`…`w08`, nu un nume); prima linie **„Conversație”** (titlul cerut de formă, **pus de centru, nu e text al lui Adrian**), apoi
  o linie goală; rândurile `A: ` (Adrian, în toate) / `B: ` (celălalt); un mesaj pe mai multe rânduri își păstrează rândurile;
  o linie goală la o pauză de peste 6 ore. Nu sunt perechi `Întrebare:` / `Răspuns:` (`perechi_dialog` = 0). `voie.tsv` al
  pachetului: un rând pe cod (`cod⇥data acordului⇥„spus lui Adrian”`), fără nume de oameni.
- **Pașii** (Laboratorul, M-87; `P` = `primire_text` după `cargo test` — 11 verzi în 0.2.1 — și `cargo build`, ca la §2):
```sh
B=<dosarul bibliotecii>; Z=$(date +%F); D=$B/prieteni-whatsapp/$Z; test ! -e $D && mkdir -p $D
V=$B/prieteni-whatsapp/validare.txt; test -e $V || : > $V                 # lista proprie a raftului (prima rulare: goală)
$P --raft prieteni --dosar $B/primire/prieteni-whatsapp --voie $B/primire/prieteni-whatsapp/voie.tsv --iesire $D \
   --validare-veche $V --tokenizer $H/integrare/kronos/vectori/mic_f32.kgr
cp $D/validare.txt $V
```
  În hub urcă doar `$D/numaratori.json` → `biblioteca/manifeste/prieteni-whatsapp-<data>.json`. Fără `--lasa`: un fișier oprit
  **nu se ridică** de bibliotecă sau de Laborator, ci se întoarce la centru. Verificările `DATE_OAMENI`, `NUME_OAMENI`,
  `LEGATURA` rămân toate: sunt a doua sită după centru.
- **De așteptat (rularea centrului, `primire_text` 0.1.0 — aceeași ieșire ca 0.2.1 fără `--fara-titlu`):** 8 primite, 0 oprite;
  2.171 de cuvinte, 3.757 de simboluri, 69 de paragrafe; `invatare_jsonl` începe cu `cc38d1c1`. Orice abatere = oprire.
- **Titlul (cererea centrului: „dacă se poate, să nu intre”) — doar după Î81:** cu `--fara-titlu` în comanda de mai sus (alt
  dosar `$D`, aceeași listă de validare, care nu se schimbă: V1 merge după nume), în JSONL intră doar corpul. Predicția: cuvintele
  scad cu exact 8, caracterele cu exact 104, fișierele și paragrafele rămân; `numaratori.json` scrie `"fara_titlu": true`.
- **A doua rulare, cu `--fara-titlu` (v0.6; Î81 (1) = b, nota centrului 30 dec 17:36) — aceasta devine raftul.** Același pachet
  (`primire/prieteni-whatsapp/`, neatins), aceeași unealtă (`primire_text` 0.2.1, 11 teste verzi), aceeași listă de validare
  (nu se copiază nimic peste ea), dosar nou; prima ieșire (`$B/prieteni-whatsapp/2026-12-30/`) rămâne neatinsă:
```sh
B=<dosarul bibliotecii>; D=$B/prieteni-whatsapp/2026-12-30-fara-titlu; test ! -e $D && mkdir -p $D
V=$B/prieteni-whatsapp/validare.txt
$P --raft prieteni --dosar $B/primire/prieteni-whatsapp --voie $B/primire/prieteni-whatsapp/voie.tsv --iesire $D \
   --validare-veche $V --tokenizer $H/integrare/kronos/vectori/mic_f32.kgr --fara-titlu
```
  **Predicția (scrisă înainte, față de M-87):** 8 primite, 1 oprit (`NUME`: `CITESTE.txt`, ca la M-87); învățare **8 fișiere,
  2.163 de cuvinte (−8), 9.770 de caractere (−104), 69 de paragrafe**; validarea 0 (Î81 (2) = a); note `PRESCURTARI` 2;
  îndreptările la fel (12 / 7 / 26); `"fara_titlu": true`; simbolurile scad (cifra nu o prezic); `invatare_jsonl` altă sumă.
  **Regula:** orice altă abatere (alte fișiere oprite, cuvinte ≠ 2.163, caractere ≠ 9.770, paragrafe ≠ 69) = oprire, nimic
  nu devine raft, se scrie în hub. În hub urcă doar `$D/numaratori.json` → `manifeste/prieteni-whatsapp-2026-12-30-fara-titlu.json`.
  Raftul rămâne în afara primei linii până la proba cititorului (doar cu „da”-ul lui Adrian); nu ține pornirea.
- **Proba de 30** (ca la `prieteni`, Î56 (1)): un cititor pe TUF, doar cu „da”-ul lui Adrian (neîntrebat încă); numărătoarea
  „mai rămâne vreun nume / vreo dată despre o persoană” trebuie să fie 0. Pachetele următoare: aceeași rețetă, aceeași listă de
  validare (doar crește), codurile continuă.
