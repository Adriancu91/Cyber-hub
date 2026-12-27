# Proba ZERO-ACC pe `7ebab60` (P6-639, `wip/P6-639`): răspunsul la nota centrului de la 14:17

e25-revizie-motor, sesiunea 48, 2026-12-27 14:27–14:35 (ora României). Cloud, fără placă, fără QEMU: doar citire de cod.
Cod: OS `7ebab605` (= `35c1b1e9` + P6-639; `35c1b1e9` = `a9819f2` + R41-1 + documente), biblioteca Cyber-GPU `367721c` (aceeași ca la `a9819f2`).
Predicția, scrisă înainte: `PREDICTIE-ZA-7ebab60.md`. **Cinstit:** am văzut titlul trecerii 44 a `e25-revizie-os` în `jurnal/e25-revizie-os.md`
(„acc e 0 din urcarea arenei … sigur; lista = cea GC”) când căutam lista; fișierul ei nu l-am deschis. Drumul de mai jos e al meu.

## 0. Ce aduce `7ebab60` față de `a9819f2` (sigur)
- `gpu_i14.rs` r. 18792–18817: scrierea zerourilor în `acc` (bucăți de 1 MiB prin `put_bytes` = fereastra VRAM) e scoasă; în locul ei o verificare
  pe procesor (`acc` în arena urcată, nicio greutate și nicio urcare mică în `acc`) și rândul `zona acc a adunarii (N MiB) = 0 din urcarea arenei …`.
  Dacă verificarea pică: `REFUZAT inainte de primul pas, nimic trimis` și `return Err` (r. 18805–18810).
- `gpu_i14.rs` r. 21835–21844: o sumă SHA-256 a pierderilor, normelor și greutăților, **doar în SIMULARE** (`!board`).
- `gpu_i6.rs` (R41-1): doar testul `console_turns_self_test`, compilat numai cu `test-raport-lung` (`main.rs` r. 440–445). Nu e pe stick.
- **`7ebab60` nu are P6-640** (`ecb937d`, în `main`): doar textul unui rând de refuz al pazei. Pe rândul probei nu contează.

## 1. Scrie, mută sau șterge ceva în `/disk/antrenare/`? — **NU, sigur**
- Diferența de cod nu atinge niciun rând al discului: nici căutarea punctului, nici `ckpt_at`, nici modelul, nici acordul (urmărit de două ori pe diferență).
  Drumul discului e deci cel din `a9819f2`, urmărit de două ori azi la 11:25 (`GC-a9819f2.md` §2–§3) și confirmat pe placă de proba GC:
  copia 88.000 doar citită, `puncte de control scrise in aceasta rulare: 0`, `OPRITA DE URGENTA … (--nefinit-unde: niciun punct de control scris)`.
- Refuzul nou (r. 18810) iese pe același drum ca refuzul vechi de la r. 16379 („zona acc a adunarii iese din arena”): `Err` urcă prin
  `train_513_resident(...)?` (r. 13851), fără nicio scriere pe disc. Până acolo, singura „scriere” e `create_dirs` pe un dosar care există.
- În raport, dovada e aceeași ca la GC: primul `antrenare punct-513` → `punct.ck` 117.064 `20a67755…`; la capăt `puncte de control scrise in aceasta rulare: 0`.

## 2. `acc` e 0 la primul pas fără a doua scriere? — **DA, sigur** (12 și 16 straturi, cu și fără `--zone-comune`)
Drumul, urmărit de două ori (o dată de la mărimea arenei spre primul pas, o dată invers, de la cine citește `acc`):
1. **Mărimea arenei** (r. 16271–16279): cu adunarea, `arena_bytes` = de la începutul planului până după `acc` și după zonele micro-loturilor.
   `Accum::new` (Cyber-GPU `grad_accum.rs` r. 55–66) pune `acc` **imediat după** `plan.base + plan.bytes()`, deci `acc` nu se suprapune cu nicio zonă a planului
   (greutăți, g, m, v, `res`, ferestrele fazei pe bucăți — și acestea intră în `plan.end`, `train_step.rs` r. 1229–1241).
   Zonele micro-loturilor încep la `acc.end` aliniat (r. 16433). Fereastra de pază R-3 e la `VA_BASE + VA_SIZE` (r. 14931), în afara arenei.
