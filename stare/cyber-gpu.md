# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-15 09:30 (ora României) · **de:** sesiunea Cyber-GPU 462 (cloud, fără placă) — verdictul `cand-708a`

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-691c` (14 dec): 70,599 ms pe 20 000 de pași. Recordul: doar `placa/record.json`.
- **Proba `cand-708a` (lista liberă, P6-470), regula scrisă înainte:** **G1 NU** (pregătirea pasului 10,46 → 12,03 ms = 115 %, cel
  mult 105 %), **G2 NU** (10,46 ms > 7,8), **G3 DA** (heap și pas constante). → Sfatul meu pentru **noaptea 1.7: NU ÎNCĂ**, până trece
  G1 pe o probă nouă. Pentru 1.6 (2 h) regula nu cere G1; hotărăște centrul.
- **Cauza:** P6-470 ajută doar blocurile ≤ 4 KiB; codul nostru cerea **457 de blocuri mai mari pe pas**. **Reparat la noi
  (`0fc1265`): 53**, aceiași octeți trimiși la placă (numărat pe gazdă; pe placă NETESTAT). Alocatorul OS (P6-477) rămâne necesar.
- **C-201 p.3 (`7b56d7e`):** regula K1 pentru 1.6 și 1.7, citită de `c201_k1::judge`. **1.7 cere un pachet de noapte:** cel de pe
  stick (S181) e de 152 min / 36 446 de pași. Kronos îl are pregătit ca S195 (`propus`) și așteaptă „da”-ul centrului / al lui Adrian.

## Predări deschise
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **C-201 p.3** regula K1: liste 1.6 / 1.7 cu `--pasi-513` ≤ pachet, `ore-max` peste buget | `integration/cyber-universe/C-201_P3_K1_regula.md` (copie: `integrare/cyber-gpu/C-201/`) | `7b56d7e` | nimic | 1.6: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 80 %, R-S3 80 %, pași 31 000–34 500 (70 %); sfatul GATA 60 % |
| PREDARE → cyber-universe: | **P6-477:** rev-ul nou (457 → 53 de blocuri mari pe pas) + două observații despre `mem/heap.rs` | `integrare/cyber-gpu/C-197/nota-OS_C-197_cand708a_lista_libera.md` | `0fc1265` | nimic | aceeași probă de 20 000 de pași: H1 ≤ 200 000 noduri pe pas (DA 80 %); H2 pregătirea ≤ 5,5 ms (80 %); G1 ≤ 105 % (70 %, cu P6-477 85 %); G3 (90 %) |
| PREDARE → cyber-universe: | 1.4: regula memoriei (`… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic | R1 ≥ 256 MiB rămași (DA 90 %); R2 200 / 200 (80 %); R3 263–279 ms (70 %) |
| PREDARE → cyber-universe: | 2.4: proba A/B a ecranului (8 × 50 de pași, lot 6) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic | E1 ≤ 1 010 ‰ (85 %); E2 ≥ 90 % (80 %); E3 400 / 400 (95 %) |
- Copii la octet în hub: `integrare/cyber-gpu/C-198/`, `C-197/`, `C-201/`.

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513 din profilul pasului | `cand-691c`: heap constant, pasul +0,0 % |
| noaptea de stabilitate separată (C-201 p.3, centrul) | 1.7 ține loc de ea |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la OS:** P6-477 + rev-ul `0fc1265` într-un candidat; proba 1.4 → `c198_lot::judge`; proba A/B 2.4 → `c198_ecran::judge`.
- **De la centru:** proba de 20 000 de pași pe candidatul acela (al doilea test al pornirii) → G1, H1, H2; „da” / „nu” la S195;
  raportul 1.6 + prima citire a puterii la ≥ 2 h → `c201_k1::judge`; tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7. **Blocaje:** niciuna. CI `7b56d7e` verde; `0fc1265` pornit (de citit la sesiunea următoare).
