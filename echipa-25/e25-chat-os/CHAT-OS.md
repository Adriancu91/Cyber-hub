# CHAT-OS — diff-uri pentru chatul cu Kronos din OS (e25-chat-os, 28 dec 2026)

Diff-urile sunt față de OS `main` `e34476c` și se aplică **în ordinea numerelor** (fiecare peste cel dinainte), toate în
`user/src/bin/kronos.rs`. Eu nu scriu în depozitul OS-ului: OS-ul le aplică după „sigur” de la `e25-revizie-os`.
**Față de diff-ul reviziei** (`e25-revizie-os/reparatii-5/C215/reparatie.diff`): acela se aplică pe `e34476c` curat, dar **nu** peste
diff-urile de aici (verificat cu `git apply --check`: pică). Diff-urile 04, 05 și 06 fac aceleași reparații (C215-2, C215-3,
C215-1) peste 01–03, iar 07 face C215-4, cu cod scris separat. Deci: **ori lanțul de aici (01–07), ori diff-ul reviziei, nu amândouă.**
Tot ce e aici e **SIMULARE pe procesor** (un disc în memorie) + construirea programului; nimic rulat în OS, în QEMU sau pe placă.

| Diff | Ce face | Testul (ieșirea în `DOVADA.txt`) | Starea |
|---|---|---|---|
| `diff/01-scoate-discutia.diff` | Toată discuția într-un fișier text nou, cu o tastă (Ctrl+S în fereastră) sau o comandă (`kronos --scoate`) | `proba/t_scoate.rs`: 9 / 9 trec; `git apply --check` trece; `cargo build --release --bin kronos` fără avertismente; fișierul scos e citit de `compara_chat` (3 perechi, 3 lăsate) | gata de revizie |
| `diff/02-raspuns-lung.diff` (peste 01) | În fereastră: răspuns de până la 128 de simboluri (sau `--n`), pe cel mult 8 rânduri, oprit din Esc; numărătoarea simbolurilor pe rândul de jos | `proba/t_raspuns.rs`: 6 / 6 trec; proba lui 01 rulată din nou: 9 / 9; 01 apoi 02 se aplică pe `e34476c`; construire fără avertismente. **Esc și rândul de jos: neprobate** (țin de fereastră → QEMU) | gata de revizie |
| `diff/03-alege-modelul.diff` (peste 02) | Ctrl+L în fereastră: lista modelelor de pe disc și de pe stick, cu cele antrenate în OS; Sus / Jos, Enter deschide fereastra cu modelul ales | `proba/t_modele.rs`: 5 / 5 trec; `default_model` e la octet aceeași; probele 01 și 02 rulate din nou trec; 01, 02, 03 se aplică în ordine; construire fără avertismente. **Lista desenată, tastele și fereastra nouă: neprobate** (→ QEMU) | gata de revizie |
| `diff/04-c215-2-bula-inalta.diff` (peste 03) | C215-2: cea mai nouă bulă, mai înaltă decât fereastra, se desenează cu ultimele 14 rânduri (înainte: fereastra goală) | `proba/t_bula.rs`: 3 / 3 trec; probele 01–03 rulate din nou trec; 01–04 se aplică în ordine; construire fără avertismente. **Desenul adevărat: neprobat** (→ captură în QEMU) | gata de revizie |
| `diff/05-c215-3-prompt-de-la-capat.diff` (peste 04) | C215-3: promptul se caută de la cel mai nou schimb înapoi (același prompt, mult mai puține codări la un istoric lung) | `proba/t_prompt.rs`: 3 / 3 trec (300 de istorice: același prompt; 300 de schimburi: 26 de codări în loc de 276) — cu un **tokenizer de probă**, nu cel al modelului; probele 01–04 rulate din nou trec; 01–05 se aplică în ordine; construire fără avertismente | gata de revizie |
| `diff/06-c215-1-istoric-prin-adaugare.diff` (peste 05) | C215-1 (+1b, 1c): schimbul nou se **adaugă la capătul** istoricului și se sincronizează; istoricul vechi nu mai e șters și rescris la fiecare răspuns | `proba/t_istoric.rs`: 6 / 6 trec (disc plin: înainte 0 din 150 de octeți rămași, acum 150 din 150); probele 01–05 rulate din nou trec; 01–06 se aplică în ordine; construire fără avertismente | gata de revizie |
| `diff/07-c215-4-litera-taiata.diff` (peste 06) | C215-4: un răspuns tăiat la buget în mijlocul unei litere (ș, ț, ă…) nu se mai termină într-un pătrățel | `proba/t_litera.rs`: 3 / 3 trec (prima rulare a căzut dintr-o greșeală a probei, îndreptată); probele 01–06 rulate din nou trec; 01–07 se aplică în ordine; construire fără avertismente | gata de revizie |
| C215-5, C215-6 (restul) | — | — | nefăcute (vezi la sfârșit) |

