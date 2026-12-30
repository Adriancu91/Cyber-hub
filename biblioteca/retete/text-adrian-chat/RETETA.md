# Rețeta „mesajele lui Adrian din conversații” (raftul `adrian`) v0.8 — comanda C-218 (A); propusă, de verificat de centru

- **v0.8 (30 dec 2026, ~13:30; notele centrului 11:31, 11:59, 12:00; Adrian 11:59 și 12:00, `DECIZII.md`):** `extrage_adrian`
  **0.7.0** (hub `d38f1cd50`, 28 de teste, doar pe date inventate). (1) Motivul nou **`D_FORMAT` → DEOPARTE** (rapoartele altor
  sesiuni lipite de Adrian), cu semnele și pragurile scrise **înainte** de numărătorile M-94 (2), judecat după toate celelalte
  reguli, deci **doar scoate** mesaje (§10a). (2) **Vocea oprită** (Adrian 11:59: „Nu mai pune dictatul”): comenzile nu mai dau
  `--lista-cuvinte`; tot dictatul rămâne `D_VOCE`. (3) **Canalele** (`--fel canale`, Î86 = a, regula CC4, §10c). (4) Trei rulări
  noi, cu predicțiile scrise înainte (§10b, §10d): ChatGPT și Claude din nou (cu `--iesire-veche`, care arată la octet că
  nimic nu s-a adăugat și nu s-a schimbat), apoi canalele. Comenzile v0.5 §8e (7) și v0.7 §9f nu se mai rulează.

- **v0.7 (30 dec 2026, ~09:14; Adrian 30 dec 08:57, `DECIZII.md`; nota centrului 08:58 din `COADA.md`):** la exportul Claude
  (`conversations`) **aceleași reguli ca la ChatGPT**: `--alegere toate`, `--cuvinte-lasate` și lista de cuvinte ca la v0.5;
  implicitul „doar proiectele” nu mai e folosit la niciun export al lui Adrian. **Comanda v0.6 (§9b) și predicția C1–C8 (§9c) se
  înlocuiesc** cu §9f (comanda) și §9g (predicția C1–C9), scrise înainte de orice rulare (Laboratorul n-a rulat v0.6: în hub nu e
  `numaratori-v06.json`). Unealta rămâne **0.6.0** (comutatorul exista de la 0.5.0, merge la ambele forme); un test nou,
  `alegerea_toate_pe_forma_lista` (25 de teste, doar pe date inventate). Am găsit și o greșeală în §9c C2 (cheile formei „arbore”). MĂSURAT pe exportul inventat: cu și fără `--alegere toate`,
  toate fișierele de ieșire la octet la fel, iar în `numaratori.json` diferă doar rândul `alegere` (și, cu lista de
  cuvinte dată, `sita_voce_reguli`: forma comenzii din §9f încercată întreagă, cu o listă de `--cuvinte-lasate` care lipsește). Î85 = a / a / a; Î86 = (a),
  pentru canale, mai târziu (0.7.0, §9d CC4).

- **v0.6 (30 dec 2026, ~08:45; nota centrului 08:31, structura exportului Claude M-91):** forma „listă” (§1) **confirmată** pe
  `conversations` (42 de conversații, 2.944 de mesaje ale omului); `extrage_adrian` **0.6.0**: la om se numără tipul bucăților
  (`om:<tip>`), bucata de text ascunsă (`hidden_in_chat`) nu se ia, motivul nou **`D_SISTEM`** (DEOPARTE); 24 de teste, doar pe date
  inventate; comanda și predicția C1–C8 (§9b, §9c). `claude_code_cloud`: regula CC1–CC5 scrisă înainte + numărătorile N1–N5;
  **de acolo nu se ia nimic** până la ele și la Î86 (§9d). Celelalte arhive: nu se iau (§9e).

- **v0.5 (30 dec 2026, ~07:10; Adrian 30 dec 06:11, `DECIZII.md`; nota centrului 06:11 din `COADA.md`):** la exportul ChatGPT
  **alegerea = toate conversațiile** (comutatorul `--alegere toate`; implicitul rămâne „doar proiectele”, pentru exportul Claude);
  motivul nou **`S_SANATATE` → DEOPARTE**; **sita vocii „scrisă corect”**: mesajele dictate care trec merg într-o ieșire separată
  (`adrian-chatgpt-voce`, eticheta „dictat de Adrian, transcris de o mașină”), celelalte rămân `D_VOCE`. `extrage_adrian` **0.5.0**,
  21 de teste (6 + 10 + 5), doar pe date inventate. Regulile, pragurile și predicția: **§8e**, scrise înainte de rulare.
  Î84 = (a), `P_CHEIE` neschimbată (centrul, 06:00).

- **v0.4 (30 dec 2026, ~04:40; după M-89, rularea Laboratorului din 02:13):** P5 din §8c **a căzut** (o transcriere numărată
  „(fără text)”), iar rularea s-a oprit, cum scria. Laboratorul a văzut (doar nume de câmpuri): câmpul se numește chiar `text` la
  **toate** cele 2.241 de transcrieri; una singură (a omului) are textul **gol**. Deci forma e bună și nu trebuie `forma.txt`;
  0.3.0 număra la fel câmpul lipsă și câmpul gol. `extrage_adrian` **0.4.0**: `(fără câmp)` (oprire) se desparte de `(gol)` (nu
  e nimic de luat: mesajul doar cu ea e `FARA_TEXT`, cum a cerut centrul la 04:41); numărătoarea nouă `P_CHEIE_fel` — pe tipar, cu
  câte au și semne de bucată lipită (nota centrului 04:41; doar numere, **judecata nu se schimbă**). Ieșirea M-89 rămâne
  nefolosită; rularea nouă: §8d (comanda + predicția P1–P8). Î82 = (1) a, (2) a (centrul, 04:41).

- **v0.3 (30 dec 2026, 01:25; pornirea centrului 01:17, `centru/PREDARE.md`):** forma „arbore” **confirmată** pe
  `laborator-tuf/biblioteca/export-chatgpt-20261230/STRUCTURA.txt` (§8a). Trei lucruri din export nu erau cum le presupusesem:
  exportul e **împărțit în două fișiere** (`conversations-000.json`, `conversations-001.json`), nodurile **nu arată o listă de
  copii** în structura urcată (doar `parent`), iar asistentul are două tipuri noi (`reasoning_recap`, `thoughts`).
  `extrage_adrian` **0.3.0**: `--export` de mai multe ori (fișierele socotite împreună; o conversație cu id repetat se ia o dată);
  copiii găsiți după părinte când lipsește lista; tipul conținutului la om numărat separat (`om:<tip>`); transcrierea de voce
  fără câmpul de text numărată (`parte:audio_transcription (fără text)`). Forma „listă” și un singur fișier „arbore” ies ca în
  0.2.0 la octet (în afară de versiune; la „arbore”, un rând nou de numere și cheile `om:` în `tipuri_bucati`) — MĂSURAT pe
  exporturile inventate. 13 teste. **Fără `forma.txt`**: numele câmpurilor sunt cele implicite.

- **v0.2 (30 dec 2026, ~01:30; nota centrului la C-218 din 30 dec 00:43, `DECIZII.md` 30 dec 00:43, Adrian 00:42):** a doua sursă —
  exportul celuilalt cont al lui Adrian (arhivă de ~600 MB, textul în `conversations.json`), în **forma „arbore”** (§8).
  `extrage_adrian` 0.2.0: `--fel arbore` (forma „listă” din v0.1 rămâne implicită și iese la fel la octet, în afară de
  versiune și de rândul nou `D_VOCE` cu 0 în numărători); motivul nou `D_VOCE`. Aceleași reguli (§2–§4), alt dosar
  (`adrian-chatgpt`), listă de validare proprie, numărătorile pe sursă. Întrebarea **Î82**.

De ce: `DECIZII.md`, 29 dec 2026 13:21 (Adrian, 13:20): raftul „scris de Adrian” se redeschide pentru **mesajele lui din
conversații — doar vorbele lui, cuvânt cu cuvânt**; răspunsurile asistentului nu se iau. Drumul (C-218): Adrian își cere
exportul datelor contului și îl lasă pe TUF; Laboratorul îl desface **deoparte**, în afara hub-ului, și rulează unealta.
Unealta: `biblioteca/unelte/extrage_adrian` 0.1.0 (Rust, `no_std + alloc` în bibliotecă; 0.2.0: 10 teste pe texte și două exporturi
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
| `D_VOCE` | (0.2.0, doar forma „arbore”) mesajul are o transcriere de voce: Adrian a vorbit, iar textul l-a scris o mașină de transcris — vorbele sunt ale lui, literele nu (legea lui Kronos, punctul 9: Î82) | **DEOPARTE** |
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
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline)   # toate verzi (0.3.0: 13; altfel oprire)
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

## 8. A doua sursă: exportul celuilalt cont (forma „arbore”; v0.2, nota centrului la C-218 din 30 dec 00:43)
- **De unde:** Adrian și-a descărcat datele celuilalt cont de conversații (Adrian, 30 dec 00:42: „extrage de acolo doar text scris
  de mine”). Arhiva (~600 MB, mai ales atașări) merge **pe TUF prin Adrian**, nu prin chat; Laboratorul o desface **DEOPARTE** și
  citește doar `conversations.json`; **atașările nu se deschid**. Nimic din export nu se copiază altundeva și nu se șterge.
