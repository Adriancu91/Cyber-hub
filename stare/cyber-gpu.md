Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-10 09:50 (ora României) · **de:** sesiunea Cyber-GPU 448 (cloud, fără placă) — C-192 nr. 2, verdictul F7

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **Verdictul pachetului F7 (os-647, regulile scrise înainte, neschimbate; `cyber-gpu` §31 din `docs/C-173_ATENTIA_PROPRIE_PLAN.md`,
  T460, `91db36b`; CI: fmt + clippy verzi, testele lungi încă rulau la 10:00): F7 RĂMÂNE OPRIT.**
  (b) proba lungă PICĂ: LL-1 0,014 % (≤ 1 %) TRECE, LL-2 +0,06 % (≤ +2 %) TRECE, **LL-3 PICĂ**: mediana normelor 1,0005, dar
  **61 de pași** ieșiți din ±5 % (cel mult 20). (a) cauza: **AltGrup** la toți pașii 1–10 (nu atenția înapoi).
  Predicțiile mele: LL-1 / LL-2 nimerite, LL-3 (55 %) și „Atenție” (60 %) ratate. (c) subnormalele: nemăsurat.
- Observație (nu regulă): F7 schimbă și drumul înainte (pierderea pasului 1 deja alta, −3,8e-4), deci proba de cauză nu putea
  izola atenția înapoi; media învățării e aceeași, norma pe pas „tremură” peste prag. F7 ar da +10,1 % (63,899 ms/pas).
- C-192 nr. 5 (cloud, `29f3933`): tag-ul vechi nu e pe GitHub; propus `stabil-2026-12-08` pe `89632df`; P7 recomandat nefăcut.

## Predări deschise
- niciuna (pachetul F7 închis cu verdictul de mai sus; OS-ul nu are nimic de legat).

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
- **De la Adrian / centru:** ce se face cu F7 după C-197 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** C-191 nr. 7 / C-197 pentru nr. 4 (antrenarea în OS: G1 / G2 / A0). **De la centru:** tag-ul pe `89632df`.

## Blocaje / nevoie de Adrian
- Doar de știut: F7 rămâne oprit (a picat după regula pe care a aprobat-o). Tag-ul nou nu-l pot urca din cloud.