## Diff 01 — scoaterea discuției într-un fișier (Adrian, 28 dec 19:07)

**Ce schimbă.**
- **Tasta:** în fereastra de chat, **Ctrl+S** scrie toată discuția într-un fișier nou, lângă istoric:
  `<istoric fără .txt>-scoasa-N.txt` (de obicei `/usb/kronos/conversatie-scoasa-1.txt`, apoi `-2`, …). Rândul de jos al
  ferestrei spune unde s-a scris și câte perechi; rândul de ajutor de la pornire pomenește tasta.
- **Comanda:** `kronos --scoate` (merge cu `--istoric <cale>` și `--dosar <dosar>`) face același lucru din terminal, **fără să
  încarce modelul**; scrie `kronos: discutia scoasa in <fișier> (N perechi; istoricul <cale> neatins)` și iese cu 0
  (cu 1 și motivul, dacă nu a putut).
- **Forma fișierului:** `Întrebare: …` pe un rând, `Răspuns: …` pe următorul, o linie goală între perechi, UTF-8, cu
  diacritice la etichete (forma din `echipa-25/e25-chat-unelte/FORMA.md`). Un răspuns gol se scrie `Răspuns:`.
- **Scrierea:** fișierul nou se creează, se scrie la capătul lui și se sincronizează (`create`, `open`, `seek` la sfârșit,
  `write`, `sync`). Nimic nu se șterge și nimic nu se rescrie: nici istoricul, nici fișierele scoase mai devreme.

**De ce.** Adrian vrea să îndrepte răspunsurile lui Kronos într-o copie a discuției; `compara_chat` (din
`e25-chat-unelte`) numără apoi ce a schimbat. Istoricul din OS folosește etichete fără diacritice și e al programului;
fișierul scos e al lui Adrian.

**Ce NU atinge.** Istoricul (`conversatie.txt`) e doar citit. Promptul, etichetele `Intrebare:` / `Raspuns:` din istoric,
alegerea simbolurilor, `--n`, „Sterge conversatia”, modelul, placa, antrenarea: neschimbate. Niciun alt fișier din OS.

**Paze puse din constatările reviziei.** Căutarea numelui liber se oprește la orice răspuns al lui `stat` care nu e
„nu există” (stick scos) și după 10.000 de nume — nu repetă bucla fără sfârșit din C215-8. O scriere oprită la jumătate
(disc plin) e spusă cu numărul de octeți; ce s-a scris rămâne, istoricul rămâne întreg.

**Proba pe procesor** (`proba/`): `ia-functiile.py` ia din `kronos.rs` cel schimbat chiar funcțiile diff-ului (nu o copie
rescrisă), iar `t_scoate.rs` le rulează peste un disc în memorie care poate fi umplut sau făcut să dea erori. Cele 9 cazuri:
forma fișierului; istoricul la octet același + sincronizarea; a doua scoatere = fișier nou; disc plin; `stat` cu altă
eroare; istoric gol sau lipsă; răspuns gol; citirea înapoi după `FORMA.md`; toate numele luate. Predicția: `PREDICTIE.md`
(8 / 8 DA, ținută; al 9-lea caz a fost adăugat la scrierea probei, înainte de prima rulare).

**Ce nu am putut proba (rămâne OS-ului, în QEMU).**
- Că fereastra primește Ctrl+S (`Event::Ctrl('s')`) și nu îl oprește serverul de ferestre — **probabil** (alte programe
  primesc `Ctrl`; am citit `gfx.rs` o dată, nu am urmărit drumul prin nucleu).
