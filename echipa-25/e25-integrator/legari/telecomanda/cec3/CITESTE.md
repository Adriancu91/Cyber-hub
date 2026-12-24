# Legarea codorului `CEC3` (T1, „doar privit”) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** `legare.diff` e gata de aplicat; sesiunea OS hotărăște și când (după C-205 / C-210, ordinea centrului).

- **Baza:** `Adriancu91/cyber-universe` `main` la **`bb77acc6`**. Din rădăcina depozitului: `git apply legare.diff`.
  Se aplică și împreună cu `legari/note-ec1/legare.diff` (verificat: întâi aceasta, apoi `note-ec1`).
- **Codorul:** `telecomanda/codec/`, neschimbat, suma `a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f`.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `telecomanda/codec/` | biblioteca, întreagă, cu testele ei |
| `kernel/src/net/telecomanda_cadre.rs` (nou) | rândurile și cadrele noi ale unei sesiuni: `salut`, `primit`, `ritm`, `cadru-intreg`, `verifica`, `viu`, `MOD `, frâna de 2 cadre |
| `kernel/src/net/telecomanda.rs` | doar bucla `session`: întreabă întâi fișierul nou, apoi merge ca înainte; + un nume de probă la rândul de test al parolei |
| `kernel/src/net/mod.rs`, `kernel/Cargo.toml`, `Cargo.lock` | modulul și dependența |
| proba | scenariul `telecomanda-cec3`, `test_telecomanda_cec3` în `main.rs`, `tools/telecomanda-cec3-test.py`, `before-` / `after-` |

**Nu schimbă:** salutul `CYBER-ECRAN 1`, cheia, recordurile, pauzele, parola unică, cine are control, `CEC2`, proba `--ecran-ab` (`NullCoder` rămâne pe `CEC2`).

## Cum se poartă
- **Alegerea:** pagina trimite `salut 1 cec3` după `TXT OK`; OS-ul răspunde `SAL 1 cec3` și `MOD vedere`, apoi un cadru întreg. Lista de după `cec3`
  e goală: mouse-ul, tastele, textul rămân pe rândurile de azi (protocolul §2, p. 7).
- **Pagina veche** nu trimite nimic și rămâne pe `CEC2`. **Singura diferență pentru ea:** primul cadru vine după cel mult 1 s (timpul lăsat salutului).
- `doar-vedere` refuză `control` și `parola` toată sesiunea; un al doilea `salut` nu-l scoate.
- Cât parola unică e pe ecran nu pleacă niciun cadru, ca azi; pagina nouă primește și `MOD ascuns`.
- Cel mai des un cadru la 70 ms (100 ms cât ecranul e în ritm redus), oricât ar cere `ritm`. Fără niciun rând 30 s: sesiunea se închide.
- Memoria: încă o copie a ecranului (8,3 MB la 1920 × 1080), doar cât e legată o pagină nouă.
- **Nelegate, notate:** mutările ferestrelor (lista pleacă goală), `look_at` și numărul ultimului rând de mouse (0) — vin cu T2.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu pagina adevărată sau cu un telefon)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe `bb77acc6`, singură și împreună cu `note-ec1` | da |
| `cargo check --release` al nucleului (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`) | 0 erori; avertismente 44 / 116 / 108, ca baza |
| `cargo test --release` al codorului | 9 / 9 |
| QEMU `telecomanda-cec3`: o pagină veche, una nouă, una `doar-vedere` | trece; cititorul din probă e scris separat, după `PROTOCOL.md` |
| QEMU `telecomanda`, `telecomanda-reporneste`, `telecomanda-releu`, `telecomanda-fereastra` (neschimbate) | trec |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh telecomanda-cec3 telecomanda telecomanda-reporneste telecomanda-releu telecomanda-fereastra`.
2. Laboratorul: `telecomanda/pagina/telecomanda.html` în QEMU, prin releu, cu desktopul pornit (proba de aici are doar consola).
3. Pe workstation, când vrea centrul: timpul unui cadru față de cei 62 ms ai codorului vechi. `--ecran-ab` ar trebui trecut pe `CEC3` pentru asta;
   nu l-am atins, ca măsurătorile vechi să rămână comparabile.
4. Scenariul nu e trecut în `tests/durate-ci.txt` (aici: ~1 minut de QEMU).

Predicția: `PREDICTIE.md`. Răspunsurile pentru `telecomanda`: `../RASPUNSURI.md`.
