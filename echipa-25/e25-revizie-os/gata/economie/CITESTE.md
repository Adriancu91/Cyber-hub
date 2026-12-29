# `proba` (C-213, U5) — din „CERERE DE PROBĂ” lista pentru stick, verificată

Scrisă de `e25-revizie-os` pentru centru (nota 2026-12-24 19:04). **Doar citește** hub-ul și o clonă a depozitului OS și **tipărește**:
nu scrie pe stick, nu pornește nimic, nu atinge chei. Python 3, fără biblioteci noi (plus `rustc`, pe care îl cere deja `tools/verifica-rand.py`).
În `centru/unelte/` o mută doar centrul, după verificare.

## Folosirea
```
python3 -I proba.py --hub <clona hub> --os <clona OS> <commit>[:<etichete>] [<commit>[:<etichete>] ...]
        [--pe <commit de pe stick>] [--ceas N] [--ore-max N] [--reia N] [--raport-pana AAAAMMZZ-HHMM] [--fara-punct] [--permite <cuvânt>]
```
- `<commit>`: commit-ul unei linii `CERERE DE PROBĂ:` din `stare/cyber-universe.md`; se ia cea mai nouă versiune a fișierului (din istoria hub-ului) care încă o are.
- `:<etichete>`: rândurile cerute, cu etichetele cererii (`r,b`, `M,Z`); o cerere fără etichete își numără rândurile `1, 2, …`; fără etichete = toate.
  `(Z) același + \` --x\`` = rândul primei etichete + cuvintele.
- `--pe`: versiunea de pe stick; regulile vin din **sursele ei** (`ciclu.rs`, `auto.rs`, `tools/verifica-rand.py` scoase cu `git show`). Implicit: ultima cerere dată.
- `ceas N`: cel din cerere; dacă cererea nu are, `--ceas` e obligatoriu; un `--ceas` diferit de al cererii = refuz.

## Ce face, în ordine
1. Rândurile **literă cu literă** din cerere (spațiile duble strânse ca în `verifica-rand.py`; rândurile prescurtate cu `…` nu sunt luate).
2. Lista: setările (`ceas`, `ore-max`, `reia`), apoi `antrenare punct-513` · rândurile · `antrenare punct-513` (fără, cu `--fara-punct`). LF la fiecare rând.
3. Fiecare rând judecat de **codul lui `ciclu.rs` / `auto.rs`** al versiunii de pe stick (prin `verifica-rand.py` de acolo); limitele listei din aceleași surse:
   `ceas` 1–`MAX_MINUTES`, `ore-max` obligatoriu peste `TRAIN_513_STEPS_SHORT` pași, cel mult `MAX_BOARD_TESTS` teste pe placă, `reia` 1–`MAX_RESUMES`.
4. **Cuvintele oprite** (refuz): `antrenare punct-nou`, `antrenare copiaza-pachet`, `antrenare model-513`, `antrenare roteste`, `ramai`,
   `--punct-513` fără `--nefinit-unde`. `--permite <cuvânt>` le lasă să treacă, scris `PERMIS DE MÂNĂ` (doar cu o hotărâre a centrului).
5. **Potrivirea cu pachetul de pe disc** — ce a lipsit la DP: din cel mai nou raport din `rezultate/os-automat/` care spune ce pachet e pe disc
   (`reteta N are faza pe bucati (K = k)`, `pachetul /disk/antrenare/pachet: reteta N, faza pe bucati X s`, `(fara faza pe bucati)`).
   `--ferestre-pachet` fără `--faza-bucati` pe un pachet cu bucăți = refuz („va fi REFUZAT pe placă”), invers la fel; un raport mai nou cu
   `antrenare copiaza-pachet` = refuz (pachetul poate fi altul).
6. **R10-1:** un rând cu `--nefinit-unde --punct-513` trebuie să fie rândul reluat din punct (cel mai nou raport cu `REIAU de la punctul`) +
   `--nefinit-unde`; se compară coada rândului de la `--lot-513` (acolo stă ce ține semnătura punctului: pașii, rata, pachetul, fazele).
