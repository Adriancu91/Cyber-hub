# PREDARE → laborator-tuf: foaia pentru QEMU, acum și cu telefonul (T3-b, C-211)

**Înlocuiește** `T1g-laborator-tuf.md`. **Pagina e mai nouă** (suma: în `stare/telecomanda.md`); s-a schimbat și scriptul ei, deci semnul lui din antet se socotește din nou din fișier (funcția `headers` din `telecomanda/simulator/releu_proba.py` o face singură).
**Ce e nou în pagină:** (1) pe telefon, cu tastatura deschisă, „Comenzi” se deschide din prima atingere (până acum prima se pierdea); (2) fișierele alese deodată pleacă în ordinea din listă; (3) **31 dec:** treptele rotiței pleacă întregi și după un touchpad. Protocolul și releul: neschimbate.
**Releul adevărat rămâne cum e.** Pagina se pune pe el numai la nota centrului și cu „da”-ul lui Adrian la voi.

## De probat: OS-ul din `main`, în QEMU, pe copia releului
Ce are program se face singur. Toate cer Playwright cu Chromium; OS-ul se construiește cu `tools/build.sh`; porturile le aleg ele.

| Nr. | Ce | Bine înseamnă | Aici, în cloud |
|---|---|---|---|
| 1–7 | `python3 telecomanda/simulator/proba_t1g.py --os <dosar>` (~3 minute): legarea, controlul, textul, fișierele, fila ascunsă, reluarea, ca de pe un calculator | „proba: OK” | trece |
| 8–10 | `python3 telecomanda/simulator/proba_t3b.py --os <dosar> --poze <dosar>` (~2 minute): telefonul imitat; editorul și Kronos deschise și scrise cu degetul; controlul luat și refuzat când apare lista automată; cele 4 cifre | „proba: OK” | trece, de 2 ori |
| 10a | **nou, 30 dec seara:** `python3 telecomanda/simulator/proba_t3c.py --os <dosar>` (~2 minute; cu `--meniu` după ce `T3c-meniu.diff` e în `main`): etichetele de pe bară, colțul ferestrei, marginea ecranului, meniul Start | „proba: OK” | trece |
| 10b | **nou:** aceeași, cu `--mare`: OS-ul la 1920 × 1080 (placa `bochs-display` din QEMU) | „proba: OK” | trece |
| 10c | **nou, 31 dec:** `python3 telecomanda/simulator/proba_t2g.py --os <dosar> --azi` (~1 minut): rotița și două degete peste discuția cu Kronos. **Fără `--azi`** după ce `T2g-rotita.diff` e în `main`; atunci și probele 1–10 primesc `--rotita` (`proba_t1g.py`, `proba_t3b.py`) | „proba: OK” | trece, în amândouă felurile |
| 11 | `xvfb-run -a python3 telecomanda/simulator/proba_t3b.py --os <dosar> --minute 11` | „proba: OK” | trece |
| 12 | de mână, în Firefox: legarea, „Verifică”, un rând scris, un fișier dus și luat | la fel ca în Chromium | neprobat |
| 13 | cifrele din antet la mouse, scris, fereastră trasă | doar scrise. Predicția mea la 1280 × 800, cu KVM: ≥ 13 cadre / s, 65 % | doar pe procesor emulat |
| 14 | dacă aveți un telefon la îndemână, pe copia de probă: tastatura lui deschisă, o atingere pe „Comenzi” | panoul se deschide din prima | doar imitat |

Predicția mea: 1–11 din prima, 85 %. Pe `main` din 31 dec (`7c21077`) 1–10 și 10c trec aici; 11 n-a fost rulat din nou.
**De știut la 10a:** până intră `T2g-asteptare.diff` în `main`, S12 pică uneori (aici 3 din 7 rulări întregi): fereastra mărită nu se redesenează până la următoarea mișcare. E o greșeală a OS-ului, găsită și reparată; nu o căutați la voi. Dacă pică altceva, scrieți rândul.

## Un rând la rezultat, vă rog
Dacă `telecomanda` sau `telecomanda-cec3` mai cad după P6-693 (reparația e în `main` din 30 dec, 11:02): rândurile cu `telecomanda:` din jurnalul serial al acelei rulări.

## Ce așteaptă încă legarea din OS
`schimb/` în forma T1-d (`T1d-laborator-tuf.md`), `legari/` și `plafon/` (`T5-`, `T6-laborator-tuf.md`), `avertizare/` (`T2c-cyber-universe.md`, `T2e-laborator-tuf.md`).