- Că `seek` la capăt + `write` + `sync` merg pe discul de test și pe stick, cum merg la `save`.
- Caz propus pentru `kronos-fereastra`: după două răspunsuri, `Ctrl+S`, apoi `cat` pe `conversatie-scoasa-1.txt` →
  două rânduri `Întrebare:` și două `Răspuns:`; și `run kronos --scoate` → rândul „discutia scoasa in …”, cod 0.

**De știut (pentru centru și `e25-chat-unelte`).**
- `compara_chat` socotește linia goală drept graniță între discuții: fișierul scos cu 3 perechi apare cu „discutii: 3”.
  Numărătorile perechilor nu se schimbă. Dacă perechile aceleiași discuții trebuie lipite, se scoate un singur rând din
  `export_text` (linia goală); am lăsat linia goală pentru că așa cere sarcina.
- Azi fiecare răspuns e pe un singur rând. Când diff-ul 02 va aduce răspunsuri pe mai multe rânduri, rândurile de
  continuare trebuie scrise fără să înceapă cu `Întrebare:` / `Răspuns:` (regula din `FORMA.md`).
- Rândul de jos al ferestrei are loc pentru ~75 de litere (C215-10): numele obișnuit încape; un `--istoric` cu o cale
  lungă intră sub buton (mesajul întreg e și în jurnalul programului).

## Diff 02 — răspunsul mai lung, pe mai multe rânduri, cu oprire din tastă

**Ce schimbă (doar fereastra de chat).**
- **Limita ca parametru:** `--n <număr>` rămâne parametrul (ca azi). Nou: când `--n` **nu** e scris, fereastra folosește
  `ANSWER_N` = **128 de simboluri** în loc de 32. `kronos-chat` (lansatorul) nu dă `--n`, deci primește 128.
  **De ce 128:** de patru ori cât azi; cam 2 secunde pe procesor la ~73 simboluri/s (cifra din hub pentru #513 — un
  CALCUL, nemăsurat în fereastră); cam 450 de caractere ≈ 10 rânduri de bulă din cele 15 care încap. Cifra e o propunere:
  se schimbă dintr-un singur loc (`ANSWER_N`).
- **Mai multe rânduri:** răspunsul nu se mai oprește la primul sfârșit de rând, ci: la cel mult `ANSWER_LINES` = 8 rânduri,
  la prima linie goală, sau când modelul începe singur un schimb nou (un rând care începe cu `Intrebare:` / `Raspuns:` —
  acela se taie). Primul rând se păstrează mereu, ca azi.
- **Oprirea din tastă:** cât scrie Kronos, **Esc** oprește răspunsul; ce a scris până atunci rămâne și se salvează; rândul
  de jos spune „oprit din Esc după N simboluri”. Tot ce se tastează între timp (și un Enter nerăbdător) se aruncă — nu mai
  pornește o a doua întrebare (o parte din C215-6). Rândul de jos arată din 4 în 4 simboluri „Kronos scrie... N simboluri”.
- **Istoricul:** rândurile următoare ale unui răspuns stau imediat sub rândul lui `Raspuns:`, până la linia goală.
  `history_turns` le citește înapoi; bula le desenează rând cu rând; `--scoate` (diff 01) le scrie sub `Răspuns:`.

**De ce.** Adrian (C-215): 32 de simboluri taie răspunsul la jumătatea propoziției; fereastra nu se putea opri.

**Ce NU atinge.** `--conversatie` și `--intreaba` (terminalul și panoul de pe TUF): tot un rând, tot `--n` de azi (proba,
cazul 1: 118 începuturi de text dau la fel ca vechiul cod). Promptul, alegerea simbolurilor (tot lacomă), modelul, formatul
istoricului pentru răspunsurile de un rând, „Sterge conversatia”, rezumatul. Nimic din placă sau antrenare.

**Ce nu am putut proba (QEMU, sesiunea OS).**
- Esc între simboluri (`wait_event_for(1)`), aruncarea tastelor și rândul de jos: **citite o dată**, nerulate.
  `wait_event_for(1)` adaugă cel mult ~1 ms pe simbol (probabil; nemăsurat).
