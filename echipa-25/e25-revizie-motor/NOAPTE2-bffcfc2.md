# Noaptea 2 pe `bffcfc2` (`cand-857a`): `antrenare punct-deoparte` și reluarea din 88.000 — răspuns la nota centrului de la 13:38
**Scris:** 2026-12-26, sesiunea 40 (cloud, fără placă). Citire de cod OS `bffcfc24` față de `9cc7becb` (diff: P6-627 + P6-628; în nucleu doar `antrenare_model513.rs`, `gpu_i14.rs`, `auto.rs`, `mod.rs`). Predicția scrisă înainte: `PREDICTIE-NOAPTE2-bffcfc2.md` (commit `796c315e5`). Rândurile de cod sunt pe `bffcfc24`.

## §0 Pe scurt
- **(A1) sigur:** `antrenare punct-deoparte` doar citește `punct.ck`. Scrie numai `…/deoparte/punct-513-pas88000.ck.nou`, apoi îl redenumește în `…/deoparte/punct-513-pas88000.ck`. Nu poate strica `punct.ck` pe niciun drum (disc plin, eroare, tăiere). Loc: 216.208 MiB liberi, deci ajunge.
- **(A2) sigur:** după copie, rândul nopții e PRIMIT. **Reia din 88.000** pe faza a doua (simboluri), fără `punct-nou`. Primul punct (92.000) are amprenta K5 și cheile pazei și înlocuiește `punct.ck`. Copia rămâne.
- **(A3)** `ore-max 7` ajunge cu mult (sigur): lista ține ~2 h 15 – 2 h 45. Notele și modelul pe stick **n-au fost în lista lui A2 nici pe 24 dec**: Q-26 și Q-28 au fost liste separate. Le las tot separate (probabil cel mai sigur).
- **(A4)** QEMU a văzut deciziile (testul de pornire), nu drumul întreg. Scenariul `--lungi` al R35-5 nu e făcut.
- **(B) sigur pentru copie:** noaptea de la capăt nu atinge `deoparte/`. **Atenție:** pe `bffcfc2`, `antrenare punct-nou` fără pas e **refuzat** pentru 88.000 (P6-623), iar noaptea de la capăt are **două** rânduri (cele două faze), ca Q-25 pe 24 dec. Lista întreagă e în §5.
- **Pornește reluarea (A).** Nu am găsit nimic care să ceară varianta B.

## §1 (A1) `antrenare punct-deoparte` — sigur (drumul urmărit de două ori)
`antrenare_model513.rs`:
- r. 889-893: pe placă calea e `CKPT_513_PATH` = `/disk/antrenare/punct-513/punct.ck` (`gpu_i14.rs` r. 23211).
- r. 896-899 `aside_path`: copia merge la `/disk/antrenare/deoparte/punct-513-pas88000.ck`. Pasul vine din antetul punctului, cheia `pas`. Punctul scris de `cand-801k` o are (`@36dee32` r. 21622).
- r. 921-1004 `punct_deoparte_at`, în ordine:
  - antetul se citește;
  - un punct în bucăți e refuzat. 88.000 e „1122 MiB intr-un fisier” (raportul A2 din 24 dec), deci aici nu e cazul;
  - o copie cu același nume și aceeași sumă = „deja deoparte … nimic scris” (r. 946). Cu altă sumă = refuz, nu scrie peste ea;
  - un `.nou` rămas = refuz, nu-l șterge (r. 952);
  - locul se verifică: `free < size + 64 MiB` = refuz (r. 955);
  - `create_dirs(deoparte)`, `create(.nou)`. Apoi, bloc cu bloc: **citire** din `punct.ck`, **scriere** în `.nou`;
  - golire, recitirea întreagă a lui `.nou` cu SHA-256, comparată cu suma calculată la citire;
  - abia apoi `rename(.nou → copia)` (r. 998).
- Singurele scrieri din funcție au ca țintă `.nou`, `deoparte/` și copia. Niciuna nu numește `punct.ck`, nici dosarul `punct-513/`.
- `fs::read` nu scrie nimic (`fs/mod.rs` r. 443-445). Nicio ștergere în toată funcția.
- Nicio altă parte din motor nu scrie în `deoparte/`: am căutat după „deoparte” în tot `kernel/src`. Sunt doar comanda, lista albă (`auto.rs` r. 698), primirea P6-628 (care doar citește) și testele de pornire.