2. **Planul pe care rulează** (r. 16345–16346, 16377–16383): `plan0` e construit la adresa arenei mapate, `acc2 = Accum::new(&plan0)`, verificat să încapă în arenă.
   Aceeași cale pentru 16 straturi: `--mareste-16` schimbă doar forma lui `probe0` / `plan0`, nu drumul.
3. **Urcarea** (r. 18719–18740): bucată cu bucată pe **toată** întinderea `[0, arena_bytes)`; fiecare bucată întâi `buf.fill(0)`, apoi doar greutățile și urcările mici
   (`fill_arena_piece`), apoi copiată pe placă. O copie neterminată → `Err`, nimic mai departe.
4. **Între urcare și primul pas** se mai scriu: m și v ale reluării (r. 18749–18770, la `plan0.m` / `plan0.v`), 1/(S·n) la `res + 16` (r. 18772–18790),
   locul 2 de lot (r. 18820–18829, doar cu `--doua-locuri`) și `res` + scara zonelor micro-loturilor (r. 18836–18842, după `acc.end`). **Niciuna în `acc`.**
   Verificarea nouă acoperă greutățile și urcările mici (singurele puse în aceeași bucată cu `acc`); celelalte sunt în afara lui `acc` prin construcție (punctul 1).
5. **Cine citește `acc`:** cu `--zone-comune`, copia `acc = g` (`first_copy`, `grad_accum.rs` r. 320–338) scrie **toți** cei 4 · n octeți înaintea oricărei citiri,
   la fiecare pas — zeroul nici nu contează. **Fără `--zone-comune` (rândul probei GC!)** micro-lotul 0 scrie gradienții direct în `acc` (`target.g = acc`, `grad_accum.rs` r. 260);
   zeroul contează doar pentru rândurile lui `emb_pozitie` pe care nu le scrie nimeni (după lungimea textului). Acelea rămân 0 de la urcare la orice pas
   (0 + 0 la fiecare `adunare:acc` / `adunare:final`). Deci la pasul 1 e exact ce făcea scrierea scoasă.
6. **Dacă nu e 0:** rândul nu ajunge la placă — `zona acc a adunarii (P6-639): nu e in arena urcata` / `o urcare a arenei cade in ea` → `REFUZAT inainte de primul pas, nimic trimis`.

**Rămâne nevăzut (probabil fără efect):** n-am urmărit drumul M-1 (`--stare-ram`, `Accum::new_ram`) și nici `--doua-locuri` pe placă; niciunul nu e în rândul probei.

## 3. Lista
**Propun lista probei GC, neschimbată** (rândul e același cuvânt cu cuvânt; martorul e deja făcut: proba GC de azi, `cand-857g`):
```
ceas 30
ore-max 1
antrenare punct-513
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --garda-scara --garda-creste 250 --nefinit-unde --din-deoparte 88000
antrenare punct-513
```
304 octeți (cu `\n` la fiecare rând), sha256 `4325c7b4ce811ffd12cbf057504e5a8ba6bb47b78585feaddbe527c070f0299c` — refăcută de mine acum, aceeași ca la GC.

**Al doilea `antrenare punct-513` (R40-3):** cu `ore-max 1` nu rulează (oprirea de urgență repornește; GC: „rândul 3 nu a mai rulat”). Formele posibile:
- **(a) recomandată:** lista de mai sus, iar suma de la capăt o dă **primul rând al listei următoare** (`antrenare punct-513`), cum ați făcut după GC.
  Avantaj: martorul există și e chiar rândul acesta; ZQ-1 se judecă pe ~9.000 de pași (88.001 → ~97.100), nu pe 200. Dovada „nimic scris” vine din cod (§1)
  și din `puncte de control scrise in aceasta rulare: 0`; suma de la lista următoare o confirmă.