7. Tipărește lista între două linii, cu numărul de octeți și sha256 (pentru recitirea de pe stick), apoi **ce rămâne de verificat cu mâna**:
   versiunea de pe stick, laboratorul LIBER, niciun job Kronos `in_lucru`, rândul din registru, recitirea, pachetul.
Cod de ieșire: 0 = lista e bună; 1 = refuzată (fiecare motiv tipărit); 2 = unealta n-a putut rula.

## Proba pe date adevărate (`PROBA-AZI.txt`)
| Cererea | Ce a dat | Ce a scris centrul |
|---|---|---|
| DP: `8890844:r,b ca2d946:m,a --ceas 90 --pe ca2d946 --raport-pana 20261224-1755` (ce ar fi spus la 17:55) | lista `ceas 90` · `punct-513` · (r) (b) (m) (a) · `punct-513`, **700 de octeți**; **REFUZAT (4)**: „pe disc reteta 1 are faza pe bucati: randul va fi REFUZAT pe placa” (din raportul `…-1624`) | lista de 700 de octeți (`placa/COADA.md` 17:56); pe placă: `NU A RULAT … faza pe bucati (K = 4)` la toate patru (`REZULTAT.md`) |
| M-1: `fa2e17d:1 --raport-pana 20261224-1840` | `ceas 120` · `punct-513` · `test-placa --ram-vram --stare-ram` · `punct-513`, 83 de octeți; GATA | aceeași listă (`placa/COADA.md` 18:42) |
| NaN: `be9219b --ore-max 4 --reia 2` | `ceas 30` · `ore-max 4` · `reia 2` · `punct-513` · rândul Q-25 + `--nefinit-unde` · `punct-513`, 257 de octeți; R10-1 trece (= rândul reluat în `…-1624`); pachetul cu bucăți se potrivește; GATA + NOTA despre `reia` | nota 18:43 / 18:44: lista reluării de la 16:03 (`ore-max 4`, `reia 2`), fără `punct-nou`, `ceas 30`, `punct-513` primul și ultimul |
Lista NaN nu e încă scrisă de centru în hub: `ore-max 4` și `reia 2` le-am pus după lista de la 16:03 (`placa/COADA.md` 15:56); dacă centrul nu le vrea, le lasă afară.

## Testele pe un hub inventat (`teste/test_proba.py`, ieșirea în `teste/IESIRE.txt`)
`python3 -I teste/test_proba.py <clona OS> be9219b`: un hub git inventat (două versiuni ale stării, rapoarte inventate), 18 cazuri — etichete,
„același +”, fără etichete, ceasul, rândul lung fără `ore-max`, `--punct-513` fără / cu `--permite`, pachetul în ambele sensuri, `copiaza-pachet`
mai nou, `--raport-pana`, R10-1 bun / greșit, cinci teste pe placă, eticheta lipsă, cerere fără rând. **18 / 18 DA.**
Din trecerea 12 (2026-12-24 20:45): cazul 19, rândul cu `--nefinit-unde --scara-513 8192` (R12-2: unealta veche îl refuza greșit pe motivul R10-1).
`python3 -I teste/test_proba.py <clona OS> be9219b <commit OS cu R12-1>` → **19 / 19 DA** (fără al treilea argument cazul 19 e sărit).

## Cererea `638d03c` (proba (b), `--scara-513`) — `PROBA-638d03c.txt`
Pe `638d03c3` unealta se oprește cu codul 2: `verifica-rand.py` al acelei versiuni nu se mai compilează (R12-1, `RUNDA-5.md` trecerea 12).
Cu `--pe` un commit local = `638d03c3` + R12-1 dă lista: `ceas 30` · `ore-max 4` · `punct-513` · rândul Q-25 + `--nefinit-unde --scara-513 8192` ·
`punct-513`, 267 de octeți, R10-1 trece. Pe stick merge `638d03c3` (sau cel reparat): lista e aceeași, regulile listei sunt aceleași. Atenție: rândul „versiunea de pe stick = 6e037e2” din fișier numește commitul meu local, care nu există în depozit: pe stick se verifică versiunea adevărată.

