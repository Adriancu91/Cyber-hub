# Repetarea probei pe pachetul nou și lista nopții 1 (`5a8c6d76…d201`) — citire de cod, sesiunea 79 (31 dec 2026, 14:27–14:33)

Doar citire: OS `cc24ac5` (candidatul nopții, `cand-908k`) și `main` `bd33e06d`; hub-ul. Nimic rulat pe placă, nimic în QEMU, nimic în depozitul OS.
Am citit trecerea 79 a `e25-revizie-os` abia după ce mi-am făcut drumurile de mai jos; la capăt spun unde ne potrivim.
Predicția pentru noapte: `PREDICTIE-N1-5a8c6d76.md`, scrisă înainte.

## 1. Repetarea probei de 200 de pași (`proba-p200b`, 13:22) față de predicțiile mele
Surse: `rezultate/2026-12-31-workstation-p200/REZULTAT-a-doua.md` (rândurile listei, citite de centru din raportul brut) și `ciclu-auto-20261231-1334.txt` (MĂSURAT).

**Cele trei rânduri de la început (`PREDICTIE-PN3-repetare.md`): 6 DA, 1 NU, 2 necitibile din hub.**
| # | Ce am scris | Ce a ieșit | |
|---|---|---|---|
| Q3-1 | ~1.513.519.000 o. ± 24.059 | 1.513.524.671 o. | DA |
| Q3-2 | niciun „SHA256SUMS vechi scos” | rândul nu e în rezumatul centrului; raportul brut e doar pe stație | nu se poate citi |
| Q3-3 | 42 deja pe disc + 1 copiat (`reteta.json`, 24.059 o.) — nu 41 | 42 + 1, `reteta.json` 24.059 o. | DA |
| Q3-4 | `38 bucati in SHA256SUMS` la copie | 38 de bucăți la `verifica-pachet`; rândul copiei nu e citat | nu se poate citi |
| Q3-5 | `GATA … PACHET BUN` (90 %) | da | DA |
| Q3-6 | `BUN … reteta 1, 16 x 768 (12 capete), context 512, lot 6 x adunare 4, 625 min (bucati 250, K 4)` (90 %) | la literă | DA |
| Q3-7 | `ATENTIE … 12 x 768` vechi poate apărea, fără să schimbe verdictul | a apărut, BUN | DA |
| Q3-8 | `punct-513` la ambele capete 117064 `20a67755…1c8c` | da | DA |
| Q3-9 | primele trei rânduri ~6–10 min | ~5 min (18,6 s + 268 s + `punct-513`) | **NU** (mai repede; copia doar recitește) |

**Rândul plăcii (`PREDICTIE-PN-08988c7.md`): 8 / 10.**
Q-2 (forma din rețetă, 16 straturi), Q-3 (niciun `marit`, niciun `proba DP`, rândul `referinta probei DP` r. 560), Q-4 (`forma din reteta (L5, P6-605)`, INCAPE),
Q-6 (`liber dupa arena 1280 MiB`), Q-7 (aceeași sumă, niciun model nou), Q-8 (pierderea și sumele altele decât ale martorului), Q-9 (349,005 ms față de 347,995: +0,29 %), Q-10 (0 refuzate): **DA**.
- **Q-1 NU:** `BUN` da, dar nu „în primele ~2 minute”: `verifica-pachet` cu nume citește de pe stick și a ținut 268 s.
- **Q-5 NU, și o îndreptare a mea (sigur, urmărit în cod):** textul `(fara --punct-513: niciun punct de control)` **nu** încheie rândul pașilor. Pe `cc24ac5` apare
  doar într-o oprire de urgență (`gpu_i14.rs` r. 22742–22745, ramura `urgent_stop`). Am scris greșit în `P705-08988c7.md` r. 39 („Dovada în raport”) și în `P717-cc24ac5.md` r. 59
  că e dovada. **Dovada bună a unei rulări fără puncte** e: niciun rând `punct de control dupa pasul …` (r. 22424) și niciun `punctele de control (--punct-513 …)`
  (r. 19197 / 19248 / 19289), plus aceeași sumă la `antrenare punct-513` de la capete. Pe proba de azi amândouă țin (grep în ciclul 1334: zero astfel de rânduri). Concluziile acelor două fișiere nu se schimbă.

