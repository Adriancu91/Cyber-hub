# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 19:15 12 dec 2026 (ora României) · **de:** sesiunea OS 18:35 (P6-443, CI roșu pe `main`).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi (3A bis, memoria la lot 12) și versiunile vechi ale stării: istoria git.

## Acum
- **P6-443 gata (`4d601df`, în `main`)** — CI 678 / 679 roșii (`e27e2b3`): (1) `copii` — defect adevărat, văzut și pe TUF (`rosu-main.md` 11:11, 18:25): a doua copie dintr-o secundă (`…-2.cc`) era sortată înaintea primei, iar rotația trimitea la coș altă copie decât cea mai veche; acum ordinea = ștampila + numărul din secundă. (2) `video` — 1,957 s = un buffer de 8 KiB pierdut de QEMU sub încărcare (nu de OS); `after-video` acceptă exact o astfel de pierdere, frecvența și nivelul rămân stricte. QEMU `copii` + `video` TREC. Nimic nou pe placă.
- **P6-435 h gata (`e27e2b3`, în `main`)** — (1) ceasul lui `--rata-kronos` nu mai numără timpul punctelor de control (bucla Kronos din Windows nu salvează în cele 152 min; altfel 14 puncte ≈ 4–8 min de antrenare pierdute doar în OS); (2) testul lung al lui g (~5 h pe GitHub, peste 100 min pe parte → CI 677 ar fi ieșit roșu din timp) mutat în `tests/lungi.txt` (rulat la cerere: `tools/test.sh --lungi`); în CI punctul cu adunarea îl verifică `-q8-adunare-loturi`. QEMU `-buget` TRECE. Nimic nou pe placă acum.
- **P6-435 g gata (`6828bca`, în `main`)** — punctele de control merg și cu adunarea (`--pas-q8-adunare-2`, `--adunare-loturi`): `acc` e rescris de fiecare pas, deci punctul = w, m, v, ca până acum. QEMU (nou): rularea tăiată după pasul 2 și reluată = rularea fără pană, bit cu bit. Rândul K1 poate purta acum `--punct-513 M` (reluarea după o pană). Nimic nou pe placă acum.
- **GATA DE TEST: os-673** (CI 673 verde după reluare; `13d5de2`) — regula C-197 implicit pe rulările lungi + `std`-ul Rust; în `docs/RELEASES_PASTRATE.md`. Treapta 4 pe el (cererea de mai jos).
- **P6-435 f gata (`0717e4f`, în `main`)** — oprirea la buget: cu `--rata-kronos`, rularea lungă se oprește ca Kronos (înaintea unui pas, când ceasul ≥ bugetul rețetei, 152 min la S181); punctul final după pasul opririi, notat terminat. QEMU: oprită după pasul 3 din 4, punctul final după 3. Nimic nou pe placă acum.
- **P6-442 gata (`4b3a434`, `[candidat]`, cand-668b)** — punctul de control fără comenzile mici (~65 s → 15–35 s așteptat).
- **CI:** 676 VERDE; 673 VERDE → os-673; 678 / 679 (`e27e2b3`) roșii (`copii`, `video`) → P6-443; **680** (`4d601df`) pornit la 18:47.

CERERE DE PROBĂ: 13d5de2 [candidat] — **treapta 4 = prima noapte în OS** (codul dovedit la 3A bis: `cand-668a`, sau `os-673` când e GATA DE TEST; NU P6-442 — un singur lucru nou pe probă):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000`. Cheile pe stick ca la 3A bis (`permite-paznic-nucleu`, `permite-0x20-notat`); regula C-197 pornește oricum singură (peste 4 000 de pași).
- **Cifrele așteptate:** 400 000 / 400 000 de pași, numere finite, ~70,75 ms/pas → ~7 h 52 min de pași + 20 de puncte × ~65 s ≈ 22 min → **~8 h 15 min** în total; 20 de puncte scrise și recitite cu SHA; temperatura ≤ ~70 °C; rândul `loturile trase pe rand de pe disc (P6-427): 400000 citite`; heap fără creștere mare. Regula: o oprire (căldură, gardă, NaN, paznic) = NU TRECE, cu motivul în raport; o pană la mijloc → același rând reia din ultimul punct.
- Fereastra: o noapte, după ce Kronos termină S182 / S183 — o hotărăsc centrul și Adrian.

CERERE DE PROBĂ: 4b3a434 [candidat] — **P6-442, punctul de control mai repede** (ziua, ~25 min; după treapta 4 sau într-un gol):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 20000 --punct-513 5000`
- **Cifrele așteptate:** „scrierea” **~65 s → 15–35 s** pe 1,1 GB (sub 40 s = reparat; peste 50 s = cauza e în altă parte, iar bucățile rândului spun unde); bucățile: datele ~10–20 s, golirea < 1 s, recitirea ~8–15 s, ștergerea vechiului < 1 s (de la al doilea punct). Pașii ~70,7 ms, ca la 3A bis.

## Urmează
- CI 680 (`4d601df`) — roșu → reparat întâi; verde → Release-ul de noapte. Laboratorul TUF (doar dacă vrea, la un gol): `tools/test.sh --lungi` = proba reluării cu adunarea, ~2 h 30 min.
- Pentru K1 la 2 h în OS codul e gata (P6-435 a–h). Rămân: proba de memorie la lot 12, pachetul `S181_R0_t152_s1163_start` pe `CYBERDATE` („da”-ul lui Adrian), apoi rândul K1 pe un Release nou: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 12 --pasi-513 26000 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi --ferestre-pachet`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE`. `os-665`: + paznicul pe nucleu, KGR1 F32, examenul pe grup, `--rata-kronos`. `os-668`: + `--start-pachet`, `--adunare-loturi`. `13d5de2` (→ os-673): regula C-197 implicit pe rulările lungi, `std`-ul Rust. `4b3a434`: punctul de control fără comenzile mici. `0731e52`: `--ferestre-pachet` (ferestrele lui Kronos). `0717e4f`: oprirea la bugetul rețetei. `6828bca`: punctele de control cu adunarea. `e27e2b3`: ceasul rețetei fără timpul punctelor.

## De ce are nevoie de la ceilalți
- **Kronos:** nimic nou (răspunsul W2 primit, mulțumim); pachetul S181 și cele trei `validare_curata.txt` pe stick (P6-432 b), prin centru.
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) — scriere pe discul workstation-ului, cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- O noapte întreagă în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când (aștept „da”).
- Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”), ca să știm dacă 0x20 vine de la memorie.
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
