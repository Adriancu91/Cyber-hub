# PF-4 pe placă — citirea raportului față de `PF4-73e5bd8.md` §6 și `PA-HEAP-854e4dd.md` (sesiunea 60)
**Scris:** 2026-12-28 20:27–20:32 (ora României), `e25-revizie-motor`, cloud, fără placă. Am citit rapoartele din hub
`rezultate/os-automat/2026-12-28/ciclu-auto-20261228-1845.txt` (rândul 1), `…-1909.txt` și `…-1909-procesorul-513.txt` (rândul 2),
`rezultate/2026-12-28-workstation-pf4/REZULTAT.md` (centrul) și verdictul Cyber-GPU `integrare/cyber-gpu/C-210/verdict_C-210_PF4.md`.
Codul: OS `73e5bd8` (cel care a rulat) și `main` `e34476c`. Predicțiile mele (scrise înainte): `PREDICTIE-PF4-73e5bd8.md`, `PF4-73e5bd8.md` §6, `PA-HEAP-854e4dd.md` §2–§4.

## 1. Pe scurt
- **Tot ce am scris în §6 s-a văzut în raport, afară de o cifră de heap** (am greșit premisa, §3). Verdictul probei îl dă Cyber-GPU: TRECE.
- **Constatare nouă, R60-1 (sigur pe cod, probabil la cifră):** la fiecare punct de control, heap-ul procesorului ține deodată **3 copii ale punctului**. La 16 × 768 asta înseamnă 4,3 GiB (măsurat: +4.339 MiB). La 24 × 768 ar fi ~6,3 GiB. **Lista probei de 24 × 768 ar putea depăși plafonul heap-ului (8 GiB) la rândul al doilea** → oprire cu PANIC și repornire. `punct.ck` nu e atins nici atunci (§4).
- **R60-2 (sigur, mic):** la fiecare punct, OS-ul citește tot punctul vechi de pe disc doar ca să afle un număr („generația”): ~4,9 s și încă o copie în RAM.

## 2. §6 față de raport
| Ce am scris că trebuie să apară | Raportul | |
|---|---|---|
| `trecerea mutata, DOAR PROBA (--trecere-proba 600 …` | `-1845` r. 228 | DA |
| `… tine pana la 600 s (proba, P6-657; reteta: 7296 s din 18240 s)` | `-1845` r. 230 | DA |
| `capatul fazei pe bucati` după K ≈ 5.168 (CALCUL) | `-1845` r. 1081: ultimul pas pe bucăți **5175**, ceasul 600,4 s | DA (+7 pași) |
| pornirea 1: `pornesc de la pasul 1 (punctul de pe disc e al altui rand … pasi 26000 …)` | `-1845` r. 279 | DA |
| pornirea 2: `acum: faza pe SIMBOLURI, din punctul fazei pe bucati …` | `-1909` r. 215 | DA |
| `trecerea la simboluri (P6-519 pasul 4): … dupa pasul K, ceasul ~600 s` | `-1909` r. 270: 5175, 601,1 s | DA |
| `REIAU … punct-proba.ck (dupa pasul K din 8000 …)` | `-1909` r. 271: după 5175, pierderea 5,111073 | DA |
| `lot 6 x 512 … incap` (nu „revin la lotul vechi”) — din `PA-HEAP` §3–§4 | `-1909` r. 218: arena 5986 MiB … incap; 0 rânduri „revin la lotul vechi” | DA |
| `heap-ul inainte de pasi … din N MiB mapati`, N ≈ 4.100 (±300) | `-1909-procesorul-513.txt` r. 1: **5.469** MiB mapați, 314 folosiți | **NU** (§3) |
| niciun `modelul de la capatul rularii` | 0 rânduri în ambele copii din hub (copiile sunt tăiate la ~250 KB; raportul brut e pe stație) | DA, probabil |
| `punct.ck` la fel la capete | REZULTAT.md: `pasul 117064`, `20a67755…` la ambele capete | DA (citit de centru) |
| durata listei ~50 min (CALCUL) | 18:23 → 19:10 = **47 min** (rândul 1 ~22 min, rândul 2 ~24 min) | DA |

