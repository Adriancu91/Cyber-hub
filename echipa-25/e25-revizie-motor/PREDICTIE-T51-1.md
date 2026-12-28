# Predicție — a doua citire a T51-1 (verificarea lotului la `--mareste-16`), pe OS `854e4dda` / `31519f45`

Scrisă 2026-12-28 11:35, înainte să urmăresc codul (am citit doar `CITESTE.md` și `IESIRE.txt` ale `e25-revizie-os`, trecerea 51).

1. Verificarea lotului din `train_513_resident` folosește forma de dinainte de mărire, deci 12 straturi la rândurile cu `--mareste-16` (80 %).
2. Cifra de pe placă `arena 2119 MiB` din A3 / A4 se reface pe procesor cu biblioteca la 12 straturi, lot 6 × 128 (85 %).
3. Verificarea nu schimbă nimic din ce ajunge pe placă (nici lotul, nici arena, nici semnătura punctului) cât timp lotul cerut încape și la 16 straturi; azi încape (90 %).
4. Reparația din `reparatie.diff` dă aceeași regulă de mărire ca locul unde rularea chiar mărește modelul (12 → 16, altfel dublu) (85 %).
5. Costul în RAM al verificării, cu reparația, la 16 × 768 lot 6 × 512: sub 2 MiB vârf pe gazdă, aruncat înaintea mapării (70 %; la P-A am măsurat 0,15 MiB pentru un plan întreg).
6. Găsesc cel puțin un lucru pe care trecerea 51 nu-l spune (de ex. un caz în care reparația ar socoti o formă pe care rularea n-o folosește) (40 %).