- **Forma PRESUPUSĂ** (de confirmat cu `--structura --fel arbore`; doar nume de câmpuri): fișierul e o listă de conversații, fiecare
  cu `title`, `create_time` (număr: secunde de la 1970), `conversation_id` (sau `id`) și `mapping` — un obiect cu nodurile
  (id → `{message, parent, children}`). Un mesaj are `author.role` (`user` = Adrian, `assistant`, `system`, `tool`), `create_time`,
  `content.content_type` și `content.parts` (o listă de șiruri și de obiecte cu `content_type`), `metadata` (cu `attachments`).
  Dacă numele diferă: `forma.txt` cu rânduri `cheie=valoare` (cheile din `FormaArbore`, `src/lib.rs`), fără schimbare de program.
- **Ce se ia** (aceleași reguli (1)–(6) ale C-218 și §2–§4 de mai sus, pe mesajele cu rolul omului):
  1. **Fiecare nod o singură dată**, și cele de pe ramurile părăsite sau rescrise (un mesaj rescris de Adrian e tot vorba lui);
     ordinea: în adâncime, de la rădăcină, copiii în ordinea din export. Același text de două ori → `DUBLURA` (al doilea iese).
  2. Text doar din conținutul de tip `text` și `multimodal_text`, doar părțile-șir; **părțile-obiect** (imagini, sunete, fișiere)
     se numără după tip (`parte:<tip>` în `tipuri_bucati`) și nu se iau. Alt tip de conținut la om (de ex. instrucțiunile lui
     puse deoparte de program, `user_editable_context`) → `FARA_TEXT`, ca și mesajele însemnate „nevăzute în conversație”.
  3. **Transcrierile de voce:** ale asistentului nu se iau niciodată (se citesc doar pentru `D_COPIAT`, ca orice text al lui);
     ale lui Adrian merg **DEOPARTE** (`D_VOCE`), nu la învățare, până hotărăște centrul (Î82 (1)).
  4. Alegerea conversațiilor (§3): **implicit doar proiectele**; după numărători, centrul îl întreabă pe Adrian dacă lărgește
     (acolo sunt și proiectele mai vechi).
- **Pașii** (Laboratorul; arhiva e pe TUF, desfăcută DEOPARTE — M-88): vezi §8b (forma e confirmată; comanda de acolo).

- **Validarea:** listă proprie (`<biblioteca>/adrian-chatgpt/validare.txt`), separată de `adrian-chat`, `primire/adrian`,
  `adrian-carti`; aceleași reguli V1–V4 (§4), pe conversații întregi.
- **Memoria:** `conversations.json` poate avea zeci sau sute de MB (arhiva are ~600 MB cu atașări); programul îl desface în memorie
  (de ~5–10 ori mărimea). Laboratorul scrie întâi mărimea fișierului în hub; dacă e peste ~1 GB, mă oprește și fac citirea pe bucăți.
- **Predicția** (regula de judecată, ca §6): testele trec; `mesaje_om + mesaje_asistent + mesaje_alt_vorbitor = mesaje`; suma pe
  motive + luate + validare = mesajele omului din conversațiile alese; `tipuri_bucati` fără tipuri pe care nu le cunosc (altfel
  oprire și v0.3); peste jumătate scoase → întreb centrul înainte de „gata”.

### 8a. Forma confirmată (30 dec 01:25, pe `STRUCTURA.txt` urcată de Laborator la 01:17 — doar nume de câmpuri)
- **Fișierele:** `conversations-000.json` (100 de conversații) și `conversations-001.json` (61) — MĂSURAT de Laborator; fiecare e
  o listă de conversații (sus = listă). Câmpurile conversației: `conversation_id`, `id`, `title`, `create_time` (număr),
  `mapping` (obiect), plus câmpuri care nu ne trebuie (`current_node`, `default_model_slug`, `is_archived`, `voice` …).
- **Nodurile** (`mapping.*`): `id`, `message` (nul la rădăcină: câte unul pe conversație, 100 + 61), `parent`. Mesajul:
  `author.role`, `author.name` (mereu nul), `content.content_type`, `content.parts`, `create_time`, `metadata`.
- **Rolurile:** doar `user` (2.887 + 852 = **3.739**) și `assistant` (6.999 + 1.496 = **8.495**); niciun `system` / `tool` —
  MĂSURAT de Laborator. Mesaje 9.886 + 2.348 = 12.234 = 3.739 + 8.495 (SOCOTIT: se închide).
- **Tipurile de conținut:** `text`, `multimodal_text`, `reasoning_recap` (cu `content.content`), `thoughts` (cu
  `content.thoughts`); cele două din urmă sunt ale asistentului (câte unul la fiecare `source_analysis_msg_id`) — din ele nu se ia
  nimic (nu sunt în `tipuri_text`). **Părțile-obiect:** `audio_transcription`, `audio_asset_pointer`, `image_asset_pointer`,
  `real_time_user_audio_video_asset_pointer` — doar numărate; transcrierile de voce ale omului → `D_VOCE` (DEOPARTE, Î82 (1)).
- **Ce nu se vede în structura urcată** (Laboratorul a lăsat afară câmpurile adânci): lista `children` a nodurilor, câmpurile
  din părțile-obiect (numele câmpului cu textul transcrierii), câmpurile din `metadata` (`attachments`,
  `is_visually_hidden_from_conversation`). De aceea 0.3.0 nu se bizuie pe ele: copiii se găsesc după `parent` dacă lista lipsește
  (numărat în `noduri_copii_din_parinte`), o transcriere fără câmpul `text` e numărată (`(fără text)`) și oprește rularea (P5).
  Nu mai trebuie o a doua structură înainte de rulare.

### 8b. Comanda pentru Laborator (v0.3, `extrage_adrian` 0.3.0)
```sh
H=<copia hub-ului, la commitul cu 0.3.0>; B=<dosarul bibliotecii>; E2=<dosarul DEOPARTE cu exportul desfăcut>; Z=$(date +%F)
ls -l $E2/conversations-*.json                       # mărimile → în hub, lângă numere; dacă un fișier e peste ~1 GB: oprire
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 13 verzi
P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
X=""; for f in $E2/conversations-*.json; do X="$X --export $f"; done   # toate fișierele, în ordinea numelor
D=$B/adrian-chatgpt/$Z; mkdir -p $D; V=$B/adrian-chatgpt/validare.txt; test -e $V || : > $V
$P --fel arbore $X --iesire $D --cuvinte-lasate $B/primire/cuvinte.txt --validare-veche $V
cp $D/validare.txt $V
```
- În hub: **doar** `$D/numaratori.json` → `biblioteca/manifeste/adrian-chatgpt-<data>.json` (+ mărimile fișierelor). `raport.txt`
  (fără text) rămâne lângă date, pentru Adrian. Textul nu se citește, nu se copiază, nu se urcă. Exportul nu se schimbă, nu se șterge.
- Dacă `$B/primire/cuvinte.txt` nu există, rularea merge fără el (lista „lăsate” e goală; regula `P_NUME` e mai strictă, nu
  mai blândă).

### 8c. Predicția (scrisă înainte de cifre; dacă un punct cade → oprire, numerele în hub, eu fac v0.4)
- **P1** testele: 13 / 13.
- **P2** `export`: `conversatii` 161, `mesaje` 12.234, `mesaje_om` 3.739, `mesaje_asistent` 8.495, `mesaje_alt_vorbitor` 0;
  `export_fisiere` 2, `conversatii_repetate` 0.
- **P3** `noduri_copii_din_parinte` = **0** (lista `children` e în export, doar n-a fost urcată) **sau 12.395** (lipsește peste
  tot: 9.986 + 2.409 noduri); altă cifră = arbore amestecat → oprire.
- **P4** la om doar `om:text` și `om:multimodal_text`, cu suma **3.739**; orice alt `om:…` (de ex. `om:thoughts`) → oprire.
- **P5** `parte:audio_transcription (fără text)` lipsește (0); altfel numele câmpului e altul → oprire (Laboratorul urcă doar
  numele câmpurilor din părțile-obiect, eu scriu `forma.txt`).
- **P6** ca §6 (3): suma pe motive + luate + validare = `mesaje_om` din conversațiile alese (`alegere_conversatii`).
- **De știut (nu oprește):** `real_time_user_audio_video_asset_pointer` apare de 88 + 320 = 408 ori (MĂSURAT) — semn că o parte
  din mesajele lui Adrian sunt vorbite; ele merg la `D_VOCE` (DEOPARTE), nu la învățare, până la Î82 (1). Dacă `LIMBA` + `SCURT`
  + `P_*` + `S_*` + `D_*` scot peste jumătate din mesajele conversațiilor alese, întreb centrul înainte de „gata” (punctul 6).

### 8d. v0.4: rularea din nou cu `extrage_adrian` 0.4.0 (după M-89; tura a patruzeci și noua, 30 dec 2026)
- **De ce din nou, deși textul ar ieși la fel:** în 0.3.0 o transcriere goală are aceleași efecte ca în 0.4.0 (nu dă text;
  mesajul doar cu ea e `FARA_TEXT`; nu e însemnat „voce”) — dar predicția a căzut, deci ieșirea M-89 nu se folosește (regula din
  §8c). 0.4.0 schimbă **doar numărătorile**: pe cele 4 exporturi inventate, `invatare`, `DOAR-PENTRU-MASURARE`, `deoparte`,
  `validare.txt` și `raport.txt` ies **la octet ca la 0.3.0** (MĂSURAT aici, `cmp`); în `numaratori.json` se schimbă doar
  versiunea, cheia nouă `P_CHEIE_fel` și numele `(fără câmp)` / `(gol)` (în loc de `(fără text)`). 16 teste (6 + 10).
