# Runda a cincea, nota 13:32 (1) — `verifica_noapte` față de ce verifică OS-ul cu adevărat

**e25-revizie-motor · 24 dec 2026, 14:35–14:42 · doar citire de cod (cloud, fără placă).**
- **Unealta:** `echipa-25/e25-pachete/pachet_kronos/src/noapte.rs` (aici „U r. N”) și `src/bin/verifica_noapte.rs`, hub la `52e381e5f`; FORMAT.md §34.
- **OS:** `cand-801k` = `36dee321` (A2, noaptea 1) și `main` = `4022d32b` (P6-603). Fișierele care judecă pachetul sunt **identice** pe cele două
  (sigur: `git diff 36dee321 main` gol pentru `antrenare_pachet.rs`, `antrenare_copiaza_pachet.rs`, `date_bucati.rs`, `antrenare_reteta.rs`; în
  Cyber-GPU `f4cc9ec` → `253b531` gol pentru `run_recipe.rs`, `kfe1.rs`, `kgr1.rs`). Singurele diferențe 801k → main pe drumul acesta: amprenta
  datelor în semnătura punctelor (P6-599) și 8 micro-loturi (P6-602). Unde un rând diferă între ele, scrie.
- OS-ul verifică pachetul de **trei ori**, în momente diferite: (C) la `antrenare copiaza-pachet` (copia pe disc, `antrenare_copiaza_pachet.rs`,
  care la capăt cheamă `antrenare_pachet.rs::check`); (S) la `--start-pachet`, înaintea pasului 1 (`antrenare_mini.rs:1116-1184`); (F) la
  `--ferestre-pachet --faza-bucati`, înaintea pasului 1 (`antrenare_ferestre.rs:152-197`, `antrenare_mini.rs:1241-1357`). Un refuz la (S) / (F)
  înseamnă „NU A RULAT, nimic trimis” (`gpu_i14.rs:15494-15535`): fără pagubă pe placă, dar **noaptea se pierde**. Unealta e un al patrulea
  moment, pe Windows, **înainte de stick** — de aceea contează mai ales ce prinde (S) / (F) și unealta nu.
- „Sigur” = urmărit de două ori; „probabil” = citit o dată.

## Pe scurt
1. **Pentru B: unealta spune BUN la un start de 16 × 768, OS-ul (801k și main) îl refuză la (S)** (sigur: bucla nopții ia `train::M513`, 12 straturi,
   `gpu_i14.rs:15273`; `package_start_513` cere ca rețeta să aibă forma plăcii, `antrenare_mini.rs:1169-1174`; `load_start(&a)` e chemat cu forma
   aceea, `15486`). E L2 din `DRUMUL-B.md`, văzut acum din partea uneltei: **`verifica_noapte --forma 16x768` = BUN nu înseamnă „B pornește”.**
   Copia (C) trece și ea (verifică doar forma startului față de rețetă). Abia candidatul cu L2 face din BUN-ul uneltei un semn bun.
2. **Niciunul nu știe ce start și ce ferestre sunt cele cerute** (perechea (a): `98c154eb…` mărit + `a9e175fd…`). Ambele verifică sumele *față de
   `SHA256SUMS` din dosar*, nu față de hotărâre. Propunerea: `verifica_noapte --start <sha> --ferestre <sha>` (le scrie centrul din `DECIZII.md` /
   S232); până atunci verificarea 3 din `B-PORNIRE.md` rămâne de făcut de om.
3. Unealta e **mai strictă** decât OS-ul în 10 locuri (fișiere în plus, nume repetate, rețeta față de `argumente`, `setari_model`, `faze`, `pe_grupe`,
   `sha256` din rețetă, `sir`, mărimea startului, numerele nefinite *înainte* de stick). OS-ul e **mai strict** în 7 (vocabularul 16.384, forma plăcii,
   sirul întreg recitit, K = 4, adunarea rândului, pașii rândului, cuvintele necunoscute din comandă). Tabelul de mai jos.

