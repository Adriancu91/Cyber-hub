# PREDARE → cyber-universe: ce nu știe încă OS-ul, spus pe față (T2-b, C-211)

**De ce:** integratorul a citit în cod ce are OS-ul azi (`echipa-25/e25-integrator/legari/telecomanda/RASPUNSURI.md`). Fără nota asta, o tastă necunoscută s-ar pierde pe tăcute, iar un text de peste 64 KiB n-ar avea cum să încapă.
**Forma:** `telecomanda/PROTOCOL.md`, rândurile **[T2-b]** (§2, §4, §10). Toate sunt adaosuri: un OS sau o pagină fără ele merg ca înainte. Nu intră înaintea C-205 / C-210.

## Ce se leagă
1. **Taste (`intrari/`, neschimbată):** când maparea voastră nu are nimic pentru un `Event::Key { down: true, again: false, code, modifiers }`, trimiteți
   `NUT <Input::last()> <code> <modifiers>`. Pagina spune omului și stinge butonul. Cu asta puteți scrie `taste` în `SAL ` de pe acum. Shift și Ctrl singure nu primesc `NUT `.
   Când o tastă ajunge în OS, nu se schimbă nimic în pagină.
2. **`SAL ` cinstit, cu ce e azi în cod:** `mouse,text,taste`, plus ce legați (`copiere`, `fisiere`, `legari`, `placa`). **Fără `rotita` și fără `dreapta`** (cuvânt nou) până nu ajung la programe.
3. **Textul copiat (`schimb/`, schimbată; înlocuiește predarea T4):** funcție nouă în `Store`, `clipboard_limit()`. Puneți acolo mărimea adevărată (65 536 azi). Un text mai lung e refuzat înainte să plece și nu e tăiat niciodată. Cine n-o scrie rămâne cu 256 KiB.
4. **Controlul refuzat:** textul de după `CONTROL REFUZAT:` se vede acum mare, peste imagine. Scrieți acolo de ce și, dacă se știe, până când.

## Ce le trebuie rotiței și clicului dreapta (nu e grabă)
| | Azi (după integrator) | De adăugat | Apoi, în `SAL ` |
|---|---|---|---|
| Clic dreapta, mijloc | ajung în coadă; serverul de ferestre se uită doar la stânga | un eveniment nou lângă `Event::Click`, cu butonul; programul care nu-l știe îl trece cu vederea | `dreapta` |
| Rotița | nu există nicăieri | un câmp în evenimentul din coadă (trepte de 120, `dy` pozitiv = în jos); serverul îl dă ferestrei **de sub mouse**, ca eveniment nou; mouse-ul USB / PS/2 poate veni mai târziu | `rotita` |
| Page Up / Down | nu există | două taste noi; sunt cele mai folositoare din listă, pentru că țin loc de rotiță pe telefon | nimic: `NUT ` dispare singur |

Coada de 63 de evenimente ajunge: pagina trimite cel mult 60 de mișcări pe secundă, iar coada se golește la ~10 ms. Ar ajuta doar ca două mișcări la rând, fără buton schimbat, să se unească.

## Cum se verifică
- `cargo test --release` în `schimb/`: 8 / 8; `intrari/`: 8 / 8. Un exemplu întreg: `simulator/src/main.rs` (`known_today`, `NUT `) și `src/dosar.rs`.
- În QEMU, cu pagina nouă: F5 → „OS-ul nu știe încă tasta F5”; un text de 70 KB lipit → refuzat, nimic scris în OS.

**De citit și:** `telecomanda/IMPERECHERE.md` §5, ce ar cere de la voi. Așteaptă hotărârea lui Adrian; nu porniți nimic din ea.