## 2. Lista nopții 1 `LISTA-NOAPTEA-1-PACHET-NOU.txt` (795 o., `5a8c6d76…d201`, recitită acum) — **„sigur”**
**(a) Punctul 117.064 nu se poate pierde — sigur, urmărit de două ori.**
- Rândurile 4–6 (`copiaza-pachet`, `verifica-pachet`, `punct-513`) nu ating `punct-513/` (văzut azi la 13:22: aceeași sumă la capete).
- `punct-deoparte` (`antrenare_model513.rs` r. 982–1066): doar citește `punct.ck`; scrie `.nou`, recitește, redenumește doar la aceeași sumă; o țintă existentă nu o rescrie niciodată
  (aceeași sumă = „deja deoparte”, alta = NU). Loc: cere 1.122 + 64 MiB.
- `punct-nou 117064` (r. 646–708): scrie doar `acord-punct-nou.txt`; după un NU al copiei sau un pachet nebun e REFUZAT (r. 633–640; flagurile se șterg la începutul fiecărei liste, `auto.rs` r. 268–271);
  și e refuzat dacă `verifica-pachet` ar veni după el (RO73-3, `auto.rs` r. 329–340) — aici vine înainte.
- Rândul 1 (`gpu_i14.rs` r. 19195–19300): `ckpt_513_find` nu-și găsește punctul (cel de pe disc e de 12 straturi, altă semnătură) → `ckpt_513_guard` (r. 24550–24588):
  forma diferă (12 / 16), deci modelul scos nu ajunge; doar acordul pentru exact acel pas și acea semnătură îl lasă, și e mutat în `acord-punct-nou-folosit.txt` → `pornesc de la pasul 1`.
  Primul lucru scris peste `punct.ck` e punctul 4.000 al nopții (scriere sigură `.nou` / `.vechi`, `recover` R36-2 la r. 19200–19207).
- **Toate cele 7 rânduri `test-placa` / `antrenare …` sunt pe lista albă a lui `cc24ac5`** (`auto.rs` r. 723–745); rândul plăcii: `verifica-rand.py` pe `cc24ac5` → **PRIMIT**
  (refăcut de mine); cele două rânduri ale nopții sunt identice la octet, iar rândul listei (c) e același.

**(b) Cele două rânduri, faza pe bucăți → faza pe simboluri — sigur pe cod.** Rândul 2 găsește capătul fazei pe bucăți al rândului 1 (`from_patches`, r. 19240–19245),
ia m, v, pasul AdamW și ceasul mai departe. Pe un pachet de 16 straturi fără `--mareste-16` forma vine din rețetă (văzut pe placă azi, PN-1).

**(c) `ore-max 12` — ajunge, cu o rezervă mică (CALCUL din MĂSURAT, probabil).**
- Ceasul rețetei: 625 min, fără scrierea punctelor (P6-719). Pași: 15.000 s / 116,3 ms (A3) ≈ 128.976 pe bucăți + 22.500 s / 350,5 ms (azi) ≈ 64.186 pe simboluri = **~193.200** (cu medianele 195.245): sub 196.607, deci oprirea vine la buget.
- Puncte: ~50 × **1.446 MiB** (12 × 126.383.616 o.) × ~61,8 s (48 s pentru 1.121 MiB la noaptea din 20 dec) ≈ **52 min**. Rândurile de început ~7 min (azi: 18,6 s + 268 s; copia deoparte ~1 min). Pornirile celor două rânduri ~3–4 min fiecare (azi ~183 s în afara pașilor).
- **Total ≈ 691 min ≈ 11 h 31 min**, ± ~10 min. `ore-max` se numără de la începutul listei, iar după o pană din nou de la pornirea reluată (`urgenta.rs` r. 768–771, chemat la fiecare pornire, `auto.rs` r. 256): o pană nu scurtează fereastra.
- **12 h lasă ~29 min rezervă.** Pornită la 19:00, lista ar fi tăiată exact la 07:00, ora la care Kronos vrea stația înapoi. 13 h dă ~89 min, dar poate ține stația până la 08:00. O tăiere `ore-max` e curată (punctul scris, lista (c) reia), dar cere încă o pornire. Alegerea e a centrului și a lui Kronos; codul merge la fel cu oricare.

