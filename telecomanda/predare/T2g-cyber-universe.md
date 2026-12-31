# PREDARE → cyber-universe: rotița de la telecomandă și programul care nu se trezește (T2-g, C-211)

Două `diff`-uri mici, fiecare de sine stătător, scrise de noi. Se aplică pe `main` la `0b8b984`, împreună sau separat, și lângă `T3c-meniu.diff` (verificat cu `git apply --check`). **Nimic pentru placă.** Probate în QEMU, în cloud (SIMULARE).

## 1. `T2g-asteptare.diff` — un program care nu e trezit (întâi acesta)
**Ce se vede:** fereastra lui Kronos mărită din buton rămâne desenată la mărimea veche până la următoarea mișcare a mouse-ului. Aici, cu telecomanda legată, pe 2 procesoare emulate: **5 din 30** de măriri și micșorări, fiecare nedesenată și după 8 secunde. Cu reparația: 0 din 60.
**De ce:** `wait_event` (`kernel/src/ui/mod.rs`) se uită după evenimente cu `SERVER.try_lock()`. Dacă alt fir ține lacătul chiar atunci, programul adoarme la loc, iar comentariul spune că îl trezește cel care ține lacătul. Nu e așa: firul de intrare trezește doar dacă a venit ceva nou, iar programul care desenează și ecranul telecomenzii nu trezesc pe nimeni. Trezirea s-a pierdut, evenimentul stă în coadă.
**Nu ține de telecomandă:** drumul e același pentru orice eveniment (tastă, clic, mărire) și pentru mouse-ul adevărat. Cât de des se întâmplă fără telecomandă n-am măsurat; telecomanda ia lacătul des, deci îl face mai probabil.
**Reparația:** dacă lacătul e luat, programul îl așteaptă în afara cozii și se uită din nou (ca la `proc/mod.rs`, unde un `try_lock` ratat iese din așteptare).

**Nu e cauza** roșului de pe TUF la `kronos-fereastra` (31 dec, „Esc pe lista a inchis fereastra”): acolo lipsește rândul „lista de modele”, deci, probabil, cele 4 secunde fixe ale testului nu ajung pentru citirea modelului pe banc. Un test care așteaptă rândul acela, în loc de secunde, ar scăpa de el.

## 2. `T2g-rotita.diff` — rotița de la distanță
- OS-ul are rotiță din P6-706; rândul `r` al telecomenzii era încă refuzat. Acum ajunge la `input::push_wheel`, cu mouse-ul mutat întâi la locul din rând, iar `SAL ` spune `rotita`. Pagina o folosea deja.
- Părțile de treaptă (touchpad) se adună; când sensul se schimbă, restul se uită. `dx` nu mișcă nimic: OS-ul are doar sus și jos.
- Drepturile sunt cele ale celorlalte rânduri: fără control, refuzat.
- Scenariul `telecomanda-intrari` are pași noi: rotița peste fereastra din spate, trei părți de treaptă, o treaptă înapoi și, lipit de ea, un clic în altă fereastră.

## Cum am verificat
- Cu amândouă, pe `7c21077`: `telecomanda` 32, `telecomanda-cec3` 15, `telecomanda-intrari` 14, `usb-mouse` 7, `windows` 6, `desktop` 19, `kronos-fereastra` 66: TREC. `telecomanda-intrari` cu pașii noi pică pe nucleul nereparat și pe cel fără „uită restul”.
- Cu pagina: `proba_t2g.py` (calculator și telefon imitat); cifrele în `telecomanda/simulator/README.md`, T2-g.
- Toate trei (și `T3c-meniu.diff`), pe `0b8b984`: `proba_t2g.py`, `proba_t3c.py --meniu`, `proba_t3b.py --rotita`: OK; scenariile OS-ului n-au fost rulate pe toate trei împreună.
- **Neprobat:** mouse și touchpad adevărate, workstation. Capturile din `tests/screens/` și README-urile (`kernel/src/input/`, `kernel/src/net/`) nu sunt în `diff`.

Se verifică: `tools/test.sh telecomanda-intrari telecomanda-cec3 kronos-fereastra`, apoi `python3 telecomanda/simulator/proba_t2g.py --os <dosar>`.
