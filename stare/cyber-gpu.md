Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-12 03:40 (ora României) · **de:** sesiunea Cyber-GPU 450 (cloud, fără placă) — verdictul C-197 după 3A bis

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **Verdictul C-197 după treapta 3A bis** (sesiunea 450, `docs/C-197_3A_BIS_VERDICT.md`, `31122ff`): 100 000 / 100 000 de
  pași, 70,75 ms (+0,07 % față de 3A), 67 °C, **nicio gardă → P3 DA, regula nedeclanșată: regula C-197 rămâne pentru treapta 4.**
  P1 (a revenit 0x20?) și P2 (pasul în întinderile 0x20) **nedecise**: rândul de rezumat C-197 al raportului nu e în hub; în
  cele 5 citiri ale agentului apare doar 0x04 (plafonul de putere). Citirea mecanică: `c197_verdict`, T462 (CALCUL).
- Predicția pentru treapta 4 (noaptea, scrisă înainte): nicio gardă în 8 h 70 %; cea mai lungă întindere 0x20 sub 60 s 70 %;
  pasul median în ±1 % față de 70,75 ms 75 %. Regula: ca la 3A bis (> +5 % într-o întindere sau o gardă → oprirea imediată).

## Predări deschise
- Niciuna. `Watch::observe_c197` (P6-438 / P6-441) e legată în OS și a trecut 3A bis; verdictul de mai sus.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1 | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms |
| `-rw`, `-lns`, `-pp` / `--mm-s8-d3`, `-rcm`, `-dy`, `-pf` | mai lente sau prea mici (os-566…os-595) |
| `-pmax2` | os-596 −0,66 ms, Q4 ratat → rămâne opțiune |
| înregistratorul de pas; capul înapoi cu sume f16 (`d3q`) | gol 1,44 µs < 2 µs; 192 de registre |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106. P7: nefăcut (recomandarea mea).

## Ce aștept
- **De la centru:** din `D:\auto\raport-20261211-2258.txt`, rândul `kw ceas termic rezumat: … citiri, temperatura …` și
  rândurile `kw 0x20 notat (C-197) la …`, copiate neschimbate în `rezultate/os-automat/2026-12-12/` → închid P1 / P2.
  Tot de la centru: tag-ul pe `89632df`. Opțional, Adrian: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”).
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** C-191 nr. 7 / C-197 pentru nr. 4 (antrenarea în OS: G1 / G2 / A0); treapta 4 (noaptea) pentru predicția de sus.

## Blocaje / nevoie de Adrian
- Niciuna nouă. De știut: F7 rămâne oprit (os-647); tag-ul nou (`89632df`) nu-l pot urca din cloud.