- **`P_CHEIE_fel`** (nota centrului 04:41: „numărători pe tipar … câte din ele au și semne de bucată lipită”, fără text; un mesaj
  `P_CHEIE` e numărat la primul fel care se potrivește): `BEGIN` (bloc de cheie);
  `TOKEN` (un cuvânt lung care nu e nici doar hexazecimal, nici cale); `PAROLA` (cuvintele „parolă”, „password” …); altfel
  `DOAR_HEX` (doar 0–9 a–f: sume SHA-256, commit-uri — **dar și unele chei**), `DOAR_CALE` (cu `/`, fiecare bucată sub 24 de
  caractere, fără `+` `=`: căi de dosare), `HEX_SI_CALE`. La fiecare fel: `mesaje`, `cuvinte` și `cu_semne_lipit` = câte ar fi
  fost prinse și de `D_COD`, `D_JURNAL`, `D_LUNG` sau `D_COPIAT` (bucată lipită). Nu mută niciun mesaj. Dacă un tipar prinde
  vorbire obișnuită (multe mesaje fără semne de lipit), îl strâng în v0.5 cu probă scrisă înainte; nimic lărgit pe ghicite.
- **Comanda** (ca §8b, alt dosar de ieșire; hub-ul la commitul cu 0.4.0):
```sh
H=<copia hub-ului, la commitul cu 0.4.0>; B=<dosarul bibliotecii>; E2=<dosarul DEOPARTE cu exportul desfăcut>
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 16 verzi
P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
X=""; for f in $E2/conversations-*.json; do X="$X --export $f"; done
D=$B/adrian-chatgpt/2026-12-30-v04; mkdir -p $D; V=$B/adrian-chatgpt/validare.txt; test -e $V || : > $V
wc -l $V                                              # → în hub: câte rânduri avea lista înainte (0 sau 1)
$P --fel arbore $X --iesire $D --cuvinte-lasate $B/primire/cuvinte.txt --validare-veche $V
```
  `cp $D/validare.txt $V` **doar dacă trec P1–P8**. În hub: `$D/numaratori.json` (ca
  `laborator-tuf/biblioteca/adrian-chatgpt-20261230/numaratori-v04.json`) și rândul `wc -l`. Textul nu se citește, nu se urcă.
- **Predicția (scrisă înainte; un punct căzut → oprire, numerele în hub, eu fac v0.5):**
  - **P1** testele 16 / 16.
  - **P2** `export`, `export_fisiere`, `conversatii_repetate`, `noduri_copii_din_parinte` (12.395), `alegere_conversatii`,
    `motive`, `invatare` (245 / 9.087 / 51.796), `validare.mesaje` (3) și `validare.cuvinte` (63): **toate = M-89**.
  - **P3** `tipuri_bucati` = M-89, cu o singură schimbare: `parte:audio_transcription (fără text)` 1 → `parte:audio_transcription
    (gol)` 1; `(fără câmp)` lipsește; `parte:audio_transcription` = 2.241.
  - **P4** cele 4 sume din `sha256` = M-89 (`invatare_jsonl` `32c976c0197b5e2f90c4dd7fbba412512705691943dd6080e40fc5cac55c53d3`,
    `validare_jsonl` `43f23fe9e9d0a087cc43c2e732f4cc060714060688348218919f1616db978e29`, `deoparte_jsonl`
    `f097f341d0b345ee653f4dfbda7abb0cd652c902b31930e5a013e9c6c0a8d800`, `validare_txt`
    `66b0316c98be399550f53a33284a02b2d9c7b11b5fedaf5b84cff979c131e3ad`).
  - **P5** `validare.de_ce` = `{"V1_CHEIE": 3}` dacă `$V` era gol, ori `{"V2_LISTA": 3}` dacă avea deja lista din M-89 (V2 vine
    înaintea lui V1; aceleași conversații); `lista_validare` = 1.
  - **P6** suma pe motive + luate + validare = 614 = mesajele omului din conversațiile alese (ca §8c P6).
  - **P7** `P_CHEIE_fel`: suma mesajelor = **159**, suma cuvintelor = **37.652** (= `motive.P_CHEIE`); la fiecare fel
    `cu_semne_lipit` ≤ `mesaje`.
  - **P8** `versiune` = `extrage_adrian 0.4.0`; nicio altă cheie nouă în afară de `P_CHEIE_fel`.
- **După rulare:** dacă trec toate, manifestul `manifeste/adrian-chatgpt-2026-12-30.json` (numerele) și, după `P_CHEIE_fel`,
  propunerea pentru `P_CHEIE` (rămâne, ori v0.5 strânsă cu probă). „Gata” doar cu centrul (punctul 8); lărgirea alegerii e la Adrian.

### 8e. v0.5: toate conversațiile, `S_SANATATE`, sita vocii (`extrage_adrian` 0.5.0; Adrian 30 dec 06:11, nota centrului 06:11)
Scris **înainte** de orice rulare; după ce se văd cifrele nu se schimbă nimic (o schimbare = v0.6, cu motivul).

**1. Alegerea.** `--alegere toate` (doar la exportul ChatGPT): `AFARA_TITLU` rămâne (§3 (1)); conversațiile despre proiecte își
păstrează numele (`ALEASA_TITLU`, `ALEASA_CUVINTE`); toate celelalte devin `ALEASA_TOATE` (în locul lui `NEALEASA`). Fără
comutator (implicit `proiecte`), totul e ca în 0.4.0 — MĂSURAT aici: pe cele 4 exporturi inventate, `invatare`,
`DOAR-PENTRU-MASURARE`, `deoparte`, `validare.txt` și `raport.txt` ies **la octet ca la 0.4.0** (`cmp`); în `numaratori.json` doar
versiunea și cheile noi (punctul 6).

**2. Regulile pe mesaj rămân toate** (§2, aceeași ordine): `FARA_TEXT`, `P_*` (cu `P_CHEIE` neschimbată, Î84 a), `S_FAMILIE`,
`S_FIRMA`, `S_BANI`, apoi **`S_SANATATE`** (nou), `D_COD`, `D_JURNAL`, `D_LUNG`, `D_VOCE`, `D_COPIAT`, `SCURT`, `LIMBA`, `DUBLURA`.

**3. `S_SANATATE` → DEOPARTE** (păstrat pe TUF, în `deoparte/adrian.jsonl`, nefolosit; Adrian îl poate elibera). Se aplică la
**orice** rulare (și la „proiecte”: e mai strict). Vine **după** datele private și după `S_FAMILIE` / `S_FIRMA` / `S_BANI`: un mesaj
despre sănătate cu o sumă, un nume sau o adresă iese afară, nu ajunge deoparte. Căutarea, ca la §3: litere mici, fără diacritice.
- **la început de cuvânt** (`CHEI_SANATATE`, 53): boala, bolnav, medic (și medicament, medical …), pastil, diagnost, tratament,
  spital, doctor, farmaci, simptom, durere, dureri, „ma doare”, analizele, „analize de”, sange, glicemi, colesterol, diabet,
  cancer, tumor, chirurg, infarct, depresi, anxiet, psiholog, psihiatr, terapi, vaccin, covid, raceal, sanatat, alergi, dentist,
  stomatolog, cardiolog, neurolog, oftalmolog, pediatr, antibiotic, paracetamol, ibuprofen, aspirin, insulin, migren, ameteal,
  fractur, „tensiunea arteriala”, „tensiune arteriala”, ecografi, radiografi, reumat, artrit;
- **cuvinte întregi** (`CUVINTE_SANATATE`, 8; ca început de cuvânt ar prinde altceva — „bolid”, „februarie”): boli, bolii, bolile,
  bolilor, analize, febra, gripa, gripei.
- Lăsate dinadins afară (ar prinde vorbirea de lucru): „operație”, „tensiune” singur, „virus”, „injecție”, „rețetă”, „analiză”.
  Știu că „diagnostic” și „tratament” prind și vorbire tehnică („diagnosticul erorii”); le-am păstrat fiindcă centrul le-a numit
  și fiindcă greșeala merge spre DEOPARTE (nu se pierde nimic). Probă pe texte inventate: 5 prinse, 4 neprinse (testul
  `sanatatea_merge_deoparte`).

**4. Vocea „scrisă corect” (citirea centrului la vorbele lui Adrian).** Un mesaj e **dictat** dacă are o transcriere de voce cu text
(§8 (3)). El trece doar dacă, în ordine: (a) trece toate regulile de la 2–3 (altfel iese cu motivul lor: afară, ori DEOPARTE la
`S_SANATATE` / `D_*`) și nu e lipit (`D_COPIAT`); (b) `SCURT` și `LIMBA` (română); (c) **cel puțin 90 %** din cuvintele lui sunt în
lista de cuvinte (`PRAG_CUNOSCUTE`); (d) nu are semne de transcriere stricată. Cine nu trece la (b)–(d) **rămâne `D_VOCE`**
(DEOPARTE), cu felul căderii numărat în `sita_voce`. Nimic îndreptat, nimic rescris.
- **(c) cuvintele:** un „cuvânt” = bucată între spații, fără punctuația de la capete, doar litere și `-` înăuntru (cele cu cifre sau
  semne nu se numără); litere mici; `ş ţ` cu sedilă = `ș ț` cu virgulă; **diacriticele contează** („sa” ≠ „să”). Știut = în listă,
  ori cu `-` și toate bucățile în listă („într-o”, „s-a”), ori pe `CUNOSCUTE` / `--cuvinte-lasate`. Un mesaj care ar trece **fără**
  diacritice e numărat separat (`V_NECUNOSCUTE_TRECE_FARA_DIACRITICE`), dar **nu trece** — ca centrul să vadă cât se pierde din
  cauza lor și să hotărască, fără să citească nimeni.
