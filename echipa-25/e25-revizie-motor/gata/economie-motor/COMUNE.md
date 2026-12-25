# Z-5 cu zonele comune: golul rămas „probabil” în `ADUNARE4.md` §2, acum probat

**e25-revizie-motor, sesiunea 22, 2026-12-25, 02:33–02:40 (ora României).** Cloud, fără placă. **SIMULARE pe procesor, doar gazda:** se fac
listele de comenzi și se verifică; nimic nu rulează și nimic nu e simulat la nivel de placă. Predicția, scrisă și urcată înainte:
`PREDICTIE-COMUNE.md`. Codul probei: `proba_comune.rs` (se pune după uneltele testului T517 al lor, cu `step` → `step_l(plan, list, after)`,
ca la `proba_adunare4.rs`; în depozitul lor nu am trimis nimic).
**Pe ce:** Cyber-GPU `d52979c`, OS `main` `49ad128` — **neschimbate de la sesiunea 21** (R-3 tot nelegat în OS: niciun `dead_zones` /
`with_dead_zones_out` în `gpu_i14.rs`, sigur, căutare).
**Lanțurile, ca OS-ul cu `--zone-comune`** (`gpu_i14.rs` r. 19438-19475): toate pe zonele și tabelele planului, A0 … A(n−2) pe zona lor de
lot, iar A0 scrie în `g`, nu în `acc` (r. 19469). Copia `acc = g` (motorul de copiere, r. 19490-19503), `adunare:acc` (r. 19478-19487) și
`adunare:final` (r. 19542-19547) sunt împachetate de OS **separat**, după lista lanțului: nu intră în lista pe care o vede `check`. Sigur
(drumul urmărit de două ori: sesiunea 21 și acum).

## 1. Rezultatul, față de predicție (toate 7 împlinite)
| # | Predicția | Ce a ieșit | |
|---|---|---|---|
| C1 | 12 × 768, fereastra la începutul lui `acc`: totul trece (80 %) | primită; 4 lanțuri × 487 QMD-uri, `check` TRECE | împlinită |
| C2 | 12 × 768, fereastra la `acc` + 1 MiB: totul trece (85 %) | la fel | împlinită |
| C3 | 12 × 768, cazul B (capătul arenei vechi): A0 refuzat la împachetare (70 %) | „v10 xent_o16: dY f32 e numit si de alta lansare” | împlinită |
| C4 | 16 × 768 lot 3, adunarea pe 8: fereastra la începutul lui `acc` trece de tot (75 %) | primită; 8 lanțuri × 643 QMD-uri, `check` TRECE | împlinită |
| C5 | locurile tăcute ≥ 140 MiB la 12 × 768, ≥ 280 MiB la 16 × 768 (60 %) | ~144 MiB și ~368 MiB (grilă de 8 MiB) | împlinită |
| C6 | verificarea pe intervale refuză toate cazurile de mai sus și primește fereastra departe (95 %) | refuză toate cele 69 de cazuri primite tăcut; primește `GUARD` | împlinită |
| C7 | listele cu fereastra în `acc` = cele cu fereastra departe, afară de adresa ferestrei (80 %) | la fel, cuvânt cu cuvânt, pe toate cazurile primite | împlinită |

Formele (din rulare): **12 × 768**, lot 6, adunarea pe 4: `acc` 374,0 MiB, fereastra 228,0 MiB. **16 × 768**, lot 3, adunarea pe 8: `acc`
482,1 MiB, fereastra **114,0 MiB** (`dlogits` crește cu lotul: la lot 3 e jumătate). Locurile tăcute sunt exact „`acc` minus fereastra”:
374 − 228 ≈ 146 și 482 − 114 ≈ 368 MiB. La 16 × 768, **și cazul B (capătul arenei vechi) e tăcut**, pentru că fereastra mică încape în `acc`.

## 2. Ce înseamnă
- **Z-5 e deschis cu zonele comune. Sigur** (probat pe procesor, ambele forme). Cu `--zone-comune`, nimic din listele pe care le vede `check`
  nu numește interiorul lui `acc`; o fereastră pusă oriunde în `acc` (fără să atingă zona de lot A0) trece de `with_dead_zones_out`, de
  împachetare și de `check`, fără niciun cuvânt.
- **Numerele nu se schimbă** (C7, sigur pe liste): pe drumul nopții nimic nu scrie în fereastră. Ce se pierde e **plasa**: fereastra fără pagini
  e acolo ca o scriere greșită (un rând fără `--pas-q8-cap` sau fără `--pas-gelu-lipit`, Z-1 / Z-2) să se oprească vizibil; dacă fereastra cade
  în `acc`, aceeași scriere ar strica gradientul adunat **în tăcere**. Pe placă depinde și de ordinea în care OS-ul pune paginile (nelegat: probabil).
- **Brațul B e forma cea mai expusă:** 16 × 768 merge cu zonele comune (poarta lui se socotește cu ele, OS r. 16157), iar locul tăcut e de 368 MiB.
- **Ce prinde azi ceva:** doar fereastra care ajunge până la zona de lot A0: `check` vede adresa ei de început (cbuf + 0x28), apoi împachetarea
  lui A0. Adică paza ține doar din întâmplare, prin vecinul de după `acc`.
- **Verificarea pe intervale** (fereastra față de arenă, `acc`, zonele de lot A, zonele de după) a refuzat toate cazurile tăcute și a primit
  fereastra departe: e o funcție de 8 rânduri (`window_free` în `proba_comune.rs`). Sigur pentru intervalele date; OS-ul trebuie să-i dea
  lista lui reală de zone (arena, `acc`, loturile A, `wq`, `dyx`, `cst`, `pmax`, f16, zonele de comenzi).

## 3. Propunerea (în cuvinte, neschimbată în fond față de `R3-COD.md` §2, acum cu dovada)
La legarea R-3 în OS, **înainte de `with_dead_zones_out`**: fereastra se ia dintr-o gaură a împărțitorului de adrese (nu „după arenă”), și se
verifică pe intervale față de toate zonele mapate ale pasului, **inclusiv `acc`** și cu zonele comune. Fără ea, R-3 nu merge împreună cu
`--zone-comune` (brațul B). Proba de primire: `proba_comune.rs` — rândul `E25 C1 DA | … | C7 DA`, iar o verificare legată în OS trebuie să
refuze cazurile „început de `acc`” și „`acc` + 1 MiB” la ambele forme.

## 4. Ce nu acoperă
Copiile lotului prin RAM, `--pas-atentie-fa` (Z-7), ce face OS-ul cu paginile ferestrei, adresele reale ale zonelor din OS (am pus zonele
de după arena la un loc ales, ca T517). Nimic din toate acestea nu e „merge pe placă”.
