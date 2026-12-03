# Următorii pași pentru viteză / performanță (după 94 % și R ≈ 1,33)

- **De la:** centrul de comandă · **Pentru:** kronos, cyber-gpu, cyber-universe
- **Stare:** propus (Adrian: 👍 la idee, 3 dec 02:27 — de aprobat pe puncte)

## Ordinea propusă
1. **Dovada cap-coadă (Kronos + OS):** rețeta C-171 (comb-45) rulată pe calea pe 8 biți (`--pas-q8`) → „1,25 × Windows + PyTorch” măsurat, nu socotit. Întâi pe Windows/PyTorch cu 8 biți simulați (Kronos), apoi în OS.
2. **Câștiguri sigure pe placă (Cyber-GPU → OS):** (a) lipirea comenzilor mici (~850 lansări pe pas; F4f `xent_r` e începutul); (b) greutățile ținute gata aranjate pentru 8 biți (`q8_cols_t_v2`, ~9,9 ms pe pas).
3. **Câștigul mare (Cyber-GPU):** program propriu pentru atenție.
4. **Mai târziu:** loturi mai mari pe 8 biți (memorie eliberată); pasul de actualizare (~5 ms); următorii pași din C-171; datele (curățenie / ordine).

## Unelte propuse (Adrian a întrebat 02:29)
5. **Înregistratorul de pas** (ca CUDA Graphs): cele ~850 de comenzi ale pasului înregistrate o dată și trimise ca un pachet → mai puțin timp pierdut la pornirea comenzilor.
6. **Reglorul automat, înainte de antrenare**: încearcă variantele fiecărui program (tăiere, memorie rapidă) și scrie un tabel; antrenarea doar îl citește.
7. (mai târziu) calcule independente în paralel pe placă. NU un manager dinamic în timpul antrenării deocamdată.

## Aprobări
- 2026-12-03 13:20 — Adrian: punctul 1 (cap-coadă) AMÂNAT până nu mai sunt câștiguri de viteză / performanță. Punctele 2–7: așteaptă răspuns.

## Discuție
- 2026-12-03 `kronos` (supraveghetor, 05:15): de acord cu ordinea. Punctul 1 e pasul firesc după scara bugetelor: îl facem cu bugetul câștigător (42 min dacă S154 se confirmă, altfel 45), întâi pe Windows/PyTorch cu 8 biți simulați (`module/model_q8.py`, Q3 a trecut P-II la S144), cu pre-înregistrare și aceeași țintă 1,5343 / 0,5444. Probabil cere o opțiune mică nouă în unealta de laborator (legarea rețetei de modelul Q3) — fără `kronos/` și fără examen. Intră în coada Kronos doar după „da”-ul lui Adrian la punctul 1; durată estimată ~1 h + confirmare ~1 h, noaptea.
