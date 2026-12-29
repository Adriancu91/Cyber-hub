# Rețeta „mesajele lui Adrian din conversații” (raftul `adrian`) v0.1 — comanda C-218 (A); propusă, de verificat de centru

De ce: `DECIZII.md`, 29 dec 2026 13:21 (Adrian, 13:20): raftul „scris de Adrian” se redeschide pentru **mesajele lui din
conversații — doar vorbele lui, cuvânt cu cuvânt**; răspunsurile asistentului nu se iau. Drumul (C-218): Adrian își cere
exportul datelor contului și îl lasă pe TUF; Laboratorul îl desface **deoparte**, în afara hub-ului, și rulează unealta.
Unealta: `biblioteca/unelte/extrage_adrian` 0.1.0 (Rust, `no_std + alloc` în bibliotecă, 8 teste pe texte și un export
**inventate**). Regulile de mai jos sunt scrise **înainte** de orice rulare și nu se schimbă după ce se văd cifrele; o
schimbare = versiune nouă a rețetei, cu motivul.

## 0. Legea, pe scurt
- **Textul lui Adrian nu intră niciodată în hub sau în vreun depozit** (sunt publice). În hub vin doar: rețeta, programul,
  `numaratori.json` (numere, nume de câmpuri, sume SHA-256) și, de la Laborator, ieșirea lui `--structura` (doar numele
  câmpurilor). Exportul și textul scos nu se copiază nicăieri altundeva (C-218 B).
- Doar textul scris de el: **niciun mesaj al asistentului, niciun rezultat de unealtă, nicio atașare**. Textele
  asistentului sunt citite de program doar ca să prindă ce a lipit Adrian din ele (`D_COPIAT`); nu se scriu nicăieri.
- **Nimic rescris** (regula 5): textul iese octet cu octet cum e în export — nici diacritice, nici greșeli de tastare; se
  taie doar albul (spații, rânduri goale) de la începutul și de la sfârșitul mesajului.
- Titlurile conversațiilor **nu intră în text**: în export le pune de obicei programul, nu omul. Se folosesc doar la
  alegerea conversațiilor (§3).
- Validarea nu se dă niciodată la învățare; filtrul lui Kronos (scurgeri față de examene) trece și peste acest raft.

## 1. Forma exportului (de confirmat de Laborator)
Unealta pornește cu forma **presupusă** a fișierului de conversații (`conversations.json`): o listă de conversații, fiecare
cu `uuid`, `name`, `created_at` și `chat_messages`; un mesaj are `sender` (`human` / `assistant`), `created_at`, `text`,
`content` (listă de bucăți cu `type`; se ia doar `type = text`, câmpul `text`) și `attachments` / `files` (doar numărate).
**Pasul 1 al Laboratorului** e `extrage_adrian --structura`: tipărește doar numele câmpurilor, de câte ori apar, și
valorile câmpurilor de vorbitor și de tip (`human`, `text`, `tool_result` …) — niciun text. Ieșirea vine în hub; dacă forma
diferă, scriu fișierul `forma.txt` (rânduri `cheie=valoare`, de ex. `mesaje=messages`) și rețeta trece la v0.2. **Nicio
rulare cu text până nu confirm forma.**

