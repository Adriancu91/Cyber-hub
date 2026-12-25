# Proba (a) `--nefinit-unde` pe punctul 88.000: ce spune `locate` și ce pază rămâne în picioare
e25-revizie-motor, sesiunea 27, 2026-12-25 ~07:45. **Citire de raport + citire de cod**, în cloud, fără placă; nimic rulat aici.
Raportul: `rezultate/os-automat/2026-12-25/ciclu-auto-20261225-0737.txt` (`cand-834c`; „de la 07:37:20” după ceasul raportului, 18 min după `citeste_raport.py`). Cod citit: Cyber-GPU
`g0-g2-fundatie` @ `d52979c` (programele din `tools/nak/`, `crates/nvidia-ga104/src/`), OS `main` @ `767590ae` (= foaia `CITIRE-AB-MAIN.md`).
Răspunde la nota centrului de la 24 dec 18:44, punctul (2). Foaia de citire scrisă înainte: `CITIRE-AB.md` + `CITIRE-AB-MAIN.md`; predicțiile: `PREDICTIE-AB.md`, `PAZA-NAN.md` §3.

## 1. Ce scrie raportul (rândurile)
| Ce | Rândul | Valoarea |
|---|---|---|
| punctul primit doar pentru diagnostic | r. 270 | „PRIMIT DOAR pentru --nefinit-unde … in aceasta rulare nu se scrie nimic”; `ferestre.bin` `a9e175fd…` (= S230) |
| reluarea | r. 271 | „REIAU … dupa pasul 88000 … pierderea 2.319762” |
| locul | r. 290 | primul nefinit în ordinea drumului înapoi: **`straturi.1.atentie.in_proj_bias`** (128 NaN, 0 +inf, 1 −inf); 131 tensori deasupra curați; **2 tensori atinși, 1.589 valori**; **„într-unul din micro-loturile de dinainte (acc are deja nefinite)”** |
| al doilea tensor | r. 293 | `straturi.0.atentie.in_proj_bias`: 1.422 NaN, 20 +inf, 18 −inf |
| cel mai mare \|g\| curat | r. 291 | 1,308·10⁵ în `straturi.1.atentie.in_proj_weight` (în unitățile lui S, `CITIRE-AB-MAIN.md` §3.2) |
| nimic scris | r. 332 | „puncte de control scrise in aceasta rulare: 0 (asteptat 0 …)” |
| sha256 al punctului la cele două capete | — | **nu e în acest fișier** (e în raportul listei, încă neurcat în hub la 07:42) |

`compara_pas_lung.py 1624 0737 --de-la 88001` → `REZULTAT: IDENTICE`, 23 / 23 rânduri, NaN la 90.290 cu 2,7153902 la amândouă (rulat aici).

**Predicțiile, cinstit:** AB-1 (90 %) **împlinită**: OS-ul nou reface la a șasea zecimală drumul nopții A2, deci (b) se poate citi față de A2.
`PAZA-NAN.md` §3 (a) (65 %: cap / ultimul LN / ultimele 2 straturi, un singur micro-lot) **ratată**: locul e la intrare (straturile 0–1),
iar micro-lotul vinovat e unul dintre primele trei, nu ultimul.

## 2. De ce sunt atinse doar cele două bias-uri (sigur: cod citit de două ori + raport)
- Bias-ul lui qkv se face din **același** dqkv ca dW și dX, dar pe alt drum: `Self::bias_grad(out, (dqkv, gt_(3)) … "inapoi:qkv-db")`
  (`train_step.rs:3482`) = suma pe coloane **pe 32 de biți** (`tools/nak/colsum.comp` r. 18-19 și `colsum_part.comp`: `float`, fără f16).
  O sumă f32 de numere finite de mărimea asta nu dă NaN; deci **dqkv (f32) avea deja valori nefinite** în cele două straturi.
- dW și dX ale lui qkv trec pe **8 biți** (`q8_train.rs:67` și `:71`, „inapoi:qkv-dX” / „inapoi:qkv-dW”). Acolo un maxim infinit dă
  scara 1,0 (`PAZA-NAN.md` §1, K3) și **iese un număr finit, greșit**. Raportul o arată pe placă: dqkv-ul stratului 0 avea cel puțin
  1.460 de coloane nefinite (bias-ul lui), iar `straturi.0.atentie.in_proj_weight`, LayerNorm-ul stratului 0 și tabelul simbolurilor
  au ieșit **curate** (r. 290: doar 2 tensori atinși). **K3 nu mai e doar din formulă: s-a întâmplat la pasul 90.290.**
- Urmarea: la pasul acela gradientul greutăților straturilor 0–1 și al intrării era **greșit, dar finit**. Azi pasul e oprit doar pentru că
  bias-ul (f32) duce NaN-ul în normă. Plasa e bias-ul: toate cele 4 liniare ale unui strat îl au (`train_step.rs:3339`, `3366`, `3407`, `3482`,
  toate `Prog::Colsum`, r. 2969), deci o depășire în dY-ul oricărei liniare se vede în normă (sigur pe lista de bază; pe rescrierile nopții probabil: n-am urmărit
  toate cele ~20 de rescrieri până la bias; vezi §4 pentru cap).

