# Legarea textului copiat și a fișierelor (T4) — pentru sesiunea `cyber-universe`

**Nimic nu e aplicat în depozitul OS.** `legare.diff` se aplică **peste `../cec3/` și `../intrari/`**, în ordinea asta.

- **Baza:** `main` la **`d6a92c8`**: `git apply ../cec3/legare.diff && git apply ../intrari/legare.diff && git apply legare.diff`.
- **Biblioteca:** `telecomanda/schimb/`, neschimbată, suma `84690632c16c0c2e9fbf1f8bea9fc46bc2922dab79de5f378426f9e864d58e3b`.

## Ce schimbă
| Fișier | Ce |
|---|---|
| `telecomanda/schimb/` | biblioteca, întreagă, cu testele ei |
| `kernel/src/net/telecomanda_schimb.rs` (nou) | `Swap` + `Store`-ul OS-ului: memoria de copiere (`ui::clip`) și **un singur dosar**, cel în care ajung deja fișierele telecomenzii (`FILES_IN`: `/usb/primite`, în probă `/disk/primite`) |
| `kernel/src/net/telecomanda.rs` | rândurile §10 (`lista`, `ia`, `pana`, `pune`, `b`, `capat`, `lasa`) prin **aceeași poartă** ca `primeste` / `copiaza`; o bucată între două priviri la ecran; `COP ` când copiază un program al OS-ului; `release` la orice ieșire din control; `FILES_IN` și `is_secret` văzute de fișierul nou |
| `kernel/src/net/telecomanda_intrari.rs` | `SAL 1 cec3 mouse,taste,text,copiere,fisiere` |
| proba | scenariul `telecomanda-schimb`, `test_telecomanda_schimb` în `main.rs`, `tools/telecomanda-schimb-test.py`, `before-` / `after-` |

**Nu schimbă:** `copiaza`, `lipeste`, `primeste`, `bucata`, `trimite` de azi (rămân pentru unealta de pe calculator), regula numelor care arată a cheie, cine are control, criptarea.

## Cum se poartă
- **Textul:** cel mult **64 KiB** (cât ține memoria de copiere a OS-ului), nu 256 KiB cât spune §10: `pune … text <n>` peste asta primește pe loc `NUA <id> memoria de copiere a OS-ului tine cel mult 64 KiB`, înainte să plece vreo bucată. `COP ` doar când copiază OS-ul, nu și după textul pus de pagină.
- **Fișierele:** până la 64 MiB, scrise pe disc în blocuri de 256 KiB (nu stau întregi în memorie), sub `telecomanda.part` până sunt întregi, apoi redenumite; `… (2)` lângă un nume luat; trebuie să rămână liberi 16 MiB după fișier.
- **Numele care arată a cheie** (cheie, token, permite, parola, secret, .key) nu se primesc, nu se listează și nu pleacă, ca la `primeste` / `trimite`.
- **Fișierul început** se șterge la `lasa`, `vedere`, placă ocupată, capătul sesiunii; unul rămas după o pană se șterge la primul rând de schimb al sesiunii următoare (nu la pornirea OS-ului: hotărâți voi dacă vreți și acolo).
- **`lista`** pune ultimul fișier scris primul, dar e doar ordinea din dosar: sistemele de fișiere ale OS-ului nu țin ora unui fișier.
- **Hotărâri de luat:** dosarul (am luat `FILES_IN`, cel de azi); 64 KiB sau o memorie de copiere mai mare; întrebarea 9 a `telecomanda` (o singură formă de rânduri sau două).

## Ce am verificat aici (SIMULARE pe procesor, în cloud; nimic pe placă, nimic cu pagina adevărată)
| Proba | Rezultat |
|---|---|
| `git apply --check` pe `d6a92c8`, după `cec3` și `intrari`; bibliotecile din copie = cele din hub | da |
| `cargo check --release` al nucleului (trei feluri) | 0 erori; avertismente 44 / 116 / 108, ca baza |
| `cargo test --release` al bibliotecii | 7 / 7 |
| QEMU `telecomanda-schimb` (nou), 31 de verificări: fără control refuzat; fișierul rămas după „pană” șters și cel cu nume de cheie ascuns; text în ambele sensuri cu ăîșț; `COP `; 600 000 de octeți dus-întors, aceeași SHA-256; `(2)`; sumă greșită, nume nepermise, număr care nu crește; jumătate de fișier + `vedere` / legătură ruptă → nimic rămas | trece; cât merge fișierul vin cadre (2 în 0,6 s la venit, 9 în 1,8 s la plecat) |
| Celelalte scenarii ale telecomenzii (`-intrari`, `-cec3`, `telecomanda`, `-fereastra`, `-releu`, `-reporneste`) | trec; o stricătură făcută dinadins (fără `release`) e prinsă |

## Ce mai trebuie probat
1. Sesiunea OS: `tools/test.sh telecomanda-schimb telecomanda-intrari telecomanda-cec3 telecomanda telecomanda-fereastra telecomanda-releu telecomanda-reporneste`.
2. Laboratorul: lista din `telecomanda/predare/T4-laborator-tuf.md` (1–5, 7, 8; la 6 ștergerea vine abia la sesiunea următoare, vezi mai sus). Fișiere de 20 MB: neprobate aici.
3. Pe stick-ul FAT32 adevărat: nume lungi cu diacritice și `(2)` (aici: discul de probă FAT32 din QEMU).
