# R25-1 — „primul pas” al unei rulări reluate (L-1 al lui `e25-revizie-motor`, citit a doua oară, și ce mai atinge)

**Unde:** `kernel/src/drivers/gpu_i14.rs` (OS `017a301b`), funcția `train_513_resident`: închiderea `prepare` (r. 18778–19862),
`run_steps` (r. 20076 și 20096), rândul de pornire R-3 (r. 16237). Numerele de rând sunt pe `017a301b`; cu lanțul de patru aplicat se mută cu ~4.

**Ce e greșit (sigur, drumul urmărit de două ori):** în `prepare`, `k` e pasul din toată antrenarea (`data.get(k)`, pasul = k + 1),
iar bucla pornește de la `start = r.done` (r. 18363, 20009). Toate cele 28 de locuri `k == 0` din `prepare` și cele 2 din `run_steps`
înseamnă „primul pas al acestei rulări”, dar la o rulare reluată dintr-un punct nu sunt niciodată adevărate.
Urmări, în ordinea gravității:
1. **`--greutati-o-data` (P6-600) + orice reluare = rularea se oprește la primul pas** („NU A RULAT: greutati o data: lipsesc semnele copiilor”).
   Profilul pasului (`mprof`, r. 18859) se face doar la `k == 0`, masca copiilor la fel (r. 19762), iar fără mască fiecare pas e refuzat (r. 19766).
   **Rândul `--faza-bucati` din faza a doua pornește mereu dintr-un punct**, deci cu `--zone-comune --greutati-o-data` (cerute de centru
   pentru rândul nopții, C-210 22:05) faza a doua nu poate rula niciodată, iar o noapte reluată se oprește înaintea primului pas.
   Nicio pierdere de date (refuz înaintea oricărei trimiteri), dar noaptea e pierdută. **Gravitate: blocaj.** Azi niciun rând din hub nu le are.
2. **`--fara-zone-moarte` (P6-613) reluat: `dead_zones::check` nu rulează deloc** (`dead_now = k < 1 sau 2`, r. 19531), iar rândul de pornire
   scrie oricum „lista finala verificata”. Singurul semn: lipsește rândul `R-3: … check: … DA` de la capăt. Paza e doar tăcută: fereastra n-are
   pagini, deci o scriere greșită tot oprește canalul. **Mărunt azi** (R-3 e refuzat pe faza pe bucăți, deci nu poate intra în noapte — L-3, sigur;
   rândurile Z / Z-R3 nu au `--punct-513`).
3. **`--pas-v10-opt` reluat: lista de pornire (copiile f16 ale greutăților) nu se trimite** (r. 20076); primul pas citește copii nescrise
   în rularea aceasta. **Probabil** (n-am găsit altă scriere a copiilor la reluare, o singură căutare). Azi nu se atinge: drumul v10 nu e pe niciun rând (noaptea e pe `--pas-q8`).
   Restul locurilor `k == 0` sunt rânduri de raport (numărători spuse o dată): la o reluare lipseau din raport.

**Reparația (`reparatie.diff`, peste lanțul de patru):** în `prepare` și la cele două locuri din `run_steps`, `k == 0` → `k == start`;
`dead_now = dead_on && k < start + (1 sau 2)`; rândul de pornire spune „lista finala **va fi** verificata inaintea primului pas al rularii
(…; randul R-3 de la capat spune DA)”. Pentru o rulare nouă `start = 0`: **același cod, aceleași liste, același raport** (în afară de textul acelui rând).
Dacă se aplică și R24-2: `reparatie-peste-R24-2.diff` (2 rânduri, după R22-3 + R24-2 + R25-1) face la fel în textul refuzului lui R24-2 (`k == start`, `at == start`).
**Ce NU schimbă:** nicio listă de comenzi, niciun program, nicio scriere pe disc, nimic din punct, acord, modele sau pachet; nimic pe rândurile fără `--punct-513`.

**Probat aici (SIMULARE pe procesor / compilare):**
- `test/` (model pe procesor al regulii „primul pas”, scris din codul citit): **azi 4 cazuri greșite (b, d, f, h), reparat 0** — `IESIRE.txt`.
- `git apply` pe `017a301b` + lanțul de patru (R5-1, R8-1, R8-2, R16-1); se aplică și peste R22-3 + R24-2.
- `cargo check --release` (fără trăsături / `qemu-test` / `qemu-test,test-gpu-sim`): 0 erori, avertismente 45 / 116 / 108 = baza; la fel cu R22-3 + R24-2 + adaosul.
- `e25-integrator/legari/aplica-toate.sh --fara-qemu` pe lanț + R25-1: **TOATE TREC, 12 legări**, avertismente = baza.

**Proba în QEMU (rămâne a sesiunii OS):** scenariul cu model mic `-513-zone-moarte` + `--punct-513 M`, oprit după primul punct și reluat:
azi la reluare lipsește rândul `R-3: … check: … DA`; reparat apare (iar `-513-zone-moarte-refuz` refuză și la reluare). La fel cu
`--zone-comune --greutati-o-data` + `--punct-513`: azi reluarea iese „NU A RULAT … lipsesc semnele copiilor”; reparat rulează și are rândul „greutati o data”.
