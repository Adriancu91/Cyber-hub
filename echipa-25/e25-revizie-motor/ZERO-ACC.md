# Primul pas al fiecărei rulări: ~66 s (12 straturi) / ~85 s (16 straturi) pierdute cu zerouri scrise a doua oară (fără întrebare)

e25-revizie-motor, sesiunea 45, 2026-12-27 05:27–05:35 (ora României). Cloud, fără placă, fără QEMU: citire de cod și de rapoarte.
Cod: OS `18126e15` (`main`), Cyber-GPU `b6f38fa` (cel legat în `kernel/Cargo.toml` r. 35–37). Rapoarte: I16 (`rezultate/os-automat/2026-12-27/ciclu-auto-20261227-0025*`), P626 (`…/2026-12-26/ciclu-auto-20261226-1307*`, `-1320*`).
Nu e o probă: n-am scris predicție. Proba propusă (§4) are rezultatul așteptat scris aici, înaintea oricărei rulări.

## 1. Ce arată cifrele (sigur, din rapoarte)
| Raportul | Forma | `procesorul in pasul 1 (us)` | Cuvinte VRAM | µs pe cuvânt |
|---|---|---|---|---|
| `-1307` (P626, martor) | 12 × 768, 98.032.128 greutăți | `partile lui trimise aici 66370125` (`-1307.txt` r. 431) | (rândul P6-631 nu exista încă) | 0,677 |
| `-0025` (I16, cu paza) | 16 × 768, 126.383.616 greutăți | `pregatit aici 85282539` (`-0025-randuri-513.txt` r. 284) | `126383638 la inceputul pasilor` (r. 505) | 0,675 |

Cuvintele de golit sunt **exact numărul greutăților + 22**, iar timpul pe cuvânt e același la ambele forme. Pasul 1 al lui I16 ține 85,3 s
din cele ~300 s ale lanțului; cei 200 de pași, 70 s. Restul pasului e curat: `placa 346 ms`, `pasul intreg 348 ms` (placa lucrează 99,5 % din pas).

## 2. De unde vin (sigur, drumul urmărit de două ori)
1. `gpu_i14.rs` r. 18780–18790 (din P6-366): când există adunarea (`acc2`), zona `acc` (4 × numărul greutăților octeți: 482 MiB la 16 straturi,
   374 MiB la 12) e pusă pe zero cu `put_bytes(st.mem.writer_mut(), …)`, în bucăți de 1 MiB.
2. `writer_mut()` e colectorul `PendingVram` (`gpu_golden.rs` r. 66–69): fiecare cuvânt de 4 octeți intră într-o listă.
3. La prima trimitere spre placă, `flush` (`gpu_golden.rs` r. 164–180) scrie lista **cuvânt cu cuvânt prin fereastra VRAM, fiecare citit înapoi**.
   De aici ~0,68 µs pe cuvânt. Cu paza se golește la citirea înapoi a cuvântului pazei (înaintea ceasului); fără pază, după ceas (P6-631).

## 3. Zerourile sunt deja acolo, de două ori (sigur)
- **Urcarea arenei** (`gpu_i14.rs` r. 16271–16277 și 18705–18726): cu adunarea, `arena_bytes` merge de la începutul planului **până după `acc`**
  (`acc.end`, plus zonele micro-loturilor). Fiecare bucată e întâi umplută cu zero (`buf.fill(0)`, r. 18709), apoi primește doar greutățile
  și loturile mici (`fill_arena_piece`), nimic în `acc`. Se urcă prin programul de copiere: `arena urcata o data RAM -> VRAM: 5737 MiB … 513 ms`
  (`-0025.txt` r. 268). Socoteala: 5.253 MiB arena planului + 482 MiB `acc` = 5.735 MiB ≈ 5.737. Deci `acc` e zero pe placă înainte de pasul 1.
- **Copia `acc = g`** (cu `--zone-comune`, rândul nopților de la noaptea 2): `Accum::first_copy` (Cyber-GPU `grad_accum.rs` r. 320–338) copiază
  **toți** cei 4 × `n_params` octeți ai lui `acc`, la fiecare pas, după micro-lotul 0 și înaintea oricărei citiri a lui `acc` în pasul acela.
- Deci scrierea de la r. 18780–18790 pune zero peste zero, cu o viteză de ~2.000 de ori mai mică decât urcarea arenei
  (482 MiB în 85 s față de 5.737 MiB în 0,5 s).

## 4. Ce aduce, riscul, proba
- **Câștigul:** ~66 s la 12 × 768, ~85 s la 16 × 768, la **fiecare** rulare #513 cu adunare (toate de la K-C1 încoace). La o probă scurtă
  de ~8 min, cam 1/6 din timpul plăcii (I16: 85 s din 468 s ai listei). La o noapte cu paza, ~1 min de ceas de perete (0,3 %); fără pază, minutul
  e în ceasul rețetei (~240 de pași la 272 ms).
- **Legătura cu P6-631** (sesiunea OS îl întreabă pe centru dacă vrea „golirea înaintea ceasului”): fără scrierea dublă, la începutul pașilor ar rămâne
  doar ~22 de cuvinte (probabil `res` / scara), deci **martorul și rândul cu paza ar avea aceleași rate din primul minut, fără să mutăm nimic**. E un răspuns mai mic decât reparația ceasului (probabil; n-am urmărit cele 22 de cuvinte).
- **Propunerea, în cuvinte:** scrierea zerourilor în `acc` de la r. 18780–18790 să nu se mai facă (arena urcată le are), sau, dacă se vrea o pază,
  `acc` să fie verificat zero prin citirea înapoi a câtorva bucăți cu programul de copiere. Nu schimbă nicio cifră a pasului.
- **Riscul (probabil mic):** un drum care citește `acc` înaintea copiei `acc = g` și înaintea urcării arenei. N-am găsit niciunul: pe drumul fără
  `--zone-comune`, `acc` e tot zero din urcare la pasul 1. Nu am citit toate drumurile vechi (`--pas-q8-adunare-2` fără `--adunare-loturi`).
- **Proba (SIMULARE / QEMU, nimic nou pentru placă), cu ce aștept:** același rând cu și fără scrierea zerourilor (de ex. `--lungi …-513-garda`):
  (a) pierderile și normele tuturor pașilor **la bit** (RP-1, aceleași sume); (b) rândul P6-631 dă `cuvinte VRAM negolite: ~22` în loc de numărul
  greutăților + 22; (c) în SIMULARE, `bucatile fata de urcarile planului: N / N identice` neschimbat. Pe placă, la prima probă care o are:
  `pregatit aici` (cu paza) sau `partile lui trimise aici` (fără) la pasul 1 sub 1 s, restul pașilor neschimbați.

## 5. Mărunt, din același raport (sigur din cifre, cauza probabilă)
Pasul 2 al lui I16 a durat 702,7 ms (`-0025-randuri-513.txt` r. 247) cu placa la 345 ms: în el intră `rezultatele + jurnalul + randul 592655` µs
ale pasului 1 (r. 284), o dată pe rulare (probabil primele scrieri ale rândurilor). Nu contează nici la probe, nici la nopți.

## Nevăzut
N-am rulat nimic. N-am deschis `2e57096` (I16): bucata de la §2 e din P6-366, mai veche, deci probabil aceeași acolo. Nu e o slăbiciune de siguranță.
