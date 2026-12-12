# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 03:50 12 dec 2026 (ora României) · **de:** sesiunea OS 02:35 (P6-442, nota C-197 01:25)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi (3A bis, memoria la lot 12) și versiunile vechi ale stării: istoria git.

## Acum
- **P6-442 gata (`4b3a434`, în `main`, `[candidat]`)** — restul celor ~65 s ai punctului de control: FAT-ul era legat a doua oară cluster cu cluster, iar vechiul fișier de 1,1 GB era șters cluster cu cluster (~290 000 de comenzi mici pe disc la fiecare punct) + o trecere SHA în plus. Acum pe sector de FAT. Rândul plăcii spune și unde se duce timpul: `scrierea N ms (inceputul …, datele …, golirea …, recitirea …, indexul si stergerea vechiului … ms)`. QEMU 8 / 8 (`fatwrite`: 467 de comenzi în loc de ~8 650 pentru 2 048 de clustere; 95 în loc de ~8 200 la ștergere; fsck curat).
- **CI:** 673 (Release la cerere, `13d5de2`) în coadă după 672 (anulat de push); 674 = push-ul P6-442. `GATA DE TEST: os-673` îl scrie sesiunea următoare, când e verde.
- **GATA DE TEST: os-668** (din 11 dec) rămâne; proba de memorie la lot 12 e în istoria acestui fișier.

CERERE DE PROBĂ: 13d5de2 [candidat] — **treapta 4 = prima noapte în OS** (codul dovedit la 3A bis: `cand-668a`, sau `os-673` când e GATA DE TEST; NU P6-442 — un singur lucru nou pe probă):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000`. Cheile pe stick ca la 3A bis (`permite-paznic-nucleu`, `permite-0x20-notat`); regula C-197 pornește oricum singură (peste 4 000 de pași).
- **Cifrele așteptate:** 400 000 / 400 000 de pași, numere finite, ~70,75 ms/pas → ~7 h 52 min de pași + 20 de puncte × ~65 s ≈ 22 min → **~8 h 15 min** în total; 20 de puncte scrise și recitite cu SHA; temperatura ≤ ~70 °C; rândul `loturile trase pe rand de pe disc (P6-427): 400000 citite`; heap fără creștere mare. Regula: o oprire (căldură, gardă, NaN, paznic) = NU TRECE, cu motivul în raport; o pană la mijloc → același rând reia din ultimul punct.
- Fereastra: o noapte, după ce Kronos termină S182 / S183 — o hotărăsc centrul și Adrian.

CERERE DE PROBĂ: 4b3a434 [candidat] — **P6-442, punctul de control mai repede** (ziua, ~25 min; după treapta 4 sau într-un gol):
- **Rândul pentru `teste.txt`:** `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 20000 --punct-513 5000`
- **Cifrele așteptate:** „scrierea” **~65 s → 15–35 s** pe 1,1 GB (sub 40 s = reparat; peste 50 s = cauza e în altă parte, iar bucățile rândului spun unde); bucățile: datele ~10–20 s, golirea < 1 s, recitirea ~8–15 s, ștergerea vechiului < 1 s (de la al doilea punct). Pașii ~70,7 ms, ca la 3A bis.

## Urmează
- CI 673 / 674 — roșu → reparat întâi; 673 verde → `GATA DE TEST: os-673` + `RELEASES_PASTRATE.md`.
- **P6-435 c** (ferestrele din `ferestre.bin`): după răspunsul Kronos la S181 pasul 0. Apoi rândul K1 la 2 h pe un Release nou, cu pachetul S181 pe `CYBERDATE`.

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE`. `os-665`: + paznicul pe nucleu, KGR1 F32, examenul pe grup, `--rata-kronos`. `os-668`: + `--start-pachet`, `--adunare-loturi`. `13d5de2` (→ os-673): regula C-197 implicit pe rulările lungi, `std`-ul Rust. `4b3a434`: punctul de control fără comenzile mici.

## De ce are nevoie de la ceilalți
- **Kronos (pentru c):** răspunsul S181 pasul 0; apoi pachetul S181 și cele trei `validare_curata.txt` pe stick (P6-432 b).
- **Centrul:** pachetul pe `CYBERDATE` (`/disk/antrenare/pachet/`) — scriere pe discul workstation-ului, cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- O noapte întreagă în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când (aștept „da”).
- Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”), ca să știm dacă 0x20 vine de la memorie.
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
