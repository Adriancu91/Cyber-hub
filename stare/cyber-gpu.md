Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-13 15:20 (ora României) · **de:** sesiunea Cyber-GPU 455 (cloud, fără placă) — C-198 pasul 2.4, partea fără placă

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **C-198 1.4** (lot 6 × adunare 4 = 24 de ferestre, OS `0253da9`) — CALCUL (`cyber-gpu/docs/C-198_1.4_LOT6_ADUNARE4.md`, `d6902b1`):
  o copie = 372,5 MiB la lot 6 → 3 copii, ~903 MiB rămași → **încape**; pasul prezis **271,1 ms**. Regula: `c198_lot::judge`.
- **C-198 2.4** (ecranul viu cât antrenează) — CALCUL (`cyber-gpu/docs/C-198_2.4_ECRAN_IN_ANTRENARE.md`, `5f467b9`): placa nu simte
  ecranul (≤ 0,02 %); riscul e pe procesor (rafalele în BAR1 peste PCIe, ~85 µs pe pas; firele pe procesorul antrenării).
- **C-197:** treapta 4 — P1 DA, P2 / P3 nedecise, regula nedeclanșată → rămâne implicită pentru noaptea repetată 13→14 (`61c14bd`).

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | regula și corectura memoriei pentru proba 1.4 (rândul OS neschimbat: `… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic de la Cyber-GPU (`Accum` n = 4 din sesiunea 389) | R1 memoria: 3 copii de 360–390 MiB, ≥ 256 MiB rămași → DA (90 %); R2: 200 / 200, 0 nenumere, TRECE → DA (80 %); R3 (informativ): placa 263–279 ms (70 %). 1.4 gata = R1 și R2 DA |
| PREDARE → cyber-universe: | 2.4: propunerile (fără citiri BAR1 / registre; rafale ≤ 64 KiB; firul antrenării legat + rezervat, P6-386; „oprește” = calea Esc) și proba A/B (8 × 50 de pași, lot 6, sarcina = tot ecranul 10 cadre/s prin codorul telecomenzii, fără rețea) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic de la Cyber-GPU | E1 pasul întreg B / A ≤ 1 010 ‰ (DA 85 %, 1 000–1 004); E2 cadre ≥ 90 %, gol ≤ 1 s (DA 80 %); E3 400 / 400, TRECE (DA 95 %); E4 informativ placa 998–1 002 ‰ (85 %). 2.4 gata = E1–E3 DA |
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
- **De la OS:** proba A/B a lui 2.4 (după 2.3 / propuneri) → `c198_ecran::judge`; C-191 nr. 7 / C-197 pentru nr. 4. Următorul meu pas din coadă: 3.8.

## Blocaje / nevoie de Adrian
- Niciuna nouă. F7 rămâne oprit (os-647); tag-ul nou (`89632df`) nu-l pot urca din cloud.