## Ce nu face (cu mâna, mai departe)
Nu vede ce e de fapt pe stick sau pe disc (doar ce spun rapoartele urcate în hub); nu citește `laborator-ocupat.txt` și coada Kronos;
nu știe dacă o cerere vrea liste separate (ex. M-1 și M-2, „fiecare cu `ceas 120`”): alegi rândurile prin etichete; nu judecă aprobările.

## Trecerea 22 (2026-12-25): două reparații
- **R22-1:** de la P6-610 (`432463b0`) `verifica-rand.py` citește `kernel/Cargo.toml`; `proba` îl copiază acum (cu `Cargo.lock`). Fără el, pe orice OS de azi totul ieșea „nu a fost judecat”.
- **R22-2:** cererile de forma „(Z) același cu `X` înainte de `Y`” (cererea `8da513c`) sunt citite: X se pune înaintea capătului Y al rândului de bază.
- Testele: `python3 -I teste/test_proba.py <OS> be9219b 8da513c4 8da513c4 3c7a01ab` → **22 / 22 trec** (`teste/IESIRE.txt`). Pe cererile adevărate: `PROBA-8da513c.txt`, `PROBA-3c7a01a.txt`.
- R24-1 (25 dec, trecerea 24): o etichetă cu cratimă, `(Z-R3)`, nu era văzută; rândul ei se pierdea fără niciun cuvânt și lista ieșea „GATA” doar cu (Z). Acum `(X-Y)` e etichetă, iar cuvintele de după „același cu / același +” pe care nu le ia nicio etichetă opresc unealta (cod 2), în loc să fie sărite (testele 21, 22).
## Trecerea 27 (2026-12-25): R27-1
- **R27-1:** pe linia de comandă o etichetă cu cratimă (`3c7a01a:Z-R3`) era refuzată („argument necunoscut”), deși R24-1 o citea în cerere: un singur rând (Z-R3) nu se putea alege, iar lista „M / Z / O + R-3” (două cereri) nu se putea scoate. Acum `<commit>:Z-R3` merge.
- Testele: `python3 -I teste/test_proba.py <OS> 738dd068 738dd068 738dd068 738dd068` → **24 / 24** (23 și 24 noi; amândouă picau înainte cu „argument necunoscut”). Lista probei pornite la 11:09: `PROBA-834e.txt` (`8da513c:M,Z,O 3c7a01a:Z-R3 --pe 3c7a01a`, 683 octeți, `60dfd93e…`).
- Atenție: pe un calculator nou `verifica-rand.py` cere biblioteca Cyber-GPU din `~/.cargo` (`cargo fetch --manifest-path kernel/Cargo.toml` în clona OS); fără ea toate cazurile ies „nu a rulat”.

## Trecerea 28 (2026-12-25): R28-1
- **R28-1:** o listă cu `reia N` și un rând cu `--punct-513` primește acum o NOTĂ: `reia` lucrează doar după o tăiere adevărată (curent, reset de mână); `ceas N` nu taie un `test-placa` care face pași (fiecare test împinge ceasul listei la 20 min, fiecare pas la 5 min). Cererea `c579448` se baza pe o tăiere de ceas care nu vine.
- Testele: `python3 -I teste/test_proba.py <OS> c579448 c579448 c579448 c579448` → **25 / 25** (25 nou; pe unealta de ieri pică). Lista cererii: `PROBA-c579448.txt` (`c579448 --pe c579448 --reia 1 --permite --punct-513`, 247 octeți, `4a69535a…`).

## Trecerea 29 (2026-12-25): R29-1
- **R29-1:** cu `ore-max N` mai scurt decât un rând cu `--punct-513` (socoteala: 0,27 s pe pas, ~54 s pe punct, ~5 min pornirea), NOTA spune pe la ce pas taie limita, că lista se închide (oprirea de urgență nivelul 1) și că `reia N` nu o reia: restul rulează doar dintr-o a doua listă cu același rând (raportul: `REIAU de la punctul …`).
- Testele: `python3 -I teste/test_proba.py <OS> e96a8e54 e96a8e54 e96a8e54 e96a8e54` → **26 / 26** (26 nou; înainte `cargo fetch` în `kernel/`, ca `verifica-rand.py` să găsească biblioteca). Lista propusă pentru proba reluării: `PROBA-TAIERE-ore-max.txt` (de două ori aceeași; 253 octeți, `a36e3d45…`; rândul PRIMIT de `verifica-rand.py` pe `e96a8e54`).

