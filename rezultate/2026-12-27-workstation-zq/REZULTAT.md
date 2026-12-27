# Proba ZERO-ACC (A2) — pornirea fără a doua scriere a zerourilor în zona de adunare — TRECE

Scris de centru, 28 dec 00:06. Pe placă: 27 dec 22:53–23:54 (3.652 s), `cand-857i` (`7ebab60`, P6-639; candidat de mână făcut de Laborator din `wip/P6-639`).
Lista = cea a probei GC, neschimbată (304 B, sha256 `4325c7b4…299c`). Martorul = proba GC (27 dec 11:44–12:44, `cand-857g`): `rezultate/2026-12-27-workstation-gc/REZULTAT.md`.
Pornirea în DECIZII.md 27 dec 22:49. Regula, scrisă înainte: trece doar cu ZQ-1 și ZQ-2 DA. Reviziile: e25-revizie-os trecerea 44; `echipa-25/e25-revizie-motor/ZA-7ebab60.md`.
Rapoartele: `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-2354*.txt`; raportul listei `D:\auto\raport-20261227-2253.txt` (citit de centru).

## Ce s-a văzut (MĂSURAT)
- **Lista:** 2 rulate, 0 refuzate; oprită de `ore-max 1` după pasul 97.325 (rândul 3 tăiat, ca la GC).
- Rândul nou: `zona acc a adunarii … = 0 din urcarea arenei …, fara a doua scriere prin fereastra VRAM (P6-639, ZERO-ACC)`.
- **ZQ-1 — DA.** `compara_pas_lung` față de martor, pașii 88.001–97.119: **91 / 91 rânduri comune identice** (88.100 … 97.100), niciun număr nefinit. La 90.290 aceleași trei încercări (8.192 NaN, 4.096 NaN, 2.048 bun); S înapoi la 4.096 / 8.192 / 16.384 ca la martor; 3 refaceri, 7 scrieri ale cuvântului pazei.
- **ZQ-2 — DA.** Pregătirea pasului 1 pe procesor: **0,046 s** (46.001 µs); martor **65,9 s** (65.934.569 µs). Pașii următori neschimbați (~41–42 ms).
- **ZQ-3 (informativ) — DA.** Cuvinte VRAM negolite la începutul pașilor: 10 (0 la pornirea ceasului).
- **Câștigul în ora probei:** 9.325 de pași față de 9.119 (**+206 pași**, capătul 97.325 față de 97.119) — cele ~66 s câștigate la pornire.
- **Discul:** `puncte de control scrise in aceasta rulare: 0`; `OPRITA DE URGENTA … (--nefinit-unde: niciun punct de control scris)`; primul `antrenare punct-513`: `punct.ck` pasul 117.064, sha256 `20a67755…1c8c` (același).

## Verdict
**TRECE: ZQ-1 și ZQ-2 DA.** Fiecare pornire a unei rulări lungi e mai scurtă cu ~66 s (la 12 straturi; ~85 s socotit la 16), fără nicio schimbare a cifrelor.

## Starea plăcii după
Windows; stick `cand-857i`; `D:\auto\teste.txt` consumat; `laborator-ocupat` LIBER. `punct-proba.ck` e tot cel al probei A3 (ZERO-ACC nu l-a atins).
