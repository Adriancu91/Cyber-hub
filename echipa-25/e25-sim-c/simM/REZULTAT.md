# Pasul 3 · Media punctelor — REZULTATUL (24 dec 2026)

**SIMULARE pe procesor**, model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0). Fișa: `echipa-25/e25-cercetas/fise/R-media-punctelor.md`.
Predicția: `simM/PREDICTIE.md` (în hub la 08:40, commit `f0101c825`, înaintea cifrelor). Cifrele: `rezultate/simM/media-s1.json`,
`media-s2.json`; le face `cod/mediaL.py` din punctele salvate de brațul B al SIM-L (în afara hub-ului, `/home/claude/sim-date/L/`).

## Tabelul (biți pe octet pe proba nevăzută; mai mic = mai bine)
| | s1 | s2 |
|---|---|---|
| punctul 750 (lr la vârf, 1e-3) | 2,0943 | 2,0982 |
| punctul 900 | 2,0665 | 2,0714 |
| punctul 1.050 | 2,0558 | 2,0530 |
| punctul 1.200 | 2,0357 | 2,0401 |
| punctul 1.350 (= cel mai bun singur, chiar înaintea ramurii) | 2,0205 | 2,0228 |
| **media celor 5** | **1,9620** | **1,9642** |
| media − cel mai bun singur | **−0,0585** | **−0,0586** |
| B răcit pe ramura de 10 % (nota finală SIM-L) | 1,9437 | 1,9466 |
| media − B răcit | +0,0183 | +0,0177 |

## Verdictul, după pragul din fișă
- **„Media ≤ cel mai bun punct − 0,003”:** −0,0585 și −0,0586 → **TRECE**, la ambele semințe, cu de ~20 de ori pragul.
- Am prezis −0,03 … −0,06 și „trece”: a ieșit la capătul de sus. Am prezis că media rămâne sub B răcit cu 0,02–0,05: a ieșit +0,018,
  puțin sub banda mea (media e ceva mai aproape de răcire decât credeam), dar tot **mai slabă decât răcirea**.

## Paza
- Notele punctelor refăcute din fișiere sunt aceleași cu cele scrise de B în timpul rulării (de exemplu 1.050, s1: 2,0558 în ambele) ✔.
- Notele punctelor scad la fiecare punct, ca un palier care încă coboară (nu e un palier plat: modelul e departe de capăt).

## Ce nu spune proba
- Punctele sunt la doar 150 de pași unul de altul, pe un model mic, încă departe de capăt; la Kronos, cu puncte la ~1.000 de pași și
  un model aproape plat, câștigul poate fi altul (lucrarea din fișă îl arată mai mic spre final).
- Media nu înlocuiește răcirea: aici rămâne cu ~0,018 în urma unei ramuri de răcire de 150 de pași. E o notă „ieftină” de la vârf,
  bună pentru a urmări lanțul fără ramură, nu un model de dat mai departe (m, v nu se potrivesc cu greutățile mediate).
- Totul e SIMULARE pe un model mic; nu promite nimic pentru placă.
