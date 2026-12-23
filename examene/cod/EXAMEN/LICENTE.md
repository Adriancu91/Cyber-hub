# Licențele și atribuirile COD-1

Verificate la sursă pe 23 dec 2026 (adresele și sumele în `PROVENIENTA.json`).

## CD1 — HumanEval
- Sursa: `https://github.com/openai/human-eval`, revizia `b9453e8f1865df0a0057a1383767caa400acfbcf`,
  fișierul `data/HumanEval.jsonl.gz`.
- Autorii: Mark Chen et al. (OpenAI), „Evaluating Large Language Models Trained on Code”, arXiv:2107.03374 (2021).
  Problemele sunt scrise de mână de autori.
- Licența: **MIT**. Textul, din `LICENSE` la aceeași revizie:

```
The MIT License

Copyright (c) OpenAI (https://openai.com)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
THE SOFTWARE.
```

## CD2 — MBPP (Mostly Basic Python Problems)
- Sursa: `https://github.com/google-research/google-research`, revizia `b58316bfe718ba898b4a6f332624186b17140061`,
  fișierul `mbpp/mbpp.jsonl` (problemele 11–510, partea de test a autorilor).
- Autorii: Jacob Austin et al. (Google), „Program Synthesis with Large Language Models”, arXiv:2108.07732 (2021).
  Problemele sunt scrise de oameni (crowdsourcing), fiecare cu soluție și 3 teste.
- Licența: **CC BY 4.0** după fișa setului publicată de Google pe Hugging Face
  (`google-research-datasets/mbpp`, revizia `4bb6404fdc`: `license: cc-by-4.0`); depozitul `google-research` e
  în întregime sub **Apache-2.0** (`LICENSE` din rădăcină). Ambele permit folosirea și schimbarea, cu atribuire.
- Atribuirea (CC BY 4.0): „MBPP, Austin et al. 2021, Google, CC BY 4.0
  (https://creativecommons.org/licenses/by/4.0/)”. **Schimbările noastre:** rândurile CRLF trecute în LF; la
  variantele greșite, un singur semn schimbat în soluție (mutanții).

## Ce nu e de la autori
Doar programele din `../program/` (scrise de agentul `examene`) și alegerea mutanților (un program, după o regulă
fixă). Niciun text de model.
