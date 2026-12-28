# Manuale EN, textul M1 + M2 — rulat pe TUF, 28 dec 2026, fără descărcare

Rețeta: `biblioteca/retete/manuale-en/RETETA-TEXT.md`, cu uneltele din hub `2438c0b0c`. Arhivele sunt cele de la M-48 (`lm.tar.gz` sha1 `4abc1211…`, `liii.tar.gz` `1c8d163d…`). Toate cifrele de aici sunt MĂSURATE.

**M1, *Light and Matter* (Crowell):**
- `crowell_text`: 11 teste verzi; `latex_text`: 27 de teste verzi.
- Toate sumele sunt ca în rețetă:
  - `carte.log` `b13035f4…` (37 de capitole, 1 absent, 653 incluse, 314 condiții m4);
  - capitolele la un loc `dd513722…`;
  - `raft4/texte.jsonl` `5acd6f07…`;
  - `raft/texte.jsonl` `3340f3cc…`;
  - `raft/numaratori.json` `95e720cb…`.
- **37 de texte, 243.190 de cuvinte.** Numărătoarea e în `m1.numaratori.json`.

**M2, *Lessons In Industrial Instrumentation* 2.32:**
- Sumele sunt ca în rețetă: `liii_2v32.latex` `2d02302a…`, `m2.latex` `ff1c0c2b…` (awk: 5 blocuri citate, 35 secțiuni de bibliografie, 16 lstset, 5.567 de rânduri tăiate).
- `raft/texte.jsonl` `8007d44b…`, `raft/numaratori.json` `8187998a…`: **un text, 618.971 de cuvinte**. Numărătoarea e în `m2.numaratori.json`.
