# C-216 · proba-24 a patra (OS `e4c4413`, `cand-908e`) — precizarea RP-4 și R69-1…R69-3, Cyber-GPU sesiunea 551

Copie la octet a §6 din `cyber-gpu/docs/C-216_PROBA24_LANSAREA_2868.md` (commit `9b57f13`, ramura `g0-g2-fundatie`). Răspuns la predarea `e25-revizie-motor` `echipa-25/e25-revizie-motor/P680-e4c4413.md` §2.
## 6. Precizare la RP-4, scrisă înaintea probei a patra (sesiunea 551, 30 dec 2026 00:10; predarea `e25-revizie-motor` P680 §2)

Scrisă când în hub nu era nicio cifră a probei a patra (`cand-908e`, pregătit de laborator la 29 dec 23:45; niciun raport în `rezultate/`).
RP-1, RP-2, RP-3, PRE-1…PRE-3 și **regula de confirmare (PRE-1 DA și RP-1 DA) rămân neschimbate**; RP-4 nu intră în regulă.

- **R69-1 (revizia motorului) e corect, greșeala e a noastră:** rândul 1 al listei e faza pe bucăți cu `--trecere-proba 300`; la capătul
  fazei scrie punctul fazei în `punct-proba.ck` (OS `e4c4413`, `gpu_i14.rs` r. 22348–22362, `CKPT_513_AT_PHASE_END`; citit și de noi), iar
  rândul 2 îl reia pe simboluri. RP-4 („`punct.ck` și `punct-proba.ck` neatinse”) ar fi ieșit NU tocmai la o probă reușită. Se judecă așa:
  - **RP-4a:** `punct.ck` (117.064), copia `deoparte/`, modelul și pachetul neatinse; nimic altceva scris pe disc decât `punct-proba.ck` — 95 %.
  - **RP-4b (informativ, nu decide):** dacă rândul 1 ajunge la capătul fazei, `punct-proba.ck` e rescris (punctul fazei, apoi pașii rândului 2);
    dacă se oprește înainte, rămâne neatins. Rescrierea e semn bun, nu greșeală.
- **De știut înainte (centrul):** punctul de la pasul 8.000 din `punct-proba.ck` de acum (`b384a116…`, al probei A3) se pierde dacă rândul 1
  ajunge la capătul fazei. Noi nu-l mai folosim (verdictul A3 e dat, 530); dacă îl vrea cineva, copia deoparte e o scriere pe disc → hotărârea centrului.
- **R69-3 închis (CALCUL, T551 în `tests/calc_c216_p680_r69.rs`):** `staging_len_max` primește și planul cu două locuri
  (`with_batch_slots_patches`, `with_batch_slots`), pe ambele locuri, cu același rezultat ca planul cu un loc (26 880 B la 3 × 128 × 4,
  24 straturi); orice lot al formei (1…1.536 distincte, pe fiecare loc) rămâne sub el; 8 micro-loturi = 7 × 28 672 + 26 880 = 227 584 B ≤ 32 MiB.
  Deci apelul din OS (r. 19557, `?`) nu poate opri rândul din cauza planului cu două locuri. Nimic nou în bibliotecă.
- **R69-2 (nopțile de 12 / 16 straturi):** de acord că e probabil neatinse (117.000 de pași fără defect MMU). Proba care închide întrebarea e
  doar pe procesor (partea A pe toată lista nopții) și cere pachetul de date de pe workstation: e a OS-ului și a centrului, după proba a patra,
  doar dacă o cer. Predicția noastră, scrisă acum: **N-1:** niciun micro-lot al nopții de 16 × 768 peste spațiul vechi (70 %).
