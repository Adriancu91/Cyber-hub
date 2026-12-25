# Diagnosticul NaN pe placă — 25 dec 2026, 07:18–07:38: LOCUL E GĂSIT

**Versiunea:** `cand-834c` (`3955688`, P6-611). **Lista:** `ceas 30` · `ore-max 4` · `reia 2` · `antrenare punct-513` · rândul nopții A2 + `--nefinit-unde` · `antrenare punct-513`. **Rapoartele:** `rezultate/os-automat/2026-12-25/ciclu-auto-20261225-0737.txt`; raportul listei `raport-20261225-0718.txt` (pe stick, citit de centru). Toate cele 3 rânduri au rulat (rândul de antrenare: 1.079,8 s).

## Ce a ieșit
- **Punctul fără amprentă a fost primit:** `PRIMIT DOAR pentru --nefinit-unde (R14-1; in aceasta rulare nu se scrie nimic, punctul ramane fara amprenta)`; amprenta de acum: `ferestre.bin a9e175fd0adb64c392e4a0b3ef410bbb319cb0787a9ba3fdaa07fddef8192cb1` (= pachetul S230), `index.json fb5501ec…`.
- `REIAU de la punctul … (dupa pasul 88000 din 170000, pierderea 2.319762)`; `OPRIT INAINTE, dupa pasul 90289`; pasul 90.290: pierderea 2,7153902, norma gradientului NaN — același pas și aceeași pierdere ca la cele două căderi de ieri.
- **Primul nefinit în ordinea drumului înapoi: `straturi.1.atentie.in_proj_bias`** (stratul 1 din 12, atenția, intrarea q / k / v): 128 NaN, 0 +inf, 1 −inf.
- **Și `straturi.0.atentie.in_proj_bias`:** 1.422 NaN, 20 +inf, 18 −inf.
- **Deasupra e curat:** 131 de tensori fără nefinite; cel mai mare |g| **1,308e5**, în `straturi.1.atentie.in_proj_weight`.
- Raportul spune că nefinitele au intrat „într-unul din micro-loturile de dinainte (acc are deja nefinite)”.
- `puncte de control scrise in aceasta rulare: 0`. **Punctul 88.000 neatins: sha256 `e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a` la început și la sfârșit.**

## Față de predicții (scrise înainte)
- Cyber-GPU: capul 50 %, ultimele 2 straturi 30 %, **mai jos 20 %** → a ieșit „mai jos”: primele două straturi. „Un singur micro-lot” (80 %): raportul spune un micro-lot de dinainte; care anume nu e scris.
- Revizia de motor: cap / ultimul LN sau atenția ultimelor 2 straturi 65 % → **nu**.

## Citirea centrului (probabil, de judecat de Cyber-GPU)
Doar **deplasările** (bias) intrării atenției din straturile 0 și 1 sunt stricate, cu +inf și −inf pe lângă NaN, iar greutățile aceluiași loc au gradient mare, dar număr (1,3e5). Gradientul unei deplasări e o sumă pe coloane peste toate pozițiile lotului. Arată a **depășire la suma pe coloane** (o sumă care trece de cel mai mare număr al formatului scurt, apoi +inf − inf = NaN), nu a model stricat. Nu e măsurat: e o presupunere din forma numerelor.