Cazurile cerute:
- **Disc plin:** refuz înainte, „nimic scris”, sau o scriere scurtă. Atunci `.nou` rămâne, iar punctul e neatins.
- **Tăiere de curent în timpul copiei:**
  - rămâne un `.nou` parțial. `punct.ck` nu e deschis pentru scriere niciun moment;
  - **urmarea (sigur):** orice `punct-deoparte` următor refuză („il poate sterge doar omul”). Fără copie întreagă, rândul nopții e refuzat curat (§2). Deci după o tăiere în timpul copiei, varianta A cere ca omul să șteargă `.nou`;
  - o tăiere chiar în timpul redenumirii poate lăsa copia sub două nume (Z9-1). Tot nu atinge `punct.ck`.
- **Tabela sistemului de fișiere:** că o scriere ruptă în tabelă n-ar putea atinge alt fișier e doar probabil (nu am urmărit FS-ul). E același risc ca la orice punct scris într-o noapte. Ultimul `antrenare punct-513` îl prinde oricum.
- **Loc:** probele de la 13:07–13:39 arată `loc pe disc 216208 MiB liberi`. Copia cere 1.122 + 64 MiB. Noaptea (Z4-2, `gpu_i14.rs` r. 18590-18600) cere 2 × 1.123 − 1.123 + 375 + 256 ≈ 1.750 MiB. Ajunge, sigur.
- **Durata:** citirea și scrierea ~30–50 s, recitirea ~16 s (punctul de 88.000 s-a scris în 31 s și s-a recitit în 16 s, pe 24 dec).

## §2 (A2) Rândul nopții după copie — sigur (urmărit de două ori)
Rândul din „LISTA NOPȚII 2” e același, cuvânt cu cuvânt, cu cel din §5. Drumul în `train_513_resident`:
1. **Faza.** `row_phase_513` (r. 23426-23435) + `reluare::row_phase`:
   - punctul are semnătura „… dupa bucati 4”, nu e oprit, 88.000 < 170.000;
   - acordul de pe disc e legat de **pas și semnătură** (`agreed`, `antrenare_model513.rs` r. 596-599). Cel vechi (probabil 116.964, `CITIRE-L3`) nu se potrivește cu 88.000;
   - → **faza pe simboluri**, `after_k = 4`.
2. **Semnătura** (r. 18391-18431): cuvintele noi (zonele, R-3, R-8, paza) nu intră în ea.
   - Dovezi pe placă: P626b (`ciclu-auto-20261226-1339.txt` r. 258-259, cu toate economiile + `--nefinit-unde`) și proba pazei (`--garda-scara`, 26 dec 02:53). Amândouă au reluat din 88.000;
   - deci baza semnăturii rândului nopții = semnătura punctului.
3. **Primirea** (r. 18467, `ckpt_513_kept_before_k5` r. 23372-23383):
   - fiind o rulare care scrie (nu `--nefinit-unde`, nu probă: 170.000 de pași), se verifică: `fel` #513, fără `oprit`, punctul fără amprentă, baza semnăturii egală;
   - apoi `kept_aside` (r. 904-919): copia există, are aceeași mărime și același SHA-256. Cele două fișiere se citesc acum, ~30 s;
   - → `ckpt_513_find(…, before_k5_ok = true)` (r. 23575-23579) primește punctul. Restul verificărilor rămân: startul, pasul, mărimile, K2 pe w / m / v.
4. **Rânduri:**
   - `… PRIMIT pentru o rulare care scrie, fiindca are copia intreaga /disk/antrenare/deoparte/punct-513-pas88000.ck (sha256 …)` (r. 18471-18476);
   - apoi `REIAU de la punctul … dupa pasul 88000 din 170000, pierderea 2.319762`. Ceasul rețetei, m, v și pasul AdamW vin din punct;
   - rândul R14-1 „PRIMIT DOAR pentru --nefinit-unde” nu mai apare (r. 18478 cere acum și `nf_where`).
5. **Paza.** Punctul n-are cheile pazei → `16384 / 0 / 0` (r. 18571). Nu e refuz.
6. **Punctele.** `ckpt_at` = `ckpt_on && !nf_where && pas multiplu de 4000` (r. 18840) → 92.000, 96.000, …
   - Punctul se scrie cu `ckpt_sig`, adică **cu amprenta K5** (r. 18421-18429 → r. 21275), plus cheile pazei (r. 21280-21286);
   - scrierea: noul punct e scris și recitit întâi, abia apoi vechiul e șters. Deci 88.000 dispare din `punct.ck` la 92.000, cum scrie rândul. Copia din `deoparte/` nu e atinsă.
