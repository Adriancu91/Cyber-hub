# Gutenberg EN, treptele 6 + 7 (G4) — adus și curățat pe TUF, 27 dec 2026

Rețeta: `biblioteca/retete/gutenberg-en/RETETA-T6T7.md`. Uneltele: hub `51cfcf9fa`, `gutenberg_text` 0.2.0, cu 10 teste verzi. Toate cifrele de aici sunt MĂSURATE.

**Aducerea:** 16:20:12–23:17:25, din oglinda oficială, câte o cerere la 2 s.
- Lista are 1.429 de rânduri, `5264143c…`, la fel cu rețeta.
- **1.392 de cărți aduse.** Alte **37 n-au text simplu** (`fara_text.txt`, doar numere); rămân pentru TeX/PDF.
- Pe disc ocupă 636 MB. Sumele fișierelor sunt în `sume.txt`.

**Verificările din §4:**
1. Testele: 10 verzi.
2. Oglinda: 28 / 28 de fișiere ale probei au suma din `t6t7/proba-28-sha256.txt`.
3. Proba de 28 iese la octet ca în rețetă: `texte.jsonl` `98e3f214…`, `numaratori.json` `a84306a1…` (26 de cărți, 1.518.809 cuvinte).
4. Rularea întreagă (23:17:59–23:20:03, 124,6 s, 2,1 GB memorie):
   - **1.287 de cărți intră, cu 83.384.904 cuvinte** și 1.293.104 paragrafe. Predicția era 1.200–1.330 de cărți și 60–85 mil. de cuvinte, deci ambele sunt în plajă; cuvintele sunt aproape de capătul de sus.
   - Ies 105 cărți: 62 prea scurte, 26 dubluri G9b, 8 dubluri, 7 fără semne, 2 în două limbi (G17g).
   - `texte.jsonl` are SHA-256 `302bd59731b87efe3bd37aaf85b5ea7f8e4bc03cc97ae81a16e2dd3ee15dca9e`, iar `numaratori.json` `1cb41e592bebe5b521537e493c0e9b75e75827fdda0cae47a8675048cdadf543`.

Datele rămân pe TUF, în `~/biblioteca-kronos/gutenberg-t6t7-20261227/raft/`.
