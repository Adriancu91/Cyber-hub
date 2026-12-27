# T44 — ZERO-ACC (P6-639, `wip/P6-639` `7ebab605`): e `acc` tot 0 la pasul 1?

Doar un model pe procesor (`model_t44.py`, Python 3, fără biblioteci), scris de noi după citirea codului:
OS `7ebab605` `gpu_i14.rs` r. 16271–16279 (mărimea arenei), 18719–18737 (urcarea), 18749–18830 (ce se scrie până la pasul 1),
15123–15145 (`fill_arena_piece`); Cyber-GPU `367721c` `grad_accum.rs` r. 55–66 (`Accum::new`).

**Ieșirea** (`IESIRE.txt`): 4.800 de cazuri, VRAM cu resturi; `acc` murdar la pasul 1: 0 cu codul vechi, 0 cu P6-639; 0 refuzate. Contra-proba (urcarea tăiată înaintea lui `acc`) dă MURDAR. TRECE.
Cinstit: prima rulare a modelului a dat 96 de refuzuri. Greșeala era a modelului: pusesem o urcare mică după capătul planului, deci în `acc`. Verificarea nouă a refuzat-o, cum trebuia. Am mutat-o în plan, ca în cod.
**Ce nu schimbă P6-639:** nicio scriere pe disc, nicio semnătură de punct, niciun program de pe placă.
**Proba în QEMU (a sesiunii OS, dacă vrea):** rândul `bucatile fata de urcarile planului: N / N identice` pe `kronos-gpu-antrenare-513-q8-adunare`. El compară și bucățile lui `acc`. ZQ-1 la bit singur nu spune mult: în simulare memoria plăcii pornește probabil goală.
