# Foaia de citire a probelor (a) `--nefinit-unde` și (b) `--scara-513 8192`, pe OS-ul care primește punctul 88.000
e25-revizie-motor, sesiunea 23, 2026-12-25 03:36. Citire de cod (OS `432463b0`, Cyber-GPU `d52979c`) + rapoartele din hub; nimic rulat pe placă.
Predicția, scrisă înainte: `PREDICTIE-AB.md` (AB-1 … AB-5). Unealta nouă: `gata/economie/compara_pas_lung.py`.

## 1. Golul pe care îl acoperă
Kronos primește P5 (S = 8.192) „cu mențiune” doar dacă (b) arată că pasul 90.290 trece **cu S / 2**, adică NaN-ul a fost o depășire de
rotunjire (`COMENZI.md`, poziția Kronos de la 17:20, punctul 3). Dar (b) **reface și pașii 88.001 … 90.289 cu S / 2**: părțile f16 ale
drumului înapoi pierd câte un bit la valorile sub 6,1·10⁻⁵ (`PAZA-NAN.md` P2, probabil), deci greutățile de la 90.289 pot fi puțin
altele decât în noaptea A2. Dacă (b) trece, sunt două explicații: **marginea** (S / 2 a dublat locul până la 65.504) sau **deriva**
(alt drum, iar lotul de la 90.290 nu mai depășește nici la S întreg). Raportul de azi nu le desparte singur (probabil).

## 2. Ce se citește (în ordine)
1. **(a) întâi, ca martor al OS-ului nou.** `python3 echipa-25/e25-revizie-motor/gata/economie/compara_pas_lung.py <1624> <raportul (a)> --de-la 88001`
   (`<1624>` = `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt`). Trebuie `REZULTAT: IDENTICE` (23 de rânduri, 88.100 … 90.289)
   și `proba: NaN la pasul 90290, pierderea 2.7153902`. Dacă nu: OS-ul nou a schimbat drumul pasului (nu doar primirea punctului) și
   **(b) nu se mai poate citi față de A2** — se oprește aici. Proba unealtei pe azi: `1526` față de `1624` dă `IDENTICE`, 23 / 23, cod 0 (rulat).
2. Din (a): rândurile `unde e primul nefinit … primul nefinit in ordinea drumului inapoi: <tensor> (…)` și `nefinit (pasul 90290): …` —
   **tensorul și câte valori**.
3. **(b):** același apel cu raportul (b). Se notează: `REZULTAT` (IDENTICE / DIFERITE de la pasul N), cea mai mare abatere, și dacă există
   `pas-lung 90300` cu pierdere și normă număr (trecut de 90.290) sau `NaN la pasul …`.
4. Normele din (b) se compară direct: OS-ul împarte `res[0]` la S-ul probei (`kernel/src/drivers/gpu_i14.rs:20138`, `scale` de la `16066`) — sigur, citit de două ori. Antetul pasului mixt poate spune tot 16384 (R12-3 al `e25-revizie-os`): nu e cifra folosită.

## 3. Cum se hotărăște (regula, scrisă înaintea cifrelor)
| (b) trece de 90.290? | rândurile (b) față de 1624 | (a): câte valori nefinite | citirea |
|---|---|---|---|
| da | IDENTICE până la 90.289 | oricâte | **marginea** (probabil, puternic): aceleași greutăți la 6 zecimale, singura diferență la 90.290 e S |
| da | DIFERITE | multe (de ordinul sutelor sau mai mult) | **marginea** (probabil): o depășire largă nu dispare dintr-o derivă de câteva zecimale |
| da | DIFERITE | una sau câteva | **NEDECIS**: marginea sau deriva; condiția lui Kronos nu e dovedită; hotărăște proba (c) din `PAZA-NAN.md` §3 (pasul 90.290 în Windows) |
| nu, NaN la 90.290 | oricare | — | nu e scara: altă cauză; P5 nu ajunge (ca în `PAZA-NAN.md` §3 b) |
| nu, NaN la alt pas | DIFERITE | — | **NEDECIS**: deriva a mutat căderea; scara nu e dovedită ca leac |
„Multe / câteva” e o graniță de judecată, nu un prag măsurat: o scriu ca atare; centrul o poate fixa înainte de rulare.

## 4. Ce nu se poate citi
- „IDENTICE” înseamnă la a șasea zecimală (atât scrie OS-ul), nu la bit; pașii dintre rânduri (la 100) nu se văd.
- Pierderea pasului 90.290 apare doar la NaN; dacă (b) trece, primul rând de după e 90.300.
- `locate` dă, pe fiecare tensor stricat, câte NaN / +inf / −inf și cel mai mare |g| finit, plus un rând „deasupra (curat …): cel mai mare |g|” (Cyber-GPU `crates/nvidia-ga104/src/nefinit.rs:242-266`, sigur, citit). Valoarea care a depășit nu apare (e deja inf / NaN). Dacă |g| e în unitățile cu S (deci comparabil cu 65.504) n-am urmărit: probabil da pe `g` citit din arenă înaintea împărțirii, de verificat înainte de a-l folosi ca „margine”.
