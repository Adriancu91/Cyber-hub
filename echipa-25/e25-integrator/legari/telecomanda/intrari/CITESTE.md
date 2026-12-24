# Legarea rândurilor de mouse, taste și text (T2) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** `legare.diff` se aplică **peste `../cec3/legare.diff`** (ordinea cerută de `telecomanda`: codorul, intrările, schimbul).

- **Adusă la zi (24 dec, 12:59) după `telecomanda/predare/T2b-cyber-universe.md`:** o tastă pe care OS-ul n-o are primește acum `NUT <n> <cod> <modificatori>`, nu `TXT REFUZAT`. Restul e neschimbat.
- **Baza:** `Adriancu91/cyber-universe` `main` la **`4022d32b`**; se aplică și pe `d6a92c8`.
  Din rădăcina depozitului: `git apply ../cec3/legare.diff && git apply legare.diff`. Se aplică și cu `note-ec1` după ele.
- **Biblioteca:** `telecomanda/intrari/`, neschimbată, suma `f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e`.
- **Imaginea de probă** `tests/screens/telecomanda-fereastra.png` a ieșit altfel cu câțiva octeți la mine (scrisă de `tools/test.sh`); **n-am pus-o în diferență**.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `telecomanda/intrari/` | biblioteca, întreagă, cu testele ei |
| `kernel/src/net/telecomanda_intrari.rs` (nou) | `Hand`: rândurile `m`, `k`, `t`, `sus` ale unei pagini noi → serverul de ferestre; tastele după tastatura americană (`us_character`) |
| `kernel/src/net/telecomanda.rs` | `Control::line`: rândurile noi trec prin **aceeași poartă** ca `tasta` / `clic` (control + placă liberă); la orice ieșire din control: `release`; numărul ultimului rând luat înaintea fiecărei imagini |
| `kernel/src/net/telecomanda_cadre.rs` | `SAL 1 cec3 mouse,taste,text`; octetul 8 al `CEC3` = ultimul rând făcut; 300 ms după un rând, plăcile din jurul mouse-ului primele (`look_at`) |
| `kernel/src/ui/server.rs`, `ui/mod.rs` | `ui::pointer(loc, butoane)`: mouse-ul la un loc **absolut**; întâi se golesc cozile (ce a venit înainte rămâne înainte), apoi o singură mișcare socotită de la cursorul adevărat. `holding()` doar pentru probă |
| proba | scenariul `telecomanda-intrari`, `test_telecomanda_intrari` în `main.rs`, `tools/telecomanda-intrari-test.py`, `before-` / `after-`; `telecomanda-cec3-test.py` așteaptă noul `SAL` |

**Nu schimbă:** parola unică, cine are control, criptarea, salutul punții, rândurile de azi (`tasta`, `text`, `mouse`, `clic`, `atingere`), pagina veche.

## Cum se poartă
- **Doar cu control:** fără el, `m` / `k` / `t` / `sus` primesc `TXT CONTROL REFUZAT`, ca `tasta`. Pentru o pagină care **n-a** spus `salut 1 cec3`, rândurile rămân necunoscute, ca azi.
- **`m`:** loc absolut, adus la marginea ecranului; mutarea înaintea apăsării. Clicul ajunge la program ca azi (doar stânga, la apăsare); dreapta / mijloc ajung în serverul de ferestre, care încă nu le dă programelor.
- **`k`:** doar ce are OS-ul: litere, cifre, semne (cu Shift), Enter (și cel din dreapta), Backspace, Tab, Esc, săgeți, Home, End, Delete, F1, Ctrl + literă. **Altceva** (Page Up, F2, Alt + …, Ctrl + cifră) → `NUT <n> <cod> <modificatori>` (protocol §4, [T2-b]), nimic scris; doar la apăsare, nu la repetare sau ridicare; nimic pentru Shift / Ctrl / Alt / Meta singure.
- **`t`:** literă cu literă, ca `text` de azi, cu ă â î ș ț.
- **`r` (rotița):** `TXT REFUZAT: OS-ul nu are inca rotita`; `rotita` nu e în `SAL`.
- **Ce era ținut** se ridică la `sus`, la `vedere`, când placa se ocupă, la `telecomanda vedere` de pe calculator, la capătul sesiunii (și legătură ruptă).
- **Hotărâre de luat de sesiunea OS** (părerea sesiunii `telecomanda`: da, așa)**:** am spus `taste` în `SAL`. Fără el pagina trimite `tasta` vechi și **nu poate lipi textul la Ctrl + V** (§10.4); cu el, o tastă pe care OS-ul n-o are e spusă paginii, nu se pierde. Dacă vreți doar `mouse,text`, scoateți `taste` din `KNOWS`.

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu pagina adevărată)
| Proba | Rezultat |
|---|---|
| `git apply` pe `4022d32b` și pe `d6a92c8`, cu toate celelalte legări, în două ordini | da |
| `cargo check --release` al nucleului (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`) | 0 erori; avertismente 44 / 116 / 108, ca baza |
| `cargo test --release` al bibliotecii | 8 / 8 |
| QEMU `telecomanda-intrari` (nou): 20 de mișcări + clic pe pixelul cerut; tastele, trei neștiute cu `NUT` o singură dată; text apoi clic în altă fereastră; fereastră trasă; `sus`, `vedere`, legătura ruptă cu butonul ținut | trece |
| QEMU `telecomanda-cec3`, `telecomanda`, `-fereastra`, `-releu`, `-reporneste` | trec (cu `intrari` legat, și apoi cu `schimb`) |
| Două stricături făcute dinadins | prima formă a probei **n-a prins-o** pe una (butonul neridicat la `vedere`); am adăugat verificarea, acum pică. Cealaltă (cozile negolite înaintea clicului) pică |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh telecomanda-intrari telecomanda-cec3 telecomanda telecomanda-fereastra telecomanda-releu telecomanda-reporneste`.
2. Laboratorul, cu pagina adevărată și desktopul pornit: lista din `telecomanda/predare/T2-laborator-tuf.md` (rândurile 1, 2, 4, 6, 7; 3 și 5 cer rotița și tastele pe care OS-ul nu le are).
3. Scenariul nu e în `tests/durate-ci.txt` (aici: ~1 minut de QEMU).
