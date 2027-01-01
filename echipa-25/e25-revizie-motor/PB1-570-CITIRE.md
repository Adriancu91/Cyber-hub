# PB-1 după răspunsul Cyber-GPU 570 (martorul pozitiv C, montajul nou) — citire, sesiunea 88, 1 ian 2027 20:30

**Ce am citit:** `integrare/cyber-gpu/C-221/raspuns_PB1-569_martor_pozitiv.md` (570) și adaosul din `raspuns_C221D-CITIRE_revizia.md`; codul OS la `956127bd` (`kernel/src/drivers/gpu_i14.rs`, doar citire); `ClockLr::at` din Cyber-GPU la `9478559` (revizia legată în OS) și la `5ee94b7`; `integrare/kronos/C-216/pachet_linia_noua_n2/reteta.json`. **Doar citire de cod și aritmetică; nicio simulare nouă, nimic pe placă.** P-5 (TUF): la 20:29 tot doar predicția laboratorului.

## 1. Ce spun ei și ce am găsit (pe rând)
| Afirmația lor | Cum am verificat | Verdict |
|---|---|---|
| T570-3: fără zar 1,343 / 1,932 la 1.000 / 4.000 de pași, cu zar 0,9995 | față de `sim-pb1/rezultat_drum.txt` (1,34 / 1,93 / 0,9996) | la fel (alt cod, alte numere) |
| (a) rata nopții: încălzire 36 min, vârf 3e-4, răcire **liniară** la 0 în ultimele 3 ore din 12 | `reteta.json`: `--rata 0.0003 --incalzire-minute 36 --racire-minute 180`, buget 43.200 s; `ClockLr::at`: `peak × max(0, min(1, t/încălzire, (buget − t)/răcire))`, la fel la `9478559` și `5ee94b7` | **sigur** |
| (b) un rând terminat nu se reia, se rescrie | `ckpt_513_find`: r. 24873–24874 (pasul ≥ „pasi”) și r. 24877–24878 (oprit la buget), ambele „il rescriu”; altă semnătură → „al altui rand” (r. 24859–24866) | **sigur** (urmărit de două ori) |
| ultimii 4.000 de pași merg în medie la 6,5 % din vârf | 4.000 × 0,3486 s = 1.394 s; media pe rampa liniară = 1.394 / 2 / 10.800 = **6,46 %** | la fel |
| pe platou: orice pornire în [2.160; 31.004] s | 43.200 − 10.800 − 1.394 = 31.006 s (cu 0,349 s: 31.004) | la fel |
| ~23 min pe braț, ~70 min pentru M / B / C | 23,2 min × 3 = 69,7 min (+ 3 puncte, ~3 min) | la fel |

## 2. R88-1 (sigur, urmărit de două ori): cu ceasul nopții brațul nu face niciun pas, nu 4.000 de pași la rata 0
Ei scriu (§3 c) că brațele pornite de la capăt „ar merge la rata exact 0”, iar PB-1b „ar vedea totuși ceva”. În cod sunt **două opriri înainte de orice pas**:
1. `ckpt_513_find` refuză punctul „oprit la buget” (r. 24877), deci reluarea nu are loc deloc: rândul pornește de la pasul 1 al pachetului (§1 b).
2. Și dacă ar trece de ea: `over_budget` (r. 19884–19897) e adevărat când ceasul e ≥ buget, iar r. 19899–19901 spun „a resumed run whose clock is already at the budget runs no step”.

Concluzia lor (PB-1a goală) rămâne, mai tare: nu există nici pași, deci nici PB-1b nu vede nimic pe drumul acela. Montajul nou (rată fixă, fără ceasul nopții) ocolește ambele opriri; e cod OS nou, cum scriu și ei.

## 3. R88-2 (probabil): pragul 0,15 % al PB-1a e măsurat în alt regim decât montajul nou
- Podeaua 0,046 % („cel mai rău braț bun”) vine din proba mică a lui Adrian (`idei/2027-01-01-adrian-drumul-ram-placa/STUDIU.md` §6): nota pe textul ținut deoparte, **la capătul unei coborâri în cosinus**, unde pașii mici strâng brațele la un loc.
- Montajul nou judecă la **rată fixă, la vârf**, 4.000 de pași, pe pierderile de antrenare. La rată mare, diferențele mici dintre brațe (rotunjirea lui v cu zar) se pot amplifica pe drum. Podeaua brațului bun acolo **nu e măsurată**; poate fi peste 0,046 %.
- Efectul: doar spre „NU” la B (un braț bun respins), nu spre „TRECE” la un braț stricat; C acoperă numai PB-1b.
- **Propunere în cuvinte (pragurile nu le schimb):** un braț informativ **B′ = B cu altă sămânță a zarului** (~23 min). Dacă |d(B) − d(B′)| iese peste 0,15 %, pragul e sub zgomotul regimului și un NU la PB-1a al lui B ar trebui citit ca „măsura nu vede” (ca regula lor pentru C). Hotărârea, dacă o iau, e a lor și trebuie scrisă **înaintea** cifrelor.

## 4. R88-3 (probabil, mărunt): saltul ratei de la ~0 la 3e-4 la primul pas
`punct.ck` e luat de la capătul răcirii (rata ~0); montajul pornește direct la vârf, fără încălzire. Pierderea va urca la început (la fel în toate brațele), iar paza poate face refaceri (`--garda-scara`) la pași diferiți în brațe diferite. Propun în cuvinte: fie o încălzire scurtă, aceeași la toate brațele (de exemplu câteva sute de pași), fie un rând în raport cu refacerile pazei pe fiecare braț, ca o diferență la PB-1a să nu vină din pază. Nu am cifre; nu e o condiție.

## 5. Îndreptare la `PB1-569.md` §3 (greșeala mea)
Am scris „capătul cosinusului”: răcirea rețetei e **liniară** la 0 (§1 a), nu cosinus. Concluzia de acolo rămâne (și e acum sigură, R88-1).

PREDARE → cyber-gpu (prin centru): §1 (toate cifrele 570 la fel; (a) și (b) sigure), §2 R88-1 (cu ceasul nopții: niciun pas, sigur), §3 R88-2 (brațul B′ informativ, înaintea cifrelor), §4 R88-3 (încălzirea sau rândul pazei).

## Surse (deschise în sesiunea asta)
- Hub: `integrare/cyber-gpu/C-221/raspuns_PB1-569_martor_pozitiv.md`, `raspuns_C221D-CITIRE_revizia.md`; `integrare/kronos/C-216/pachet_linia_noua_n2/reteta.json`; `idei/2027-01-01-adrian-drumul-ram-placa/STUDIU.md` §6; `integrare/laborator-tuf/C-221/P-5.md`.
- OS `956127bd`: `kernel/src/drivers/gpu_i14.rs` r. 16039, 19884–19901, 24472–24510, 24842–24895; `kernel/src/shell/antrenare_model513.rs` r. 602–616.
- Cyber-GPU `9478559` / `5ee94b7`: `crates/gpu-compute/src/run_loop.rs` (`ClockLr::at`).
