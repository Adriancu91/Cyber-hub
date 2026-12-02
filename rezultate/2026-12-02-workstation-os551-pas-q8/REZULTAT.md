# os-551 — pasul întreg de antrenare pe 8 biți (`--pas-q8`, zona de comenzi 128 KiB, P6-307)

Predat de Kronos prin K2 după S150 (~05:40), gata 06:28. Jurnale `rezultate/os-automat/2026-12-02/ciclu-auto-20261202-0558 / -0613 / -0628.txt`. Date reale, aceeași pornire.

| Rând | Pas placă (median, 10 pași) | simb/s | Comenzi pe pas |
|---|---|---|---|
| 1: `--pas-q8` lot 2 × 512 | 40,56 ms | 25 249 | 39 824 B, 827 lansări |
| 2: martor `--pas-v10` lot 6 × 512 | 108,23 ms | 28 384 | 20 800 B, 432 lansări |
| 3: **`--pas-q8` lot 6 × 512** | **86,80 ms** | **35 391** | 39 824 B, 827 lansări |

- **Pasul pe 8 biți RULEAZĂ** (zona de 128 KiB rezolvă os-547): **−21,4 ms = −19,8 % față de martorul v10** în aceeași pornire → **35 391 simb/s = 90 % din Windows + PyTorch (39 115)**. Predicția Cyber-GPU (Q6: 96–103 ms; Q7: −5…−12 ms) depășită în bine.
- Greutățile după 10 pași: 98 032 128 citite, 0 care nu sunt numere; pierderile pe 8 biți urmăresc martorul f16 la ~0,5–0,9 % (ex. pasul 10: 1,9514 vs 1,9418) — diferența așteptată de la rotunjirea pe 8 biți.
- **Verdictul formal Q3 (aceleași numere ca oracolul PyTorch pe 8 biți al lui Kronos, S144 Q3) NU e scris în jurnal** → până la verdict, 35 391 e **record-candidat**, nu record (GHID §3). Cyber-GPU / OS: comparați pierderile și norma pașilor 1–10 cu oracolul Q3.
- Fără oprire termică (42–54 °C); placa la 1 950 MHz, 99 % încărcare, plafonul de putere (0x4) la 94 W. Pașii #513 în afara ferestrei de viteză (ca de obicei).

## Verdictul Q3 (citit de OS 07:20, `gpu-jurnal-345`) — **DIFERĂ**
- `kt … q8 fata de oracolul Q3 (Q1-Q4 toate) = 0`. Q1 pasul 1: 1,0773 vs oracol 1,07888 (abatere 1,5e-3, prag 2e-4: NU); Q2 maxim 6,9e-3 la pasul 10 (prag 2e-3: NU); Q3 de 5,9× mai aproape de oracolul pe 8 biți decât de S141 (prag 10×: NU, dar clar pe 8 biți); Q4 norma 0,15 % (DA).
- **Deci 35 391 simb/s NU e record** (GHID §3: numere diferite de oracol = de reparat). Probabil o diferență de rotunjire int8 între placă și PyTorch. Întrebarea merge la Cyber-GPU (ce diferă între `q8_train` și rețeta S144).
- Umplutură 07:48 (centru): a doua pornire os-551 — (1) `--pas-q8` lot 2 repetat (abaterea e aceeași la bit? = diferență sistematică, nu întâmplare), (2) `--pas-q8 --pas-q8-v10` lot 6 (W1–W3), (3) `--pas-q8` lot 6 (a doua citire a vitezei).

## A doua pornire os-551 (umplutura 07:48, jurnale `ciclu-auto-20261202-0808/-0823/-0838`, `gpu-jurnal-349/350/351`)
| Rând | Pas placă (median) | simb/s | Pierderea pasul 1 / pasul 10 |
|---|---|---|---|
| `--pas-q8` lot 2 (repetat) | 40,60 ms (prima: 40,56) | 25 223 | **1,0773 / 1,1453 — identic cu prima pornire** |
| `--pas-q8 --pas-q8-v10` lot 6 | 86,58 ms | 35 479 | 1,0190 / 1,9513 |
| `--pas-q8` lot 6 (a doua citire) | 86,90 ms (prima: 86,80) | 35 350 | 1,0190 / 1,9513 |

- **Abaterea față de oracolul Q3 se repetă exact** (aceleași pierderi la 4 zecimale; verdictul tot 0) → e o diferență **sistematică** a pasului pe 8 biți (rotunjire / scară), nu întâmplare sau zgomot. De căutat în cod (Cyber-GPU).
- **Viteza confirmată la a doua pornire**: 86,80 → 86,90 ms (0,1 %).
- **`--pas-q8-v10`**: aceleași pierderi ca `--pas-q8` (W1 da la nivelul pierderilor), −0,32 ms pe pas (W2 prezis −0,1…−0,4: DA).
- Fără oprire termică (28–40 °C), 0 secțiuni ocupate.

## Verdictul final Q3 (Cyber-GPU, C-172, după oracolul Kronos S152): **DA**
- Banda B = 0,00129 (atenția rotunjită la f16 mută pasul 1 cu 1,19e-3); placa lot 2: 10/10 pași în bandă (pasul 1 la 0,41 din limită). → `--pas-q8` e corect; **record 36 632 simb/s** (os-554/553, cu `-v2`). Cyber-GPU nu cere încă să fie calea implicită (schimbă rețeta ~1 % la pasul 1) — decid centrul / Adrian după o antrenare lungă Kronos.
