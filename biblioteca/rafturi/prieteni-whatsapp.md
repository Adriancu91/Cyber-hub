# Fișa raftului `prieteni-whatsapp` (conversațiile lui Adrian cu prieteni, cu acordul lor)

Scrisă de sesiunea `biblioteca`, tura a patruzeci și șaptea, 30 dec 2026, ~01:00 (nota centrului din 30 dec 00:24;
`DECIZII.md` 30 dec 00:24, Adrian 00:19; înainte: notele centrului la C-218 din 29 dec 13:25 și 13:27).
**Starea (30 dec 01:35): pachetul e curățat și numărat de centru; sumele Laboratorului (M-87) sunt aceleași, la octet
(manifestul `manifeste/prieteni-whatsapp-2026-12-30.json`); aștept proba cititorului (doar cu „da”-ul lui Adrian, neîntrebat
încă) și Î81. Nu e „gata”.** Rețeta: `retete/text-adrian/RETETA.md` v0.6 §8.
**La zi 30 dec ~21:00 (Î81, nota centrului 17:36):** (1) **b** — a doua rulare, cu `--fara-titlu`, în dosar nou, devine raftul
(comanda și predicția: rețeta §8, „A doua rulare”; `PREDARE → centru`); (2) **a** — validarea nu se schimbă; (3) vorbele
oamenilor = **1.822** (centrul, `wc -w`); etichete + titluri = 340 + 8 = **348**; cele 24 de rânduri fără etichetă sunt
rândurile următoare ale mesajelor scrise pe mai multe rânduri. Raftul rămâne în afara primei linii până la proba cititorului.
Familia: **„datele noastre”** (`GATA-PENTRU-KRONOS.md` §1c), cu rafturile `adrian` și `adrian-carti`.

## 1. Sursa, eticheta și „licența”
- Nu e sursă publică: conversații ale lui Adrian (WhatsApp) cu prieteni care **și-au dat acordul spus lui** (Adrian, 30 dec
  00:19: avea acordul doar pentru acestea, nu pentru celelalte). Dreptul vine de la autori (Adrian și fiecare prieten).
  Câți oameni și cum și-au dat acordul ține centrul; pe TUF, `voie.tsv` are un rând pe cod (`w01`…`w08`), fără nume.
- **Eticheta, mereu lângă raft:** „conversații ale lui Adrian cu prieteni, cu acordul lor; datele personale scoase de
  centru (doar scoateri)”. În sume stă pe rând separat, nu la „scris de oameni” din surse publice (§1 din `GATA`).
- **Niciun text, niciun nume de fișier cu temă, niciun titlu în hub.** Doar numere și sume. Textul stă doar pe TUF.
- Nu e AI în el: mesajele sunt scrise de oameni; centrul a scos (nu a rescris). Spre deosebire de `adrian-carti`,
  raftul nu are eticheta „trecut printr-un AI”.

## 2. Ce a făcut centrul înainte (curățarea; după nota din 30 dec 00:24 — SCRIS DE CENTRU)
- 11 conversații primite → **8 rămase** (`w01`…`w08`, câte un prieten fiecare). 3 scoase întregi: una doar despre o
  plată; una despre un copil care nu era în discuție (cu plăți); una despre moartea unui om.
- 414 mesaje primite → **340 rămase**. Din conversațiile rămase au ieșit 39 de mesaje (26 cu sume de bani, 8 despre alți
  oameni, 2 cu o notă școlară, 2 cu un loc, 1 cu o adresă); 4 bucăți tăiate dintr-un mesaj (nume de locuri); 5 nume
  înlocuite cu o literă. **Nimic rescris.**
- Asta e prima sită (a centrului). A doua e `primire_text` (§4); a treia, proba cititorului (§5).

## 3. Forma pachetului (cea dată de centru; rețeta v0.5 §8 o descrie)
- Un fișier `.txt` pe conversație, numele `<cod>-<tema>-<număr>.txt` (codul = `w01`…`w08`).
- **Prima linie: „Conversație”** — titlul cerut de formă, **pus de centru, nu e text al lui Adrian**; apoi o linie goală.
- Mesajele pe rânduri: `A: ` = Adrian (în toate conversațiile), `B: ` = celălalt; un mesaj pe mai multe rânduri își
  păstrează rândurile; **o linie goală la o pauză de peste 6 ore**. Nu sunt perechi `Întrebare:` / `Răspuns:` (sunt mesaje,
  nu întrebări și răspunsuri), deci `perechi_dialog` iese 0 și nota `DIALOG_STRAMB` nu se aplică.
- De știut pentru Kronos: e **text de mesaje** (prescurtări, pe alocuri fără diacritice); Kronos hotărăște greutatea.

## 4. Regulile de curățare prin program (`primire_text`, aceleași la fiecare rulare)
- Doar N1–N7 (codarea și așezarea; rețeta §3). La rularea centrului: 12 spații, 7 caractere nevăzute, 26 emoji scoase.
  Niciun cuvânt schimbat. **Nicio îndreptare „cu mâna”** (textul e al oamenilor care l-au scris; ca la `adrian`).
- Opririle rămân toate (`LEGATURA`, `DATE_OAMENI`, `NUME_OAMENI`): a doua sită după centru. **Un fișier oprit nu se ridică cu
  „lasă” de bibliotecă sau de Laborator**: se întoarce la centru (M-87).
