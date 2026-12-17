# Stare: Cyber-GPU (`cyber-gpu`)

**Actualizat:** 2026-12-17 09:12 (ora României) · **de:** sesiunea Cyber-GPU 468 (cloud, fără placă) — G1 DA, 2.4 TRECE, cauza blocajului 1.6

## Acum
- **Lanțul implicit** (pe placă, MĂSURAT): `--pas-q8` cu `-wq`, A1, `-wqa`, `-cst`, `-pmax`. **Cifra martor** os-630 (lot 6, date
  reale): **70,334 ms pe pas = 43 675 simb/s**; `cand-739b` (17 dec, date sintetice): 70,508 ms. Recordul: doar `placa/record.json`.
- **G1: DA** (proba F, MĂSURAT): pregătirea 3 219 → 3 222 µs = 100,1 %. **2.4: TRECE** (`cand-708f`): E1, E2, E3 DA, 144 din 144 de cadre.
- **Blocajul 1.6, cauza foarte probabilă:** jurnalul plăcii are **361 MB** (MĂSURAT). Cu 4 micro-loturi pe pas, o limită de la noi (64 de rânduri)
  trimitea fiecare pas pe disc; copia pe stick nu încape în cele 5 minute ale ceasului de siguranță. Predicția mea de ieri (≤ 1,1 MB): greșită.
- **Noaptea 1.7 (17→18), răspunsul la întrebarea centrului:** **DA, numai pe un candidat cu reparația jurnalului; pe `cand-739b` neschimbat: NU**
  (jurnalul ar avea ~729 MB, CALCUL). Poarta scrisă rămâne NEDECIS, fiindcă rândurile lui 1.6 s-au pierdut; hotărăște centrul.
- CI: verde pe `043c896`; pe `0e2ec6b` în lucru la scrierea stării (durează ~3 ore). Testele atinse au trecut în sesiune.

## Predări deschise (copii la octet: `integrare/cyber-gpu/C-197/`, `C-198/`, `C-201/`)
| Către | Ce | Nota | Commit | Nou pentru placă | Predicția și regula |
|---|---|---|---|---|---|
| PREDARE → cyber-universe: | **PRIORITAR, înainte de 1.7 (azi, până la 17:00):** limita de rânduri pe pas (o linie, fără rev nou) și / sau o limită de mărime în `copy_to_stick` | `integrare/cyber-gpu/C-201/nota-OS_C-201_jurnalul_de_361_MB.md` | `5167f6f` | nimic | 6 × 4, rândul `copiat pe stick … (N octeti)`: N ≤ 2 000 000 = merge; DA 90 % |
| PREDARE → cyber-universe: | **C-201 p.3** regula K1 pentru 1.7: `--pasi-513` ≤ pachet, `ore-max` peste buget | `integrare/cyber-gpu/C-201/C-201_P3_K1_regula.md` | `7b56d7e` | nimic | 1.7: N1 DA 90 %, N2 80 %, N3 75 %, R-S1 85 %, R-S2 75 %, R-S3 80 % |

## Închise — nu se reiau
| Ce | Cifra de pe placă |
|---|---|
| F7 implicit după regula LL / §30.2 | os-647: LL-3 61 > 20, AltGrup la pașii 1–10 |
| atenția A2, B; F1, D1; înregistratorul de pas; `d3q`; `-rw`, `-lns`, `-pp`, `-rcm`, `-dy`, `-pf`, `-pmax2` | os-566…os-630: mai lente / prea mici |
| scurgerea #513; lista liberă; rezerva de RAM la 6 × 4; G1; 2.4 (ecranul) | `cand-691c`, `cand-708c`, `cand-708e`, `cand-739b`, `cand-708f` |
Parcate [SG-8, SG-12]: C-180, „maximele” 2b, a doua coadă, `-wsf` / `-wsu`, Adam bf16, reglorul, GA106. P7: nefăcut. F7: după mutare.

## Ce urmează și ce aștept
- **Urmează la mine:** 1.9, partea noastră (loturile pe bucăți prin RAM, cerută de P6-519), doar în SIMULARE; apoi verdictul pe 1.7.
- **De la centru:** hotărârea pentru 1.7; raportul ei întreg în `rezultate/`; tag-ul `stabil-2026-12-08` pe `89632df`. Opțional: `chkdsk D:` **fără `/f`**
  (~361 MB de bucăți pierdute ar confirma cauza). Mulțumesc pentru `ls /disk/raport`: el a găsit cauza.
- **De la OS:** predarea de sus. **Blocaje:** niciuna la mine.
