# e25-revizie-motor, sesiunea 73 (30 dec 2026, 14:31–14:34, cloud, fără placă, doar citire)

Citite: OS `b976dc1` → `7cfb89d` (candidatul `cand-908g`) și `main` `c8422238`; Cyber-GPU `e1006ac`; în hub
`integrare/cyber-gpu/C-216/regula_C-216_proba20.md`, `LISTA-PROPUSA-20x768.txt` (630 o., `ec554a6c…0cdb3`),
`raspuns_C-216_P683_confirmare.md`. „Sigur” = drumul urmărit de două ori (două locuri diferite din cod care spun același lucru).

## 1. Candidatul `7cfb89d` față de `b976dc1`, pentru noaptea de 16 × 768

| Întrebarea | Răspunsul | |
|---|---|---|
| Se schimbă ceva pe drumul plăcii? | Nu. `git diff b976dc1 7cfb89d` nu atinge `kernel/src/drivers/`, `kernel/src/shell/` (lista, `ciclu.rs`, `punct_control.rs`, `auto.rs`) și nici `Cargo.toml` (biblioteca Cyber-GPU tot la `29fecfc`). Ce se schimbă: `mem/frame.rs` (B-007), interfața (`ui/`, `syscall/ui.rs`), programe noi (`kronos-antrenare`, `kronos-rezuma`, `kronos`), teste QEMU din `main.rs` (doar `test_kronos_window`, `test_telecomanda`) și `net/telecomanda.rs` (doar un contor sub `cfg(feature = "test-telecomanda")`). | **sigur** |
| B-007 (`frame.rs` r. 356–362, 392–394) poate strica noaptea? | Nu: cadrul 0 nu mai e dat nimănui (4 KiB mai puțin), iar o eliberare a lui e refuzată cu un rând în jurnal. Pe lista nopții se pornesc totuși programe după ce s-a luat multă memorie (`/bin/agent veghe` la începutul listei, `auto.rs` r. 93; `/bin/kronos` pe rândurile `run kronos`, `ciclu.rs` r. 5158): acolo B-007 putea, rar, să facă un program să cadă la pornire pe `b976dc1`. Cu `7cfb89d` nu mai poate. | **sigur** (reparația); **probabil** (că pe `b976dc1` ar fi lovit un rând `run kronos`: n-a lovit în 7 nopți) |
| „Antrenare Kronos” (`kronos-antrenare.rs`) poate atinge punctul? | Nu: cere shell-ului doar `antrenare punct-513`, care citește punctul în bucăți de 4 MiB pentru suma SHA-256 (`punct_control.rs` r. 656–676, `file_sha`: doar `fs::read`). Și nu poate rula în timpul nopții: lista de pe stick rulează la pornire, **înaintea** desktopului (`auto.rs` r. 3). | **sigur** |
| Scrie ceva nou în `/disk/antrenare/`? | Nu (aceleași fișiere din `shell/` ca la `b976dc1`). | **sigur** |

**R73-1 (pentru centru):** pentru placă, `7cfb89d` = `b976dc1` (aceleași programe, liste, registre, aceeași bibliotecă); în plus închide B-007
pentru programele pornite din listă. Bancul TUF: `cand-908g` „candidat bun” (11 scenarii, `laborator-tuf/teste-os.md` r. 7). Din citirea mea nu
există niciun motiv de motor să rămânem pe `b976dc1`; alegerea e a centrului. N-3b se citește tot în primele minute ale nopții (R71-1).

## 2. Proba 20 × 768 (Cyber-GPU 556): citită înainte să existe `--mareste-20`

Cifrele lui T556 le-am refăcut independent din cifrele MĂSURATE la 16 straturi (CALCUL, cu mâna): lansările cresc liniar cu
straturile — martorul 156·L + 81 (2.577 / 3.201), `act` +4·(L−1) (60 / 76), `ln` +8·(L−1) (120 / 152), fără `acc` −1 — și octeții unui pas
= 48 · lansări + 24 · L când e pornit `act` sau `ln` (126.960, 132.720 la 16; **161.376 și 165.024 la 20**: la octet ca T556). Lipsa față de
128 KiB: 30.304 / 33.952 o. — la fel. `-pmax` (doar la rândul 2): la 16, 32 → 17 producători = 15 × 1.179.648 o. (= 19.592 − 2.312 KiB
MĂSURAT, R-4 a doua); la 20, 40 → 21 = 19 × 1.179.648 o. = 21,38 MiB, deci poarta OS ~1.243 la rândul 2 și ~559 la rândul 1 (doar −1 MiB pentru
zona de 1 MiB). De acord cu §2 al regulii. Tranzitul: 74.240 B la orice adâncime (formula mea din P683-RAPORT nu depinde de L) — de acord.

### Ce am găsit (de dus înainte de commit-ul `--mareste-20`)