**(d) Ce n-a fost văzut niciodată pe placă în acest rând (de citit în primele 30 de minute):** ferestrele adevărate ale pachetului nou (azi au fost loturi sintetice);
acordul folosit de un rând de altă formă (QEMU da, placa nu); puncte de 1.446 MiB (până acum 1.121); trecerea la simboluri pe datele adevărate la 16 × 768 (A3 a trecut-o pe 4.000 de pași); ~50 de puncte într-o rulare.

## 3. Pana și reluarea — sigur pe cod (`reluare.rs` pe `cc24ac5`, `decide` r. 130–166), cu cazurile care nu se reiau
| Când cade | Ce face `reia 2` | Ce faci |
|---|---|---|
| în rândul 1, **înainte de punctul 4.000** (~primele 13 min ale lui) | nu reia: pe disc e punctul de 12 straturi, al altui rând (r. 157) → INTRERUPT, lista ESUAT; nimic scris, acordul consumat | pui **din nou lista nopții 1**, neschimbată: copia spune „deja deoparte” (aceeași sumă), acordul se scrie iar. **Nu** lista (c): ar fi refuzată (T46-2, fără acord) |
| în rândul 1, după un punct | reia rândul 1 din punct, apoi rândul 2 | nimic |
| în rândul 2, înainte de primul lui punct | reia rândul 2 din capătul fazei pe bucăți (`change`, r. 154) | nimic |
| în rândul 2, după un punct | reia rândul 2 (antetul `== [10/12]`, R74-1 reparat în `cc24ac5`) | nimic |
| în timpul scrierii unui punct | `recover` pune înapoi ultimul punct întreg; reia de acolo | nimic |
| în rândurile 4–8 (copii, acord) | nu reia (nu e un rând de antrenare) → INTRERUPT | lista nopții 1 din nou (vezi R79-1) |
| a treia pană / tăiere `ore-max` | — | lista (c) `f9f48844…bcbd` |

Confirm, independent, **RO79-2** al `e25-revizie-os` (primul rând al tabelului) și ce spune el: lista nopții 1 neschimbată, nu (c).

**R79-1 (de știut, sigur pe cod; nu cere cod nou înainte de pornire):** o pană **chiar în timpul copiei deoparte** (rândul 7, ~1 min) lasă
`deoparte/punct-513-pas117064.ck.nou`. Codul nu-l șterge niciodată (r. 1012–1013, „il poate sterge doar omul”), deci orice listă a nopții 1 pusă după aceea spune
`punct-deoparte: NU: a ramas … .nou` → `punct-nou` REFUZAT (T54-1) → rândurile REFUZAT, ESUAT. Punctul rămâne neatins, dar **noaptea nu mai pornește până ce un om șterge fișierul `.nou`**
(din terminalul OS-ului, cu „da”-ul cuvenit). Probabilitatea e mică (un minut din ~11,5 ore). La fel, o pană între `punct-nou` și pornirea rândului 1 lasă acordul pe disc, nefolosit:
fără pierdere (copia există), iar lista nopții 1 pusă din nou îl rescrie.

**R79-2 (mărunt; confirm RO79-3):** `antrenare model-pe-stick` fără pas copiază toate modelele de lângă punct; cele vechi spun „DEJA PE STICK”, dar fiecare e recitit de pe disc și de pe stick
(stick-ul a citit azi ~5,6 MB/s). Durează, dar e după noapte: o tăiere acolo nu strică nimic.

## 4. Unde mă potrivesc cu `e25-revizie-os` (trecerea 79, citită după)
Același „sigur” pe punctul 117.064 și pe copie, același RO79-2, aceeași rezervă mică la `ore-max 12` (eu ~29 min, ea ~20 min). Eu adaug R79-1 (`.nou` rămas după o pană în copie),
cifra 1.446 MiB pe punct și faptul că 12 h se potrivesc cu ora 07:00 a lui Kronos.
