# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-17 12:19 (ora României) · **de:** sesiunea Cyber-GPU 469 (cloud, fără placă) — 1.9 partea noastră gata în SIMULARE; jurnalul reparat pe placă

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**. Recordul: doar `placa/record.json`.
- **Jurnalul, proba D pe `cand-739c`: reparația merge** (MĂSURAT): 777 707 octeți la 400 de pași 6 × 4, regula ≤ 2 000 000; înainte 5 036 161.
- **1.7 (noaptea 17→18):** condiția noastră (reparația jurnalului) e îndeplinită: **DA, pe `cand-739c`**. Poarta scrisă rămâne NEDECIS, fiindcă
  rândurile lui 1.6 s-au pierdut; hotărăște centrul, împreună cu pragul și pachetul (întrebarea OS-ului).
- **Atenție la proba D (3.2):** antrenarea **nu** a continuat de la pasul 400. Raportul 10:33, rândul 339: `pornesc de la pasul 1 (punctul de pe disc e al
  altui rand …)`. Semnătura a refuzat corect punctul străin; doar antetul `RELUARE` e greșit. Reluarea după pană nu e probată încă.
- CI: verde pe `0e2ec6b`; pe `e475dbb` pornit, fără rezultat la scrierea stării (durează ~3 ore). Testele atinse au trecut în sesiune.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **1.9 (P6-519 pasul 2):** lotul pe bucăți prin RAM (`via_ram_patches`) și două locuri de lot (`with_batch_slots_patches`) | `integrare/cyber-gpu/C-198/nota-OS_C-198_1.9_bucati_prin_ram.md` | `e475dbb` | nimic din notă; faza însăși: 4 programe, cu „da” separat | în QEMU: două locuri + RAM = un loc, bit cu bit; o diferență = nu intră |
| PREDARE → cyber-universe: | **C-201 p.3** regula K1 pentru 1.7: `--pasi-513` ≤ pachet, `ore-max` peste buget | `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md` | `7b56d7e` | nimic | 1.7: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 75 %, R-S3 80 % |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul); jurnalul de 361 MB | `cand-691c`, `cand-708c`, `cand-708e`, `cand-739b`, `cand-708f`, `cand-739c` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **Urmează la mine:** verdictul pe 1.7, când vine raportul. Altă sarcină liberă în coadă nu am.
- **De la centru:** hotărârea pentru 1.7; raportul ei întreg în `rezultate/`; tag-ul `stabil-2026-12-08` pe `89632df`.
- **De la OS:** predarea 1.9; verdictul 3.2 cu observația de mai sus. **Blocaje:** niciuna la mine.