Predicția mea (`PREDICTIE-PF4-73e5bd8.md`, 5 din 6 la citire) rămâne cum era; aici doar cifrele plăcii.

## 3. De ce am greșit heap-ul (cinstit)
- În `PA-HEAP` §2 am presupus că trecerea pornește **într-o pornire nouă a OS-ului** (ca pe 24 dec). La PF-4 ambele rânduri au rulat **în aceeași pornire** (`testul pe placa nr. 1 / nr. 2 in aceasta pornire`, `-1845` r. 4 și `-1909-randuri-513-semne.txt`). Heap-ul mapat nu scade într-o pornire, deci rândul 2 a început de la cât lăsase rândul 1 (5.469 MiB).
- Partea folosită înaintea pașilor a ieșit cum am scris: **314 MiB** (prezis ~0,3–0,4 GiB), 1 creștere în pași (prezis 0 la reluare, 1 la pornirea de la zero).
- La rândul 1 (de la zero) heap-ul înaintea pașilor a fost **1.130 MiB** mapați (am prezis ~2.100: ZERO-ACC a scos mai mult decât am socotit). Dar în pași a crescut de 7 ori, până la 5.469 (am prezis o singură creștere, ~480). Asta n-am văzut-o: e R60-1.

## 4. R60-1 — trei copii ale punctului în heap la fiecare scriere. Sigur pe cod, probabil la cifre
**Drumul (urmărit de două ori, pe `73e5bd8` și pe `main` `e34476c`):**
1. `kernel/src/drivers/gpu_i14.rs` r. 21466–21480: w, m, v sunt copiate din VRAM în trei `Vec<f32>` (3 × 482 MiB = **1.446 MiB**, copia 1), apoi date lui `ckpt_513_checkpoint` (r. 21507) și ținute vii până după `save_with` (`drop(ck)` la r. 21532).
2. `kernel/src/shell/punct_control.rs` r. 355–363: punctul e codat într-un `Vec<u8>` întreg (`bytes`, **copia 2**), scris la `.nou`, apoi aruncat.
3. r. 376: recitirea e `load(&new)`, iar `load` (r. 478–482) face `read_all` (tot fișierul: **copia 2 din nou**) și `decode` (punctul întreg încă o dată: **copia 3**), apoi `same_bits` cu punctul din memorie. În acel moment trăiesc copia 1 + fișierul citit + punctul decodat = **3 × mărimea punctului**.
4. Calea „pe bucăți” (punct peste ~4 GiB, `CHUNK_MAX`, r. 433–455) recitește deja bucată cu bucată, doar cu suma SHA-256 („no second copy in RAM”). Punctele de 16 și de 24 de straturi sunt sub 4 GiB, deci merg pe calea cu 3 copii.
5. Ce face heap-ul când nu mai poate crește: `kernel/src/mem/heap.rs` r. 33 (`HEAP_MAX` = 8 GiB) și r. 216–218 (`grow` refuză peste plafon). Alocarea care nu reușește ajunge la PANIC (`kernel/src/main.rs` r. 11947–11962): într-o listă automată OS-ul repornește, iar raportul primește `INTRERUPT`.

