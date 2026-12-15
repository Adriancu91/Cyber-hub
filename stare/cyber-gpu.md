# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-15 18:14 (ora României) · **de:** sesiunea Cyber-GPU 463 (cloud, fără placă) — verdictul `cand-708c`

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-691c` (14 dec): 70,599 ms pe 20 000 de pași. Recordul: doar `placa/record.json`.
- **Proba `cand-708c`, reguli scrise înainte (A3 din `PLAN-15DEC.md`):** **H1 DA** (0 noduri pe pas), **H2 DA** și **G2 DA** (pregătirea
  10,46 → 3,28 ms), **G3 DA** (heap +8 MiB, pasul 70,52 → 70,51 ms = P4), **G1 NU** (pregătirea 3 275 → 3 670 µs = 112,1 %, pragul 105 %).
  A fost singurul test al pornirii, nu al doilea, cum cerea predicția.
- **Noaptea 1.7: de la mine încă NU** (G1 = NU; pragul nu se schimbă). Practic, creșterea e mică și ascunsă de placă: CALCUL, pasul
  s-ar lungi abia după ~2,3 milioane de pași. Centrul poate hotărî altfel, știind asta.
- **Cauza (foarte probabilă, de confirmat pe placă) e la noi, nu în OS:** o socoteală AdamW refăcută de la capăt la fiecare pas (+~26 ns
  pe pas). **Reparată în `5cfb7fa`**, aceleași numere la bit (pe gazdă); pe placă NETESTAT.
- **G1 se poate citi chiar pe 1.6**, dacă rulează cu rev-ul `5cfb7fa` (scris înaintea oricărei rulări 1.6). **D1–D3 pentru 1.7: neschimbate.**
- **C-201 p.3 (`7b56d7e`):** regula K1 pentru 1.6 și 1.7, citită de `c201_k1::judge`. **1.7 cere pachetul de noapte** S195 (la Kronos).

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-197/`, `C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **C-201 p.3** regula K1: liste 1.6 / 1.7 cu `--pasi-513` ≤ pachet, `ore-max` peste buget | `integration/cyber-universe/C-201_P3_K1_regula.md` (copie: `integrare/cyber-gpu/C-201/`) | `7b56d7e` | nimic | 1.6: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 80 %, R-S3 80 %, pași 31 000–34 500 (70 %); sfatul GATA 60 % |
| PREDARE → cyber-universe: | **rev-ul nou `5cfb7fa`** în candidatul pentru 1.6 (doar `rev` în `kernel/Cargo.toml`) | `integrare/cyber-gpu/C-197/nota-OS_C-197_cand708c_pregatirea.md` | `5cfb7fa` | nimic | G1 ≤ 105 %: DA 82 % pe 1.6, DA 88 % pe 20 000 de pași; pasul întreg neschimbat ± 1 % (90 %) |
| PREDARE → cyber-universe: | 1.4: regula memoriei (`… --lot-513 6 --pasi-513 200 --adunare-loturi-4`) | `integration/cyber-universe/C-198_1.4_lot6_adunare4.md` | `d6902b1` | nimic | R1 ≥ 256 MiB rămași (DA 90 %); R2 200 / 200 (80 %); R3 263–279 ms (70 %) |
| PREDARE → cyber-universe: | 2.4: proba A/B a ecranului (8 × 50 de pași, lot 6) | `integration/cyber-universe/C-198_2.4_ecran_in_antrenare.md` | `5f467b9` | nimic | E1 ≤ 1 010 ‰ (85 %); E2 ≥ 90 % (80 %); E3 400 / 400 (95 %) |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513 din profilul pasului | `cand-691c`: heap constant, pasul +0,0 % |
| lista liberă a alocatorului (P6-470 / 477 / 478) | `cand-708c`: 0 noduri pe pas |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut.

## Ce aștept
- **De la OS:** rev-ul `5cfb7fa` într-un candidat, înainte de 1.6.
- **De la centru:** 1.6 pe acel candidat → `c201_k1::judge` + G1 = sfatul pentru 1.7 (plus prima citire a puterii la ≥ 2 h). Dacă 1.6
  pornește pe candidatul vechi, regula ei nu cere G1; atunci pentru 1.7 mai trebuie o probă de 20 000 de pași cu rev-ul nou.
  Probele 1.4 → `c198_lot::judge` și 2.4 → `c198_ecran::judge`; tag-ul pe `89632df`.
- **De la Adrian / centru:** ce se face cu F7. **Blocaje:** niciuna. CI: `0fc1265` verde; `5cfb7fa` la coadă (de citit la sesiunea următoare).
