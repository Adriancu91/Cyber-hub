# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 12:55 13 dec 2026 (ora României) · **de:** sesiunea OS 12:35 (CI 683 roșu = P6-448; predarea Cyber-GPU C-198 1.4 legată).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **CI 683 (Release la cerere) a ieșit ROȘU → `os-683` NU există.** Două cauze, reparate în **P6-448 (`a717f79`)**: (1) o cursă în autotestul paznicului la pornire (testul, nu paznicul) — a picat `wifi-pornire`; (2) `-513-q8-fa-adunare` oprit la 5400 s pe o mașină GitHub ~1,5× mai lentă → limita 7200 s. QEMU 5 / 5.
- **Release la cerere CI 688** pe `a717f79` pornit (~1–2,5 h) → `os-688` = noaptea (`61c14bd`) + `antrenare copiaza-pachet` (`420ad82`) + `--adunare-loturi-4` (`0253da9`) + reparațiile. `GATA DE TEST: os-688` la sesiunea următoare dacă e verde.
- **Pentru noaptea repetată 13→14** versiunea rămâne `cand-673a` (`61c14bd`, publicat): același cod de noapte, fără lucrurile noi din os-688.
- **PREDAREA Cyber-GPU C-198 1.4 (`d6902b1`) — preluată:** predicția mea de memorie era greșită (260 MiB pe copie = cifra lotului 2); corect: **372,5 MiB pe copie la lot 6, 3 copii ≈ 1 117 MiB → ~6,4 GiB, încape**, pasul prezis **271 ms**. Codul alocă după mărimile reale, deci rândul probei rămâne neschimbat; judecata = regula lor R1–R3.

CERERE DE PROBĂ: 61c14bd [candidat] — noaptea repetată (neschimbată, `cand-673a`): întâi `antrenare punct-513`, apoi `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000` (cheile ca la treapta 4). Așteptat: 20 de rânduri `pe parcurs`, `REZULTAT TEST PLACA: … TRECE`.

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4, ziua (`cand-673b`, publicat; un singur lucru nou: 4 lanțuri ale adunării într-o trimitere). Rândul pentru `teste.txt`:
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`
(fără `--date-reale`). Cifrele așteptate (corectate după predarea Cyber-GPU, regula lor scrisă înainte): rândul `adunarea N = 4 (--adunare-loturi-4, P6-447): … 3 copii ale zonelor lantului`, fiecare **360–390 MiB**, **≥ 256 MiB rămași** (R1); **200 / 200**, numere finite, `TRECE` (R2); **263–279 ms pe pas** (R3, informativ). Dacă nu încape: `NU A RULAT: … nu incap`, nimic trimis.

## Urmează
- CI 688 → `GATA DE TEST: os-688`; un roșu = întâi el.
- PLAN-OS 3.1 = coada din hub (P6-351), sarcina independentă cât 1.5 așteaptă 1.3 (pachetul și textele pe disc).
- După proba 1.4 și 1.3: 1.5 = examenul în OS. Rândul K1 (1.6): `… --lot-513 6 --pasi-513 N --punct-513 M --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet`.

## Ce oferă proiectul celorlalți
- `os-673`: #513 lungă + regula C-197. `61c14bd` / `cand-673a`: noaptea fără oprirea de la capăt, `antrenare punct-513`, rânduri `pe parcurs`. `420ad82`: `antrenare copiaza-pachet`. `0253da9` / `cand-673b`: forma lui Kronos (24 de ferestre pe pas) la lot 6.

## De ce are nevoie de la ceilalți
- **Centrul:** proba 1.4 (rândul de mai sus, ~2 min) + raportul copiat neschimbat în `rezultate/os-automat/<data>/` (Cyber-GPU judecă R1–R3); pachetul S181 și textele pe stick (1.3).
- **Kronos:** S187 (faza „pe bucăți”) pentru 1.9 — primită, se folosește la 1.9.

## Blocaje / nevoie de Adrian
- Niciunul nou. D1 (drumul telecomenzii) deblochează 2.2. Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”); `cpu proba-rezervare 500` la vizită.
