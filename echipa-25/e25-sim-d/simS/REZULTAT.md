# SIM-S — ciornele din text — REZULTAT (probă de înlocuire; MĂSURARE pe procesor, pe modelele mele mici)

**Pe scurt (2026-12-24 16:20): la prag NU TRECE.** Pe răspunsurile scurte la întrebări (dialog) ciornele dau **M = 1,41** simboluri
pe pas, sub 1,5. Pe continuările lungi de text (wiki) dau **M = 2,64**, peste prag — dar aproape tot câștigul de acolo vine din
**repetările** unui model mic ales lacom („în anul 2008, în anul 2008, …”), pe care le prinde conversația proprie. Regula scrisă
dinainte cere să treacă amândouă, deci verdictul e NU TRECE.

**De ce e o probă de înlocuire:** răspunsurile întregi ale lui K-C1 la EC-1 și conversațiile de antrenare V1 nu sunt în depozitul
public al lui Kronos (acolo sunt doar 20 de răspunsuri-exemplu și conversațiile ținute deoparte); nu le-am cerut și nu le-am refăcut.
Deci cifrele de aici sunt pe simbolurile modelelor mele mici (1.776 și 16.384 de simboluri), nu pe ale lui Kronos, și **nu spun cât ar
câștiga Kronos**. Predicția (scrisă înaintea măsurătorii): `PREDICTIE.md`. Codul: `ciorne.py` (ciornele, M), `proba_s.py`
(răspunsurile, alese lacom, apoi M). Cifrele: `rezultate/dialog.json`, `rezultate/wiki.json`.

**Pragul (din fișă, neschimbat):** M ≥ 1,5 pe toate răspunsurile la un loc (cu rezervă + conversația proprie); citit dinainte:
felul „amândouă”, separat pe dialog și pe wiki, trece doar dacă trec amândouă.

## Tabelul
| măsura | răspunsuri | simboluri de răspuns | rezerva (simboluri) | M rezervă | M proprie | M amândouă | ciorna oferită / primite pe ciornă |
|---|---|---|---|---|---|---|---|
| dialog (model SIM-D a1) | 6.000 (lungimea medie 3,25) | 19.489 | 198.768* | 1,406 | 1,000 | **1,406** | 99,6 % / 0,81 |
| wiki (model SIM-A AdamW s1) | 200 × 80 | 16.000 | 4,11 mil. | 1,391 | 2,370 | **2,642** | 99,0 % / 1,68 |

*rezerva la dialog = toate biografiile + întrebările-răspuns ale jumătății „învățare”, pe simbolurile lumii. La dialog modelul răspunde corect la 1.862 din 6.000 (31,0 %, ca în SIM-D).

- **dialog: 1,406 < 1,5 → nu.** Ciorna vine aproape mereu din rezervă și e bună pentru începuturile comune (de felul
  „Institutul Politehnic din”), dar valoarea propriu-zisă (data, numele firmei) e a omului nevăzut. Conversația proprie nu ajută
  deloc (răspunsul nu repetă întrebarea).
- **wiki: 2,642 ≥ 1,5 → da**, dar: doar din rezervă, 1,39 (cât găsise și cercetașul pe text omenesc, 1,12, puțin mai mult aici pe
  bucăți de cuvânt); din conversația proprie, 2,37 — adică ciorna prinde buclele de repetare. Exemplele din `rezultate/wiki.json`
  arată bucle lungi în toate primele 4 continuări.
- **VERDICT: NU TRECE** (dialogul cade).

## Față de predicție
- dialog 1,2–1,6 → 1,41 **da**; proprie ~1,0–1,1 → 1,00 **da**.
- wiki 1,4–2,2 → 2,64 **greșit** (peste: repetările sunt mai multe decât credeam); rezervă 1,2–1,5 → 1,39 **da**.
- Verdictul NU TRECE, prin dialog **da**.

## Ce nu spune proba
- Nimic despre Kronos: răspunsurile lui K-C1 sunt propoziții întregi care repetă cuvinte din întrebare („North Bergen are o
  suprafață de …”) — mai aproape de mijloc între cele două măsuri de aici; și Kronos se repetă mult mai puțin decât un model de 7 mil.
  Rezerva lui ar fi conversațiile de antrenare (8,9 mil. simboluri), nu textul meu.
- M nu e viteză: câștigul real = M / costul verificării pe placă (de măsurat; fișa spune că la cost > 1,1 pași câștigul mic dispare).
- Cu modele mici, „wiki” trece din cauza unui defect (buclele), nu a unei calități; nu e un argument pentru ciorne.

## Ce n-a mers / abateri
- Prima variantă a căutării în rezervă era prea înceată pentru 4,1 mil. de simboluri; am scris-o cu numpy (aceeași regulă, inclusiv la
  egalitate). Verificat: aceeași cifră la dialog (1,406, la toate zecimalele), iar pe 300 de cazuri la întâmplare ciorna e aceeași.
- Fără alte abateri de la `PREDICTIE.md`.

## Cum se reface
Din `echipa-25/e25-sim-d/simS/`: întâi modelele (SIM-D `simD/lant.sh`, rularea a1; SIM-A `simA/lantA.sh`, rularea adamw1; greutățile
stau local), apoi `python3 proba_s.py dialog --model /home/claude/simD-date/model-a1.pt --iesire rezultate/dialog.json` și
`python3 proba_s.py wiki --model /home/claude/simA-date/model-adamw1.pt --iesire rezultate/wiki.json` (~1 și ~4 minute).