- **(d) semnele de stricare** (`V_STRICAT`): același cuvânt de 4 ori la rând; același șir de 2–3 cuvinte de 3 ori la rând; aceeași
  literă de 5 ori la rând; un cuvânt numai din litere de peste 30 de litere; un cuvânt de 4+ litere mici fără nicio vocală
  (a e i o u y, după scoaterea diacriticelor). Cele scrise cu litere mari (GPU, HTML) nu se socotesc.
- **Lista de cuvinte** (răspunsul la „are licență? de unde vine?”): unealta **nu are** o listă, iar dicționarele cu drepturi nu se
  iau (Î4, `NU-SE-POATE.md`). O facem **pe TUF, din două rafturi „gata”** ale bibliotecii, scrise de oameni, cu licența citită:
  **Wikisource RO** (`raft/curat.jsonl`, 8.902 texte, CC BY-SA 4.0, operele în domeniul public; `GATA` §1 rândul 1) — limba scrisă,
  și **Europarl v7 RO** (`ep/texte.jsonl`, 1.238 de texte, refolosire cu sursa numită; rândul 16) — limba vorbită de azi, ținută
  în scris. Intră o formă care apare de **cel puțin 5 ori** în cele două la un loc (`PRAG_LEXICON`; greșelile de tipar rar ajung de
  5 ori). Lista e **doar o listă de cuvinte** (fără fraze, fără numere de apariții), stă pe TUF lângă date, **nu vine în hub** și nu
  intră la învățare; în hub doar `lista_sha256` și numerele. Atribuirea (cele două surse) se scrie în manifestul raftului vocii.
  Știu că Wikisource are și ortografie veche („sînt”): lista primește câteva forme în plus, deci sita e cu atât mai puțin strictă
  la ele — de știut, nu oprește.
- **Validarea vocii, proprie:** fișierele ei (`invatare/voce.jsonl`, `DOAR-PENTRU-MASURARE/voce.jsonl`) sunt separate de cele scrise,
  dar conversațiile se împart **o dată pentru amândouă** (V1–V4 ca la §4): o conversație de validare își duce la validare și
  mesajele scrise, și pe cele dictate, ca să nu se scurgă una în alta. V4 se aplică și separat vocii (de la 10 conversații cu
  mesaje dictate luate, cel puțin una la validare). Lista `validare.txt` e una singură.
- **„Gata”** pentru `adrian-chatgpt-voce`: doar după proba de 30 citită de Adrian pe TUF (nota centrului 06:11 (4)); eu nu o
  marchez.

**5. Ieșirea** (dosar nou): ca §8b, plus `invatare/voce.jsonl` și `DOAR-PENTRU-MASURARE/voce.jsonl` — `{"id","raft":
"adrian-chatgpt-voce","eticheta":"dictat de Adrian, transcris de o mașină","text"}`. În `raport.txt` (fără text) dictatele luate
apar „LUAT (DICTAT)”. **6. Cheile noi în `numaratori.json`** (doar numere; cele vechi rămân, cu același înțeles — `motive`,
`invatare`, `validare` sunt ale tuturor mesajelor, ca înainte, iar `invatare` / `validare` doar ale celor scrise): `alegere`;
`luate_pe_alegere` (luate + validare, scris + dictat, pe fel de alegere); `dictate` (mesaje, cuvinte); `motive_dictate` (aceleași
motive, doar pentru dictate; scrisele = `motive` − `motive_dictate`); `sita_voce` (TRECE, SCURT, LIMBA, V_STRICAT, V_NECUNOSCUTE,
V_NECUNOSCUTE_TRECE_FARA_DIACRITICE, OPRITA); `sita_voce_reguli` (pragul, câte forme are lista, suma ei); `invatare_voce`,
`validare_voce`; în `sha256`: `invatare_voce_jsonl`, `validare_voce_jsonl`; în `motive`: `S_SANATATE`.

**7. Comanda (Laboratorul; hub-ul la commitul cu 0.5.0; ~5 min, fără descărcare, fără citit text):**
```sh
H=<copia hub-ului, la commitul cu 0.5.0>; B=<dosarul bibliotecii>; E2=<dosarul DEOPARTE cu exportul desfăcut>
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 21 verzi
P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
# pasul 1 — lista de cuvinte, din cele două rafturi „gata” (găsite după sumă; altă sumă → oprire)
WS=<…>/wikisource-ro-20261201/raft/curat.jsonl; EP=<…>/europarl-ro-v7/ep/texte.jsonl
sha256sum $WS $EP    # = edc0bdea836e68a471ea92ee48792f1b2ab283893e2808f46e72e705fba68668 și b5546d9744988122c07ab2e8ec4155597f159e6d3ed31f58d34a05b81949a782
mkdir -p $B/liste; L=$B/liste/cuvinte-ro-v1.txt
$P --fa-lista-cuvinte --din $WS --din $EP --prag 5 --lista $L > $B/liste/cuvinte-ro-v1.numaratori.json
# pasul 2 — extragerea
X=""; for f in $E2/conversations-*.json; do X="$X --export $f"; done
D=$B/adrian-chatgpt/2026-12-30-v05; mkdir -p $D; V=$B/adrian-chatgpt/validare.txt
wc -l $V                                              # → în hub (1, lista de după M-90)
$P --fel arbore $X --iesire $D --alegere toate --lista-cuvinte $L --cuvinte-lasate $B/primire/cuvinte.txt --validare-veche $V
```
`cp $D/validare.txt $V` **doar dacă trec P1–P10**. În hub (`laborator-tuf/biblioteca/adrian-chatgpt-20261230/`):
`numaratori-v05.json`, `cuvinte-ro-v1.numaratori.json` și rândul `wc -l`. Lista, textul și raportul rămân pe TUF; nimic citit.

**8. Predicția (scrisă înainte; un punct căzut → oprire, numerele în hub, eu fac v0.6):**
- **P1** testele 21 / 21.
- **P2** lista: cele două sume = §7; `texte` 8.902 + 1.238 = 10.140 (MĂSURAT de Laborator la rafturi), `fara_text` 0; `cuvinte`
  sub 25.080.203 (= 15.510.960 + 9.569.243: bucățile cu cifre sau semne nu se numără) și peste 80 % din el; `forme_pastrate` între
  100.000 și 600.000 (SOCOTIT, o plajă largă: nu știu încă).
- **P3** `export`, `export_fisiere`, `conversatii_repetate`, `noduri_copii_din_parinte`, `tipuri_bucati`: **toate = M-90**
  (`numaratori-v04.json`).
- **P4** `alegere` = `toate`; `alegere_conversatii`: `AFARA_TITLU` 1 / 2, `ALEASA_TITLU` 1 / 9, `ALEASA_CUVINTE` 3 / 605,
  `ALEASA_TOATE` 156 / 3.123; `NEALEASA` lipsește.
- **P5** închiderea: suma `motive` + `invatare` + `validare` + `invatare_voce` + `validare_voce` (mesaje) = **3.737** (= 9 + 605 +
  3.123).
- **P6** vocea: `dictate.mesaje` ≤ **1.035** (transcrierile omului cu text, M-89); `dictate.mesaje` = suma `motive_dictate` +
  `invatare_voce.mesaje` + `validare_voce.mesaje`; suma `sita_voce` = `motive_dictate.D_VOCE` + `motive_dictate.DUBLURA` +
  `invatare_voce.mesaje` + `validare_voce.mesaje`; `sita_voce.OPRITA` = 0; `sita_voce_reguli.lista_cuvinte_forme` =
  `forme_pastrate` și `lista_cuvinte_sha256` = `lista_sha256` de la pasul 1.
- **P7** proiectele: `luate_pe_alegere.ALEASA_TITLU` + `ALEASA_CUVINTE` ≤ **248** (= 245 + 3 din M-90; acolo nu e voce, deci se
  schimbă doar prin `S_SANATATE`), iar 248 minus ele ≤ `motive.S_SANATATE.mesaje`.
- **P8** `P_CHEIE_fel`: suma mesajelor = `motive.P_CHEIE.mesaje`, a cuvintelor = `motive.P_CHEIE.cuvinte`; la fiecare fel
  `cu_semne_lipit` ≤ `mesaje`.
- **P9** `validare.de_ce.V2_LISTA` între 1 și 3 (conversația veche din listă rămâne la validare cu cele 3 mesaje de la M-90, minus
  câte ar cădea la `S_SANATATE`); `lista_validare` ≥ 1.
- **P10** `versiune` = `extrage_adrian 0.5.0`; nicio cheie nouă în afară de cele de la punctul 6.
- **De știut (nu oprește):** `lista_validare` așteptată ~10–20 (SOCOTIT: ~1 din 10 conversații cu mesaje luate); dacă motivele scot
  peste jumătate din cele 3.737 (la M-90: 59,6 % din cele 614), întreb centrul înainte de „gata” (punctul 6 din `CLAUDE.md`), ca
  la Î84; ce scoate `S_SANATATE` și cât pierde vocea din cauza diacriticelor se văd în numere și le duc centrului.
