# PREDARE → laborator-tuf: foaia pentru QEMU, acum și cu telefonul (T3-b, C-211)

**Înlocuiește** `T1g-laborator-tuf.md`. **Pagina e mai nouă** (suma: în `stare/telecomanda.md`); s-a schimbat și scriptul ei, deci semnul lui din antet se socotește din nou din fișier (funcția `headers` din `telecomanda/simulator/releu_proba.py` o face singură).
**31 dec, 13:46: OS-ul din `main` are acum toate cele trei reparații** (P6-722 – P6-724), deci probele se rulează cu `--rotita` și `--meniu`, ca mai jos; pagina e aceeași ca la 11:03.
**Ce e nou în pagină:** (1) pe telefon, cu tastatura deschisă, „Comenzi” se deschide din prima atingere (până acum prima se pierdea); (2) fișierele alese deodată pleacă în ordinea din listă; (3) **31 dec:** treptele rotiței pleacă întregi și după un touchpad. Protocolul și releul: neschimbate.
**Releul adevărat rămâne cum e.** Pagina se pune pe el numai la nota centrului și cu „da”-ul lui Adrian la voi.

## De probat: OS-ul din `main`, în QEMU, pe copia releului
Ce are program se face singur. Toate cer Playwright cu Chromium; OS-ul se construiește cu `tools/build.sh`; porturile le aleg ele.

| Nr. | Ce | Bine înseamnă | Aici, în cloud |
|---|---|---|---|
| 1–7 | `python3 telecomanda/simulator/proba_t1g.py --rotita --os <dosar>` (~3 minute): legarea, controlul, textul, fișierele, fila ascunsă, reluarea, ca de pe un calculator | „proba: OK” | trece |
| 8–10 | `python3 telecomanda/simulator/proba_t3b.py --rotita --os <dosar> --poze <dosar>` (~2 minute): telefonul imitat; editorul și Kronos deschise și scrise cu degetul; controlul luat și refuzat când apare lista automată; cele 4 cifre | „proba: OK” | trece, de 2 ori |
| 10a | `python3 telecomanda/simulator/proba_t3c.py --meniu --os <dosar>` (~2 minute): etichetele de pe bară, colțul ferestrei, marginea ecranului, meniul Start | „proba: OK” | trece, 3 din 3 |
| 10b | aceeași, cu `--mare`: OS-ul la 1920 × 1080 (placa `bochs-display` din QEMU) | „proba: OK” | trece |
| 10c | `python3 telecomanda/simulator/proba_t2g.py --os <dosar>` (~1 minut): rotița și două degete peste discuția cu Kronos | „proba: OK” | trece |
| 10d | **nou, 31 dec:** `python3 telecomanda/simulator/proba_t1h.py --os <dosar>` (~1 minut), și cu `--mare`: fereastra trasă, octeții pe cadru, meniul peste Kronos mărit. Pe un `main` de la P6-728 încoace adăugați `--mutare` (`T1h-mutare.diff` e legat din 31 dec) | „proba: OK” | trece, în amândouă felurile |
| 11 | `xvfb-run -a python3 telecomanda/simulator/proba_t3b.py --os <dosar> --minute 11` | „proba: OK” | trece |
| 12 | de mână, în Firefox: legarea, „Verifică”, un rând scris, un fișier dus și luat | la fel ca în Chromium | neprobat |
| 13 | cifrele din antet la mouse, scris, fereastră trasă | doar scrise. Predicția mea la 1280 × 800, cu KVM: ≥ 13 cadre / s, 65 % | doar pe procesor emulat |
| 14 | dacă aveți un telefon la îndemână, pe copia de probă: tastatura lui deschisă, o atingere pe „Comenzi” | panoul se deschide din prima | doar imitat |

Predicția mea: 1–11 din prima, 88 %. Pe `main` din 31 dec, 12:35 (`027f6cf`), trec toate aici, și 11.
**Pe un `main` mai vechi de P6-722** S12 (10a) pică uneori, iar `--rotita` și `--meniu` nu se potrivesc: rulați pe unul mai nou.

## Un rând la rezultat, vă rog
Dacă `telecomanda` sau `telecomanda-cec3` mai cad după P6-693 (reparația e în `main` din 30 dec, 11:02): rândurile cu `telecomanda:` din jurnalul serial al acelei rulări.

## Ce așteaptă încă legarea din OS
`schimb/` în forma T1-d (`T1d-laborator-tuf.md`), `legari/` și `plafon/` (`T5-`, `T6-laborator-tuf.md`), `avertizare/` (`T2c-cyber-universe.md`, `T2e-laborator-tuf.md`).
