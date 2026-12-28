# PREDICȚIE — e25-drum24 (scrisă 28 dec 2026, 18:22, înaintea oricărei probe și înainte să citesc `ciclu.rs`, poarta și mărirea)

Citite până acum: cele trei studii din `SARCINA.md`, `shell/antrenare_mini.rs` r. 1186–1253 (lista formelor și testul ei) și `drivers/gpu_i14.rs` r. 15440–15680 (unde se citește forma și unde se verifică `--lot-513`). Cod OS: `e34476c`. Restul e ce cred, nu ce am văzut.

| # | Ce | Regula (DA dacă) | Predicția |
|---|---|---|---|
| D-1 | Lista formelor (pasul 2) | diff-ul atinge cel mult 2 fișiere și sub 60 de rânduri schimbate; proba pe procesor: 20 și 24 primite doar cu semnul „probă”, refuzate fără el cu textul de azi la literă, 28 refuzat mereu | DA, 85 % |
| D-2 | Textul refuzului | la un rând care nu e probă textul refuzului pentru 20 / 24 de straturi rămâne octet cu octet cel de azi | DA, 90 % |
| D-3 | Lotul 3 × 8 (pasul 3) | rândul de azi primește `--lot-513 3` cu 8 adunări fără nicio schimbare în `ciclu.rs` (lista rândurilor) | NU, 60 % (cred că adunările sunt legate de lot într-o listă fixă: 6 × 4, 12 × 2…) |
| D-4 | Poarta (pasul 3) | `model_mare` (biblioteca, `367721c`) primește 24 × 768 la 3 × 8 fără schimbare în bibliotecă | DA, 75 % |
| D-5 | Lotul probei mici | la un lot care nu încape, `--lot-513` coboară azi la lotul vechi (2) în loc să oprească rândul — la forma mare asta trebuie schimbat în „NU A RULAT” | DA, 70 % |
| D-6 | Mărirea (pasul 4) | 16 → 24 nu se poate cu `--mareste-16` de azi fără o schimbare în OS (dublarea ar da 32) și cere o hartă nouă în bibliotecă | DA, 80 % |
| D-7 | Punctul probei | `antrenare punct-513` citește un `punct-proba.ck` de 24 de straturi fără schimbare (forma vine din fișier) | DA, 60 % |
| D-8 | Alte locuri cu forma scrisă | mai găsesc cel puțin un loc, în afara listei, care ține de „12 sau 16” (text, zone comune, copia 88000, semnătura punctului) și care trebuie atins | DA, 70 % |

**Ce se poate strica (înainte de citit):**
1. Semnul „probă” e socotit din numărul de pași în două locuri diferite: dacă lista formelor îl socotește altfel decât locul care alege `punct-proba.ck`, o formă mare ar putea scrie în `punct.ck`. Diff-ul trebuie să folosească aceeași regulă, nu o copie.
2. Un rând-probă reluat: dacă `punct-proba.ck` de 24 de straturi rămâne pe disc și următoarea probă e de 16 straturi, reluarea trebuie să-l refuze după formă, nu să-l încarce.
3. Lotul care „revine la cel vechi” la forma mare ar porni o antrenare la un lot necerut.
4. Marja de +832 MiB de la 24 × 768 e socotită pe un liber întreg; a doua antrenare dintr-o pornire are liberul fărâmițat (poarta se uită la cea mai lungă bucată?).
5. Timp: 5 pași în ~80 de minute. Cred că termin 1–3 întregi și 4–5 în cuvinte; diff la mărire doar dacă e mic.

Pragurile nu se schimbă după cifre.

## Adăugat 28 dec 18:27, înaintea probei F (după ce probele A–E au rulat; pentru E — cuvântul `--mareste-24` — n-am scris o predicție separată, doar D-6)
| # | Ce | Regula (DA dacă) | Predicția |
|---|---|---|---|
| D-9 | Mărirea păstrează funcția și la hărțile noi | pe un model mic (E 32, 2 capete, context 16, vocabular 64, bias-uri nenule), `model_mare::grow` printre, 12 → 24 și 16 → 24: pierderea aceluiași lot înainte și după diferă cu cel mult `DP1_TOL` = 1e-5 (pragul bibliotecii); martor 12 → 16 la fel | DA, 90 % |