- `kronos-fereastra` pornește cu `--n 12`: bugetul rămâne 12, dar răspunsul modelului mic poate avea acum mai multe
  rânduri → **probabil** textul așteptat al istoricului trebuie înregistrat din nou. Caz nou propus: o întrebare, Esc
  după primele simboluri → rândul „oprit din Esc”, istoricul are schimbul cu răspunsul scurtat.

**De știut.**
- **Merge împreună cu diff-ul 04 (C215-2):** un răspuns de 128 de simboluri cu cuvinte lungi poate trece de 15 rânduri
  de bulă, iar fără 04 fereastra s-ar arăta goală. 02 nu se aplică fără 04.
- Un istoric editat de mână, cu un rând de text lipit sub un `Raspuns:` (fără linie goală), se citește acum ca rând al
  acelui răspuns (înainte era sărit). Istoricul scris de program are mereu linia goală.
- Un răspuns tăiat la buget în mijlocul cuvântului `Intrebare` (de pildă `Intreb`) rămâne ca ultim rând. Rar; nereparat.
- `compara_chat` lipește rândurile unui răspuns cu un spațiu (regula N din `FORMA.md`): perechea e una singură (DOVADA, 4).

## Diff 03 — alegerea modelului din fereastră (C215-9, punctul 7 din `docs/CHAT_KRONOS.md`)

**Ce schimbă.**
- **Ctrl+L** în fereastra de chat deschide lista modelelor (`.kgr`) găsite în: dosarul în folosință, `/disk/kronos`,
  `/usb/kronos` și fiecare dosar de sub `/disk/antrenare/` (modelele antrenate în OS, de pildă cel al nopții 2). Fiecare
  fișier o singură dată; cel în folosință e marcat „(in folosinta)”. **Sus / Jos** aleg, **Enter** deschide, **Esc** = înapoi.
- **Enter pe alt model:** programul pornește o fereastră nouă cu modelul ales și o închide pe aceasta. Pornirea se face cu
  un singur cuvânt, `--fereastra=<model>` (formă nouă, ca `--rezuma=<fișier>`), fiindcă OS-ul dă unui program pornit de
  alt program un singur argument. Tot drumul de încărcare (suma, verificările, mesajele) e cel de azi, neatins.
- **Istoric pe model:** un model ales din listă își ține discuția în `<dosar>/conversatie-<numele modelului>.txt`, ca
  schimburile unui model să nu intre în promptul altuia și să nu apară ca ale lui (a doua jumătate din C215-9). Dacă
  modelul ales e chiar cel implicit, fereastra se deschide ca din lansator (`--fereastra`, istoricul obișnuit).
- **Antetul:** un model fără sumă publicată (antrenat în OS) apare cu numele fișierului, nu „model necunoscut”.

**Ordinea implicită: neschimbată.** `default_model` (513 → 477 → 459 → primul `.kgr` din dosar) nu e atinsă: e la octet
aceeași înainte și după (DOVADA, diff 03, punctul 4). Lansatorul `kronos-chat` deschide același model ca azi. Un model
antrenat nu e ales niciodată singur (proba, cazul 2).

**Ce NU atinge.** `kronos-chat.rs`, `--model`, `--dosar`, `--conversatie`, `--intreaba`, încărcarea și verificarea
modelului, promptul. Nimic din placă sau antrenare (dosarul `/disk/antrenare` e doar citit, ca listă de nume).

**Ce nu am putut proba (QEMU, sesiunea OS).**
- Că fereastra primește Ctrl+L și săgețile (`KEY_UP` / `KEY_DOWN`); desenul listei (18 rânduri pe ecran, lista se mișcă
  odată cu alegerea); pornirea ferestrei noi cu `spawn_with` și închiderea celei vechi. **Citit o dată, nerulat.**
- Că programul are voie să citească numele din `/disk/antrenare` (drepturile de dosare ale lui `kronos`): **neverificat**.
  Dacă nu are voie, lista arată doar modelele din dosarele Kronos (fără eroare).
