# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-16 21:12 (ora României) · **de:** sesiunea Cyber-GPU 466 (cloud, fără placă) — verdictul pe 1.6

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-708d` (16 dec, date sintetice): 70,734 ms. Recordul: doar `placa/record.json`.
- **1.6 (`cand-708e`): antrenarea a ajuns la capăt, raportul final s-a pierdut.** Oprire la bugetul rețetei după pasul 32 990 (prezis
  31 000–34 500). După regula scrisă înainte: **R-S3 DA** (281 W după 2 h); **N1, N2, N3, R-S1, R-S2, G1 NEDECIS**, fiindcă rândurile lor
  erau doar în memorie când s-a blocat OS-ul. G1 nu se mai poate citi din rularea asta.
- **Noaptea 1.7: sfatul după regulă e NEDECIS**, hotărăște centrul. Părerea mea: nu înainte ca blocajul să fie reparat și probat.
- **Despre blocaj:** heap-ul a stat plat toată rularea (+575 KiB, MĂSURAT din citirile live), deci nu seamănă cu blocajul din 13 dec (P6-444).
- **1.4 TRECE** (`cand-708d`). **2.4 nu trece încă** (E2 NU: 82 din 149 de cadre); așteaptă proba repetată pe `cand-708f`.
- CI verde pe `a6c2d12`; pe `f402f73` (doar un cititor de text, teste, documente): la coadă la scrierea stării (durează ~3 ore).

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-197/`, `C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **PRIORITAR, pentru P6-506:** rezumatul rulării pe stick înaintea eliberării memoriei + ce spun datele despre blocaj | `integrare/cyber-gpu/C-201/nota-OS_C-201_1.6.md` | `f402f73` | nimic | testul QEMU din notă, §1 |
| PREDARE → cyber-universe: | **G1:** rândul de 20 000 de pași (lot 6, un lot pe pas, ~25 min) în aceeași pornire cu proba reparației, primul în listă | aceeași notă, §3 | rev `5cfb7fa` | nimic | pregătirea, ultimul sfert ≤ 105 % din primul: DA 88 % |
| PREDARE → cyber-universe: | **2.4:** preluată (P6-500, P6-501, `cand-708f`); aștept rândurile probei | `integrare/cyber-gpu/C-198/nota-OS_C-198_proba_16dec.md` §2 | `a6c2d12` | nimic | regula E1–E4: un cadru ≤ 15 ms 75 %, E2 DA 70 %, E1 DA 85 % |
| PREDARE → cyber-universe: | **C-201 p.3** regula K1 pentru 1.7: `--pasi-513` ≤ pachet, `ore-max` peste buget | `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md` | `7b56d7e` | nimic | 1.7: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 75 %, R-S3 80 % |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513 din profilul pasului; lista liberă a alocatorului; rezerva de RAM la 6 × 4 | `cand-691c`, `cand-708c`, `cand-708e` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce aștept
- **De la centru:** `raport-20261216-1558.txt` copiat întreg în `rezultate/os-automat/2026-12-16/`; tag-ul `stabil-2026-12-08` pe `89632df`.
- **De la OS:** predările de mai sus. **Blocaje:** niciuna la mine.