## Trecerea 33 (2026-12-26): cererea `bc5d60d` (R8P)
- `python3 -I proba.py --hub <hub> --os <OS> bc5d60d --ceas 30` (și `--pe b0448213`) → ambele rânduri PRIMITE, `GATA`; lista `PROBA-bc5d60d.txt` (404 octeți, sha256 `d19661cb19a9dbc1…`). Fără schimbări în unealtă.
- Testele: `python3 -I teste/test_proba.py <OS> bc5d60d bc5d60d bc5d60d bc5d60d bc5d60d` → **30 / 30** (înainte `cargo fetch` în `kernel/`).

## Trecerea 35 (2026-12-26): patru reparații (`NOAPTE-9cc7bec.md`)
- **R35-1:** `--p-impaturit --zone-comune --greutati-o-data --fara-zone-moarte` sunt acum în afara semnăturii, ca `--nefinit-unde` și `--garda-scara`. Fără asta, P626b era refuzat greșit la R10-1.
- **R35-2:** un rând care scrie (peste 26.000 de pași, `--faza-bucati`, fără `--nefinit-unde`) e refuzat când cel mai nou raport care a citit `punct.ck` spune „fara amprenta datelor (scris inainte de K5)”. Pe placă ar fi „trecerea la simboluri … REFUZATA”. Cu `--pastreaza`, pe un OS cu R35-5, rămâne doar o notă.
- **R35-3:** `<commit>#N` alege cererea N a unui commit cu mai multe cereri (`9cc7bec` are două). Unealta scrie o NOTĂ când un commit are mai multe; înainte o lua doar pe prima, fără niciun cuvânt.
- **R35-4:** fiecare notă se tipărește o singură dată.
- **`--pastreaza`:** pune `antrenare punct-pastreaza` după primul `antrenare punct-513`. Pe un OS fără comandă: refuz.
- Testele: `R35_PE=<commit OS cu R35-5> python3 -I teste/test_proba.py <os> 9cc7becb 9cc7becb 9cc7becb 9cc7becb 9cc7becb` → **37 / 37**. Cu unealta de ieri pică 31, 31b, 32 și 33.

## Trecerea 40 (2026-12-27): R40-2 + verificarea R40-1; cererea `fab92af` — `PROBA-fab92af.txt`
- **R40-2:** `--garda-creste N` (P6-633) și `--din-deoparte N` (P6-634) nu sunt în semnătura punctului; unealta le lua drept deosebire și refuza greșit rândul `fab92af` pe motivul R10-1. Acum le scoate (ca pe `--scara-513 S`).
- **R40-1:** pe un OS fără reparația din `reparatii-5/R40-1`, un rând `--faza-bucati … --nefinit-unde --din-deoparte N` e refuzat dinainte: pe placă faza s-ar citi din `punct.ck` (azi 117.064, terminat) și rândul ar fi REFUZAT înainte de primul pas.
- `proba.py fab92af --pe 18126e15 --ore-max 1`: lista `ceas 30` · `ore-max 1` · `antrenare punct-513` · rândul · `antrenare punct-513`, **304 B, sha256 `4325c7b4…`**, REFUZAT (R40-1). Pe `18126e15` + reparația: aceeași listă, GATA. Ieșirile: `reparatii-5/R40-1/IESIRE-proba.txt`.
- `ore-max` lipsea din cerere ca setare a uneltei (cererea îl scrie în listă): fără `--ore-max 1` unealta refuză, cum trebuie. Cu `ore-max 1`, ultimul `antrenare punct-513` nu rulează (R29-1): sha-ul de la capăt se citește din Windows sau dintr-o listă următoare.
- Testele vechi: 38 / 38 (`teste/IESIRE.txt`).

