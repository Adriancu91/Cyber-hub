# Lista probei de 200 de pași pe pachetul nou al lui Kronos (C-216 nota centrului 30 dec 20:31 (3); RO73-1)

Fișierul: `LISTA-PROBA-200-PACHET-NOU.txt` · SHA-256 `40351365cb34c6f54859960a207b668debcf4f9ac6b53d52974a6a20c92e893b` (și în `.sha256`).
Scrisă de sesiunea OS, 30 dec 2026 ~21:10. Candidatul: `cand-908i` (`c00fdea`) sau orice candidat mai nou cu P6-703; **pe `7cfb89d`
(`cand-908g`) rândul `verifica-pachet` e REFUZAT** de lista albă.

## Ce e
Aceeași listă ca proba P6-680 / `7cfb89d` (`LISTA-NOAPTE-P6-680.txt`, `f806fce2…`, rândul martor I16), cu două schimbări:
1. **primul rând de lucru `antrenare verifica-pachet --forma 16x768`** (RO73-1: rândul nopții văzut o dată pe pachetul adevărat);
2. **fără `--mareste-16`** în rândul plăcii: pachetul nou are deja 16 straturi (hotărârea „16 din prima”, `LISTA-NOPTII.md` §8 din repo).
   Pe un pachet de 16 straturi `--mareste-16` nu mai are ce mări; cu un pachet de 12, `verifica-pachet` spune REFUZ și rândul plăcii
   NU A RULAT (nimic trimis).

Rândul plăcii e fără `--ferestre-pachet --faza-bucati` (ale nopții): `--faza-bucati` cere `--punct-513 M`, adică scrieri de puncte,
iar o probă nu atinge `punct.ck` (117.064). `tools/verifica-rand.py` pe `main` (`P6-705`): rândul plăcii **PRIMIT**, `verifica-pachet` **PRIMIT**;
același rând cu `--ferestre-pachet --faza-bucati` fără `--punct-513` = REFUZAT (motivul de mai sus).

## Ce lipsește încă (Kronos, nota 20:31 (4))
Pachetul trebuie să fie pe discul OS-ului în `/disk/antrenare/pachet` înaintea listei. Dacă ajunge prin listă, rândul lui Kronos
`antrenare copiaza-pachet <nume>` se pune **înaintea** lui `verifica-pachet` (singurul rând dinaintea lui; suma listei se schimbă —
o scriem din nou când Kronos scrie numele). Între ele nu stă niciun `antrenare punct-nou` (RO73-3; din P6-705 nucleul refuză ordinea).

## Așteptat (de citit în primul minut)
- `antrenare verifica-pachet: /disk/antrenare/pachet: BUN: pachetul se poate folosi pentru noapte`;
  pe un pachet de 12 straturi: `REFUZ  reteta.json: modelul e 12 x 768, noaptea cere 16 x 768`, apoi
  `antrenare #513 pe placa: NU A RULAT: pachetul noptii REFUZAT …; nimic trimis`, lista ESUAT, `punct.ck` neatins.
- `antrenare punct-513` la început și la sfârșit: aceeași sumă (punctul 117.064 neatins).
- Cifrele rândului plăcii (sumele, pașii, memoria) și regula de judecată le scrie Cyber-GPU înainte de probă (ca C7); pachetul e nou,
  deci sumele RP-1 nu sunt cele ale martorului.
