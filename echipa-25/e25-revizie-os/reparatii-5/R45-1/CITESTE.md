# R45-1 — poarta modelului mărit pe faza pe bucăți (OS `2ea6c312`, `kernel/src/drivers/gpu_i14.rs` r. 16296–16332)

**Ce e greșit (sigur, drumul urmărit de două ori; blocaj, fără pierdere de date):**
- Pe faza pe bucăți, poarta `model_mare` numără arena planului pe **simboluri** (`model_mare::budget`, T = 512): 5.985 MiB la 16 × 768. Din ea scade doar R-3 al planului pe bucăți (−57 MiB); R-8 e 0 pe bucăți.
- Arena care se mapează de fapt e cea a planului pe **bucăți**: ~2.656 MiB.
- Cu liberul măsurat la I16 / P626 (7.474 MiB), poarta spune LA LIMITĂ (marja ~360 MiB, sub pragul de 512).
- O probă (≤ 26.000 de pași) pornește. **O noapte nu pornește:** `NU A RULAT: poarta spune LA LIMITA si randul nu e o proba`. Asta e valabil și pentru `--mareste-16`, și pentru pachetul de 16 straturi (P6-605).
- Cu poarta de azi, noaptea ar porni abia de la un liber măsurat ≥ 7.626 MiB.

**Ce schimbă (`reparatie.diff`, 11 rânduri, `git apply --check` trece pe `2ea6c312`):**
- Pe placă, pe faza pe bucăți: arena porții = `probe0.bytes()`, adică arena planului care se mapează, cu R-3 scos deja. Raportul primește un rând nou: `poarta pe faza pe bucati (R45-1): …`.
- Pe simboluri: ramura P6-632 de azi rămâne neschimbată.

**Ce NU schimbă:**
- `acc`, zonele și rezerva porții; `batch_fits`; poarta pe simboluri (deci și cea de la a doua pornire, după trecere, care dă ÎNCAPE ca la I16);
- SIMULARE, semnătura punctelor, scrierile pe disc.

**Modelul (pe procesor, cu biblioteca `367721c`):** `model_t45_poarta.rs`. Se rulează ca test de integrare al lui `nvidia-ga104`, într-o copie locală: `cargo test --release --test t45_poarta -- --nocapture`. Ieșirea e în `IESIRE.txt`:
- azi, la 16 straturi: LA LIMITĂ, marja 360 → noaptea nu pornește;
- cu R45-1: ÎNCAPE, marja 3.632 → pornește;
- la 12 straturi poarta nu se folosește, iar planul dă 2.118 MiB (raportul P626: 2.119).

**Nu e compilat aici** (nucleul nu se construiește în această sesiune): îl compilează sesiunea OS cu `tools/build.sh`.

**Proba:**
- QEMU nu o poate arăta: în SIMULARE poarta doar raportează forma plăcii.
- Pe placă, dovada e rândul porții din raportul A3: azi `-> LA LIMITA (marja ~360 MiB)`, iar cu R45-1 rândul nou și `-> INCAPE`.
- Pe procesor e de ajuns modelul de mai sus.
