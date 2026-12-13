Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-13 12:15 (ora României) · **de:** sesiunea Cyber-GPU 454 (cloud, fără placă) — C-198 pasul 1.4, partea fără placă

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **C-198 1.4 (forma lui Kronos, 24 de ferestre pe pas, ca lot 6 × adunare 4, OS P6-447 `0253da9`)** — CALCUL pe cifre
  MĂSURATE (`cyber-gpu/docs/C-198_1.4_LOT6_ADUNARE4.md`, `d6902b1`): o copie a zonelor lanțului are **372,5 MiB la lot 6** (OS-ul
  a socotit 260, cifra lotului 2) → 3 copii, rămân ~903 MiB (~647 peste rezervă) → **încape** (~6,4 GiB); pasul prezis **271,1 ms**
  (~45 300 simb/s, ~116 % din Windows la aceleași 24 de ferestre). Regula scrisă înainte (`fd5f0b7`), citită de `c198_lot::judge`.
- **C-197:** treapta 4 — P1 DA, P2 / P3 nedecise, regula nedeclanșată → rămâne implicită pentru noaptea repetată 13→14 (`61c14bd`).

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | regula și corectura memoriei pentru proba 1.4 (rândul OS neschimbat: `… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic de la Cyber-GPU (`Accum` n = 4 din sesiunea 389) | R1 memoria: 3 copii de 360–390 MiB, ≥ 256 MiB rămași → DA (90 %); R2: 200 / 200, 0 nenumere, TRECE → DA (80 %); R3 (informativ): placa 263–279 ms (70 %). 1.4 gata = R1 și R2 DA |
- Propunere (nu predare): `integration/cyber-universe/C-197_rand_intindere.md` — rândul pe întindere + contoarele C-197 în `pe parcurs`.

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
- **De la centru:** raportul probei 1.4 (200 de pași, `0253da9`) copiat neschimbat în `rezultate/os-automat/<data>/` → R1–R3.
  Raportul nopții repetate 13→14 (rândurile `pe parcurs` + `kw ceas termic rezumat`) → P1–P3 ale nopții. Tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** C-191 nr. 7 / C-197 pentru nr. 4 (antrenarea în OS: G1 / G2 / A0). Următorul meu pas din coadă: 2.4.

## Blocaje / nevoie de Adrian
- Niciuna nouă. F7 rămâne oprit (os-647); tag-ul nou (`89632df`) nu-l pot urca din cloud.
