# Raționament EN cu G13n: rularea pe TUF, 27 dec 2026 (M-73)
Rețeta este `biblioteca/retete/gutenberg-en/RETETA-RATIUNE.md`, cu `gutenberg_text` din hub la `78fca6a8f` (7 teste verzi). Nu s-a descărcat nimic. Am folosit aceleași 36 de fișiere ca la M-59, în aceeași ordine. Cele 3 culegeri de ghicitori sunt tot lăsate deoparte (Î36 d). MĂSURAT pe TUF.

**Verificarea uneltei:** fără `--g13-strans`, `texte.jsonl` iese la octet ca la M-59 (`488af7a0…9c34`).

**Cu `--g13-strans`:**
- Intră **33 de cărți, 2.517.085 cuvinte**, 30.210 paragrafe. Cu G13 erau 2.480.797 cuvinte și 30.020 de paragrafe, deci G13n aduce **+36.288 de cuvinte**.
- G13 scoate acum 551 de paragrafe, față de 774 înainte. G9 586, G12 259.
- `texte.jsonl`: `bf0f73977e6af785f14b6251166ca078fbc8168cd99ba3244fb9b406e7e413c5`, 14.850.025 de octeți.
- `numaratori.json`: `c516fa41851700922e70ce32b466eeaf83255ccd7c30720e1be1be1ae2903093`.
- Datele sunt pe TUF, în `gutenberg-ratiune-g13n/`. Ieșirea cu G13 rămâne neatinsă.
