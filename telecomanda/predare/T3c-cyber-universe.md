# PREDARE → cyber-universe: meniul Start peste ferestre și bara până la marginea ecranului (T3-c, C-211)

Găsite de pe telefonul imitat, cu OS-ul din `main` (`13efb1b`) în QEMU, în cloud (SIMULARE). Se întâmplă la fel cu mouse-ul și tastatura adevărate: vin din OS, nu din pagină. **Nimic pentru placă.** Fără grabă.

## Ce am găsit
1. **Cu fereastra lui Kronos mărită pe tot ecranul, „Start” pare mort.** Meniul se deschide (`desktop: meniu deschis`), dar e desenat în fereastra de fundal a desktopului, deci dedesubtul ferestrei. Orice fereastră peste colțul din stânga jos îl acoperă la fel. (`user/src/bin/desktop.rs`, `draw_menu`)
2. **Cu o fereastră deschisă, Esc cu meniul Start deschis închide fereastra, nu meniul.** Tastele merg la fereastra din față (`kernel/src/ui/server.rs`, `handle_key`); la fel săgețile și Enter. Scenariul `desktop` proba tastele meniului doar fără nicio fereastră deschisă.
3. **Ultimele 4 rânduri de puncte ale barei nu răspund** la „Start”, „Cauta” și etichete (`desktop.rs`, `click`: `BAR_H - 4`). Cu mouse-ul împins până jos, un clic nu face nimic. Pe telefon bara are 7 pixeli, deci se simte și mai tare.

## Reparația: `T3c-meniu.diff` (scrisă de noi; se aplică pe `main` la `0a11efd`, verificat cu `git apply --check`)
- Serverul de ferestre ține minte unde e meniul desktopului: partea aceea se desenează deasupra ferestrelor, dar sub anunțurile nucleului (parola unică), și primește clicurile și tastele. Un clic pe o fereastră, alături de meniu, îl închide.
- `taskbar` (apelul 59) are operația 2, primită doar de la programul care are desktopul.
- Zonele barei merg până la marginea ecranului.
- Scenariul `desktop` are pași noi: clic chiar pe marginea de jos; meniul peste o fereastră; Esc închide meniul și nu ajunge la fereastră.

## Cum am verificat
- QEMU, cu diff-ul pe `13efb1b`: `desktop` 19 / 19, `windows` 5, `appwindow` 8, `lansator` 21, `kronos-fereastra` 52, `telecomanda` 32, `telecomanda-cec3` 15: TREC. Pasul despre meniu, pus pe OS-ul nereparat, pică („meniul nu e deasupra ferestrei”).
- De pe telefonul imitat: `proba_t3c.py --meniu` și `proba_t3b.py`: OK.
- **Neprobat:** meniul la 1920 × 1080 (acolo, cu diff-ul, au trecut legarea, scrisul și etichetele), text mare, tema luminoasă. Capturile din `tests/screens/` nu sunt în diff (le refac scenariile). README-urile (`user/`, `kernel/src/ui/`, `kernel/src/syscall/`) rămân de completat la voi.

Se verifică: `tools/test.sh desktop`, apoi `python3 telecomanda/simulator/proba_t3c.py --meniu --os <dosar>`.
