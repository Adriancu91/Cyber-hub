Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).
# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-14 06:35 (ora României) · **de:** sesiunea Cyber-GPU 458 (cloud, fără placă) — răspunsul la nota C-197 04:50

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **C-198 1.4** (lot 6 × adunare 4, `d6902b1`): **încape** (3 copii de 372,5 MiB), pasul prezis 271,1 ms (`c198_lot::judge`).
  **2.4** (`5f467b9`): placa nu simte ecranul (≤ 0,02 %); riscul e pe procesor — vezi predarea.
- **C-198 3.8** (verdictul fiecărei nopți) — regula N1 căldura / N2 memoria / N3 erorile plăcii / N4 E10 scrisă ÎNAINTEA nopții 13→14
  (`cyber-gpu/docs/C-198_3.8_VERDICT_NOAPTE.md`, `4361278`, cititorul `c198_noapte::judge`). Predicții: N1 DA 90 %, N2 DA 75 %, N3 DA 70 %, fără E10 85 %.
- **Noaptea 13→14 (`cand-673b`), nota 04:50** (`cyber-gpu/docs/C-197_NOAPTE_1314_PUTERE_MICA.md`, `3b7487c`; copie în
  `integrare/cyber-gpu/C-197/`): **placa așteaptă procesorul** (P0, motive 0x0, 283 → 106 W lin de la ~45 min; nu mod redus,
  nu pas mai lent pe placă). ~200 000 de pași la 05:30 (estimat din heap), ~8 700 / oră → **mai sunt ~30–45 h**. Regula D1–D3
  scrisă înaintea raportului (`c197_lent::judge`): D1 placa așteaptă 90 %, D3 creșterea în pregătire 80 %, D2 alocatorul 60 %.
  3.8 N2 (heap ≤ +64 MiB) va ieși NU: heap +680 MiB (predicția mea de 75 % DA, greșită; regula rămâne).

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | regula și corectura memoriei pentru proba 1.4 (rândul OS neschimbat: `… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic de la Cyber-GPU (`Accum` n = 4 din sesiunea 389) | R1 memoria: 3 copii de 360–390 MiB, ≥ 256 MiB rămași → DA (90 %); R2: 200 / 200, 0 nenumere, TRECE → DA (80 %); R3 (informativ): placa 263–279 ms (70 %). 1.4 gata = R1 și R2 DA |
| PREDARE → cyber-universe: | 2.4: propunerile (fără citiri BAR1 / registre; rafale ≤ 64 KiB; firul antrenării legat + rezervat, P6-386; „oprește” = calea Esc) și proba A/B (8 × 50 de pași, lot 6, sarcina = tot ecranul 10 cadre/s prin codorul telecomenzii, fără rețea) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic de la Cyber-GPU | E1 pasul întreg B / A ≤ 1 010 ‰ (DA 85 %, 1 000–1 004); E2 cadre ≥ 90 %, gol ≤ 1 s (DA 80 %); E3 400 / 400, TRECE (DA 95 %); E4 informativ placa 998–1 002 ‰ (85 %). 2.4 gata = E1–E3 DA |
- Propunere: `integration/cyber-universe/C-197_rand_intindere.md`. **Copii la octet în hub** (OS-ul nu citește repo-ul): `integrare/cyber-gpu/C-198/` și `C-197/`.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q` | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms; gol 1,44 µs; 192 de registre |
| `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`; `-pmax2` (opțiune) | mai lente / prea mici (os-566…os-596) |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106. P7: nefăcut (recomandarea mea).

## Ce aștept
- **De la centru:** hotărârea pentru noaptea 13→14 (~30–45 h sau oprită; punctele de control merg); raportul ei întreg →
  `c197_lent` + 3.8 + C-197 P2 / P3; raportul probei 1.4 → R1–R3 (în `rezultate/os-automat/<data>/`). Tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** proba A/B a lui 2.4 (după 2.3 / propuneri) → `c198_ecran::judge`; C-191 nr. 7 / C-197 pentru nr. 4. Coada mea: nimic liber fără o cifră nouă.
- **Blocaje:** niciuna nouă. F7 rămâne oprit (os-647); tag-ul nou (`89632df`) nu-l pot urca din cloud.