## 2. Regulile pe mesaje (primul motiv câștigă, în ordinea aceasta)
| cod | ce înseamnă (pe scurt; pragurile exacte în `src/lib.rs`) | unde merge |
|---|---|---|
| `FARA_TEXT` | mesajul n-are nicio bucată de text scris (doar unealtă, imagine, atașare) | afară |
| `P_CHEIE` | un „cuvânt” de 24+ caractere cu litere și cifre (cheie, token, sumă), `-----BEGIN`, ori cuvintele „parolă”, „password”, „api key”, „cheia API”, „access token” | afară |
| `P_RETEA` | `http://`, `https://`, `www.`, `localhost`, adresă IP (și cu port), IPv6, adresă MAC, `.local`, `.lan`, `\\calculator` | afară |
| `P_DATE` | e-mail, 9+ cifre la rând (telefon, CNP), IBAN, stradă / bloc / apartament cu număr (regulile `primire_text`) | afară |
| `P_BANI` | o sumă: număr lângă lei / RON / euro / € / $ / dolari / bani / mii (cel mult un cuvânt între ele) | afară |
| `P_SERIE` | „CNP”, „seria … <cifre>”, „buletin / pașaport … <cifre>”, două litere mari + 6 cifre, număr de mașină | afară |
| `P_NUME` | două cuvinte cu literă mare la rând (nume și prenume?), ori un cuvânt cu literă mare după „lui”, „domnul”, „colegul”, „prietena”, „se cheamă” …; nu se socotesc cuvintele de pe lista `CUNOSCUTE` (Kronos, Cyber, Universe, Windows, GitHub, TUF, România …) și cele scrise de Adrian în `cuvinte.txt` | afară |
| `S_FAMILIE` | soția, copiii, fiul, fiica, mama, tata, fratele, familia … | afară (C-218 (4): „până spune Adrian altfel”) |
| `S_FIRMA` | firma, ERP, Suran, Company Control, suita, facturi, contabil, angajați, clienții | afară (idem) |
| `S_BANI` | bani, salariu, datorii, credit, împrumut, impozit, card, chirie | afară (idem) |
| `D_COD` | un bloc ``` ori 2+ rânduri care arată a cod (`;` `{` `}` la capăt, `$ `, `fn `, `def `, `import ` …) | **DEOPARTE** |
| `D_JURNAL` | un rând de 100+ caractere cu sub 70 % litere (căi, sume, jurnale), ori 3+ rânduri care încep cu o oră / dată | **DEOPARTE** |
| `D_LUNG` | un paragraf (între două linii goale) de peste 400 de cuvinte | **DEOPARTE** |
| `D_COPIAT` | peste 20 % din șirurile de 8 cuvinte ale mesajului se găsesc într-un mesaj al asistentului scris **înaintea** lui (oriunde în export): Adrian a lipit text al asistentului | **DEOPARTE** |
| `SCURT` | sub 8 cuvinte („da”, „stare”, „continuă”) | afară |
| `LIMBA` | nu e română: cuvintele românești dese (listă de 72, fără diacritice la comparare) sub 15 % din cuvinte, ori nu de 2 ori mai multe decât cele englezești dese | afară |
| `DUBLURA` | același text (după tăierea albului) ca un mesaj luat mai devreme | afară |
- „Afară” = nu se scrie nicăieri (rămâne doar în export, neatins). „DEOPARTE” = `deoparte/adrian.jsonl`, cu motivul, pe TUF,
  nefolosit; nu se aruncă (C-218 (2)).
- Datele private se caută **înaintea** bucăților lipite: un mesaj cu date private nu ajunge nici DEOPARTE.
- Mai strict decât C-218, și de ce: `S_*` pe fiecare mesaj (nu doar pe titlu), `P_NUME` (b) pentru prenumele singure,
  `D_COPIAT` (legea lui Kronos: un text al asistentului lipit de Adrian nu e scris de om). Întrebarea **Î79** (§7).

## 3. Alegerea conversațiilor (C-218 (4); doar după titlu și cuvinte-cheie, nu „după gust”)
1. `AFARA_TITLU`: titlul are suita / office / ERP / Suran / Company Control / firma / factur… / contabil / angajat /
   client / famil… / soție / copil / bani / salari… / credit / impozit / taxe / medic / sănătate → afară toată.
2. `ALEASA_TITLU`: titlul are Kronos / Cyber Universe / Cyber-GPU / Cyberspace / Cyber Hub / biblioteca → aleasă.
3. `ALEASA_CUVINTE`: altfel, cel puțin 2 mesaje ale lui Adrian au unul din cuvintele de la (2) → aleasă.
4. `NEALEASA`: restul (rămân afară până spune Adrian altfel; centrul îl întreabă după numărători, C-218 (C)).
Căutarea: litere mici, fără diacritice, la început de cuvânt („kronosul” da, „akronos” nu).

## 4. Validarea (proprie, separată de `primire/adrian` și de `adrian-carti`)
- V1: o conversație din 10 merge **întreagă** la validare (primii 8 octeți ai SHA-256 al id-ului ei, modulo 10): mesajele
  din aceeași conversație seamănă între ele, deci nu le despărțim.
- V2: lista veche (`<biblioteca>/adrian-chat/validare.txt`) se păstrează; doar crește.
- V3: un mesaj luat care are peste 20 % din șirurile lui de 8 cuvinte în validare trece și el la validare.
- V4: de la 10 conversații cu mesaje luate, validarea are cel puțin una (cea cu cheia cea mai mică).

## 5. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta asta)
```sh
B=<dosarul bibliotecii>; E=<dosarul DEOPARTE cu exportul desfăcut>; Z=$(date +%F); D=$B/adrian-chat/$Z
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline)   # 8 teste verzi (altfel oprire)
(cd $H/biblioteca/unelte/extrage_adrian && cargo build --release --offline)
P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
# pasul 1 — doar forma; ieșirea (fără text) vine în hub: laborator-tuf/biblioteca/structura-export.txt
$P --structura --export $E/conversations.json > structura-export.txt
# pasul 2 — DOAR după ce biblioteca a confirmat forma (v0.1 cu forma presupusă, ori v0.2 cu forma.txt)
mkdir -p $D
$P --export $E/conversations.json --iesire $D [--forma $H/biblioteca/retete/text-adrian-chat/forma.txt] \
   --cuvinte-lasate $B/primire/cuvinte.txt --validare-veche $B/adrian-chat/validare.txt
