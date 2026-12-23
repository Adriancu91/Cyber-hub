# SIM-4 — rezultatul: ieșirea ieftină (SIMULARE pe procesor, model mic)

**Verdictul după pragul scris: PICĂ.** C1 iese cu **+15,7 %** mai slab decât F (pragul: cel mult 1 %, sau sub de două ori zgomotul, adică 0,5 %). Rândurile calculate erau sub limită (321 din 4.096 = 7,8 %), dar învățarea nu a ținut pasul.

## Tabelul (biți pe octet pe proba nevăzută, ieșirea întreagă; mai mic = mai bine)
| Brațul | Rânduri calculate la antrenare | la jumătate (750 de pași) | la final (1.500) | față de media F |
|---|---|---|---|---|
| F, sămânța 1 | 4.096 (100 %) | 2,3713 | **2,1922** | — |
| F, sămânța 2 | 4.096 (100 %) | 2,3684 | **2,1973** | — |
| C1: ținta + 64 din tabel + 256 la întâmplare | 321 (7,8 %) | 2,7295 | **2,5398** | **+15,7 %** |
| C2: ținta + 320 la întâmplare (martor) | 321 (7,8 %) | 2,9124 | **2,7888** | +27,1 % |

- **Zgomotul:** F s1 față de F s2 = 0,0051 (0,23 %); de două ori zgomotul = 0,0102. Diferența C1 − F = 0,345, de ~34 de ori mai mare: **dovedit**, nu zgomot.
- **Tabelul ajută, dar nu destul:** C1 e cu 0,249 biți/octet mai bun decât C2 (aceeași cantitate de rânduri). Ținta e printre cei 64 din tabel în **73,6 %** din pozițiile probei.
- **Ce s-a văzut la antrenare:** pierderea pe candidați scade mult mai jos la C1/C2 (3,76 / 3,14 nat) decât la F (4,5–4,7), dar asta e pierderea pe o mulțime mică, mai ușoară; pe ieșirea întreagă modelul e mai slab. Adică modelul învață bine „care dintre candidați”, dar nu învață destul de bine să coboare toate celelalte ~3.800 de simboluri.
- **Predicția mea** (`PREDICTIE.md`): C1 +1,5 %, C2 +8 %. Am greșit mult: în realitate +15,7 % și +27,1 %.

## Așezarea
Model 4 × 256, fereastra 128, vocabular 4.096 (același cu e25-sim-a), 1.500 de pași × lot 16 × 128 de simboluri (~3,1 mil. simboluri, ~1,2 treceri prin textul de antrenare), AdamW lr 1e-3, încălzire 100, cosinus. Text: Wikipedia RO, 2.070 de articole la antrenare, 133 nevăzute la probă (`date/MANIFEST.json`). Tabelul: istorii de 1–3 simboluri numărate pe textul de antrenare, prag 2, 72 MB. Cei 256 / 320 la întâmplare sunt aceiași pentru tot lotul, la fiecare pas alții; dublurile (ținta sau un candidat din tabel ieșit și la întâmplare) se scot.
Codul: `cod/sim4.py`, `cod/tabel.py`; rezultatele brute: `rezultate/sim4/*.json`; verdictul se reface cu `python3 cod/raport.py`.

## Ce n-a mers / ce rămâne deschis
- Pierderea pe candidați a fost cea „goală”, fără corectură pentru faptul că rândurile la întâmplare țin locul multor rânduri necalculate (așa e formulată proba). O corectură simplă e cunoscută ca idee publică; am adăugat **după** verdict un braț de diagnostic, **C1k** (vezi mai jos). El nu schimbă verdictul.
- O singură sămânță la C1 și C2 (cum cere sarcina). Diferențele sunt însă mult peste zgomot.

## Brațul de diagnostic C1k (adăugat după verdict; fără prag, nu schimbă nimic)
C1k = C1 + corectura simplă: logiții celor 256 luați la întâmplare primesc + log((4.096 − 65) / 256), ca fiecare să țină locul mai multor rânduri necalculate. Rezultat: **2,6100** (+18,9 % față de media F), adică **mai rău** decât C1 (2,5398). Predicția mea (+4 %) a fost greșită. Deci, la acest model, corectura asta simplă nu repară decalajul; motivul nu l-am aflat (nemăsurat).

## Ce NU spune proba
- Nimic despre timpul pe placă (la noi, pe procesor, un pas C2 a durat ~0,37 s față de ~0,43 s la F, iar C1 ~0,60 s din cauza căutării în tabel, făcută aici în Python, nu înainte de pas). **Nu se trage nicio concluzie despre viteză.**
- Nimic despre Kronos: model mic, puțin text, puțini pași. Cu alt lr, mai mulți pași sau alt număr de candidați, diferența poate fi alta.
- Nu spune că ideea e moartă: spune că varianta „goală”, la 7,8 % din rânduri, pierde mult la acest model.
