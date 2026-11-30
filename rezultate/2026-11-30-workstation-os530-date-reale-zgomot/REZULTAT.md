# 30 nov 01:12 — nucleul os-530, date reale: P3p și martorul `dw-lat`, de câte două ori (zgomotul) — RECORD 28 229 simb/s

- Rulat 30 nov ~01:15–02:05, `ceas 70`, nucleul os-530 (`22db121`), `--date-reale`, lot 6. Sursa: `rezultate/os-automat/2026-11-30/ciclu-auto-20261130-0122/0136/0150…`, `gpu-jurnal-269…`.

| rând | verdict S141 | ms pe pas placă | simb/s |
|---|---|---|---|
| (1) P3p | **n-a ajuns la #513:** `antrenare mini pe placa: oprita: memorie insuficienta: 69042176 octeti` (eroare nouă, alta decât E10) | — | — |
| (2) martor `dw-lat` | ACELEAȘI NUMERE | 109,22 | 28 127 |
| (3) P3p | ACELEAȘI NUMERE | **108,82** | **28 229** |
| (4) martor `dw-lat` | ACELEAȘI NUMERE | 109,33 | 28 098 |

- **Record nou pe date reale: 108,82 ms = 28 229 simb/s** (≈ 72 % din Windows), cu aceleași numere ca PyTorch în toți cei 10 pași.
- Toate citirile pe date reale până acum: P3p 108,99 / 108,82; martor 109,46 / 109,22 / 109,33 → P3p e mai rapid cu ~0,4–0,5 ms de fiecare dată; zgomotul dintre porniri ~0,2–0,3 ms pe aceeași variantă.
- **E11 (nou):** primul rând al pornirii s-a oprit la `antrenare mini` cu „memorie insuficientă” (69 MB). Pentru Cyber Universe.

## Pornirea scurtă de la 02:17 (P3p date reale lot 6 × 2)
- Rândul 1: **E11 din nou** — `antrenare mini … memorie insuficienta` (jurnal `gpu-jurnal-274.txt`, 343 KB, identic ca mărime cu 269). Tipar: **primul rând al pornirii, când e lot 6 pe date reale** (01:12 și 02:17); la 00:10 primul rând a fost lot 2 pe date reale și a mers.
- Rândul 2: P3p **108,79 ms = 28 238 simb/s** (record mic, = S141).
- Citirile P3p pe date reale: 108,99 / 108,82 / 108,79 → media 108,87; martorul 109,46 / 109,22 / 109,33 → media 109,34. **P3p −0,47 ms, stabil.**

## Pornirea de la 03:47 (nucleul os-531), rândul 2: P3p date reale lot 6
- 109,20 ms = 28 131 simb/s, = S141. **Atenție:** rândul a rulat după proba lungă `--mm-tc` și raportul spune „lanțul a mai rulat 734 s după cerere (cererea ține 600 s): IEȘIT din fereastră” → o parte din pași nu au fost la viteza maximă. **Ipoteză pentru zgomotul de ~0,3–0,6 ms:** cât din cei 10 pași cad în fereastra de 600 s a rândului. De verificat de Cyber Universe (poate și antrenarea ar trebui să ceară 1 800 s).
- E11 nu a apărut (primul rând al pornirii a fost proba, nu lot 6 pe date reale) — se potrivește cu tiparul.

## Ultima pornire a nopții, 04:37 (nucleul os-531): P3p date reale ca prim rând + martor
- Rândul 1: **E11 din nou** (`antrenare mini … memorie insuficienta: 69042176 octeti`, `gpu-jurnal-282.txt`, 343 295 octeți — identic cu 269 și 274). **Tipar confirmat 3 / 3: E11 apare de fiecare dată când primul rând al pornirii e lot 6 cu `--date-reale`** (01:12, 02:17, 04:37); nu apare când primul rând e lot 2 pe date reale (00:10) sau proba `--mm-tc` (03:47).
- Rândul 2: **E10** (`i7-citit: ESEC`, `gpu-jurnal-283.txt`, 122 188 octeți, cu jurnalele GSP-RM). Nimic n-a rulat din #513 în această pornire.
