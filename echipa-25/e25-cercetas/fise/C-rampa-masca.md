# C · Rampa: straturile noi intră treptat (o mască de la 0 la 1), cu orice pornire
**Ce e:** fiecare strat nou primește un număr c, înmulțit cu ce adaugă stratul la „curent”: c = 0 la mărire (modelul dă exact
aceleași răspunsuri), apoi c urcă în linie dreaptă până la 1 în φ pași. Greutățile noi pot fi orice (copiate întregi, la
întâmplare) — păstrarea răspunsurilor nu mai depinde de zerouri. Merge și pe lățime și pe capete, nu doar pe adâncime.

**Sursa (deschisă):** Yao, Zhang, Li, Wang — „Masked Structural Growth for 2x Faster Language Model Pre-training” (arXiv
2305.02869 v2, 2024; https://arxiv.org/html/2305.02869v2, PDF https://arxiv.org/pdf/2305.02869v2). Licența: „arXiv.org perpetual
non-exclusive license” → doar ideea.
**Raportat:** viteză **1,8×** la Bert-base, **2,2×** la Bert-large (70 h 48 → 32 h 10, GLUE 83,2 față de 82,2), **1,4×** la GPT-2
(~110 M, nesigur: din anexă necitită; perplexitate 41,20 față de 41,31 fără reglare, 24,14 față de 23,90 cu reglare — puțin mai
slab). φ = 5.000 de pași; orice φ peste 500 a fost stabil. AdamW: stările vechi păstrate, cele noi de la zero (exact ca la noi).
Proba lor „fără mască” (aceeași pornire): GLUE 82,2 față de 83,2 → masca ajută. Ei spun că zerourile fac neuronii noi să
primească gradienți asemănători (încetinesc) și că cea mai bună pornire „rămâne o întrebare deschisă”.

**Ce cere de la motor:** un singur număr pe strat nou, înmulțit cu ieșirea atenției și a MLP-ului înainte de adunare (în față și
la întoarcere: gradientul ramurii × c); c scris de program la fiecare pas (din numărul pasului, biți ficși). Pentru adâncime,
`x + c·f(x)` e totuna cu masca lor, la straturile cu LN înainte (ca Kronos). După rampă (c = 1) numărul dispare.
**Costul (DEDUS):** o înmulțire pe element în două adunări pe strat nou → sub 1 % din pas; codul: un parametru la programul
de adunare + o regulă în `grow`. Nu schimbă memoria.
**Riscuri:** pe GPT-2 câștigul e mai mic (1,4×) și nota după reglare puțin mai slabă; n-au comparat direct cu „ieșiri la zero”
(regula noastră). Un parametru nou (φ) de ales înainte de probă, nu după.
**De ce o vrem:** e lipiciul dintre stiva întreagă (`C-stiva-intreaga.md`, care pică G-1a) și pragul centrului: stivă + rampă =
pornire bună **și** note identice la mărire (G-1a trece la bit, ca azi).

**Proba mică pe procesor (propusă; aceeași cu fișa stivei, un braț în plus):** **Gsr** = 4 → 8 stivă întreagă + rampă cu
φ = 10 % din pașii de după mărire (150), la 10 % din T. **Prag (a):** imediat după mărire nota Gsr = nota dinainte (≤ 0,002,
pragul G-1a). **Prag (b):** la T, Gsr nu e mai slab decât Gs cu mai mult de 2 × zgomotul, și e mai bun decât Gz cu cel puțin
2 × zgomotul → regula „stivă + rampă” devine regula de mărire propusă lui Kronos.
**Verdict: ÎNCERCĂM — al doilea, în aceeași probă cu stiva** (un braț în plus, ~15 min de procesor).
