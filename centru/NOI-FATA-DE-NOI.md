# Noi față de noi — antrenările liniei noi, una sub alta

**De ce există (C-221 E, Adrian 1 ian 05:35):** „facem comparații cu noi: ce viteze, ce învățare am avut și unde am ajuns”.
Aici nu se compară nimic cu Windows și cu nimeni din afară. Un rând pe antrenare, scris de centru din raportul brut al stației.
Etichete: MĂSURAT = citit din raport; SOCOTIT = aritmetică pe cifre măsurate.

## Tabelul

| | Noaptea 1 | Noaptea 2 |
|---|---|---|
| Data | 31 dec 2026 14:54 → 1 ian 02:21 | 1 ian 2027, 09:29 → 22:17 |
| Pornire | de la zero | în continuare, din modelul nopții 1 (`7dd7f930…`, pasul 193.803) |
| Model | 16 × 768, 126.383.616 greutăți | același |
| Text | pachetul `linia_noua_16x768`: 482,6 mil. simboluri (252 mil. cuvinte), 32 de surse | `linia_noua_16x768_n2`: același text, ferestre noi (amestecat din nou) |
| Rețeta | bucăți 250 min, apoi simboluri; vârf 6e-4; buget 625 min | bucăți 1 min, apoi simboluri; vârf 3e-4 (încălzire 36 min, răcire 180 min); buget 720 min |
| Durata antrenării | 11 h 27 min (MĂSURAT) | ~12 h 30 min (ceasul 43.200 s + 1.762 s de puncte; SOCOTIT) |
| Pași | 193.803 (129.526 pe bucăți + 64.277 pe simboluri) | 123.819 (518 pe bucăți + 123.301 pe simboluri); oprită la buget |
| Pasul pe bucăți | ~114,7 ms (MĂSURAT, Cyber-GPU 567) | ~114 ms (primii 10 pași, MĂSURAT) |
| Pasul pe simboluri | 349,46 ms, mediana (MĂSURAT) | 349,47 ms, mediana (MĂSURAT) |
| Simboluri pe secundă | bucăți ~107.000; simboluri ~35.200 (SOCOTIT: 12.288 pe pas) | simboluri ~35.200 (SOCOTIT) |
| Simboluri trecute prin model | 2,38 mld. (SOCOTIT: pași × 12.288) | 1,52 mld. (SOCOTIT); cu noaptea 1: 3,90 mld. |
| Pierderea | **9,8539 → 2,3065** (media pe 500 de pași: 8,1175 → 2,2628; ultimul sfert 2,505) | pe simboluri **~2,35 → ~2,15** (mediile primilor / ultimilor 10.000 de pași); ultima fereastră de 500: **2,1330**; ultimul pas 2,0093 |
| Puncte de control | 50, toate recitite; ~58 s fiecare pe simboluri (4,2 % din timp) | 31, toate recitite; ~57 s fiecare (3,9 % din timp) |
| Erori / pași săriți | 0 / 0 | 0 / 0 |
| Placa | RTX 3070 Ti, ~275 W, 67 °C | la fel (12:01) |
| Note (examene) | de la Kronos, după noaptea 2 | de la Kronos |
| Modelul scos pe stick | 3.688 s pentru 505 MiB (~137 KB/s) | — |

## Ce s-a schimbat între ele și de ce
- Noaptea 2 pleacă din modelul nopții 1, cu ferestre noi (sămânța 20270101) — cererea lui Adrian din 1 ian 04:12.
- Vârful ratei e mai mic (3e-4), fiindcă modelul nu mai e la început.
- Faza pe bucăți e de 1 minut: codul de pe stick (`cc24ac5`) cere rețeta 1; forma „A-scurt”.

## Ce urmărim de la o antrenare la alta
1. Pierderea la capăt, pe același fel de măsură (simboluri).
2. Pasul în ms și simbolurile pe secundă.
3. Cât timp iau punctele de control și scoaterea modelului pe stick (C-221 B).
4. Notele lui Kronos pe aceleași examene.

Surse: `rezultate/2026-12-31-noaptea-1/REZULTAT.md`, `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md`,
`rezultate/os-automat/2027-01-01/ciclu-auto-20270101-0942.txt`, rețeta lui Kronos din `integrare/kronos/C-216/`.
