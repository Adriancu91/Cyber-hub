# Office în OS — ce scoatem curat din COS și K.G.B. (centru, 5 dec 2026, 21:05)

Cerut de Adrian (20:49): „vezi ce poți să scoți curat din COS (Cyber Office Studio) și K.G.B. (Kronos Global Business) să le pui în OS; **nimic din Suran**”.

## Ce am găsit (doar citire, nimic schimbat în cele două depozite)
| Depozit | Ce e | Se poate pune în OS? |
|---|---|---|
| `Adriancu91/K.G.B` (public, ultimul commit 13 nov) | **Rust**, ~70 000 de rânduri: nucleu (`kgb-core`, `kgb-store`, `kgb-net`) + 23 de module; interfața Tauri/WebView pentru Windows | **DA — sursa principală.** Modulele sunt logică pură: niciunul nu folosește direct discul sau firele; dependențe doar serde / serde_json / uuid. Licențe verificate în `LICENSES.md`: nimic GPL/AGPL. Proprietar (Adrian). Testele trec pe Linux (verificat de centru: calc, planner, notes, business, sheets) |
| `Adriancu91/cyber-office-studio` (privat, v0.9.6, 11 nov) | Electron + React/TypeScript, 27+ biblioteci npm (editor de text, PDF, OCR) | **Doar ca model**: lista de funcții, cercetarea (`CERCETARE.md`), fișierele de test `.docx` / `.xlsx`. Codul JS nu rulează în OS (n-avem motor JavaScript și nici nu-l vrem) |

## Ce NU intră (Suran + ce ține de Windows)
- `suite/src/erp/` din COS (ERP Suran) și `suiteExtras: erp`; `Propunere gestiune stoc.md`; orice fișier cu Suran / DEEE / SIATD / EWC / borderou / Anexa 3.
- `app/cos/` din K.G.B. (copia interfeței COS, conține bucăți Suran) și toată partea Tauri / WebView2 / `windows-sys`.
- `kgb-net` (iroh + tokio: prea mare; OS-ul are rețeaua lui).
- Depozitul privat COS nu se copiază în hub (hub-ul e public).

## Planul (în ordine)
1. **Adaptor de nucleu**: `kgb-core` + `kgb-store` pe OS — salvarea pe disc / stick în loc de Windows (`MoveFileExW` → redenumirea atomică a OS-ului), ceasul OS-ului în loc de `now_ms`. Modulele rămân neschimbate.
2. **Module mici, fără dependențe străine**: `kgb-calc`, `kgb-notes`, `kgb-planner`, `kgb-contracts`, `kgb-vault`. Unde există deja unealta TUF (calculator #15, notițe #17, agendă #58), logica K.G.B. devine motorul ei; interfața rămâne a OS-ului.
3. **Documente**: `kgb-write`, `kgb-docs`, `kgb-pdf`, `kgb-extract` — depind de zip / quick-xml / lopdf / hayro (MIT/Apache); întâi se verifică dacă merg fără `std` sau prin stratul `std` al OS-ului.
4. **Foi de calcul**: `kgb-sheets` (motor de formule ironcalc + calamine + umya) — cel mai greu; plan separat.
5. **Afaceri, generic (nu Suran)**: `kgb-business` (produse, depozite, recepții / ieșiri cu storno, facturi, TVA) — **doar dacă Adrian îl vrea**.
6. Modulele de nișă (service auto, închirieri, rețete, membri, cursuri, avize, mentenanță, piață, lucrări, echipă, știri, programări) — mai târziu, la cerere.

Reguli: codul K.G.B. e al lui Adrian (proprietar), deci se poate prelua; codul străin din dependențe doar cu licența păstrată; fiecare modul portat intră cu testele lui rulate în QEMU.
