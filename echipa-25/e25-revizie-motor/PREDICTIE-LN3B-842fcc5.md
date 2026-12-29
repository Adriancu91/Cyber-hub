# Predicția înaintea citirii lui Cyber-GPU 543 (R-4 pasul 3b, `842fcc5`) — sesiunea 62, 2026-12-29 02:35

Scrisă înainte să rulez unealta `tools/nak/compara_ln_fwd.py` și înainte de a doua mea citire a listărilor. Nu se schimbă după cifre.

| # | Ce aștept | Încrederea |
|---|---|---|
| P3B-1 | Unealta, rulată de mine pe `842fcc5`, dă aceleași cifre ca §9 (LN-1, LN-2 0 diferite; martorii a/b/c ies cu 1) | 85 % |
| P3B-2 | SHA-256 al cuvintelor „Encoded shader” din cele două listări = fișierele `.sass` din depozit = constantele `LN_FWD_SHA256` / `LN_FWD_Q8_SHA256` din bibliotecă | 85 % |
| P3B-3 | Citirea mea, pe listări (fără unealtă): aceeași ordine a sumelor (pe fir pas 256, fluture 16…1, cele 8 warp-uri în ordine), aceleași constante (1/c, ε), același `ffma` în `y` | 80 % |
| P3B-4 | Unealta are cel puțin un loc unde ar putea spune „la fel” pe nedrept (o identitate prea largă sau o instrucțiune tratată ca „fără efect”) | 25 % |

Dacă P3B-1…P3B-3 ies DA și P3B-4 NU: „probabil”-ul meu din `P662-76e9279.md` §4 devine „sigur pe listări”; LP-1 rămâne judecătorul pe placă.