- **După rulare:** manifestele `manifeste/adrian-chatgpt-2026-12-30-v05.json` (scris) și rândul vocii în `GATA` §1c ca „pe drum,
  aștept proba lui Adrian”; propunerea mea pentru `V_NECUNOSCUTE_TRECE_FARA_DIACRITICE` și pentru `S_SANATATE` după cifre.

## 9. v0.6: exportul contului Claude (nota centrului 30 dec 08:31; structura M-91; `extrage_adrian` 0.6.0)
Structura (doar nume de câmpuri și numărători): `laborator-tuf/biblioteca/export-claude-20261230/STRUCTURA.txt` (Laborator,
30 dec 07:31; 12 arhive, sumele lor acolo). Regulile de mai jos sunt scrise **înainte** de orice rulare pe acest export.

### 9a. `conversations` — forma „listă” din §1, confirmată (fără `forma.txt`)
Lista de conversații (42) cu `uuid`, `name`, `created_at`, `chat_messages`; mesajul cu `sender` (`human` 2.944, `assistant`
4.083, alt vorbitor 0), `content` (listă de bucăți cu `type`), `attachments`, `files`: exact numele presupuse în §1. Ce era
nou față de §1 și cum se tratează (0.6.0; 24 de teste, doar pe exportul inventat `tests/proba/export-lista-v06.json`):
1. **La om sunt și alte bucăți decât textul:** `image` 569, `document` 199, `injected_prompt_block` 120 (câmpurile `prompt`,
   `injection_source`: text pus de program în rolul omului, nu tastat), `tool_result` 46. **Nu se ia niciuna** (se ia doar
   `type = text`, câmpul `text`, ca până acum); 0.6.0 le numără separat, `om:<tip>`, ca la „arbore”.
2. **`hidden_in_chat`** (adevărat / fals la 1.073 de bucăți; structura nu spune ale cui și de ce tip): **o bucată de text a
   omului cu `hidden_in_chat` = adevărat nu se ia** (nu e ce a văzut și a tastat el în fereastră) și se numără
   `om:text (ascuns)`. Mai strict: la îndoială, afară.