- Caz propus pentru `kronos-fereastra`: două modele mici în `/disk/kronos`, Ctrl+L → rândul din jurnal „lista de modele:
  2 gasite”; Jos, Enter → „model ales din lista: …”, apoi fereastra nouă scrie „fereastra de conversatie cu …” și
  istoricul `conversatie-<model>.txt`.

**De știut.**
- Fereastra nouă pornește cu setările obișnuite: un `--istoric`, `--dosar` sau `--n` dat ferestrei vechi nu se duce mai
  departe (un singur argument la pornire). Din lansator nu se dau oricum.
- Un dosar cu foarte multe puncte de antrenare: lista ține câte nume încap în 16 KiB (proba, cazul 5: 655 din 2.000);
  restul nu se văd. Cazul 5 a fost adăugat la scrierea probei, înainte de prima rulare (nu era în predicție).
- Un model F32 mare (16 straturi, ~0,5 GiB) se încarcă la fel ca din `--model`: durata și memoria nu sunt măsurate aici.
- `sursa` din fișierul modelului nu e încă arătată în antet (C215-9 o cere): rămâne de făcut.

## Diff 04 — C215-2: fereastra goală când cea mai nouă bulă e prea înaltă

**Ce schimbă.** În desenarea bulelor (`Chat::draw`), regula „încape / nu încape” e scoasă într-o funcție mică,
`bubble_skip`: dacă bula încape, se desenează toată (ca azi); dacă e **cea mai nouă** și singură e mai înaltă decât
fereastra (peste 15 rânduri), se desenează **ultimele ei 14 rânduri**; altfel desenarea se oprește acolo (ca azi).

**De ce.** Constatarea C215-2 a reviziei: un răspuns lung lăsa fereastra complet goală. Cu diff-ul 02 (răspunsuri de până
la 128 de simboluri) cazul devine posibil chiar din fereastră, deci 02 și 04 merg împreună.

**Ce NU atinge.** Bulele care încap (proba, cazul 2: 134 de istorice făcute de probă, aceleași bule ca înainte), culorile,
mărimile, câmpul de scris, butonul. Începutul unui răspuns prea lung nu se vede (nu există încă derulare: punctul 3 din
`docs/CHAT_KRONOS.md`); e întreg în istoric și în fișierul scos cu Ctrl+S.

**Cinstit despre probă.** Bucla de desenare e **copiată** în probă (fără ecran), nu luată din fișier — doar `bubble_skip`
și `wrap` sunt cele din fișierul schimbat. La cazul 2 am adăugat, după prima rulare (care trecuse), numărătoarea „câte
istorice au cea mai nouă bulă încăpută” și pragul ei (cel puțin 100 din 200): proba a devenit mai strictă, nu mai largă.
Ideea reparației e a reviziei (`reparatii-5/C215/reparatie.diff`); codul de aici e scris separat, peste diff-urile 01–03.

**Ce rămâne OS-ului (QEMU):** un istoric pus dinainte cu un răspuns de ~1.000 de caractere → captura arată bula.

## Diff 05 — C215-3: promptul căutat de la cel mai nou schimb

**Ce schimbă.** `ask_prompt` (folosită de fereastră, de `--conversatie` și de `--intreaba`) pornește de la întrebare și
adaugă schimburi vechi, de la cel mai nou înapoi, cât timp promptul încape în 3/4 din context. Înainte pornea cu tot
istoricul și scotea câte un schimb vechi, codând de fiecare dată tot ce rămânea.

**De ce.** Constatarea C215-3: cu un istoric lung (care nu se golește singur), cea mai mare parte din așteptarea de
dinaintea fiecărui răspuns era această căutare. Proba, 300 de schimburi: 276 de codări și 10,5 MB de text codat înainte;
26 de codări și 64 KB acum. **Cât timp se câștigă în OS: nemăsurat** (viteza codării nu e măsurată aici).

**Același prompt?** În probă, da: 300 din 300 de istorice (la 266 istoricul nu încăpea întreg) dau același text și același
număr de schimburi folosite. **Probabil** și cu tokenizerul adevărat: cele două căutări dau același rezultat ori de câte
ori un istoric mai lung nu se codează în mai puține simboluri decât unul mai scurt — adevărat pentru tokenizerul de probă,
neverificat pentru BPE-ul modelului (nu am rulat modelul). Dacă undeva diferă, diferența e de un schimb vechi în plus sau în minus.

