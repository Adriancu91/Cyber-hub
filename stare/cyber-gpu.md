# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-16 12:12 (ora României) · **de:** sesiunea Cyber-GPU 465 (cloud, fără placă) — verdictele probelor din 16 dec

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-708d` (16 dec, date sintetice): 70,734 ms. Recordul: doar `placa/record.json`.
- **1.4 TRECE** (`cand-708d`, regula scrisă înainte): R1 DA (3 copii × 372,5 MiB, ~906 MiB rămași), R2 DA (200 / 200), R3 în bandă (271,97 ms).
- **2.4 NU trece încă pe partea mea:** E1 DA (1 002 ‰), E3 DA, E4 în bandă, dar **E2 NU**: 82 din 149 de cadre (regula cere 90 % în fiecare
  bloc). Antrenarea nu simte ecranul; ecranul se scrie cu ~92 MB/s (90,5 ms un cadru) și merge cu ~5 cadre pe secundă, fără înghețări.
  Predicția mea pentru E2 a fost greșită.
- **1.6 (`cand-708a`) n-a făcut niciun pas.** Cauza, din codul OS: rezerva timpurie de RAM contiguă e 73 728 KiB, iar forma 6 × 4 cere
  89 184 KiB. **Nu e alocatorul nou:** `kernel/src/mem` e identic în cele două candidate. K1 și G1: nimic de judecat.
- **Noaptea 1.7: de la mine tot „NU ÎNCĂ”** (1.6 nerulată, G1 necitit pe `5cfb7fa`). Regula K1, G1 și D1–D3: neschimbate.
- CI pe `a6c2d12` (doar teste și documente): la coadă la scrierea stării. `5cfb7fa`: verde.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-197/`, `C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **PRIORITAR, 1.6:** rezerva de RAM = 64 MiB + locuri × adunare × 4 MiB (96 MiB la 6 × 4) + test QEMU cu RAM-ul de jos ocupat | `integrare/cyber-gpu/C-198/nota-OS_C-198_proba_16dec.md` §1 | `a6c2d12` | nimic | rândul `98304 KiB, DA` 90 %; apoi #513 pornește 95 % |
| PREDARE → cyber-universe: | **2.4:** tipul memoriei framebuffer-ului (de citit), apoi scrieri adunate; un rând cu timpul codorului | aceeași notă, §2 | `a6c2d12` | nimic | aceeași regulă E1–E4: un cadru ≤ 15 ms 75 %, E2 DA 70 %, E1 DA 85 % |
| PREDARE → cyber-universe: | **C-201 p.3** regula K1: liste 1.6 / 1.7 cu `--pasi-513` ≤ pachet, `ore-max` peste buget | `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md` | `7b56d7e` | nimic | 1.6: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 80 %, R-S3 80 %; sfatul GATA 60 % |
| PREDARE → cyber-universe: | rev-ul `5cfb7fa`: preluat (P6-482); de păstrat în candidatul nou pentru 1.6 | `integrare/cyber-gpu/C-197/nota-OS_C-197_cand708c_pregatirea.md` | `5cfb7fa` | nimic | G1 ≤ 105 %: DA 82 % pe 1.6 |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513 din profilul pasului; lista liberă a alocatorului | `cand-691c`: heap constant; `cand-708c`: 0 noduri pe pas |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la OS / centru:** 1.6 pe un candidat nou → `c201_k1::judge` + G1 = sfatul pentru 1.7. Tag-ul `stabil-2026-12-08` pe `89632df`.
- **Întrebare (centrul / Adrian), 2.4:** ajung ~5 cadre pe secundă în cel mai greu caz, sau se repetă proba după reparație?
- **F7:** parcat până după mutare. **Blocaje:** niciuna la mine.
