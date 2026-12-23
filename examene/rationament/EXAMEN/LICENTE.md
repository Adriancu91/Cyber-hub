# Licențele itemilor RAT-1

Fișierele `r*_*.jsonl` sunt copii curățate (doar ș/ț cu sedilă → cu virgulă și, la GSM8K, adnotările de calculator
`<<…>>` scoase) ale unor seturi publice. Fiecare își păstrează licența. Adresele și sumele exacte: `PROVENIENTA.json`.

## R1 — `r1_piqa_ron.jsonl` (Global PIQA, partea non-paralelă, ron_latn): CC BY-SA 4.0
Chang et al., „Global PIQA: Evaluating Commonsense Reasoning Across 100+ Languages and Cultures” (2025),
https://arxiv.org/abs/2510.24081 — https://huggingface.co/datasets/mrlbenchmarks/global-piqa-nonparallel
Licența: https://creativecommons.org/licenses/by-sa/4.0/ (atribuire + aceeași licență pentru ce se face din el).
Condiția autorilor: setul e **doar pentru evaluare**; nu se antrenează pe el, nici pe date făcute din el.
Santinela autorilor (de căutat în orice date de antrenare): `fa79314b-967a-47f1-884a-ce768a1970be`.

## R2 — `r2_gsm8k.jsonl` (GSM8K, test): MIT
Cobbe et al., „Training Verifiers to Solve Math Word Problems” (2021), https://github.com/openai/grade-school-math —
https://huggingface.co/datasets/openai/gsm8k. Textul licenței, întocmai:

```
MIT License

Copyright (c) 2021 OpenAI

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.```

## R3 — `r3_arc_easy.jsonl`, `r3_arc_challenge.jsonl` (ARC, test): CC BY-SA 4.0
Clark et al., „Think you have Solved Question Answering? Try ARC, the AI2 Reasoning Challenge” (2018),
https://arxiv.org/abs/1803.05457 — https://huggingface.co/datasets/allenai/ai2_arc (Allen Institute for AI).
Licența: https://creativecommons.org/licenses/by-sa/4.0/.

Modelul notat cu aceste fișiere nu preia licența lor (doar se măsoară); fișierele și orice se face din ele, da.