**Cifrele (MĂSURAT la 16 × 768, apoi CALCUL):**
- 16 × 768 (126.383.616 greutăți, punctul 1.446 MiB): rândul 1 a crescut cu **4.339 MiB = 3,00 × 1.446**. Rândul 2, în aceeași pornire: +482 MiB (o singură regiune), capătul **5.951 MiB** din 8.192. Rezervă ~2,2 GiB. **La noaptea de 16 × 768 nu e o problemă** (probabil: noaptea are mai multe puncte, dar la PF-4 rândul 2 a mai crescut o singură dată în 3 puncte).
- 24 × 768 (183.086.592 greutăți, punctul **2.095 MiB**, o regiune 698 MiB): rândul 1 ≈ 1.130 + 3 × 2.095 ≈ **7.416 MiB** mapați; rândul 2 în aceeași pornire, cu aceeași creștere de o regiune ca la 16: ≈ **8.114 MiB**, adică **~78 MiB sub plafon**. Lista `echipa-25/e25-drum24/gata/LISTA-PROBA-24-marire.txt` pune cele două rânduri în aceeași pornire. **Probabil** (socoteală, nu urmărire pe placă): rândul 2 al probei de 24 × 768 poate cădea cu PANIC la primul lui punct de control. RAM-ul fizic al stației trebuie să dea și el acești ~8 GiB.
- `wip/P6-662` (unde stau diff-urile de 24 × 768) nu schimbă `punct_control.rs` și `heap.rs` față de `main` (sigur, `git diff`).
- Ce rămâne neatins dacă se întâmplă: căderea vine la alocare, înaintea scrierii (pasul 2) sau după `.nou` scris și înaintea înlocuirii (pasul 3). În ambele cazuri `punct-proba.ck` vechi rămâne întreg (Z4-1 / P6-594), iar `punct.ck` nu e pe drumul probei (`DRUM24-e34476c.md`, sigur). Se pierde doar proba.

**Propunerea, în cuvinte:**
- (a) Recitirea pe calea „un fișier” să facă ce face deja calea pe bucăți: citește fișierul bucată cu bucată și compară suma SHA-256 cu cea a codării (codarea o socotește deja, r. 356, `whole`). Vârful scade de la 3 la **2 copii** (16 × 768: −1.446 MiB; 24 × 768: −2.095 MiB). Sumă egală pe aceiași octeți = aceeași verificare ca `same_bits` pe ce e scris.
- (b) Și mai mult: codarea scrisă direct în fișier, fără `bytes` întreg (cum face calea pe bucăți, r. 412–422). Vârful: **1 copie**.
- (c) Până atunci, pentru proba de 24 × 768: cele două rânduri în **două porniri** separate (ca pe 24 dec), sau citit în raportul rândului 1 `heap-ul … dupa pasi … din N MiB mapati`: peste ~7.600 = rândul 2 nu are loc.
- **Proba care ar dovedi-o (QEMU sau placă):** rândul `heap-ul … dupa pasi` la un rând care scrie un punct; cu (a) creșterea în pași trebuie să scadă de la ~3 × punctul la ~2 × punctul (la 16 × 768: de la ~4.339 la ~2.900 MiB).

**Predicția mea pentru proba de 24 × 768, dacă rulează cu lista de azi** (scrisă acum, înaintea oricărei cifre): rândul 1 `dupa pasi … din N MiB mapati` cu N între 7.100 și 7.800 (70 %); rândul 2 fie PANIC / `INTRERUPT` la primul punct, fie N peste 7.900 (55 % că una dintre ele se întâmplă).

## 5. R60-2 — punctul vechi citit tot doar pentru generație. Sigur, mic
- `punct_control.rs` r. 341–347: înaintea fiecărei scrieri, `read_all(path)` citește **tot** punctul vechi (1.446 MiB la 16 × 768), doar ca `parse_index` să spună dacă e un index de bucăți. Un punct într-un fișier dă `None` → generația 0.
- În raport asta e `inceputul` (`-1845` r. 545–550): **~4,7–4,9 s din ~62 s** la fiecare punct, plus o copie în RAM (care nu ridică vârful, fiindcă e aruncată înaintea codării).
- Propunerea: întâi mărimea fișierului; dacă e mare (un index are câteva sute de octeți), generația e 0, fără citire. Câștig: ~5 s pe punct, adică ~2 min pe o noapte de 16 × 768 (~24 de puncte). Proba: `inceputul` sub 100 ms în raport.

## 6. Ce n-am putut citi
- Raportul brut de 670 KB stă pe stație; copiile din hub sunt tăiate. „Niciun model scris” îl iau din citirea centrului și din lipsa rândului în copii.
- Nu știu cât RAM fizic are stația. Numerele de la §4 sunt doar ale heap-ului OS-ului.

Nu e o slăbiciune de siguranță.