**Ce NU atinge.** Textul promptului, etichetele, pragul de 3/4, istoricul de pe disc, răspunsul. Rândurile din jurnal
„N schimburi … M folosite” rămân cu aceleași cifre (unde promptul e același).

**Ce rămâne OS-ului (QEMU):** `kronos-kgr` (`--intreaba`: „1 schimburi … 1 folosite”) și `kronos-fereastra` neschimbate.
Ideea e a reviziei (`reparatii-5/C215/reparatie.diff`); codul de aici e scris separat, peste diff-urile 01–04.

## Diff 06 — C215-1: istoricul scris prin adăugare (în afara listei din pasul 4; cea mai gravă constatare)

**De ce l-am făcut, deși pasul 4 nu îl numește.** Diff-ul reviziei care repară C215-1 nu se mai aplică peste diff-urile
de aici (atinge aceleași locuri ca 02 și 05). Fără 06, cine aplică lanțul 01–05 ar rămâne cu pierderea de istoric nereparată.

**Ce schimbă.** O funcție nouă, `append`: creează fișierul dacă lipsește, merge la capăt, scrie, sincronizează.
`answer_one` (fereastra și `--conversatie`) și `--intreaba` scriu cu ea **doar schimbul nou**; istoricul vechi nu mai e
șters și scris la loc la fiecare răspuns. `write_new` (diff 01) e acum „creează + `append`”. În plus față de reparația
reviziei: dacă fișierul nu se termină cu sfârșit de rând (o scriere oprită mai demult), se pune întâi o linie goală, ca
schimbul nou să înceapă pe rândul lui (proba, cazul 4).

**Ce închide.** C215-1 (disc plin / scriere căzută / curent tăiat → tot istoricul pierdut), C215-1b (o citire căzută →
istoricul rescris doar cu schimbul nou), C215-1c (octeți ne-UTF-8 stricați la rescriere; proba, cazul 5).

**Ce NU atinge.** Formatul istoricului (fără erori, fișierul e la octet cel de azi: proba, cazul 2), rândul
„istoric salvat in … (N schimburi; M folosite acum)” (aceleași cifre), „Sterge conversatia”, rezumatul (`save` rămâne al lui).

**Ce rămâne OS-ului (QEMU).** `kronos-fereastra` și `kronos-kgr` neschimbate; că `seek` la capăt + `write` lungesc
fișierul pe discul de test și pe stick (aici doar disc în memorie); cazul reviziei: două răspunsuri, discul umplut, al
treilea răspuns → istoricul începe tot cu primele două.

## Diff 07 — C215-4: litera tăiată la capătul răspunsului

**Ce schimbă.** O linie în `answer_text` (funcția adusă de diff-ul 02): dacă răspunsul se termină în semnul pe care
decodarea îl pune pentru o literă pe jumătate (U+FFFD), semnul și spațiul dinaintea lui se scot. **De ce:** un răspuns
oprit la buget după primul octet al unui `ș` arăta un pătrățel pe ecran și îl salva în istoric (C215-4).
**Ce NU atinge.** Un răspuns întreg (proba, cazul 2); semnul din mijlocul unui text (cazul 3); `--intreaba` din terminal
(are propriul rând de cod, lăsat cum e). Se aplică și la `--conversatie` (aceeași funcție).

## Ce a rămas nefăcut din sarcină (pasul 4)
- **C215-5** (istoricul recitit de pe disc la fiecare tastă): neatins. Cere ca fereastra să țină schimburile în memorie —
  o schimbare mai mare a lui `Chat`, de făcut de sesiunea OS.
- **C215-6:** diff-ul 02 face oprirea din Esc, aruncarea tastelor apăsate între timp și numărătoarea de pe rândul de jos.
  **Nefăcut:** răspunsul arătat cuvânt cu cuvânt în bulă și o limită de timp.
- Echipa 25 se închide la 20:00: nu mai urmează altă sesiune `e25-chat-os`.
