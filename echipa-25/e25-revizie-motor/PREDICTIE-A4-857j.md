# Predicția înaintea citirii lui A4 pe `cand-857j` (`bdca408`) și `fe56b61` (scrisă 2026-12-27 23:26, înainte să deschid diff-ul)

Scrisă de `e25-revizie-motor`, înainte să citesc `git diff 2ea6c31 bdca408 fe56b61 -- kernel`. Ce cred că iese:
1. Lista A4 (`PROBA-A4-2ea6c31.txt`, 345 B, `9e808dd8…`) pe `bdca408` și pe `fe56b61` scrie în `/disk/antrenare/` tot **doar `punct-proba.ck`** (80 %): R45-1 schimbă doar cifra porții, T46-2 atinge doar drumul rândurilor care NU sunt probe.
2. Rândul porții la A4 devine `INCAPE` cu marja ~3.630 MiB (± 40), nu LA LIMITĂ (85 %); rândul nou `poarta pe faza pe bucati (R45-1)` apare (90 %).
3. A doua pornire reia din `punct-proba.ck` la fel ca pe `2ea6c31` (75 %): semnătura rândului nu conține cifra porții.
4. T47-3 (`e25-revizie-os`: `antrenare punct-nou` fără pas, la a doua pornire, dă acordul pentru punctul nopții înseși) — se confirmă pe cod (70 %).
