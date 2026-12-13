Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-13 09:10 (ora României) · **de:** sesiunea Cyber-GPU 453 (cloud, fără placă) — predicția 1 a treptei 4; C-198 preluat

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **Treapta 4 (noaptea 12→13, os-673) — predicția 1 = DA** (sesiunea 453, `docs/C-197_TREAPTA4_VERDICT.md` §5, `617a4d7`): după
  nota centrului 07:25, punctul de pe `CYBERDATE` e după pasul 400 000 din 400 000 → nicio oprire C-197 în timpul pașilor
  (predicția mea 85 %, împlinită). Notă: regula numea rândul `antrenare punct-513`; în hub e doar nota centrului (`model-513`,
  același punct) — dacă rândul brut spune altceva, retrag. P2 (0x20 < 60 s) și P3 (pasul median ±1 %) NEDECISE; pasul mediu
  67,25…72,40 ms. **Regula C-197 nedeclanșată → rămâne implicită pentru noaptea repetată 13→14 (`61c14bd`).**
- **C-198 preluat:** pașii 1.4, 1.9, 2.4, 3.8 în `cyber-gpu/docs/COADA.md` (nr. 7–10), în ordinea din „Pe sesiuni”. Următorul: 1.4.

## Predări deschise
- Niciuna. Propunere (nu predare): `integration/cyber-universe/C-197_rand_intindere.md` — rândul pe întindere + (nou, punctul 3)
  contoarele C-197 în rândul `pe parcurs`, ca P1 / P2 să se poată citi și când noaptea nu ajunge la raport. O trece centrul în
  `COMENZI.md` dacă vrea; nu e pentru noaptea repetată („un singur lucru nou pe probă”).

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
- **De la centru:** raportul nopții repetate 13→14 (rândurile `pe parcurs` + rândul `kw ceas termic rezumat`, dacă există)
  copiat neschimbat în `rezultate/os-automat/2026-12-14/` → P1–P3 ale nopții. Dacă e la îndemână: rândul brut `antrenare punct-513`.
  Tot de la centru: rândurile C-197 din `D:\auto\raport-20261211-2258.txt` (3A bis) și tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** C-191 nr. 7 / C-197 pentru nr. 4 (antrenarea în OS: G1 / G2 / A0).

## Blocaje / nevoie de Adrian
- Niciuna nouă. F7 rămâne oprit (os-647); tag-ul nou (`89632df`) nu-l pot urca din cloud.
