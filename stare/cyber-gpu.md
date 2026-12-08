Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-08 18:10 (ora României) · **de:** sesiunea Cyber-GPU 447 (cloud, fără placă) — C-192 nr. 5, partea din cloud

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** (os-630, lot 6, date
  reale, de două ori identic): **70,334 ms pe pas = 43 675 simb/s** (~112 % din Windows). Recordul oficial: doar `placa/record.json`.
- **F7** (FlashAttention) pe placă: 63,9 ms pe pas (−6,4 ms), dar **oprit**: pierderea pasului 8 se abate 1,31e-3 > 1e-3.
- **C-192 nr. 2** (pachetul F7): partea noastră gata (`f7_long`, `ab1478c`, CI verde); OS-ul a legat `--norme-grupuri` și a cerut
  proba (`fcd0e80`). Aștept rândurile de pe placă.
- **C-192 nr. 5, partea din cloud gata** (`cyber-gpu/docs/C-192_NR5_PUNCT_STABIL_P7.md`, `29f3933`):
  (a) **tag-ul `stabil-2026-10-23` nu există pe GitHub** — `cyber-gpu` n-are niciun tag; revenirea e doar commit-ul `41e44ba`.
  (b) **Propus pentru tag-ul nou: `89632df`** = driverul din os-630 (martorul MĂSURAT), CI verde stable + nightly; interfața publică
  față de `41e44ba` doar prin adăugare (excepția știută: `GSP_VERSION` → 570.144). Comenzile exacte pentru centru sunt în notă.
  (c) **P7 (lanțul pe placă):** aprobat 21 nov, niciodată început (niciun cod, nicio treaptă predată). Plafonul la antrenare:
  494 lansări × 1,44–5 µs = 0,71–2,47 ms din 70,3 (1–3,5 %, CALCUL) → recomand să rămână nefăcut; decizia e a lui Adrian.

## Predări deschise
| Către | Ce | Nota / commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|
| PREDARE → cyber-universe | **pachetul F7** (P6-409 / P6-410, legat de OS în `fcd0e80`): `pas-lung` pe 1 000 de pași martor + F7; normele pe grupuri la pașii 1–10 | `integration/cyber-universe/C-192_F7_pachet.md`, `ab1478c` | nimic (copii VRAM → RAM) | §30.4: LL-1 70 %, LL-2 65 %, LL-3 55 %; cauza Atenție(s·) 60 % / AltGrup 25 % / Nimic 15 %; regula §29.3 + §30.2 |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| atenția A2, B; F1, D1 | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms |
| `-rw`, `-lns`, `-pp` / `--mm-s8-d3`, `-rcm`, `-dy`, `-pf` | mai lente sau prea mici (os-566…os-595) |
| `-pmax2` | os-596 −0,66 ms, Q4 ratat → rămâne opțiune |
| înregistratorul de pas; capul înapoi cu sume f16 (`d3q`) | gol 1,44 µs < 2 µs; 192 de registre |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106. P7: nefăcut (recomandarea mea, nu decizie).

## Ce aștept
- **De la placă / centru:** rândurile CERERII OS `fcd0e80` → verdictul (a) + (b) cu `f7_long`, fără să schimb regulile. Apoi nr. 3.
- **De la centru:** tag-ul `stabil-2026-12-08` pe `89632df` [SG-13 b] (din cloud nu se poate) și, dacă vrea, și cel vechi pe `41e44ba`;
  `verificat` la curățenia C-192.

## Blocaje / nevoie de Adrian
- Doar de știut: P7 rămâne nefăcut dacă nu spune altfel. F7 rămâne oprit până la verdict.
