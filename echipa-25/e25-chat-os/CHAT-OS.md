# CHAT-OS — diff-uri pentru chatul cu Kronos din OS (e25-chat-os, 28 dec 2026)

Diff-urile sunt față de OS `main` `e34476c` și se aplică **în ordinea numerelor** (fiecare peste cel dinainte), toate în
`user/src/bin/kronos.rs`. Eu nu scriu în depozitul OS-ului: OS-ul le aplică după „sigur” de la `e25-revizie-os`.
Tot ce e aici e **SIMULARE pe procesor** (un disc în memorie) + construirea programului; nimic rulat în OS, în QEMU sau pe placă.

| Diff | Ce face | Testul (ieșirea în `DOVADA.txt`) | Starea |
|---|---|---|---|
| `diff/01-scoate-discutia.diff` | Toată discuția într-un fișier text nou, cu o tastă (Ctrl+S în fereastră) sau o comandă (`kronos --scoate`) | `proba/t_scoate.rs`: 9 / 9 trec; `git apply --check` trece; `cargo build --release --bin kronos` fără avertismente; fișierul scos e citit de `compara_chat` (3 perechi, 3 lăsate) | gata de revizie |
| `diff/02-raspuns-lung.diff` (peste 01) | În fereastră: răspuns de până la 128 de simboluri (sau `--n`), pe cel mult 8 rânduri, oprit din Esc; numărătoarea simbolurilor pe rândul de jos | `proba/t_raspuns.rs`: 6 / 6 trec; proba lui 01 rulată din nou: 9 / 9; 01 apoi 02 se aplică pe `e34476c`; construire fără avertismente. **Esc și rândul de jos: neprobate** (țin de fereastră → QEMU) | gata de revizie |
| 03 — alegerea modelului din fereastră | — | — | neînceput |
| 04… — C215-2, -3, -5, -6 | — | — | neîncepute (C215-2 și -3 au deja `e25-revizie-os/reparatii-5/C215/reparatie.diff`, față de `c8d2cb75`) |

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
- **Merge împreună cu C215-2** (`e25-revizie-os/reparatii-5/C215/reparatie.diff`): un răspuns de 128 de simboluri cu
  cuvinte lungi poate trece de 15 rânduri de bulă, iar fără C215-2 fereastra s-ar arăta goală. Recomand aplicarea lor împreună.
- Un istoric editat de mână, cu un rând de text lipit sub un `Raspuns:` (fără linie goală), se citește acum ca rând al
  acelui răspuns (înainte era sărit). Istoricul scris de program are mereu linia goală.
- Un răspuns tăiat la buget în mijlocul cuvântului `Intrebare` (de pildă `Intreb`) rămâne ca ultim rând. Rar; nereparat.
- `compara_chat` lipește rândurile unui răspuns cu un spațiu (regula N din `FORMA.md`): perechea e una singură (DOVADA, 4).