## 3. Unde se naște (probabil)
Atenția înapoi a nopții rotunjește la f16 **mărimi înmulțite cu S**, înaintea produselor pe circuitele f16:
- dO (gradientul ieșirii atenției) în `attn_back_tile0_tc_v4.comp` r. 123-124 (programul dS, v5 = aceeași sursă) și în trecerea 2 a lui
  `attn_back_tile_tc16_v4.comp` (dV = Pᵀ·dO);
- dS în trecerile 0 și 1 ale lui `attn_back_tile_tc16_v4.comp` r. 190 (`float16_t(va[m])`; fără `-DH16` dS vine f32 și se rotunjește aici).
Peste 65.504 în unitățile lui S (adică peste ~4 adevărat, la S = 16.384) valoarea devine ±∞, iar ∞ − ∞ / 0 · ∞ dau NaN în dqkv.
**128 = 2 × 64** = coloanele q și k ale unui singur cap (capul are 64) — se potrivește cu o depășire a lui dO sau a lui dS într-un cap al
stratului 1 (probabil; raportul nu spune coloanele). Singurul −∞ nu-l pot lega sigur (o coloană v prin dO, sau o coloană q / k în care
toate infiniturile au avut același semn). Stratul 0 (1.460 de valori): probabil urmare a gunoiului finit din qkv-dX-ul stratului 1
(K3) care intră în stratul 0, sau o a doua depășire; raportul nu le desparte.

## 4. Ce pază rămâne în picioare (în cuvinte; numerele nu le schimb)
| Paza (`PAZA-NAN.md`) | După (a) | Sigur / probabil |
|---|---|---|
| **P3** (pasul refăcut cu S / 2) | **rămâne cea mai potrivită**: căderea e vizibilă (bias-ul f32) și deterministă; refacerea trebuie să ia **toate cele 4 micro-loturi**, fiindcă vinovatul e unul dintre primele trei (cum e scrisă P3) | sigur că trebuie toate 4; probabil că S / 2 ajunge |
| **P5** (S fix 8.192) | **probabil ajută**: locul e exact o rotunjire la f16 a unei mărimi cu S, deci marginea se dublează acolo; dacă ajunge, spune proba (b) | probabil |
| P0 / „lotul sărit” | rămân valabile ca plasă; pierd tot pasul (24 ferestre) | sigur |
| **P4 țintit (nou)** | nu tot capul / normele pe 32 de biți: doar **intrarea atenției înapoi** — dO și dS împărțite la o putere a lui 2 înainte de f16 și înmulțite înapoi în f32 (o „scară a atenției”), sau dO / dS pe f32 doar în straturile 0–1. Prima dă aceiași biți, afară de valorile care ar cădea sub 6,1·10⁻⁵ (ca la P2), dar **la fiecare pas** → Kronos hotărăște dacă e „aceeași rețetă” | probabil (necitit cât costă în program) |
| **Regula pentru (b)** (`CITIRE-AB.md` §3, scrisă înainte) | (a) are **1.589** valori nefinite = „multe” după regulă → dacă (b) trece cu rânduri DIFERITE, citirea e **marginea**. O spun și pe dos, cinstit: doar 129 sunt în stratul de unde pornește; dacă centrul vrea să numere doar acelea, s-o fixeze **înainte** de (b) | regula e cea scrisă; nota e a mea |

**Golul care rămâne (probabil):** o depășire care ajunge **doar** într-o intrare pe 8 biți, fără un bias f32 alături, ar trece în tăcere (K3).
În straturi nu văd așa ceva (orice dY are bias); rămâne de urmărit **capul** (matricea vocabularului, fără bias, dW pe 8 biți cu `--pas-q8-cap`).

## 5. Probe ieftine care ar lămuri (propuneri în cuvinte; niciuna nu scrie în `punct-513/`)
1. **Proba (b)** (`--scara-513 8192`), cum e scrisă: dacă trece de 90.290, P5 / P3 sunt leacul pentru locul acesta.
2. `locate` să scrie și **coloanele** nefinite ale bias-ului (capul și partea q / k / v): q + k fără v → dS; și o coloană v → dO.
3. `acc` citit după fiecare micro-lot (`PAZA-NAN.md` §3 a1): spune care dintre cele trei; ferestrele pasului 90.290 sunt
   2.166.936 … 2.166.959 din `ferestre.bin` (S230), primele trei micro-loturi = 2.166.936 … 2.166.953 (socoteala din `PAZA-NAN.md` §3 a).
4. Un contor pe pas al scărilor pe 8 biți căzute la 1,0 din cauza unui maxim nefinit (K3): 0 la fiecare pas înseamnă că nicio depășire
   n-a trecut în tăcere; un rând la 100 de pași, lângă `pas-lung`.
