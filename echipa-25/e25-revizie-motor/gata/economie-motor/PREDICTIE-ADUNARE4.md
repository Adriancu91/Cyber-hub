# Predicția probei „`check` pe cele 4 lanțuri ale adunării” (sesiunea 21, 2026-12-25 ~01:35, scrisă înaintea oricărei rulări)

**Ce probez (SIMULARE pe procesor, doar gazda, nimic pe placă):** pe Cyber-GPU `d52979c`, lanțul de împachetare al lui T517 (lista nopții,
lot 6, `--pas-q8`, v10 + cap f16, `-wq -wqa -cst -pmax`), dar pe listele **adunării pe 4**, cum le face OS-ul (`gpu_i14.rs` r. 19452-19475,
`49ad128`): `step_mixed_accum(…, S, 4)`; lanțul A0 pe planul cu `g = acc` și pe zona de lot A0 (`micro_plan_513`), A1 și A2 pe planul cu
zonele de lot A1 / A2, G pe planul însuși. Planul cu R-3 (`with_dead_zones_out`, fereastra departe), apoi `dead_zones::check` pe fiecare lanț.

| # | Ce cred că iese | Încredere |
|---|---|---|
| A1 | `check` trece pe toate cele 4 lanțuri (niciun cuvânt în fereastră afară de 0x38 al erorii tăcute) | 85 % |
| A2 | fiecare lanț are exact o lansare tăcută cu paza la 0x38 (`quiet = 1`) | 85 % |
| A3 | fiecare lanț are tot 487 de QMD-uri (lista adunării diferă de a pasului simplu doar în constante) | 70 % |
| A4 | față de același lanț fără R-3: mutare pură de adrese; în fereastră ajung doar câmpul erorii și src-ul copiei netrimise (ca la T517 R3-2) | 75 % |
| A5 | Z-5 pe forma nopții: o fereastră pusă la începutul lui `acc` e PRIMITĂ de `with_dead_zones_out` | 95 % |
| A6 | …și `check` o REFUZĂ pe lanțul A0 (A0 scrie `g = acc`, deci numește `acc` peste tot) | 90 % |
| A7 | …dar `check` o PRIMEȘTE pe lanțul G (G nu numește `acc`; `g = acc + g` îl adaugă OS-ul în afara listei) | 65 % |
| A8 | o fereastră pusă la începutul zonei de lot A0 (după `acc`) e primită de `with_dead_zones_out`; `check` o refuză pe A0, o primește pe G | 60 % |

Ce nu acoperă proba: copiile lotului prin RAM (`--lot-prin-ram`, `batch_ram`), lansarea `adunare:acc` / `adunare:final` și copia pierderilor
(le adaugă OS-ul după tăietură), zonele comune (`--zone-comune`). Pragul de „trece”: rezultatul lui `check`, cuvânt cu cuvânt; nu-l schimb.
