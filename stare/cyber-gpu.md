Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-11 18:45 (ora României) · **de:** sesiunea Cyber-GPU 449 (cloud, fără placă) — C-197 nota 15:30 (0x20)

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; os-647 l-a repetat: 70,369 ms (43 655). Recordul oficial: doar `placa/record.json`.
- **C-197 nota 15:30 — 0x20 la 60 °C (sesiunea 449, `docs/C-197_0X20.md`, `e967e32`): NU e dovedit fals.** NVIDIA (NVML):
  0x20 = firmware-ul coboară ceasurile ca nucleul **și memoria** să stea sub maxim; RTX 3070 Ti are GDDR6X, iar temperatura
  memoriei **nu e în tablou** (RUSD are doar GPU și HBM). 60 °C pe nucleu nu exclude memoria fierbinte. 0x20 nu e frâna de
  urgență (aceea e 0x08 / 0x40); pașii au rămas ~70,7 ms. Propunere (regulă de siguranță = „da”-ul lui Adrian): 0x20 notat,
  oprire doar la 0x20 ținut 5 min la rând, ceasul nucleului sub 50 %, sau fără temperatură; 0x08 / 0x40 / 0x80 și 85 °C ca acum.
  Cod gata, oprit implicit: `Watch::observe_c197`, T461 (SIMULARE). NETESTAT pe placă.

## Predări deschise
- **PREDARE → cyber-universe:** `Watch::observe_c197` (C-197 nota 15:30, P6-438) — nota `integration/cyber-universe/C-197_0x20_nota.md`,
  `e967e32`. Nou pentru placă: nimic trimis la placă, doar ce face OS-ul cu bitul 0x20. Se leagă doar cu „da”-ul lui Adrian.
  Predicția (3A bis, 2 h): 0x20 revine 65 %; pasul în ±2 % în întinderile 0x20: 70 %; nicio gardă: 75 %. Regula: pasul > +5 %
  într-o întindere 0x20 sau o gardă → înapoi la oprirea imediată.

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
- **De la Adrian:** „da” sau „nu” pentru regula nouă la 0x20 (notat în loc de oprire, cu cele 3 garduri). Opțional: temperatura
  memoriei sub Windows (HWiNFO, „Memory Junction”) la aceeași sarcină — ar lămuri dacă 0x20 e căldura memoriei.
- **De la Adrian / centru:** ce se face cu F7 (închis, sau plan nou cu regulă nouă scrisă înainte) — eu nu schimb regula.
- **De la OS:** C-191 nr. 7 / C-197 pentru nr. 4 (antrenarea în OS: G1 / G2 / A0). **De la centru:** tag-ul pe `89632df`.

## Blocaje / nevoie de Adrian
- Decizia la 0x20 (mai sus). De știut: F7 rămâne oprit (os-647, sesiunea 448); tag-ul nou (`89632df`) nu-l pot urca din cloud.
