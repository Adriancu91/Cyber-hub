# P-A (`854e4dd`, P6-652) și memoria procesorului la 16 × 768 — partea motorului (sesiunea 54, 2026-12-28 08:27–08:32)

Scris de `e25-revizie-motor`, fără întrebare a centrului. Am citit doar cod: OS `854e4dda` (`wip/P6-652`) și `f3d94d47` (`cand-857m`). Am făcut o socoteală pe procesor cu biblioteca Cyber-GPU `367721c`, aceeași versiune ca în OS. Am citit și rapoartele din hub. Nimic pe placă, nimic în QEMU.
Predicția a fost scrisă înainte de rulare: `PREDICTIE-PA-HEAP.md`. Programul e în `sim-pa-heap/` (`src/main.rs`, ieșirea în `IESIRE.txt`).
Partea cu VRAM-ul porții (marjele 1.035 / 3.631) a refăcut-o deja `e25-revizie-os` (trecerea 50). Nu o repet. Aici e doar ce lipsea: **RAM-ul**.

## 1. Cât RAM costă planul de simboluri pe care poarta îl construiește pe gazdă — sigur (MĂSURAT pe procesor)
Am pus un numărător pe alocator. Construcția e aceeași ca în `gpu_i14.rs` r. 16343–16350: `Plan::new_tiles3` la T = 512, apoi rescrierile, R-3 și R-8.

| Forma | Planul ținut | Vârful | Cea mai mare alocare | După `drop` |
|---|---|---|---|---|
| 16 straturi, lot 6, cu R-3 + R-8 | 0,04 MiB | **0,15 MiB** | 0,06 MiB | 0 o |
| 16 straturi, lot 6, fără R-3 / R-8 | 0,04 MiB | 0,15 MiB | 0,06 MiB | 0 o |
| 12 straturi, lot 6 | 0,04 MiB | 0,15 MiB | 0,06 MiB | 0 o |
| 16 straturi, lot 3 | 0,03 MiB | 0,14 MiB | 0,06 MiB | 0 o |

- Planul ține doar liste de lansări și adrese, nu zonele. `zeros` = 6 × 512 × 4 o = 12 KiB.
- Predicția (sub 64 MiB, 70 %; sub 16 MiB, 40 %; 0 după drop, 95 %): **DA**. Am fost prea larg: e de ~100 de ori mai puțin.
- În nucleu, alocatorul rotunjește blocurile la 16 o și la clasele de mărime (`kernel/src/mem/heap.rs` r. 56–67, `block_size` și `class_step`). Asta adaugă cel mult 1/8, deci tot sub 0,2 MiB.
- **Ordinea, urmărită de două ori:** poarta (r. 16333–16374) vine înaintea mapării arenei și înaintea citirii punctului (`ckpt_513_find`, r. 18590). Planul e aruncat (`drop(tok)`, r. 16349) înainte de orice alocare mare. Deci nu ridică vârful heap-ului.
- Rândul „Riscuri” din `docs/plans/P6-652.md` („memorie de procesor câteva clipe”) e adevărat, dar costul e neglijabil: 0,15 MiB din cei 8.192 MiB ai `HEAP_MAX`.

## 2. Heap-ul la trecerea bucăți → simboluri la 16 straturi (PF-4) — probabil (CALCUL din MĂSURAT)
Trecerea e o rulare nouă, pornită într-o pornire nouă a OS-ului. Ea reia din punctul de la capătul fazei pe bucăți.
- La 12 straturi am văzut asta pe 24 dec. Rularea pe bucăți (`20261224-0007`) avea 4.904 MiB mapați. Rularea pe simboluri de după trecere (`-0324`, `REIAU … dupa pasul 77164`) avea **6.952 MiB mapați** (folosit 2.444 MiB). Ambele erau fără ZERO-ACC (`…-procesorul-513.txt` r. 1).
- La 16 straturi, singura reluare văzută e A4 pornirea 2, tot fără ZERO-ACC: **7.163 MiB mapați**, 0 creșteri în pași. Până la `HEAP_MAX` rămân ~1.029 MiB.
- Tiparul e același la 12 și la 16 straturi: reluarea adaugă ~2.050 MiB mapați față de rularea de la zero (12 straturi: +2.048; 16 straturi: 5.166 → 7.163, adică +1.997).
- Cu ZERO-ACC (P6-648, care e în `854e4dd` și în `f3d94d4`, verificat cu `git merge-base --is-ancestor`) dispar ~3.075 MiB mapați (măsurat la 12 straturi, `ZQ-RAPORT-2354.md` §2).
- **Așteptat pe primul candidat cu P6-648 + P6-652, la 16 straturi:**
  - pornirea de la zero: ~2.100 MiB mapați, ~0,3 GiB folosiți înaintea pașilor; o creștere în pași de ~480 MiB, la primul punct (A4 pornirea 1: 5.166 → 5.649);
  - pornirea cu trecerea (prima pe simboluri): **~4.100 MiB mapați** (±300), ~0,3–0,4 GiB folosiți, 0 creșteri.
  - Rezerva de heap la trecere: ~4 GiB în loc de ~1 GiB.
- Faza pe simboluri nu cere mai mult RAM decât cea pe bucăți. La 12 straturi: 2.444 față de 2.446 MiB folosiți înaintea pașilor. VRAM-ul diferă, RAM-ul nu.
- Asta întărește N2 din `A4-RAPORT-0425.md`: o noapte fără P6-648 ar avea la trecere ~1 GiB de heap rămas. Cu P6-648, are ~4 GiB.

## 3. Ce n-am găsit
- Nicio listă mare nouă prin `put_bytes` în P6-652. Diff-ul atinge doar poarta (`gpu_i14.rs` ~r. 16130 și 16330).
- Pe rularea pe simboluri de după trecere, P-A nu se mai rulează (`patch_k == 0` → `fit = fit_now`). Rularea își face poarta ei, ca azi.
- Probabil, nu e al P-A (l-a scris și `e25-revizie-os`): pe bucăți, `--lot-513` se verifică pe planul la T = 128 (r. 15570–15592). La trecere se verifică din nou, la T = 512. Dacă acolo n-ar încăpea, rularea revine la lotul 2 și scrie doar un rând, fără refuz. Cu ~1,2 GiB rezervă trece. Merită citit rândul `lot 6 x 512 (--lot-513 6)` în raportul primei treceri la 16 straturi.

## 4. Propunerea, în cuvinte
- P6-652 se poate uni în `main` și din partea motorului: costul în RAM e neglijabil și nu se schimbă nicio cifră din poartă.
- La prima noapte de 16 straturi, de citit două rânduri:
  - `heap-ul inainte de pasi … din N MiB mapati` la pornirea cu trecerea (aștept N ≈ 4.100, sub 4.500);
  - `lot 6 x 512 … incap` (nu `revin la lotul vechi`).

Nu e o slăbiciune de siguranță.