## Tabelul
| # | Ce | Unealta | OS (C / S / F) | Cine refuză | Cât de sigur | Ce înseamnă |
|---|---|---|---|---|---|---|
| 1 | Rândurile `SHA256SUMS` (64 hex, „  ” sau „ *”, nume simple) | U r. 118-131 | `antrenare_pachet.rs:48-63` (C, S, F) | amândouă, la fel | sigur | — |
| 2 | Un nume de două ori în `SHA256SUMS` | refuz, U r. 132-134 | nu (`sums` nu caută repetări; `want()` ia primul rând) | doar unealta | sigur | Fără pagubă: la (C) a doua copie a aceluiași fișier cu altă sumă oprește copia |
| 3 | Cele 4 fișiere de bază | U r. 176-180, 200-204 | (C) r. 162-166, `antrenare_pachet.rs:27, 72-76` | amândouă | sigur | — |
| 4 | **`index.json` obligatoriu** | refuz dacă lipsește (U r. 33) | opțional: fără el, datele = W2 de pe disc, cu suma W2 (`antrenare_mini.rs:1303-1325`) | doar unealta | sigur | Voit (nopțile de acum au șirul lor); un pachet S181 vechi e refuzat de unealtă, primit de OS |
| 5 | Fișiere în dosar care nu sunt în `SHA256SUMS`, subdosare | refuz, U r. 168-170, 188-192 | ignorate (copia ia doar ce e listat, (C) r. 233) | doar unealta | sigur | Un `desktop.ini` / `Thumbs.db` pus de Windows lângă pachet = REFUZ la unealtă, nimic la OS. Se șterge și se reverifică |
| 6 | `SHA256SUMS` se listează pe sine / nume `.tmp` | pe sine: refuz (U r. 193-195); `.tmp`: nu | (C) r. 167-169: ambele refuzate | `.tmp`: doar OS-ul | sigur | Mărunt |
| 7 | Fiecare sumă = fișierul | U r. 181-187 | (C) r. 236-243 la copiere, recitit la capăt r. 279; (S) r. 1163-1166, 1119-1121; (F) `antrenare_ferestre.rs:157-163` | amândouă | sigur | — |
| 8 | `index.json`: nu parțial, bucățile la rând, suma = total | U r. 206-242 | (F) `date_bucati::check`, `date_bucati.rs:151-192` | amândouă | sigur | — |
| 9 | **Bucățile șirului care nu stau în dosar** (cele 27 ale lui W2) și `sha256_tot` al întregului șir | nu le vede (FORMAT §34 „ce nu verifică”); `sha256_tot` doar față de `sir` din rețetă (U r. 480-484) | (F) recitește **fiecare** bucată și `sha256_tot` (`date_bucati.rs:161-192`, `antrenare_mini.rs:1339-1343`) | doar OS-ul | sigur | Un disc cu o bucată W2 stricată trece unealta și pică la (F). Fără pagubă, noapte pierdută |
| 10 | Ferestrele în șir: început ≥ 0, început + context + K ≤ total | toate ferestrele, U r. 251-288 | KFE1 refuză începuturi negative și grupe necunoscute la citire (Cyber-GPU `kfe1.rs:116-124`); (F) `window_starts_513` doar pentru pașii ceruți de rând, cu lungimea fazei (`antrenare_mini.rs:1255-1262`) | amândouă (la 170.000 de pași = aceleași ferestre) | sigur | La un rând cu mai puțini pași decât lista, OS-ul verifică mai puțin; nu strică |
| 11 | Antetul KFE1 = rețeta (adunare, lot, context, K) | U r. 424-430 | `check_windows` (Cyber-GPU `run_recipe.rs:178-192`), la (C) `antrenare_pachet.rs:106-107` și la (F) `antrenare_ferestre.rs:173` | amândouă | sigur | — |
| 12 | `pasi` / `ferestre` / `pe_grupe` din rețetă = `ferestre.bin` | U r. 431-462 | nu (OS-ul citește din rețetă doar `comanda_windows`) | doar unealta | sigur | Prinde o rețetă scrisă pentru altă listă; OS-ul n-ar observa (dar n-ar și folosi câmpurile) |
| 13 | **`comanda_windows` = `argumente`; `setari_model`; `faze`; `sha256`; `sir`** | U r. 340-344, 378-395, 397-422, 465-473, 474-485 | nu: OS-ul citește **doar** `comanda_windows` (`antrenare_reteta.rs:23-35`) și își face singur bugetul, faza, ceasul (`run_recipe.rs:211-226`) | doar unealta | sigur | Bun: dacă rețeta se contrazice, unealta spune; OS-ul ar rula ce scrie în comandă |
| 14 | **Cuvinte pe care OS-ul nu le știe în comandă** (`--amestec-2`, o opțiune nouă a lui Kronos) | nu: refăcută din `argumente`, comanda va avea cuvântul (U r. 341; `reteta.rs:80-108`) | refuz „unknown word” / „clock-dependent mixture” (`run_recipe.rs:125-136`), la (C), (S), (F) | doar OS-ul | probabil (n-am urmărit dacă `setari_model` din unealtă refuză întâi) | O opțiune nouă în rețeta Kronos = BUN la unealtă, REFUZ la copiere. Fără pagubă |
| 15 | `\` în comandă | refuz, U r. 345-347 | refuz, `antrenare_reteta.rs:31-33` | amândouă | sigur | — |
| 16 | Rețeta 0 / 1; mărimi > 0; minute > 0 | U r. 348-366 | `run_recipe.rs:105-159` | amândouă | sigur | — |
| 17 | **K = 4 și faza pe bucăți pentru un rând `--faza-bucati`** | doar K al rețetei = K al listei (U r. 404-406, 425) | (F) cere rețeta 1 cu bucăți (`antrenare_ferestre.rs:168-171`), K de la 2 la 4 care împarte contextul (`:43-45`); cu `--rata-kronos` K = 4 (`gpu_i14.rs:15421-15428`) | doar OS-ul | sigur | O rețetă K = 2 sau rețeta 0 sub un rând de noapte: BUN la unealtă, NU A RULAT la (F) |
| 18 | **Lotul / adunarea rândului față de listă** (6 × 4 sau 3 × 8 din 12 × 2) | nu (nu știe rândul) | (F) `window_starts_513`, `antrenare_mini.rs:1244-1251` | doar OS-ul | sigur | Un rând cu `--lot-513 4` = NU A RULAT. Unealta nu poate ști |
| 19 | **Pașii listei ≥ `--pasi-513` al rândului** | nu | (F) `antrenare_mini.rs:1252-1254` | doar OS-ul | sigur | — |
| 20 | **Pașii listei ajung pentru buget** (ceasul nu se termină înaintea listei) | nu | nu: doar ≥ `--pasi-513` (rândul 19) | **niciunul** | sigur | La 170.000 de pași și ~117.000 folosiți (A2) e departe. La B (pas mai lung) și mai departe |
| 21 | Startul: KGR1, `kronos_gpt`, F32, `sursa`, `kronos.setari` / `.vocabular` / `.ordine` | U r. 505-512 | (C) `antrenare_pachet.rs:115-125`; (S) `antrenare_mini.rs:1122-1132` | amândouă | sigur | — |
| 22 | Forma startului = forma rețetei | U r. 513-519 | (C) `antrenare_pachet.rs:126-130`; (S) `1133-1137` | amândouă | sigur | — |
| 23 | **Forma rețetei = forma plăcii (12 × 768)** | nu: `--forma` e doar o așteptare dată din afară (U r. 367-371) | (S) `antrenare_mini.rs:1169-1174` + `gpu_i14.rs:15273` | doar OS-ul | sigur | **Pe scurt 1:** startul B de 16 × 768 trece unealta și copia, pică la (S) pe 801k și pe main |
| 24 | **Vocabularul = 16.384** | nu: doar > 0 și tensorii pe vocabularul fișierului (U r. 520-528) | (C) doar > 0; (S) = al plăcii (`antrenare_mini.rs:1133`) | doar OS-ul, abia la (S) | sigur | Un start făcut cu alt tokenizer: BUN, copiat, NU A RULAT |
| 25 | Tensorii (nume, forme, ordine) | U r. 531-551 | (S) `kgr1::params_for` (Cyber-GPU `kgr1.rs:252-265`) | amândouă (OS-ul abia la (S)) | sigur | — |
| 26 | **Mărimea startului = antet + 4 × parametri** | refuz la octeți în plus sau lipsă (U r. 552-556) | lipsă: refuz („fisier taiat”, `kgr1.rs:233-236`); **în plus: primit** (nu se caută capătul) | octeți în plus: doar unealta | sigur | Mărunt (octeții în plus nu se citesc) |
| 27 | Numerele nefinite din start | numărate pe Windows (`verifica_noapte.rs:24-52`) | (S) `antrenare_mini.rs:1139-1141` | amândouă; unealta mai devreme | sigur | Unealta prinde înainte de stick ce OS-ul prinde la pornire |
| 28 | Locul pe disc | nu | (C) r. 208-220; la antrenare Z4-2 (P6-595) | doar OS-ul | sigur | — |
| 29 | **Startul și ferestrele sunt cele hotărâte (perechea)** | nu | nu | **niciunul** | sigur | Pe scurt 2. Azi: verificarea 3 din `B-PORNIRE.md`, de om |
| 30 | **Startul de 16 × 768 calculează funcția celui de 12 × 768 (mărirea bună)** | nu (doar forma și finitudinea) | nu pe drumul W (doar `--mareste-16` face mărirea în OS și proba DP, P6-601) | **niciunul** | sigur | Rămân: Kronos S232 pasul 3 (notele fără niciun pas = ale startului) și pierderea pasului 1 a lui B față de A2 (`NOAPTEA-B.md` B-2) |
| 31 | Tokenizerul startului (`kronos.vocabular`) = cel cu care s-a făcut șirul (`index.json`) | nu | nu (`date_bucati::check(&ix, None)`: fără tokenizer, `antrenare_mini.rs:1340`) | **niciunul** | sigur (citit de două ori) | Prinde parțial rândul 24 (vocabularul); un tokenizer de aceeași mărime, alt conținut, n-ar fi prins |
| 32 | Ordinea ferestrelor (la A2: întâi cele nevăzute) | nu (în crate: `a2::verifica`, alt program) | nu | **niciunul** dintre cele două | sigur | Ține de Kronos (`verifica` la S230) și de suma lui `ferestre.bin` (rândul 29) |
| 33 | `FORMAT.md` (conținutul) | nu (FORMAT §34) | nu (doar suma) | niciunul | sigur | Nu intră în antrenare |
| 34 | Semnătura punctelor poartă datele (nicio reluare pe alte ferestre) | — | **doar pe main** (P6-599, `gpu_i14.rs:18011-18020`); pe 801k nu | — | sigur | La A2 a ținut gardul `antrenare punct-nou`: punctul nopții 1 n-a fost reluat (raportul `ciclu-auto-20261224-1418.txt` r. 331: „punctul de pe disc e al altui rand … dupa bucati 4”) |

## Propuneri (în cuvinte, prin centru)
- **→ e25-pachete:** (a) `--start <sha>` și `--ferestre <sha>`: așteptările perechii, ca `--minute` / `--forma` (rândul 29); (b) la `--forma 16x768`
  un rând „atenție: OS-ul de pe `main` / `cand-801k` pornește din pachet doar 12 × 768” (rândul 23), scos când intră L2; (c) vocabularul = 16.384 și
  comanda trecută prin aceleași reguli ca `KronosArgs::from_command` (cuvinte necunoscute, `--amestec-2`), ca BUN-ul uneltei să fie și BUN-ul copiei
  (rândurile 14, 24); (d) opțional: `--pasi <N>` = pașii rândului (rândul 19). Toate patru sunt citire, fără risc.
- **→ centru:** ordinea pentru B: `verifica_noapte <dosar> --minute 304 --forma 16x768` pe Windows → `sha256sum -c` pe stick → (C) → abia apoi
  rândul de noapte; rândurile 9, 17-19, 23-24 le prinde numai OS-ul, înaintea pasului 1, deci primele 5 minute din `NOAPTEA-B.md` rămân necesare.