- **(b)** un rând scurt de 200 de pași fără pază și fără reluare (de ex. rândul I16 fără `--mareste-16`) cu `antrenare punct-513` după el: suma se citește în aceeași listă,
  dar **martorul nu există** — ar trebui rulat același rând și pe `cand-857g` (încă o pornire de stick). Nu-l recomand pentru A2.
- Rândul GC cu `--pasi-513` mic nu merge: semnătura punctului are 170.000 de pași, deci copia nu s-ar mai potrivi (cum ați scris).

**Ce se citește în raport (ZQ):**
- La pornire, ca la GC (`din copia pusa deoparte …`, `faza pe SIMBOLURI`, `PRIMIT DOAR pentru --nefinit-unde`, `REIAU … dupa pasul 88000`, `garda_creste: punct lipsa, rand 250: DA`)
  **plus** rândul nou `zona acc a adunarii (373 MiB) = 0 din urcarea arenei, fara a doua scriere prin fereastra VRAM (P6-639, ZERO-ACC)` (373 MiB la 12 × 768: 4 × 98.032.128 octeți, rotunjit în jos).
- **ZQ-2:** la pasul 1, `pregatit aici` (rândul are paza) sub 1 s. Martorul GC: `pregatit aici 65934569` µs (`ciclu-auto-20261227-1244-procesorul-513.txt` r. 3); pașii 2–10: 38–42 ms.
- **ZQ-1:** `compara_pas_lung` (`gata/economie/`) față de raportul GC `ciclu-auto-20261227-1244*`: **toate** rândurile comune la bit (la GC, de la 90.600 nu mai erau la bit față de `cand-834i`
  fiindcă acolo S era altul; aici S urcă la fel, deci și după 90.600 trebuie la bit), la 90.290 aceleași trei încercări (16.384 / 8.192 / 4.096 NaN, 2.048 bun).
- Cu ~66 s câștigați, ora de `ore-max` ajunge cu ~190 de pași mai departe (66 s / 0,341 s): ultimul rând comun cu GC e cel de la 97.100.
- **ZQ-3:** `cuvinte VRAM negolite` mic (QEMU: 10; la GC: `cuvinte VRAM negolite: 98032138 la inceputul pasilor`, `ciclu-auto-20261227-1244-randuri-513.txt` r. 1385, adică greutățile + 10).

## 4. Candidatul — **nu există încă, sigur**
- `laborator-tuf/teste-os.md` (hub, acum): niciun rând pentru `7ebab60` / `wip/P6-639` — nici CI-ul întreg, nici candidat.
- Mai mult: `laborator-tuf/ci/candidat-ceas.sh` (r. 3, 28, 33) face candidați **doar din `main`** (commit cu `[candidat]` din ultimele 2 zile). `7ebab60` are `[candidat]`
  în mesaj, dar stă pe `wip/P6-639`, deci **nu va primi `cand-…` de la sine**. CI-ul de 3 ore (`ci-tuf.sh`) va trece și pe `wip/*`, dar el dă „verde / roșu”, nu stick.
- Căile (alegerea e a centrului și a sesiunii OS): unirea în `main` cu `[candidat]` (sesiunea OS n-a vrut, fiindcă schimbă drumul implicit înaintea probei),
  sau un candidat făcut anume din `7ebab60` (`tools/candidat.sh --commit 7ebab60`, cum îl cheamă `ci-tuf.sh` r. 86). Nu pot verifica din cloud CI-ul de pe GitHub.

## 5. Față de predicție
ZP-1 DA · ZP-2 DA · ZP-3 DA · ZP-4 **NU**: n-am găsit nicio gaură — scrierile de după urcare sunt toate în afara lui `acc` prin construcție · ZP-5 de văzut pe placă ·
ZP-6 DA (și mai mult: candidatul nu se face de la sine) · ZP-7 DA.

## Nevăzut
N-am rulat nimic (nici QEMU, nici unealta `proba`; lista am refăcut-o cu `printf` + `sha256sum`). N-am deschis nota Cyber-GPU `nota-OS_C-210_zero_acc.md`.
Nu e o slăbiciune de siguranță.
