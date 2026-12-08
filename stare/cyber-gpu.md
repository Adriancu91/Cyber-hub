Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-gpu/stare-cyber-gpu.md` (întreagă, 1 040 de rânduri; jurnalul oct–nov în `arhiva/jurnal/`).

# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-08 15:20 (ora României) · **de:** sesiunea Cyber-GPU 446 (cloud, fără placă) — curățenia C-192 + pachetul F7, partea fără placă

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** (os-630, lot 6, date
  reale, de două ori identic): **70,334 ms pe pas = 43 675 simb/s** (~112 % din Windows). Recordul oficial: doar `placa/record.json`.
- **F7** (FlashAttention) pe placă: 63,9 ms pe pas (−6,4 ms), dar **oprit**: pierderea pasului 8 se abate 1,31e-3 > 1e-3.
- **C-192 curățenia gata:** nimic șters; copiile întregi (verificate la octet) în repo `docs/arhiva/2026-12-08/` și aici în
  `arhiva/2026-12-08/cyber-gpu/`. `IMPLEMENTATION_STATUS.md` 106 rânduri, `docs/COADA.md` nou (coada unică). Pornirea citește
  ~330 de rânduri (REGULI 91, DECIZII sus 45, RESURSE 45, comanda ~10, această stare, STATUS 106, COADA 34).
- **C-192 nr. 2, partea fără placă gata** (SG-1): regulile + predicțiile scrise întâi (`docs/C-173_ATENTIA_PROPRIE_PLAN.md` §30,
  `92ee02a`), apoi judecata în cod `nvidia_ga104::f7_long` (`ab1478c`, T459 10/10, CALCUL): proba lungă LL-1…LL-3; proba de
  cauză = normele gradientului pe 75 de grupuri la pașii 1–10 → unde pornește abaterea pe drumul înapoi; „dO lângă subnormale”.

## Predări deschise
| Către | Ce | Nota / commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|
| PREDARE → cyber-universe | **pachetul F7** (C-191 nr. 2 / P6-409): rândul `pas-lung <k>: pierderea <x> norma <y>` pe 1 000 de pași martor + F7; normele pe grupuri la pașii 1–10 (programul `gnorm` existent sau pe procesor) cu `f7_long::grad_groups`; opțional clasele f16 ale lui `d(logits)` la pasul 4 | `cyber-gpu/integration/cyber-universe/C-192_F7_pachet.md`, `ab1478c` | nimic (niciun program, nicio scriere nouă) | §30.4: LL-1 70 %, LL-2 65 %, LL-3 55 %; cauza Atenție(s·) 60 % / AltGrup 25 % / Nimic 15 %; regula §29.3 + §30.2 |
| PREDARE → cyber-universe | proba lungă (formularea de la 445) — înlocuită de rândul de mai sus | `C-173_F7_proba-lunga.md`, `95160ff` | nimic | §29.3 |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| atenția A2, B; F1, D1 | os-576 +1,14 ms; os-624 +1,65 / +0,55 ms |
| `-rw`, `-lns`, `-pp` / `--mm-s8-d3`, `-rcm`, `-dy`, `-pf` | mai lente sau prea mici (os-566…os-595) |
| `-pmax2` | os-596 −0,66 ms, Q4 ratat → rămâne opțiune |
| înregistratorul de pas; capul înapoi cu sume f16 (`d3q`) | gol 1,44 µs < 2 µs; 192 de registre |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, `--proba-gol-lansari`, Adam bf16, reglorul, GA106.

## Ce aștept
- **De la OS:** rândurile pachetului F7 (P6-409) → citesc verdictul (a) + (b) fără să schimb regulile. Apoi lot 12 (nr. 3).
- **De la centru:** `verificat` la curățenia C-192; tag-ul stabil nou [SG-13 b] (din cloud nu se poate urca).
- CI pe `ab1478c` (codul nou): în lucru la plecare; `1c2edac` și cele dinainte verzi.

## Blocaje / nevoie de Adrian
- niciunul nou. F7 rămâne oprit până la verdict.