3. **Motivul nou `D_SISTEM` (DEOPARTE),** pentru toate formele: textul are, **oriunde**, un semn pus de program în rolul omului
   (`SEMNE_SISTEM` din `src/lib.rs`: `<system-reminder`, `<task-notification`, `<local-command-`, `<command-name>`,
   `[SCHEDULED TASK`, `[Request interrupted`, `[Image #`, rezumatul de continuare „This session is being continued…” ș.a.,
   16 semne). Tot mesajul merge DEOPARTE (nu tai bucata). Locul: după `S_SANATATE`, înainte de `D_COD` (datele private câștigă).
   Aici structura arată doar începutul textelor omului (2.505 fără etichetă, 392 goale, 1 care începe cu „[Cau”); semnele din
   interior se numără abia la rulare.
4. **Ce nu se ia niciodată:** `summary` (rezumatul conversației, scris de program), `thinking` / `tool_use` / `tool_result` ale
   asistentului, `attachments[].extracted_content` (156: conținut lipit sau atașat — doar numărat), `files` (2.264, doar numărate).
   Titlul (`name`) doar la alegere (§3).
5. **Ramurile** (`parent_message_uuid`): lista are toate mesajele, și cele dintr-o ramură părăsită (mesaj editat, răspuns
   refăcut). Fiecare variantă a unui mesaj al lui e tot textul lui; cele identice cad la `DUBLURA`; cele aproape identice rămân
   amândouă (nu aleg eu „varianta bună”). Se vede în numere doar dacă Adrian a editat mult.
6. **Alegerea:** implicit **doar proiectele** (§3), cum a cerut centrul; `--alegere toate` doar după o notă nouă a centrului cu
   „da”-ul lui Adrian.
   **v0.7: „da”-ul a venit** (Adrian 30 dec 08:57, nota centrului 08:58) → `--alegere toate` (§9f).

### 9b. Comanda pentru Laborator (~3 min, fără descărcare, fără citit text; hub ≥ commitul cu 0.6.0)
**Înlocuită de §9f (v0.7). Nu se mai rulează.**
```sh
H=<hub>; B=<dosarul bibliotecii>; E3=<exportul Claude desfăcut, DEOPARTE>; P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 24 verzi (6+10+5+3)
mkdir -p $B/adrian-claude; V=$B/adrian-claude/validare.txt; touch $V; wc -l $V; D=$B/adrian-claude/2026-12-30-v06
$P --export $E3/conversations-000/conversations.json --iesire $D --validare-veche $V [--cuvinte-lasate $B/primire/cuvinte.txt, dacă există]
```
În hub (`laborator-tuf/biblioteca/export-claude-20261230/`) doar `numaratori-v06.json` și rândul `wc -l`; `cp $D/validare.txt $V`
**doar dacă trec C1–C8**. Textul, raportul și `deoparte/` rămân pe TUF, necitite. Memoria: fișierul are 117.779.788 de octeți
(MĂSURAT de Laborator); desfăcut ~0,6–1,2 GB (SOCOTIT, ca în §5).

### 9c. Predicția (scrisă înainte; un punct căzut → oprire, numerele în hub, eu fac v0.7)
**Înlocuită de §9g (v0.7), odată cu comanda.**
- **C1** testele 24 / 24.
- **C2** `export`: `conversatii` 42, `mesaje` 7.027, `mesaje_om` 2.944, `mesaje_asistent` 4.083, `mesaje_alt_vorbitor` 0;
  `atasari` 2.420 (= 156 `attachments` + 2.264 `files`, SOCOTIT din structură); `export_fisiere` 1; `conversatii_repetate` 0.
- **C3** `tipuri_bucati`, cheile fără `om:` = structura la bucată: `document` 199, `image` 569, `injected_prompt_block` 120,
  `text` 7.956, `thinking` 12.002, `tool_result` 22.230, `tool_use` 22.252 (nicio altă cheie). Cele `om:`: `om:text` 2.898,
  `om:image` 569, `om:document` 199, `om:injected_prompt_block` 120, `om:tool_result` 46; `om:text (ascuns)` între 0 și 2.898
  (nu știu; doar se numără).
- **C4** `alegere` = `proiecte`; suma `alegere_conversatii` = 42 conversații și 2.944 de mesaje ale omului.
- **C5** închiderea: suma `motive` + `invatare` + `validare` (mesaje) = mesajele omului din conversațiile alese (`ALEASA_TITLU` +
  `ALEASA_CUVINTE`); `dictate.mesaje` 0 și toată vocea 0 (forma „listă” n-are transcrieri).
- **C6** `FARA_TEXT` ≥ mesajele omului din cele alese minus bucățile `om:text` nevide din ele (nu se vede în numere; verificarea
  grosieră: `FARA_TEXT` ≥ 0 și ≤ mesajele alese). `D_SISTEM` ≤ 10 % din mesajele alese; **peste → oprire** (ar însemna că și aici
  rolul omului are mult text pus de program, iar regula trebuie văzută din nou).
- **C7** `validare.de_ce.V2_LISTA` 0 (lista nouă e goală); `lista_validare` ≥ 1 dacă sunt ≥ 10 conversații cu mesaje luate.
- **C8** `versiune` = `extrage_adrian 0.6.0`; față de 0.5.0, cheile noi sunt doar `om:*` în `tipuri_bucati` și `D_SISTEM` în
  `motive` / `motive_dictate` (MĂSURAT pe exporturile inventate: toate celelalte fișiere de ieșire la octet la fel).
- **De știut (nu oprește):** dacă motivele scot peste jumătate din mesajele alese, întreb centrul înainte de „gata” (ca la Î84);
  „gata” doar după proba de 30 citită de Adrian pe TUF (ca la ChatGPT). Manifestul: `manifeste/adrian-claude-2026-12-30.json`.

### 9d. `claude_code_cloud` — regula scrisă înainte; **până la numărătorile de mai jos și Î86, de aici nu se ia nimic**
Ce arată structura (MĂSURAT de Laborator): **3.703** de sesiuni, din care **3.701** pornite de o sarcină programată (sesiunea e în
`routine_runs.json`); intrările de tip text ale omului din `session_transcripts.json` (fără subagenți) sunt **3.283**, **toate** în
sesiuni de rutină (2.567 sunt chiar promptul unei rutine) — rândul „rămase: 0”. Deci din `session_transcripts` nu rămâne nimic nici
înainte de regulile pe text. Neclare: (i) unde sunt cele 2 sesiuni care nu sunt rutine și ce au; (ii) `channel_session_transcripts`
(56 + 3 sesiuni, 92 de texte ale omului: 29 `<task-notification>`, 24 `[Image`, 5 `<local-command-stdout>`, 2 `[Request
interrupted`, 32 fără etichetă) — „rămase: 0” pare socotit doar pe `session_transcripts` (3.283 = 657 + 708 + 774 + 887 + 257);
(iii) **`channels/messages.json`**: 2.538 de mesaje, din care **270 au autor un cont de om** (`author_account_uuid`), 2.222 un
agent, 1.592 au `notice` (anunț de sistem), 932 au `text` — acolo pare să stea ce tastează Adrian într-un canal (Î86).
**Regula (CC1–CC5), aceeași pentru orice rulare viitoare:**
- **CC1 — afară întregi:** `routines.json` (promptul sarcinilor programate), `routine_runs.json`, `agents.json` (instrucțiuni),
  `channel_memory_files.json` (memoria scrisă de model), `project_files.json` (doar căi), `channels.json`, `memberships.json`.
- **CC2 — sesiunile:** o sesiune al cărei `session_id` e în `routine_runs.json` → afară toată (numărată). O intrare cu
  `parent_tool_use_id` (subagent) → afară. Din rest: doar `role = user`, bucata `type = text`, câmpul `text`; `tool_result`,
  `image`, `file`, `tool_use` niciodată. `continues_previous_block` / `_item` = adevărat: bucata se lipește de cea dinainte doar
  dacă amândouă sunt text ale omului; altfel afară.
- **CC3 — textul:** cu un semn din `SEMNE_SISTEM` oriunde → `D_SISTEM` (DEOPARTE); identic (după tăierea albului, SHA-256) cu
  promptul unei rutine → afară (`RUTINA`); apoi regulile §2 (datele private întâi); `D_COPIAT` față de textele asistentului din
  aceeași sesiune.
- **CC4 — `channels/messages.json`, doar dacă Î86 = da:** doar mesajele cu `author_account_uuid` = contul cu rolul `owner` din
  `memberships.json`, cu `author_agent_id`, `author_routine_id`, `relayed_from_routine_id` și `notice` goale și cu `text`; atașările
  niciodată; apoi CC3; `D_COPIAT` față de mesajele agenților din același canal, scrise înainte. Unitatea validării = firul
  (`thread_root_message_id`), cum e conversația la §4; alegerea (§3) pe numele canalului.
- **CC5:** nicio rulare până nu sunt (1) numărătorile N1–N5 în hub, (2) răspunsul la Î86, (3) `extrage_adrian` 0.7.0 cu forma
  aceasta și teste pe date inventate, (4) predicția scrisă înainte. La îndoială, DEOPARTE.
**Numărătorile cerute Laboratorului (doar numere, niciun text, niciun titlu):**
- **N1** cele 2 sesiuni care nu sunt rutine: în ce fișier(e), câte intrări; intrările omului pe tip; textele omului după eticheta
  de început (ca în STRUCTURA) **și** câte au oriunde un semn din `SEMNE_SISTEM`; câte au `parent_tool_use_id`; câte au
  `continues_previous_block` sau `_item` = adevărat.
- **N2** `channel_session_transcripts` (004 + 005): sesiuni distincte; câte sunt în `routine_runs.json`; pentru celelalte, ca la N1.
- **N3** `channels/messages.json`: tabelul autor (cont / agent / niciunul) × `notice` (are / nu) × `text` (are / gol / lipsă);
  valorile `body_format` și `in_timeline`, cu numărători; la mesajele cu autor cont: câte au contul = `owner` din
  `memberships.json`, câte au atașări, `edited_at`, `in_reply_to_message_id`, câte au oriunde un semn din `SEMNE_SISTEM`, și
  cuvintele lor (despărțite de spații), în total.
- **N4** câte mesaje cu autor cont din N3 au textul (după tăierea albului) identic, după SHA-256, cu un text al omului din
  `channel_session_transcripts` sau `session_transcripts` (același text în două locuri?).
- **N5** `feedback-000`: lungimea listei `.feedback` (în structură nu apare niciun element: aștept 0).

### 9e. Celelalte arhive (după structură; **implicit nu se iau**, cum a cerut centrul)
- **`memories`** (58 de fișiere: cale, conținut, data): notele de memorie ale asistentului despre Adrian și lucrul lui — scrise
  de model (PRESUPUS, după forma lor) și cu date personale → nu.
- **`reflections`**: `time_spent` (104 zile: secunde de folosire) și `recap_chats` (5 id-uri de conversații) — doar date de
  folosire → nu.
- **`feedback`** (fișierul dinăuntru e tot `reflections/<cont>.json`): o „reflecție” a perioadei (titlu, subiecte cu procente,
  statistici, „despre timpul tău”, „de gândit”) — scrisă de program / model → nu; lista `feedback` n-are niciun element (N5).
- **`frames`** (`artifacts.json`, 53: titlu, descriere, adresă, numărători de vizite, felul: 35 documente, 5 prezentări, 12 cod,
  1 design): lista artefactelor, **nu** conținutul lor; titlurile și descrierile le pune de obicei modelul → nu.
- **`light_metadata`** (`users.json`: e-mail și nume; `login_history.json`: 33 de autentificări cu adresa IP, țara, navigatorul;
  `billing.json`): date de cont și personale → **niciodată**, nici în hub, nici în bibliotecă; propun ca arhiva să rămână
  nedesfăcută mai departe.

### 9f. v0.7: comanda pentru Laborator — `conversations` cu **alegerea „toate”** (Adrian 08:57; ~3 min, fără descărcare, fără citit text)
Aceleași reguli ca la exportul ChatGPT (§8e): alegerea „toate” (`AFARA_TITLU` rămâne, cele despre proiecte își păstrează numele,
restul `ALEASA_TOATE`); toate regulile pe mesaj, în ordinea §2 + `S_SANATATE` (§8e (3)) + `D_SISTEM` (§9a (3)), cu **aceeași listă**
`--cuvinte-lasate` ca la ChatGPT; lista de cuvinte a sitei vocii dată la fel (aici nu e voce: forma „listă” n-are transcrieri, deci
nu schimbă nimic, dar regulile și numerele stau ca la ChatGPT). Hub-ul la commitul cu rețeta v0.7 (sau mai nou).
```sh
H=<hub>; B=<dosarul bibliotecii>; E3=<exportul Claude desfăcut, DEOPARTE>; P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 25 verzi (6+10+5+4)
L=$B/liste/cuvinte-ro-v1.txt; sha256sum $L     # = 65be39c6b5c894dd4979812b804fcc19b366d6d71f103762c9630cc151a3dc54 (M-92); altă sumă → oprire
K=$B/primire/cuvinte.txt; sha256sum $K 2>/dev/null || echo "fara $K"   # aceeași listă ca la rularea ChatGPT v0.5; rândul → în hub
mkdir -p $B/adrian-claude; V=$B/adrian-claude/validare.txt; touch $V; wc -l $V    # → în hub (aștept 0: listă nouă)
D=$B/adrian-claude/2026-12-30-v07      # dosar nou; dacă există, oprire
$P --export $E3/conversations-000/conversations.json --iesire $D --alegere toate --lista-cuvinte $L --cuvinte-lasate $K --validare-veche $V
```
În hub (`laborator-tuf/biblioteca/export-claude-20261230/`) doar `numaratori-v07.json` și cele trei rânduri (`sha256sum $L`, `$K`,
`wc -l $V`); `cp $D/validare.txt $V` **doar dacă trec C1–C9**. Textul, raportul și `deoparte/` rămân pe TUF, necitite. Ieșirea
`2026-12-30-v06`, dacă a fost făcută între timp, rămâne nefolosită (nu se șterge).

### 9g. Predicția v0.7 (scrisă înainte; un punct căzut → oprire, numerele în hub, eu fac v0.8)
Ce știu din structură (M-91, MĂSURAT de Laborator): 42 de conversații, 2.944 de mesaje ale omului, 2.898 de bucăți `om:text`
(2.505 fără etichetă la început, 392 goale, 1 care începe cu „[Cau”). Titlurile nu le știe nimeni din hub, deci câte cad la
`AFARA_TITLU` nu se poate spune dinainte; îl notez cu **A** (mesajele omului din conversațiile `AFARA_TITLU`).
- **C1** testele 25 / 25.
- **C2** `export`: `conversatii` 42, `mesaje` 7.027, `mesaje_om` 2.944, `mesaje_asistent` 4.083, `mesaje_alt_vorbitor` 0;
  `atasari` 2.420 (SOCOTIT: 156 + 2.264). Cheile `export_fisiere`, `conversatii_repetate`, `noduri_copii_din_parinte` **nu apar**
  (le scrie doar forma „arbore”; MĂSURAT pe exportul inventat — §9c C2 le aștepta greșit, încă un motiv că se înlocuiește).
- **C3** `tipuri_bucati` ca la §9c C3 (fără `om:`: `document` 199, `image` 569, `injected_prompt_block` 120, `text` 7.956,
  `thinking` 12.002, `tool_result` 22.230, `tool_use` 22.252; cu `om:`: `om:text` 2.898, `om:image` 569, `om:document` 199,
  `om:injected_prompt_block` 120, `om:tool_result` 46, iar `om:text (ascuns)` între 0 și 2.898 — cele ascunse sunt numărate **și**
  în `om:text`, MĂSURAT pe exportul inventat: 5 și 1); nicio altă cheie.
- **C4** `alegere` = `toate`; în `alegere_conversatii` doar cheile `AFARA_TITLU`, `ALEASA_TITLU`, `ALEASA_CUVINTE`, `ALEASA_TOATE`
  (oricare poate lipsi; **`NEALEASA` nu apare**); suma lor = 42 de conversații și 2.944 de mesaje ale omului.
- **C5** închiderea: suma `motive` + `invatare` + `validare` (mesaje) = **2.944 − A**; suma `luate_pe_alegere` = `invatare` +
  `validare` (mesaje); `dictate.mesaje` 0, `motive_dictate` toate 0, `sita_voce` toate 0, `invatare_voce` și `validare_voce` 0.
- **C6** luate (`invatare` + `validare`, mesaje) ≤ **2.506** (bucățile `om:text` nevide, 2.505 + 1; un mesaj luat are cel puțin una);
  `FARA_TEXT` ≥ **438 − A** (= 2.944 − 2.506, SOCOTIT; bucățile ascunse doar îl măresc).
- **C7** `D_SISTEM` ≤ 10 % din cele 2.944 − A; **peste → oprire** (ca la §9c C6).
- **C8** `validare.de_ce.V2_LISTA` 0 (lista e nouă, `wc -l` 0); `lista_validare` ≥ 1 dacă sunt ≥ 10 conversații cu mesaje luate.
- **C9** `versiune` = `extrage_adrian 0.6.0`; `sita_voce_reguli.lista_cuvinte_sha256` = suma lui `$L` de mai sus și
  `lista_cuvinte_forme` = **113.402** (M-92); `motive` are și `S_SANATATE`, și `D_SISTEM`; nicio cheie în plus față de
  `numaratori-v05.json` al ChatGPT, în afară de cheile `om:*` din `tipuri_bucati` și `D_SISTEM` (MĂSURAT pe exportul inventat:
  față de ea lipsesc doar cele trei chei ale formei „arbore” de la C2).
- **De știut (nu oprește):** dacă motivele scot peste jumătate din cele 2.944 − A, întreb centrul înainte de „gata” (punctul 6 din
  `CLAUDE.md`, ca la Î84); ce scot `S_SANATATE`, `S_FAMILIE`, `S_FIRMA`, `S_BANI` se vede în numere (acum intră și conversațiile din
  afara proiectelor, unde sunt cele mai multe) și le duc centrului. **„Gata”** doar după proba de 30 citită de Adrian pe TUF, ca la
  ChatGPT. Manifestul: `manifeste/adrian-claude-2026-12-30-v07.json`; rândul în `GATA` §1c, familia „datele noastre”.
- **Canalele** (`channels/messages.json`, Î86 = a): separat, după N1–N5, cu `extrage_adrian` 0.7.0 și predicția lor scrisă înainte;
  ieșirea `adrian-claude-canale`, validarea pe fir, aceeași alegere „toate”. Nimic din cloud până atunci.

## 10. v0.8: `D_FORMAT`, vocea oprită, canalele (`extrage_adrian` 0.7.0; notele centrului 30 dec 11:31, 11:59, 12:00)
Scris **înainte** de orice rulare cu 0.7.0 și înainte de numărătorile Laboratorului de la M-94 (2); după ce se văd cifrele nu se
schimbă nimic (o schimbare = v0.9, cu motivul). Unealta: hub `d38f1cd50` sau mai nou.

### 10a. `D_FORMAT` (DEOPARTE): semnele de formatare de mașină
De ce: Adrian lipește uneori în mesajul lui răspunsul altei sesiuni (un raport, un studiu, „a doua părere”) — text scris de un
model, cu rol de om, venit din altă conversație: `D_COPIAT` nu-l prinde, iar sub 400 de cuvinte nici `D_LUNG` (nota centrului
11:31). Un mesaj cu **oricare** semn de mai jos merge `D_FORMAT` (păstrat pe TUF, în `deoparte/adrian.jsonl`, nefolosit):
| semn | ce caută (pe rând; pragul) |
|---|---|
| `F_INGROSARE` | pe un rând, `**` lipit de un cuvânt și apoi încă un `**` lipit de un cuvânt (`**așa**`); `2**3` sau `** x **` nu |
| `F_LISTA` | **cel puțin 3** rânduri care încep (după spații) cu `- `, `* `, `• `, `– ` ori cu 1–3 cifre urmate de `. ` sau `) ` |
| `F_TITLU` | un rând care începe cu 1–6 `#` și un spațiu (`## Starea`); `#kronos` nu |
| `F_TABEL` | un rând care, fără albul de la capete, începe cu `|` și are cel puțin 3 bare |
| `F_COD_SCURT` | **cel puțin 2** bucăți de cod în rând (o pereche de apostrofuri întoarse pe același rând = o bucată) |
| `F_RAPORT` | vorbele rapoartelor sesiunilor, scrise exact așa: `MĂSURAT`, `SOCOTIT`, `SCRIS DE SURSĂ`, `PREDARE →`, `Aștept centrul` (și cu `ş`), `Raportat centrului` |
| `F_SAGEATA` | **cel puțin 2** săgeți `→` / `⇒` (tastatura nu le are; le scriu modelele) |
- **Locul în ordine:** după `FARA_TEXT`, `P_*`, `S_*`, `D_SISTEM`, `D_COD`, `D_JURNAL`, `D_LUNG`, `D_VOCE`, `D_COPIAT`, `SCURT`, `LIMBA`
  și **înainte** de `DUBLURA`. Deci regula **doar scoate**: un mesaj care fără ea ar fi căzut la alt motiv cade la același motiv;
  doar unul care altfel s-ar fi luat merge `D_FORMAT` (și dublurile lui, care altfel ar fi fost `DUBLURA`). Validarea nu poate
  crește (lista veche rămâne, V3 doar scade), deci nimic nu trece din validare la învățare. MĂSURAT pe exporturile inventate:
  cu `--fara-format` (doar pentru comparații) ieșirile sunt la octet ca la 0.6.0; testul `d_format_doar_scoate_mesaje`.
- **De ce aceste praguri, alese fără cifre:** centrul a scris semnele (îngroșarea, ≥ 3 rânduri de listă, titlul cu diez, tabelul)
  și „eventual începuturi tipice de raport”; am adăugat bucățile de cod, vorbele rapoartelor din hub și săgețile, pe care Adrian
  nu le tastează. Greșeala merge spre DEOPARTE (nu se pierde nimic; Adrian poate elibera un semn). Probat pe 10 texte inventate
  obișnuite (o listă de 2 rânduri, `5**2`, o săgeată, o bucată de cod, `#kronos`, „măsurat” cu litere mici …): niciunul prins.
- **Numerele noi** (`numaratori.json`): `motive.D_FORMAT`; `D_FORMAT_semne` (pe fiecare semn, mesajele `D_FORMAT` care îl au și
  cuvintele lor; un mesaj poate avea mai multe semne) — sunt chiar numerele cerute la M-94 (2), pe ieșire; `D_FORMAT_reguli`
  (pragurile). Cu `--iesire-veche <dosar>`: `fata_de_iesirea_veche` — fiecare mesaj scris luat acum e căutat după id în
  `invatare/adrian.jsonl` și `DOAR-PENTRU-MASURARE/adrian.jsonl` ale rulării vechi, cu SHA-256 al textului: `la_fel`, `mutate`
  (alt fișier), `schimbate` (alt text), `noi` (lipsă în vechi), `scoase` (cele vechi negăsite acum). Fără niciun text.
- **Vocea:** fără `--lista-cuvinte` toate mesajele dictate rămân `D_VOCE` (`sita_voce.OPRITA`); codul sitei rămâne, nefolosit.

### 10b. Comenzile pentru Laborator: ChatGPT și Claude din nou (~5 min, fără descărcare, fără citit text)
```sh
H=<hub ≥ d38f1cd50>; B=<dosarul bibliotecii>; E2=<exportul ChatGPT desfăcut>; E3=<exportul Claude desfăcut>
P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 28 verzi (6+10+5+4+3)
K=$B/primire/cuvinte.txt; KL=""; [ -f $K ] && { sha256sum $K; KL="--cuvinte-lasate $K"; } || echo "fara $K"   # ca la v0.5 / v0.7: „fara”
# (1) ChatGPT
X=""; for f in $E2/conversations-*.json; do X="$X --export $f"; done
V=$B/adrian-chatgpt/validare.txt; wc -l $V; sha256sum $V          # lista de după v0.5 (9 conversații)
D=$B/adrian-chatgpt/2026-12-30-v08                                 # dosar nou; dacă există, oprire
$P --fel arbore $X --iesire $D --alegere toate $KL --validare-veche $V --iesire-veche $B/adrian-chatgpt/2026-12-30-v05
# (2) Claude
V3=$B/adrian-claude/validare.txt; wc -l $V3; sha256sum $V3          # lista de după v0.7 (1 conversație)
D3=$B/adrian-claude/2026-12-30-v08
$P --export $E3/conversations-000/conversations.json --iesire $D3 --alegere toate $KL --validare-veche $V3 --iesire-veche $B/adrian-claude/2026-12-30-v07
```
În hub: `numaratori-v08.json` al fiecăreia (lângă `-v05` / `-v07`, în dosarele lor din `laborator-tuf/biblioteca/`) și rândurile
`sha256sum` / `wc -l`. `cp $D/validare.txt $V` și `cp $D3/validare.txt $V3` **doar dacă trec R1–R8, respectiv Q1–Q7**. Ieșirile
v0.5 și v0.7 rămân pe TUF, nefolosite (nu se șterg). **Fără nicio probă nouă** pentru ChatGPT (Adrian 12:00: proba scrisului a
trecut); proba Claude (`proba-claude-30.txt`, M-94 (1)) se face din ieșirea **v0.8** dacă nu e făcută încă, altfel rămâne cea din
v0.7 (v0.8 doar scoate mesaje din ea).

**Predicția ChatGPT (R1–R8; față de `numaratori-v05.json`, sha `a8859f73…01adc`; un punct căzut → oprire, numerele în hub, v0.9):**
- **R1** testele 28 / 28; `versiune` = `extrage_adrian 0.7.0`; `$K` tot „fara” (altfel oprire: `P_NUME` s-ar schimba).
- **R2** `export`, `export_fisiere`, `conversatii_repetate`, `noduri_copii_din_parinte`, `tipuri_bucati`, `alegere_conversatii`,
  `P_CHEIE_fel`, `dictate` (1.035 / 16.195): toate = v0.5.
- **R3** `motive`: **fiecare** cheie = v0.5, în afară de trei: `D_VOCE` = **909** (= 608 + 301: cele 301 care treceau sita rămân
  acum deoparte; SOCOTIT: 1.035 − 126 căzute înainte la `P_*` / `S_*`), `D_FORMAT` = F (nou, oricât), `DUBLURA` ≤ 5.
  `motive_dictate` = v0.5 la `P_*` / `S_*` (126), `D_VOCE` 909, restul 0; `sita_voce.OPRITA` = 909, celelalte 0;
  `invatare_voce` și `validare_voce` 0.
- **R4** închiderea: suma `motive` + `invatare` + `validare` (mesaje) = **3.737**; `invatare` + `validare` + `D_FORMAT` +
  `DUBLURA` (mesaje) = **1.048** (= 1.031 + 12 + 5).
- **R5** `fata_de_iesirea_veche`: `vechi_invatare` 1.031, `vechi_validare` 12, **`noi` 0, `mutate` 0, `schimbate` 0**,
  `la_fel` = `invatare` + `validare`, `scoase` = 1.043 − `la_fel`. (Acesta e „doar scoate” al lui Adrian, 12:00.) Două feluri
  în care ar putea ieși altfel, amândouă rare și amândouă **oprire**: un mesaj scris identic cu unul dictat luat la v0.5 (acolo
  `DUBLURA`, acum luat: `noi` > 0), ori `D_FORMAT` care scoate toate cele 12 de la validare (V4 ar muta o conversație: `mutate` > 0).
- **R6** `validare.de_ce` doar `V2_LISTA` (toate cele 9 conversații sunt acum în listă), ≤ 12; `lista_validare` = 9.
- **R7** `luate_pe_alegere`: fiecare ≤ v0.5 la scris (`ALEASA_CUVINTE` ≤ 243, `ALEASA_TITLU` ≤ 3, `ALEASA_TOATE` ≤ 1.098 − ce era
  voce); suma = `invatare` + `validare` (mesaje).
- **R8** `D_FORMAT_semne`: fiecare semn ≤ `D_FORMAT.mesaje`; suma lor ≥ `D_FORMAT.mesaje` (fiecare mesaj are cel puțin un semn).
- **De știut (nu oprește):** dacă `D_FORMAT` scoate peste 10 % din cele 1.043 (peste 104 mesaje), spun centrului înainte de
  „gata” ce semne le-au prins (din `D_FORMAT_semne`), ca să hotărască dacă un semn prinde vorbirea lui Adrian. Altfel, după R1–R8,
  `adrian-chatgpt` (scris) e **„gata”**, cum a hotărât Adrian la 12:00 (manifestul `adrian-chatgpt-2026-12-30-v08`).

**Predicția Claude (Q1–Q7; față de `numaratori-v07.json`, sha `a6027190…a9c4a`):**
- **Q1** ca R1. **Q2** `export`, `tipuri_bucati`, `alegere_conversatii`, `P_CHEIE_fel`: = v0.7; `dictate` 0.
- **Q3** `motive`: fiecare = v0.7, în afară de `D_FORMAT` (nou) și `DUBLURA` ≤ 3; `D_SISTEM` 0, `D_VOCE` 0.
- **Q4** închiderea: suma `motive` + `invatare` + `validare` = **2.908**; `invatare` + `validare` + `D_FORMAT` + `DUBLURA` = **1.501**
  (= 1.325 + 173 + 3).
- **Q5** `fata_de_iesirea_veche`: `vechi_invatare` 1.325, `vechi_validare` 173, `noi` 0, `mutate` 0, `schimbate` 0.
- **Q6** `validare.de_ce` doar `V2_LISTA`, ≤ 173; `lista_validare` = 1. **Q7** ca R8; `sita_voce_reguli.lista_cuvinte_forme` 0.
- **De știut:** pragul de 10 % ca la ChatGPT (150 de mesaje). „Gata” pentru `adrian-claude` doar după proba lui Adrian (M-94 (1)).

### 10c. Canalele (`channels/messages.json`; Î86 = a, regula CC4 din §9d; `--fel canale`)
Ce ia unealta (0.7.0, `citeste_canale`): o „conversație” = un **fir** (`thread_root_message_id`), cu titlul = numele canalului
(`channels.json`, `content.name`), pentru alegerea §3 cu „toate”; mesajele firului în ordinea `created_at`. La om **doar** mesajele
cu `author_account_uuid` = contul cu rolul `owner` din `memberships.json`; nu ajung la om, numărate în `canale.excluse` (primul
câștigă): `C_ALT_CONT` (alt cont), `C_AGENT` (are și `author_agent_id` / `author_routine_id` / `relayed_from_routine_id`),
`C_NOTICE`, `C_ATASARI` (are atașări: textul poate vorbi despre ele; mai strict decât „atașările nu se iau”), `C_FARA_TEXT`,
`C_RUTINA` (textul, fără albul de la capete, identic după SHA-256 cu `prompt`-ul unei rutine din `routines.json` — dat mereu).
La asistent (doar pentru `D_COPIAT`): mesajele agenților cu text. Apoi **toate** regulile pe mesaj, ca la celelalte exporturi
(datele private întâi, `S_*`, `D_SISTEM`, …, `D_FORMAT`); `D_COPIAT` față de **toate** mesajele agenților scrise înainte (mai strict
decât „același canal”). Validarea pe fire (V1–V4), listă proprie. Ieșirea: `adrian-claude-canale`.

**Răspunsul pentru centru (11:31: câte mesaje are contul `owner` cu text), după tabelul N3 întreg:** **256** (MĂSURAT de Laborator:
`autor cont | fara notice | text are` = 256; toate cele 270 cu autor cont sunt ale contului `owner`, 14 fără text); dintre cele 270,
**30 au atașări** (`C_ATASARI`, nu se iau); cuvintele celor 256: **15.069**. Deci la om ajung cel mult 256 − cele cu atașări și text.
N4: 10 din cele 256 au textul identic cu un text al omului din `session_transcripts` — dacă sunt prompturi de rutine, `C_RUTINA` le
scoate; ce rămâne din cele 10 se vede în numere (mai jos).

### 10d. Comanda pentru canale și predicția (C1c–C8c; ~1 min)
```sh
C=$E3/claude_code_cloud-000/claude_code_cloud; sha256sum $C/channels/messages.json $C/channels/channels.json $C/channels/memberships.json $C/routines.json
mkdir -p $B/adrian-claude-canale; V4=$B/adrian-claude-canale/validare.txt; touch $V4; wc -l $V4     # aștept 0
D4=$B/adrian-claude-canale/2026-12-30-v08
$P --fel canale --export $C/channels/messages.json --canale $C/channels/channels.json --membri $C/channels/memberships.json \
   --rutine $C/routines.json --iesire $D4 --alegere toate $KL --validare-veche $V4
```
În hub (`laborator-tuf/biblioteca/export-claude-20261230/`): `numaratori-canale-v08.json` și rândurile; `cp $D4/validare.txt $V4`
doar dacă trec C1c–C8c. Textul, raportul și `deoparte/` rămân pe TUF, necitite.
- **C1c** ca R1. **C2c** `canale`: `canale` 3, `conturi_owner` 1, `mesaje` 2.538, `cu_cont` 270, `cu_agent` 2.222, `fara_autor` 46,
  `rutine` 773 (MĂSURAT în STRUCTURA / N3); `export.mesaje` 2.538, `export.conversatii` = `canale.fire` (între 3 și 2.538).
- **C3c** `canale.excluse`: `C_ALT_CONT` 0, `C_AGENT` 0, `C_NOTICE` 0, **`C_ATASARI` 30**; `C_FARA_TEXT` ≤ 14; `C_RUTINA` ≤ 256;
  `export.mesaje_om` + suma `excluse` = 270.
- **C4c** `export.mesaje_om` + `C_RUTINA` ≤ **256** (cele cu text, minus cele cu atașări și text), iar
  `export.mesaje_om` + `C_FARA_TEXT` + `C_RUTINA` = **240** (= 270 − 30).
- **C5c** închiderea: suma `motive` + `invatare` + `validare` = mesajele omului din firele alese (`mesaje_om` minus `AFARA_TITLU`);
  suma `alegere_conversatii` = `canale.fire` fire și `mesaje_om` mesaje; `alegere` = `toate`; `NEALEASA` nu apare.
- **C6c** `D_SISTEM` 0 (N3: niciun semn de sistem la mesajele contului); `D_VOCE` 0; `dictate` 0.
- **C7c** cuvintele luate (`invatare` + `validare`) ≤ **15.069**; `canale.cuvinte_owner` = 15.069 (aceeași numărătoare ca N3; dacă
  diferă puțin, nu oprește, explic eu de ce).
- **C8c** `validare.de_ce.V2_LISTA` 0; `lista_validare` ≥ 1 dacă sunt ≥ 10 fire cu mesaje luate; R8 la `D_FORMAT_semne`.
- **De știut (nu oprește):** dacă motivele scot peste jumătate din `mesaje_om`, întreb centrul înainte de „gata”; dacă `C_RUTINA`
  < 10, spun centrului câte din cele 10 de la N4 au rămas (pot fi texte ale lui Adrian pornite ca sesiune, ori prompturi lipite).
  Un mesaj din canal identic cu unul din exportul `conversations` nu e prins aici (alt export): dublurile între rafturi le
  prinde filtrul lui Kronos / `aduna_set`. „Gata” pentru `adrian-claude-canale`: doar după o probă de 30 citită de Adrian pe TUF
  (ca la Claude), cerută de centru.
