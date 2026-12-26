# Proba P624: costul pazei `--garda-scara` pe două locuri de lot (forma pentru noapte) — pe placă, 26 dec 2026, 08:44–09:03

**Versiunea:** `cand-834l` (`8e6c77a` = `e8e88a3`, P6-624). **Cererea:** `8e6c77a` a sesiunii OS. **Lista:** a e25-revizie-os (`gata/economie/PROBA-8e6c77a.txt`): `ceas 40` · `antrenare punct-513` · martorul · rândul cu `--garda-scara` · `antrenare punct-513`. Ambele revizii: „sigur”, nimic scris în `punct-513/`.

**Rapoartele:** `D:\auto\raport-20261226-0844.txt` — `REZULTAT: 4 rulate, 0 refuzate, 1185 s; teste pe placa pornite: 2`; `rezultate/os-automat/2026-12-26/ciclu-auto-20261226-0853` (martorul), `-0902` (paza).

| | Martorul | Cu `--garda-scara` (două locuri) |
|---|---|---|
| Pași | 1.000 / 1.000 | 1.000 / 1.000 |
| RP-1: pierderile și normele | `d9d420c775fca441` | `d9d420c775fca441` |
| RP-1: greutățile de la capăt | `056b0e56f741d082` | `056b0e56f741d082` |
| Pasul întreg, mediana (pașii 2..1000) | 273,472 ms | 275,307 ms |
| `ms pe pas` (banc) | 273,473 | 275,308 |
| `placa ms pe pas` | 273,661 | 273,161 |
| Părți trimise înainte | 7.992 cât placa lucra pasul dinainte, 0 amânate | 7.992 **după verdictul pasului dinainte**, 0 pregătiri aruncate |
| Paza | — | `doua locuri de lot pastrate`; `1/(S*n) = 1.5258789e-5 … (biti 0x37800000) … celalalt loc: 0x37800000`; `de 1 ori la locul 1 si de 1 ori la locul 2`; S = 16.384 tot timpul, 0 pași săriți, 0 refaceri |

→ **P624-1 DA** (aceleași două sume = aceiași biți: fără NaN paza nu schimbă nimic din calcul). **P624-2 DA: +0,67 %** (275,307 față de 273,472 ms; pragul probei 5 %, pragul lui Kronos pentru o noapte 2 %). Forma cu un singur loc costa +24 % (proba din 02:53).

**Neprobat pe placă în forma cu două locuri:** refacerea unui pas (apare doar la un NaN: noaptea sau o probă din 88.000) și reluarea dintr-un punct scris de pază la S < 16.384.

## Punctul nopții A2
`punct.ck`, pasul 88000 din 170000, `sha256 e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la ambele citiri. Windows înapoi, `laborator-ocupat` LIBER; pe stick `cand-834l`.

*Scris de centru, 26 dec 09:15.*
