# prieteni-whatsapp v2 — a doua curățare a centrului, rulat `--fara-titlu` (M-112, 2 ian 2027)

- Pachetul `prieteni-whatsapp-v2.zip` a sosit pe TUF la 11:30, pe legătura privată: 7.698 de octeți, SHA-256 `8c6178e8…03d9`, **aceeași cu nota centrului** (C-218, 2 ian 10:03).
  Desfăcut în `primire/prieteni-whatsapp-v2/` (10 fișiere); dosarul vechi `primire/prieteni-whatsapp/` e neatins.
- Rularea: `primire_text` 0.2.1 (11 teste verzi), rețeta text-adrian §8 cu `--fara-titlu`, aceeași listă de validare (goală; suma
  `e3b0c442…b855` aceeași înainte și după; nu s-a copiat nimic peste ea). Dosar nou pe TUF: `prieteni-whatsapp/2027-01-02-v2-fara-titlu/`.

| | v1 fără titlu (1 ian) | **v2 fără titlu** | diferența |
|---|---|---|---|
| primite / oprite | 8 / 1 (`NUME`, `CITESTE.txt`) | 8 / 1 (`NUME`, `CITESTE.txt`) | — |
| cuvinte | 2.163 | **1.892** | −271 (centrul: 2.185 → 1.914, tot −271) |
| caractere | 9.770 | 8.501 | −1.269 |
| paragrafe | 69 | 63 | −6 |
| simboluri | 3.709 | 3.260 | −449 |
| validare | 0 | 0 | — |
| îndreptări spații / nevăzute / emoji | 12 / 7 / 26 | 13 / 7 / 26 | +1 spații |

`invatare_jsonl` = `b84cd432…becd`. Câmpul `versiune` scrie tot `0.1.0` (la fel ca la v1).

## Proba cititorului (toate cele 8 conversații, 1.892 de cuvinte)
Un cititor (subagent) pe TUF, după `biblioteca/CITITOR.md` și fișa raftului; bucățile rămân în jurnalul de pe TUF.
- **curate: 4** (w02, w03, w04, w05); **mai rămâne ceva despre o persoană: 4** (w01, w06, w07, w08); altceva: 0.
- **15 locuri**: 1 loc care poate arăta pe cineva, 14 lucruri despre viața unei persoane; nume, telefoane, e-mailuri, adrese, sume, note: **0**.
- **9 din 15 sunt la îndoială** (toate cele din w01, w06, w08 și 3 din w07); **6 sigure, toate în w07**.
- Față de v1: 2 → 4 curate, 18 → 15 locuri, 7 → 1 locuri care arată pe cineva.
- Ținta (0) nu e atinsă, deci raftul nu e „gata”; hotărârea e a centrului.
- De știut: numele fișierelor (codul + tema) intră în `invatare_jsonl` ca id; la unul, tema spune legătura dintre oameni. Cititorul nu l-a numărat ca loc.