- **Titlul „Conversație” în textul de învățat (cererea centrului: „dacă se poate, să nu intre”):** se poate.
  `primire_text` 0.2.1 (azi) are opțiunea **`--fara-titlu`**: în JSONL și în numărători intră doar corpul, iar
  `numaratori.json` scrie `"fara_titlu": true`. **Implicit e oprită**: fără ea ieșirea e aceeași la octet cu 0.2.0
  (încercat azi pe fișiere inventate: `diff -r` gol), deci rularea din M-87 rămâne cum a cerut-o centrul (suma `cc38d1c1…`).
  Cum o folosim: **Î81** (`INTREBARI.md`).

## 5. Proba
- Ca la raftul `prieteni` (Î56 (1) b): **un cititor pe TUF, 30 de mesaje sau toate fișierele, doar cu „da”-ul lui Adrian**
  (neîntrebat încă; îl cere centrul). În hub doar numărătoarea: curate / mai rămâne vreun nume sau vreo dată despre o persoană
  (trebuie 0) / altceva. Biblioteca nu citește textul (nu iese de pe TUF). Până la probă: **nu e „gata”**.

## 6. Numerele
| | fișiere | mesaje | cuvinte | simboluri (W2) | paragrafe | cine a numărat |
|---|---|---|---|---|---|---|
| rularea centrului (`primire_text` 0.1.0, `--raft prieteni`) | 8 primite, 0 oprite | 340 | **2.171** | **3.757** | 69 | SCRIS DE CENTRU (nota 00:24) |
| sumele Laboratorului (M-87, 30 dec 00:58; `primire_text` 0.1.0) | 8 primite; 1 oprit (`NUME`: `CITESTE.txt`, foaia de însoțire) | — | **2.171** | **3.757** | 69 | MĂSURAT de Laborator (`manifeste/prieteni-whatsapp-2026-12-30.json`) |
- `invatare_jsonl` (rularea centrului) începe cu `cc38d1c1`, se termină cu `47aca0`. Note: `PRESCURTARI` în 2 fișiere.
- **Ce sunt cele 2.171 de „cuvinte”:** programul desparte la spații, deci în ele intră și etichetele `A:` / `B:` (câte una pe
  mesaj, ~340) și cele 8 titluri. Vorbele oamenilor, **numărate de centru fără etichete: ~876 ale lui Adrian + ~961 ale
  celorlalți = ~1.837**. 2.171 − 1.837 = 334, iar etichetele + titlurile ar fi ~348 (SOCOTIT): o diferență de ~14 pe care
  n-o pot lămuri fără text (poate mesaje pe mai multe rânduri sau etichete numărate altfel) — o notez, nu o ghicesc (Î81 (3)).
  **Lămurit de centru (17:36):** vorbele oamenilor = **1.822** (`wc -w`; ~1.837 era numărat altfel); 2.171 − 348 = 1.823, la un
  cuvânt de 1.822 (fel de a despărți, nu text lipsă); cele 24 de rânduri fără `A:` / `B:` sunt continuări de mesaje.
- **Validarea:** nota centrului nu spune câte din cele 8 fișiere au mers la `DOAR-PENTRU-MASURARE`. Cu 8 fișiere, regula
  V4 („cel puțin unul”) nu lucrează încă (pornește de la 10), deci V1 poate da și 0. Lista de validare a raftului e proprie
  (`<biblioteca>/prieteni-whatsapp/validare.txt`); nu se amestecă cu ale rafturilor `adrian`, `adrian-carti`, `prieteni`.
- **Față de predicție:** cele 8 conversații ies la octet ca la centru (`invatare_jsonl` `cc38d1c1…47aca0`, 2.171 / 3.757 / 69;
  note `PRESCURTARI` 2; îndreptări 12 spații, 7 nevăzute, 26 emoji; validarea 0). Abaterea de la „0 oprite”: în dosar era și foaia
  de însoțire a pachetului (`CITESTE.txt`, 9 fișiere `.txt` în loc de 8), oprită corect de regula `NUME` — nu e conversație, n-a
  intrat nicăieri. De știut pentru pachetele următoare: foaia de însoțire să stea în afara dosarului `primire/` (sau oprirea ei e
  de așteptat, cu 1 la `oprite.NUME`).
- **Predicția pentru Laborator (scrisă înainte de cifră):** fără `--fara-titlu`, aceleași cifre ca la centru, la octet
  (8 / 0 / 2.171 / 3.757 / `cc38d1c1…`); orice abatere = oprire și întoarcere la centru. Dacă Î81 (1) = (b), a doua rulare,
  cu `--fara-titlu`: cuvintele scad cu **exact 8** (un cuvânt de titlu pe fișier), caracterele cu exact 8 × 13 = 104
  („Conversație” + două treceri la rând nou), fișierele și paragrafele rămân la fel; simbolurile scad (cifra nu o prezic).

## 7. Ce urmează
1. ~~Sumele Laboratorului (M-87) → manifestul~~ — făcut 30 dec 01:35 (`manifeste/prieteni-whatsapp-2026-12-30.json`, §6).
2. ~~Î81~~ — răspuns 30 dec 17:36 (b / a / 1.822). Urmează a doua rulare (`--fara-titlu`) pe TUF → manifestul `…-fara-titlu`.
3. Proba cititorului → doar cu „da”-ul lui Adrian; apoi (≥ 27 / 30 curate și 0 nume) „gata” cu semnătura centrului.
4. Pachetele următoare (Adrian: „ar fi trebuit să fie de 20 ori mai multe”, fără acord la celelalte): aceeași rețetă,
   aceeași listă de validare (doar crește, V2); codurile noi continuă (`w09` …), după cum le pune centrul.
