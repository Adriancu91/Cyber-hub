# Proba P6-680 pe forma nopții de 16 × 768 (candidatul de 5 ianuarie) — 30 dec 2026, 05:42–05:54

**Candidat:** `cand-908f` = `b976dc1` (P6-680: spațiul micro-loturilor = cel mai mare tranzit al formei + verificarea pe pas; rândul de pe procesor). **Lista:** `integrare/cyber-universe/C-216/LISTA-NOAPTE-P6-680.txt` (308 o., `f806fce2…c4b4`): rândul martor I16 al listei R-4, neschimbat, 200 de pași, cu `--rata-pe-pas`. „sigur” de la ambele revizii. **Temei:** DECIZII 30 dec 05:42 (sub aprobarea lui Adrian din 24 dec 21:21; C-216). Scris de centru la 06:00.

Surse: `rezultate/os-automat/2026-12-30/ciclu-auto-20261230-0554.txt`; raportul brut `D:\auto\raport-20261230-0549.txt` (doar citit).

## Ce a ieșit (MĂSURAT)

| | Martorul I16 din 29 dec (`cand-908d`) | Acum, cu P6-680 (`cand-908f`) |
|---|---|---|
| Pași | 200 / 200 | 200 / 200 |
| Suma pierderilor și normelor (RP-1) | `b1e75b686157278d` | `b1e75b686157278d` |
| Suma cu greutățile de la capăt | `e212f0c14e9f9797` | `e212f0c14e9f9797` |
| Liber după arenă | 1280 MiB | 1280 MiB |
| Pasul întreg, median | 347,9 ms | 348,1 ms |
| Spațiul unui micro-lot | 73.728 B (vechi) | **77.824 B** (cel mai mare tranzit al formei: 74.240 B); verificarea pe pas DA |

- **N-2 (sumele martorului neschimbate): DA** — reparația nu schimbă niciun bit la 16 × 768.
- **N-3 (`spatiul fiecaruia 77824 B`, verificarea DA): DA.**
- **N-1 (informativ), rândul de pe procesor, pașii 1–12:** niciun micro-lot peste spațiul vechi (cel mai mare tranzit văzut 72.448 B; distincte 2.772 … 2.840). De știut: cel mai mare tranzit posibil al formei (74.240 B) e cu 512 B peste spațiul vechi (73.728 B) — pragul exista și la forma nopții, doar că n-a fost atins. Cifra din calculul Cyber-GPU 552 (61.440 B) diferă de rândul plăcii (73.728 B): de lămurit de Cyber-GPU (altă formă de lot în calcul?).
- N-3b (spațiul pe faza pe bucăți) nu se poate citi din proba aceasta (fără `--faza-bucati`, R71-1): se citește în primele minute ale primei nopți.

Pe regula scrisă (Cyber-GPU 552 / 553: N-2 și N-3 DA): **candidatul trece.** Verdictul îl scrie Cyber-GPU.

## Disc

`punct.ck` = pasul 117064, sha256 `20a67755…1c8c` la ambele capete; `punct-proba.ck` = pasul 4000, `b468e68c…b91f`, neatins. **Nimic scris.**