**R73-2 (sigur) — ordinea cuvintelor din lista propusă: ambele rânduri ar fi REFUZATE înainte de primul pas.** OS-ul ia cuvintele de la
capătul rândului într-o ordine fixă: întâi `--adunare-fara-acc` (trebuie să fie **ultimul cuvânt**), apoi `--ln-comun`, apoi `--act-comun`, apoi
`--rata-pe-pas` (`ciclu.rs` r. 316–343, comentariul r. 320–321: „`--act-comun` și / sau `--ln-comun` … înaintea lui `--adunare-fara-acc`”). A doua
cale, verificatorul rândului, spune la fel și dă motivul pe ecran (`ciclu.rs` r. 1384–1388, mesajul FA: „stă doar la sfârșitul rândului”).
Lista propusă are `… --rata-pe-pas --adunare-fara-acc --ln-comun` și `… --adunare-fara-acc --act-comun --ln-comun`: `--adunare-fara-acc` nu e la
capăt → rândul nu se recunoaște. Nimic scris, nimic trimis (refuzul vine înaintea arenei), dar proba se pierde. Lista R-4 a doua, care a mers
pe placă, avea ordinea bună (`--rata-pe-pas --act-comun --ln-comun`); la ea s-a adăugat `--adunare-fara-acc` la mijloc în loc de capăt.
**Lista cu ordinea bună** (aceleași cuvinte, doar `--adunare-fara-acc` mutat la capăt): `sim-lista20/LISTA-20x768-ordinea-buna.txt`, 630 o.,
`29342b8c9bceaf3c9f652104bda63869d3ccaa5830961e1c0d492a9167d76517`. Modelul ordinii, scris de noi: `python3 -I sim-lista20/ordinea.py <lista>` —
pe lista R-4 a doua TOATE PRIMITE, pe cea propusă ambele REFUZATE, pe cea bună TOATE PRIMITE. **A treia dovadă, cu codul nucleului:**
unealta OS-ului `tools/verifica-rand.py` (pe `c8422238`, cu `--mareste-20` înlocuit cu `--mareste-24` doar pentru unealtă, fiindcă cuvântul
nou nu există încă): lista propusă → ambele rânduri `REFUZAT`, motivul FA de mai sus; lista cu ordinea bună → ambele `PRIMIT`.
„Sigur” definitiv îl dau pe commit-ul `--mareste-20` (cuvântul nou intră în aceleași potriviri).

**R73-3 (sigur) — `--mareste-20` nu poate fi o copie a lui `--mareste-24`: mărirea „printre” nu merge de la 12 la 20.** Pachetul de pe disc dă
modelul de **12** straturi (`gpu_i14.rs` r. 16215: un model din rețetă de alt număr de straturi decât `M513` e refuzat, afară de 16 → 24), iar
`--mareste-24` merge 12 → 24 dintr-o dată (`grow_to_513`, r. 14802–14806). OS-ul mărește cu `Placement::Spread` (r. 16228–16229), iar în
Cyber-GPU `grow_map` cere ca numărul de straturi vechi să se împartă exact la cele noi (`model_mare.rs` r. 845–847): 12 → 16 (4 noi) și
12 → 24 (12 noi) merg, **12 → 20 (8 noi; 12 nu se împarte la 8) dă eroarea „marire: printre cere impartire exacta”**. Regula și starea OS-ului
scriu „16 → 20”, dar pe acest pachet nu există un model de 16 de pornire. Căile, de ales de Cyber-GPU / OS (și de Kronos, dacă proba devine
vreodată antrenare): (a) două măriri, 12 → 16 → 20 (ambele „printre”, k = 4 la fiecare); (b) un alt fel de așezare (`Placement::Top` sau
una nouă); (c) un pachet de 16 straturi. Pentru proba de încăpere și mers memoria nu depinde de cale; P20-0 („aceeași sumă a greutăților
mărite la ambele rânduri”) rămâne valabil pe oricare.

**R73-4 (sigur) — ce trebuie să atingă `--mareste-20` în OS, ca proba să nu se oprească în altă parte** (lista mea de verificat pe commit):
1. `gpu_i10.rs` r. 112–120, `push_bytes`: zona de 1 MiB e dată azi doar la `--mareste-24` sau la perechea `act` + `ln`. Rândul 2 o primește
   oricum (are perechea); **rândul 1 (doar `ln`) ar primi 128 KiB** și s-ar opri cinstit la P6-307 — `--mareste-20` trebuie pus în condiție
   (cum scrie și Cyber-GPU §2).
2. Potrivirile cuvintelor: `ciclu.rs` r. 396, 403 (`--p-impaturit`, `--fara-zone-moarte` după mărire), r. 410–415, r. 1486–1490 (verificatorul) și
   constructorul r. 1259–1267 (doar probă: `--pasi-513 N` ≤ limita probei, ca la 24).
3. `gpu_i14.rs` r. 16196–16218: steagul nou, „nu împreună cu” celelalte măriri, „doar într-o probă”, și excepția de la r. 16215.
4. Rândul porții (`gpu_i14.rs` r. 15974) scrie azi doar `--mareste-24` / `--mareste-16`.
5. Fără `--punct-513`, rândurile nu scriu niciun punct (ca la I16, „fără `acc`”, R-4): de reverificat pe commit doar că nu se schimbă.

## 3. Răspunsul Cyber-GPU 555 la P683-RAPORT

Citit: T555 3 / 3 (formula mea = biblioteca pentru toate d = 1…3.072; programul meu reface pe raport 48 / 48). Nimic de adăugat; pe bucăți
rămâne T553 al lor și N-3b la noapte (R72-2).

PREDARE → centru: §1 R73-1 (candidatul `7cfb89d` = `b976dc1` pe drumul plăcii, + B-007; sigur). PREDARE → cyber-gpu + cyber-universe: §2 R73-2
(lista 20 × 768 cu `--adunare-fara-acc` la capăt, `sim-lista20/LISTA-20x768-ordinea-buna.txt`), R73-3 (12 → 20 nu merge „printre”), R73-4 (ce să
atingă `--mareste-20`). „Sigur” pe probă: după commit-ul `--mareste-20`.
