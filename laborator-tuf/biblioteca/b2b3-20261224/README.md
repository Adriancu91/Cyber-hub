# B2 și B3 pe TUF, 24 dec 2026 (nota centrului 18:01, `DECIZII.md` 18:01)

Pachetul `pachet_kronos` la `8154a67d3`; testele `categorii`, `texte_vechi`, `proverbe_dictionar`: 3 grupuri ok. Doar numere aici; ieșirile rămân pe TUF.

| pasul | timp | memorie | rezultat |
|---|---|---|---|
| B1 `categorii` (arhiva Wikipediei deja pe TUF) | 2 min 11 s | 249 MB | — |
| B2 `raft` cu `wikipedia_ro.tsv` (SHA-256 `0be6a547…` verificat) | 3,3 s | 101 MB | 551.002 articole; 9.076 fără categorii, 82.514 fără raft, 199.696 pe două sau mai multe rafturi |
| proba `potrivire/test/ruleaza.sh` | — | — | **PROBA TRECE (12/12)** |
| aducerea `rowikisource` + `rowikiquote` (1 dec 2026, viteza limitată 2 MB/s) | ~27 s | — | SHA-1 **la fel** ca în RULARE-TUF §B3 (53.322.417 o. și 1.295.907 o.) |
| `texte_vechi` | 12,5 s | 194 MB | vezi `texte_vechi_manifest.json` |
| `proverbe` | 0,2 s | 8 MB | 1.894 de proverbe pe 24 de pagini (587 cu explicație) |

`rowiktionary` **nu** s-a adus. Dosarul bibliotecii: 0,38 GB din 100.
