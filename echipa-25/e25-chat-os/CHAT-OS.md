# CHAT-OS — diff-uri pentru chatul cu Kronos din OS (e25-chat-os, 28 dec 2026)

Diff-urile sunt față de OS `main` `e34476c` și se aplică **în ordinea numerelor** (fiecare peste cel dinainte), toate în
`user/src/bin/kronos.rs`. Eu nu scriu în depozitul OS-ului: OS-ul le aplică după „sigur” de la `e25-revizie-os`.
Tot ce e aici e **SIMULARE pe procesor** (un disc în memorie) + construirea programului; nimic rulat în OS, în QEMU sau pe placă.

| Diff | Ce face | Testul (ieșirea în `DOVADA.txt`) | Starea |
|---|---|---|---|
| `diff/01-scoate-discutia.diff` | Toată discuția într-un fișier text nou, cu o tastă (Ctrl+S în fereastră) sau o comandă (`kronos --scoate`) | `proba/t_scoate.rs`: 9 / 9 trec; `git apply --check` trece; `cargo build --release --bin kronos` fără avertismente; fișierul scos e citit de `compara_chat` (3 perechi, 3 lăsate) | gata de revizie |
| 02 — răspunsul mai lung de 32 de simboluri, pe mai multe rânduri, cu oprire din tastă | — | — | neînceput |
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
