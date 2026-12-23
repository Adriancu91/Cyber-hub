# V · Împărțirea egală a înmulțirilor pe unitățile plăcii („Stream-K”)

**Ce e:** o înmulțire se taie în blocuri; dacă numărul de blocuri nu se împarte la cele 48 de unități ale plăcii, ultimul „val”
rulează pe jumătate gol. Ideea: în loc de blocuri întregi, fiecare unitate primește aceeași cantitate de muncă, tăiată și de-a lungul
sumei; unde un bloc e împărțit, sumele parțiale se adună la sfârșit („lipirea”). Nu schimbă niciun număr al modelului.

**Sursa (deschisă):** Osama, Merrill, Cecka, Garland, Owens, „Stream-K: Work-centric Parallel Decomposition for Dense
Matrix-Matrix Multiplication on the GPU”, 2023, https://arxiv.org/abs/2301.03598
**Câștigul raportat:** pe A100 (108 unități), 32.824 de forme: față de aceeași înmulțire pe blocuri, în medie ×1,63 (f16), maxim ×14,7;
față de biblioteca NVIDIA în medie +13 % (f16). Cel mai mult la forme cu puține blocuri de ieșire și sumă lungă (exact dW la noi).
Ei notează că la înmulțirile limitate de memorie câștigul nu e clar. Nu e o lucrare despre modele: câștigul e pe înmulțire.

**La noi (MODEL pe procesor, `probe/valuri.py`, rezultat în `probe/valuri-rezultat.txt`):** 12 straturi × 768, capul 16.384:
| micro-lot | bloc 128 × 128, 1 / unitate | 2 / unitate |
|---|---|---|
| 6 × 512 (azi) | folosire 96,9 %, câștig ideal 2,9 % | 77,6 %, 20,3 % |
| 3 × 512 (forma mărită, 3 × 8) | 86,2 %, 11,9 % | 76,6 %, 19,2 % |
Cele mai pierdute: dW la `proj` (36 de blocuri) și la `qkv` (108). Modelul presupune costul lipirii (4 iterații) și ignoră cache-ul.

**Ce cere de la motor:** o variantă a programului de înmulțire (`mm_tc` / `mm_tv_128x128`) care primește un interval de iterații
în loc de un bloc; o zonă mică pentru sumele parțiale + semnale între blocuri (sau, mai simplu, a doua trecere care le adună);
alegerea „DP + Stream-K doar pe ultimul val” (varianta hibridă din lucrare), ca restul să rămână neschimbat.
**Cost:** 2–4 sesiuni Cyber-GPU (programul + oracolul pe procesor), o probă scurtă pe placă.
**Riscuri:** semnalele între blocuri pe placa noastră (ordinea scrierilor în memorie) sunt nedovedite → începem cu a doua trecere,
fără semnale; ordinea adunării se schimbă → rezultatul nu mai e la bit, doar în toleranță; câștigul real poate fi sub model.

**Proba mică pe procesor (propusă):** (1) oracolul: înmulțirea tăiată pe intervale + lipirea, pe formele de mai sus, față de cea
pe blocuri: diferența relativă maximă ≤ 1e-6 în f32 și pierderea a 20 de pași la 2 straturi × 768 diferă ≤ 1e-5; (2) înainte de
placă: Cyber-GPU scrie în jurnalul pasului timpul fiecărei înmulțiri dW, ca să vedem dacă pierderea din model există.
**Pragul pe placă (propus, scris acum):** pasul la 3 × 8 cu Stream-K pe dW ≥ 5 % mai rapid, pierderea pe 200 de pași în toleranța M-1a.

**Verdict: ÎNCERCĂM** — e mecanică pură (nu atinge rețeta), cade fix pe forma mărită (3 × 8) unde modelul arată ~12 %, și pe
ocuparea de 2 blocuri pe unitate, unde arată ~20 %. Nu repetă nimic din „închise” (lipirile de lansări erau altceva).