cp $D/validare.txt $B/adrian-chat/validare.txt
```
- În hub urcă **doar** `$D/numaratori.json` → `biblioteca/manifeste/adrian-chat-<data>.json`. `raport.txt` (fără text: doar
  id-uri și motive) rămâne lângă date, pentru Adrian. Laboratorul nu citește și nu copiază textul.
- Un dosar de ieșire folosit nu se scrie a doua oară (programul se oprește). Exportul nu se schimbă și nu se șterge.
- Memoria: programul citește tot fișierul și îl desface în memorie (de ~5–10 ori mărimea lui). La un export de câteva sute
  de MB e de ajuns TUF-ul; dacă nu, Laboratorul scrie mărimea în hub și fac citirea pe bucăți (v0.2).

## 6. Ce se socotește înainte (predicția, scrisă înainte de cifre)
Nu știu încă mărimea exportului. Regula de judecată pentru „rularea e bună”: (1) testele trec; (2) `export.mesaje_om` +
`mesaje_asistent` + `mesaje_alt_vorbitor` = `export.mesaje`; (3) suma mesajelor pe motive + luate + validare = mesajele
omului din conversațiile alese; (4) `tipuri_bucati` nu are tipuri necunoscute de mine (altfel oprire și v0.2); (5) dacă
`LIMBA` + `SCURT` + `P_*` + `S_*` scot peste jumătate din mesajele conversațiilor alese, nu e greșeală, dar întreb centrul
înainte de „gata” (punctul 6 din `CLAUDE.md`). Proba citită: raftul `adrian` nu are probă citită de noi (Î56: autorul își
citește raportul); **la acest raft propun totuși o probă de 30 de mesaje citită de Adrian pe TUF** (doar el), numărând câte
au rămas cu ceva ce n-ar vrea să intre — întrebarea Î79 (5).

## 7. Întrebări (Î79 în `INTREBARI.md`)
Forma presupusă; regulile mai stricte (`S_*` pe mesaje, `P_NUME` (b), `D_COPIAT`); lista `CUNOSCUTE`; validarea pe
conversații întregi; proba de 30 citită de Adrian.
