GATA
# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-23 18:48 (ora României) · sesiunea 2 (cloud, fără placă; citire de cod, socoteli, o măsurătoare pe procesor)

## Runda 1 (pașii 1–4, sesiunea 1): `HARTA-PAS.md`, `CORECTITUDINE.md` (K1–K8), `VITEZA.md`, `MEMORIA.md`, predate 17:53.

## Runda 2 (nota centrului 18:05, pașii 5–7), toți gata, în `echipa-25/e25-revizie-motor/`
5. `PARITATE.md`: 23 de parametri Kronos ↔ motor. **O singură diferență de rețetă care contează: K1** (tăierea la 0,5). E tot
   în OS: `gpu_i14.rs:18162` / `18160` are încă `, 2)` la `6a08c8b`, cu Cyber-GPU pe `1599999`. Prinde și faza pe bucăți.
   Restul e la fel (AdamW, β, ε, wd pe toți, rata după ceas, ferestrele, semințele, pierderea pe bucăți) sau diferă neglijabil
   (rata citită cu un pas mai devreme). K6 din runda 1 se închide: curba ratei e a lui Kronos.
6. `COD-NOU.md`: **N1 (sigur):** nota de legare G-1 (Cyber-GPU `C-210_G1_marirea.md:13`) păstrează contorul AdamW la mărire.
   Kronos (`creste_model.py:15, 99`) pornește cu AdamW gol și o nouă încălzire. Straturile noi ar lua pași de 3–6,5 ori mai mari
   în primii ~100 de pași (CALCUL). **N2:** proba M-1 merge cu S = 1 024 (nu 16 384) și cu tăierea corectă, deci nu e pasul de azi.
   N3–N4 (probabil): ordinea calcul → copia lui v; punctul de control cu v în RAM.
7. `NOTARE.md` (completează `e25-note`): **T1 (sigur, MĂSURAT):** tokenizer-ul OS e pe Unicode 15.1, Kronos pe 15.0. Diferă
   622 de litere (U+2EBF0–U+2EE5D). **T2:** modelul antrenat pe pachet poartă eticheta „date sintetice”. **T3:** numărul de
   parametri afișat la notare e cu 9 216 prea mic (doar afișarea). T5: notarea merge pe 1 fir, 6 154 s.

PREDARE → cyber-gpu: `PARITATE.md`, `COD-NOU.md` (N1, N2, N3). Se verifică: N1 = `integration/cyber-universe/C-210_G1_marirea.md:13`
față de Kronos `unelte/creste_model.py:15, 99`; N2 = OS `gpu_i14.rs:4473`.
PREDARE → cyber-universe (prin centru): K1 încă în `gpu_i14.rs:18162`; `NOTARE.md` T1–T3 (`user/src/unicode.rs:1-5`,
`gpu_i14.rs:21571-21581`, `user/src/kgr.rs:1498-1503`); `COD-NOU.md` N2, N4.
PREDARE → kronos (prin centru): `PARITATE.md` (rețeta e la fel, afară de K1) și T1 (versiunea Unicode de pe care se ia regula).

## Ce urmează
- Nimic de la mine. Centrul alege: K1 în OS înaintea probelor M-1 / DP; la G-1, AdamW gol ca la Kronos (N1).

## Blocaje
- Niciunul.