7. **Fără copie** (`punct-deoparte` a dat `NU`, sau copia e alta):
   - `kept_k5 = None` → `before_k5_ok = false` → ramura `Err(why) if after_k > 0` (r. 18508-18514);
   - rândul de raport: `trecerea la simboluri … REFUZATA inainte de primul pas … nimic trimis, punctul neatins`. Așa a fost și pe `9cc7bec`;
   - deci textul sesiunii OS „dacă NU → rândul nopții tot pornește” înseamnă: rândul se citește, dar e refuzat curat. Nu se antrenează nimic.

**`punct-nou`:** în lista nopții 2 nu e și nu trebuie să fie (sigur). Ar trimite rândul la faza pe bucăți, de la pasul 1.

## §3 (A3) `ore-max`, `ceas` și ce urmează după noapte
- **`ore-max 7` ajunge — sigur din socoteală:**
  - ceasul rețetei reia la 10.331,8 s, iar bugetul e 18.240 s (`-1339` r. 1237) → ~7.908 s de pași;
  - la ~279 ms pe pas (faza a doua a lui A2: 77.140 → 88.000 în 3.035 s) ies ~28.300 de pași → capătul la ~116.300;
  - la asta se adaugă ~7 puncte × ~50 s, pornirea (~2 min, cu cele trei citiri SHA-256) și copia (~1 min) → ~2 h 15 – 2 h 45 de perete;
  - `ore-max` e limita întregii liste (`auto.rs` r. 565-567, „the list's limit, in hours”), deci rămân peste 4 ore de rezervă.
- **`ceas 30` nu taie rândul lung — sigur din placă:** proba pazei (`ceas 30`) a mers 62 de minute, iar P626b (`ceas 30`) a mers ~20 de minute de pași.
- **După noapte:** în lista lui A2 (Q-25, 24 dec: `ceas 60 · ore-max 7 · reia 2 · copiaza-pachet · punct-nou · rândul · punct-513 · rândul · punct-513`) **nu erau** notele și modelul pe stick. Ele au fost liste separate:
  - Q-26: `ceas 120` · `run kronos --model ultimul-513 --note-kronos`;
  - Q-28: `antrenare model-pe-stick <pasul>`.
  
  Le-aș rula tot separat, după ce lista nopții e `GATA` și centrul a citit raportul:
  - notele vor `ceas 120`;
  - `ultimul-513` refuză singur un model neterminat (sigur, `NOAPTEA-A2.md`), deci nu se pot nota greșit;
  - pasul real pentru `model-pe-stick` îl scrie centrul din raport.
  
  Că le pot pune și în aceeași listă: probabil da. Dar `ceas 30` nu e potrivit pentru note, iar o listă mai lungă nu aduce nimic.
- **`reia 2`** (era în Q-25):
  - **Dacă OS-ul se blochează înainte de 92.000:** la repornire lista continuă direct de la rândul de antrenare (`auto.rs` r. 162-190, `reluare::decide`), deci `punct-deoparte` nu mai rulează. Punctul e tot 88.000, iar copia e întreagă, deci rândul e PRIMIT din nou.
  - **Dacă se blochează după 92.000:** reluarea e cea obișnuită, cu amprentă.
  - Probabil sigur, dar nevăzut pe placă pe drumul acesta. Fără `reia`, o pană pierde doar timp: punctul rămâne și lista se pune din nou.
  - Hotărârea e a centrului. Lista din §5 o urmează pe a sesiunii OS, fără `reia`.

## §4 (A4) Ce a văzut QEMU și ce nu
**Văzut** (testul `boot`, `ckpt_513_guard_self_test` r. 23761-23794 și `ckpt_513_start_self_test` r. 23674-23693, pe fișiere mici):
- fără copie = nu;
- după `punct_deoparte_at` = da, cu suma;
- `ckpt_513_find` primește punctul vechi, iar punctul rămâne neatins;
- alt rând = nu;
- un octet schimbat în copie = nu, iar `punct-deoparte` nu scrie peste ea;
- un punct cu amprentă nu e comparat cu nicio copie;
- a doua copiere = „deja deoparte”.

Plus `--lungi -513-impaturit` și `-513-bucati-garda` (P6-627).

**Nevăzut în QEMU:**
- drumul întreg al rândului: punct fără amprentă → `punct-deoparte` → PRIMIT → REIAU → primul punct cu amprentă scris peste `punct.ck` → copia neatinsă. Scenariul `--lungi` cerut de R35-5 e „următoarea sarcină” (`P6-628.md`, „Test”);
- copia unui fișier de 1,1 GiB pe discul real.

**Nevăzut nici pe placă** (ca în `PROBA-P626-9cc7bec.md` §4 d, aduse la zi):
1. primirea P6-628;
2. paza pe două locuri pe faza a doua, cu economiile și cu puncte;
3. **refacerea unui pas pe două locuri** la 90.290 (pe placă doar pe un loc: 8.192 → 4.096 → 2.048);
4. un punct scris la S < 16.384 și dublarea înapoi a lui S;
5. primul punct pe forma cu R-8 scris în `punct.ck`, pe simboluri.

**Ce nu se poate citi din raport:** că, la capăt, copia din `deoparte/` e tot întreagă. Niciun rând nu o recitește după noapte. Se poate verifica din Windows (SHA-256 = `e01eb2b4…94fde9a`) sau cu o comandă nouă.

## §5 (B) Varianta de la capăt, pe `bffcfc2` — copia neatinsă (sigur), lista întreagă
**Copia** stă în `deoparte/`, iar noaptea scrie doar în `punct-513/` (punct, `.nou` / `.vechi`, model, acordul folosit) și pe stick. Nimic din antrenare nu numește `deoparte/` (§1). Sigur.

**Două lucruri de știut:**
1. **`antrenare punct-nou` fără pas e REFUZAT pentru 88.000** (sigur, `antrenare_model513.rs` r. 659-667, P6-623):
   - punctul e neterminat, iar modelul lui, probabil, nu e scos (A2 s-a oprit la NaN, iar pe ramura NaN nu se scrie niciun model);
   - `antrenare punct-nou 88000` merge oricum, cu model sau fără (r. 650-656: pasul numit = pasul punctului);
   - fără acord, primul rând ar fi refuzat de `ckpt_513_guard`, curat, nimic scris;
   - forma care merge: **`antrenare punct-nou 88000`**.
2. **Noaptea de la capăt are două rânduri identice** (faza pe bucăți, apoi faza pe simboluri), ca Q-25. Un rând rulează o singură fază (`gpu_i14.rs` r. 15416-15422, `row_phase`).

**Drumul primului rând** (urmărit o dată; probabil, cu precedentul lui A2 pe 24 dec):
- acordul pentru 88.000 → `row_phase` „rulare nouă” → faza pe bucăți;
- semnătura „bucati 4” ≠ „dupa bucati 4” → `kept_k5 = None`, nicio citire de copie;
- `ckpt_513_find` dă `Err` → `ckpt_513_guard` folosește acordul și îl redenumește „folosit” → pasul 1 din startul pachetului S230 (`98c154eb…`);
- la 4.000 punctul nou, cu amprentă, ia locul lui 88.000 în `punct.ck`;
- `--p-impaturit` pe faza pe bucăți dă doar rândul „P ramane intreg” (r. 16048-16051). Planul fazei 1 e același ca la P626 (sigur);
- al doilea rând pleacă din capătul fazei pe bucăți (`from_patches`).

**Ore:** faza 1 a lui A2 a avut 7.296,8 s de ceas, faza 2 restul până la 18.240 s, plus ~29 de puncte × ~50 s → ~5 h 20 – 6 h. `ore-max 7` lasă probabil ~1 h de rezervă. `ore-max 8` dă mai mult loc, fără niciun cost.

### Listele (LF, un rând nou la capăt; sha256 calculat de mine pe textul exact de mai jos)
**A — reluarea** (aceeași cu „LISTA NOPȚII 2” a sesiunii OS; 6 rânduri, 339 de octeți, sha256 `c1f990bf87c115e63358dd4473e41a36c353ef0c3d6999d85e29f97ee240a5e6`):
```
ceas 30
ore-max 7
antrenare punct-513
antrenare punct-deoparte
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara
antrenare punct-513
```
**B — de la capăt, cu copia** (9 rânduri, 641 de octeți, sha256 `383ef889c23dab41250fb4ae75fad2fc783fc1e61955252db9318cc3d2609f6d`):
```
ceas 30
ore-max 7
antrenare punct-513
antrenare punct-deoparte
antrenare punct-nou 88000
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara
antrenare punct-513
```
- Fără `antrenare copiaza-pachet`: pachetul S230 e deja pe disc (P626 l-a folosit).
- La B, `punct-deoparte` trebuie să dea `GATA` (sau „deja deoparte”) **înainte** de `punct-nou 88000`. Dacă dă `NU`, centrul oprește lista: punctul s-ar pierde fără copie.

**Ce se citește în raport:**
- A: PN2-1…PN2-9;
- B: PB2-1…PB2-3;
- la amândouă: primul `antrenare punct-513` cu `e01eb2b4…94fde9a` și rândul `GATA … sha256 e01eb2b4…94fde9a la amandoua`.
