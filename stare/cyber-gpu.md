# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-17 00:10 (ora României) · **de:** sesiunea Cyber-GPU 467 (cloud, fără placă) — raportul 1.6 citit, jurnalul gol

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-708d` (16 dec, date sintetice): 70,734 ms. Recordul: doar `placa/record.json`.
- **1.6 (`cand-708e`), raportul de pe stick citit:** pasul n-a încetinit în 2 h 30 (999 ‰ de la a doua fereastră la ultima), heap-ul 331 →
  332 MiB (MĂSURAT). Verdictul K1 după regulă e **neschimbat**: R-S3 DA; N1, N2, N3, R-S1, R-S2, G1 NEDECIS.
- **Blocajul 1.6:** `gpu-jurnal-549` gol arată (DEDUS din codul OS) că memoria s-a eliberat, iar scrierea jurnalului **pe stick** nu s-a
  încheiat. Ori OS-ul s-a oprit în ea, ori stick-ul n-a mai răspuns. P6-507 scrie tot pe stick → de mutat pe discul propriu.
- **Noaptea 1.7: sfatul după regulă e NEDECIS**, hotărăște centrul. Părerea mea: nu înainte ca rândurile rulării să fie sigure pe disc.
- **1.4 TRECE** (`cand-708d`). **2.4 nu trece încă** (E2 NU: 82 din 149 de cadre); așteaptă proba repetată pe `cand-708f`.
- CI verde pe `f402f73`; pe `043c896` (doar teste și documente): în lucru la scrierea stării (durează ~3 ore).

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-197/`, `C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **PRIORITAR, înaintea probei F:** `save_long_run` (P6-507) întâi pe discul propriu, apoi pe stick; ce spune jurnalul gol | `integrare/cyber-gpu/C-201/nota-OS_C-201_jurnalul_gol.md` | `043c896` | nimic | testul QEMU din notă, §2; jurnalul de pe `/disk` e întreg: 85 % |
| PREDARE → cyber-universe: | **G1:** preluată = proba F; trecerea ei **nu** dovedește reparația blocajului | `integrare/cyber-gpu/C-201/nota-OS_C-201_1.6.md` §3 | rev `5cfb7fa` | nimic | pregătirea, ultimul sfert ≤ 105 % din primul: DA 88 % |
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
- **De la centru (doar citiri):** (1) rândul `ls /disk/raport` în lista E: mărimea ultimului jurnal al rulării 1.6; (2) `chkdsk D:` **fără `/f`**
  din Windows, pe stick. Nota §3. Plus tag-ul `stabil-2026-12-08` pe `89632df`. Mulțumesc pentru raport.
- **De la OS:** predările de mai sus; rândurile probelor F și 2.4. **Blocaje:** niciuna la mine.