## Trecerea 47 (2026-12-27) — `--acord-nou <pas>` (T47-3)
- **`--acord-nou <pas>`:** pune `antrenare punct-nou <pas>` chiar înaintea primului rând `test-placa` (după `antrenare punct-deoparte`, dacă e cerut cu `--pastreaza`). Acordul are mereu pasul. Pentru noaptea de 16 straturi: `--acord-nou 117064 --pastreaza --permite --punct-513 --permite punct.ck`. Se folosește doar cu „da”-ul lui Adrian.
- `antrenare punct-nou` fără pas e refuzat chiar și cu `--permite "antrenare punct-nou"`. La a doua pornire a aceleiași liste, el ar putea porni noaptea de la pasul 1 (T47-3, `reparatii-5/T47-3/`).
- Unealta verifică și că OS-ul de pe stick primește forma cu pas (P6-623). Ca listă de bifat, tipărește: pasul = cel din ultimul `antrenare punct-513`.
- Textul refuzului pentru un rând de peste 26.000 de pași e adus la zi după P6-645 `fe56b61` (T46-2). Testele: 41 / 42 pe `fe56b610` (`teste/IESIRE.txt`; cazul 35 nu se poate judeca pe un OS care are deja `punct-deoparte`, ca la trecerea 46).

## Trecerea 48 (2026-12-28) — `--acord-nou` doar cu un rând care scrie `punct.ck` (T48-1)
- `--acord-nou <pas>` e refuzat dacă după el nu vine niciun rând care scrie `punct.ck` (peste 26.000 de pași, fără `--nefinit-unde`). O probă scrie `punct-proba.ck` și nu folosește acordul, deci acordul ar rămâne pe disc și l-ar lua primul rând care scrie `punct.ck`, dintr-o listă de mai târziu (T48-1).
- Testele: 41 / 42 pe `75dd9e69` (`main` cu T47-3 și ZERO-ACC), cu cazul nou 38d (`teste/IESIRE.txt`). Cazul 35 nu se poate judeca, ca la trecerile 46 și 47. Lista A4 și lista nopții de 16 straturi rămân PRIMITE.

## Trecerea 49 (2026-12-28) — rândul care scrie `punct.ck` cere pazele T46-2 și T47-3 pe stick (T49-1)
- O listă cu un rând care scrie `punct.ck` (peste 26.000 de pași, fără `--nefinit-unde`) e refuzată dacă OS-ul de pe stick n-are T46-2 (P6-645 `fe56b61`) sau T47-3 (P6-647 `1bf21e7`). Unealta le caută în codul acelui commit. `cand-857j` (`bdca408`, al probei A4) n-are niciuna; `cand-857m` (`f3d94d47`) le are.
- `--permite garda-veche` lasă lista, cu o notă. Probele (≤ 26.000 de pași) nu sunt atinse.
- Testele: 45 / 46 pe `f3d94d47` + `bdca408` (al optulea argument al `test_proba.py`), cu cazurile noi 39, 39b, 39c, 39d. Cazul 35 nu se poate judeca, ca la trecerile 46–48.

## Trecerea 59 (2026-12-29) — RO59-1: `același rând + ` --x`` fără etichete (cererea `0a6c36f`, P6-663)
- **RO59-1 (blocaj pentru o pornire, sigur, probat):** cererea „fără `acc`” scrie al doilea rând ca „același rând + ` --adunare-fara-acc`”, fără etichete. Unealta de ieri nu recunoștea cuvântul „rând” și **pierdea rândul pe tăcute**: lista ieșea cu un singur `test-placa` (martorul), 294 de octeți, `GATA`. Pe placă FA-1 și FA-2 n-ar fi avut cu ce compara (pornire pierdută).
- Acum: fără etichete, „același [rând] + ` --x`” = primul rând + cuvintele; cu etichete, „rând” e primit și în formele vechi. `proba.py 0a6c36f --ore-max 1` → lista întreagă, **549 de octeți, sha256 `1c373397…8bf0`**, aceeași cu blocul din `integrare/cyber-gpu/C-216/predictie_C-216_fara_acc_proba.md` §2 (`cmp`): `PROBA-0a6c36f.txt`.
- Testele: `python3 -I teste/test_proba.py <OS> f3d94d47 f3d94d47 f3d94d47 f3d94d47 f3d94d47 f3d94d47 bdca408` → 46 / 47 (cazul nou 40; cu unealta de ieri pică; cazul 35 nu se poate judeca, ca la trecerile 46–49). `teste/IESIRE.txt`.
