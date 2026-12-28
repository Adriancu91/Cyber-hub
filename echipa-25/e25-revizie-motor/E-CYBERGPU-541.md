# Cyber-GPU 540–541 (C-216 E: „fără `acc`” pe placă; R-4 pasul 2) — a doua citire (sesiunea 60)
**Scris:** 2026-12-28 20:34–20:36 (ora României), `e25-revizie-motor`, cloud, fără placă. Am citit `integrare/cyber-gpu/C-216/studiu_C-216_R4_pasul2_cyber-gpu.md` (§3–§5) și `predictie_C-216_fara_acc_proba.md`, apoi codul OS `main` `e34476c` acolo unde predarea atinge OS-ul. Biblioteca Cyber-GPU n-am rulat-o: cifrele T541 / T542 sunt ale lor.

## 1. R-4 pasul (2) față de ce am cerut în `E-CYBERGPU-538.md` §2
| Ce am cerut | Ce au făcut | |
|---|---|---|
| Harta locului comun pe lista **nouă**: între `refacere:gelu` și `inapoi:proj-dW` al aceluiași strat nu scrie nimeni peste loc | R4-4: celelalte 412 lansări 0 diferite după harta mutării, doar cele 11 `refacere:gelu` noi; T542c: fiecare rând `dyx` care citește `act` vine după refacerea stratului lui și înaintea următoarei | acoperit, probabil |
| Proba „loc comun otrăvit cu NaN” | nefăcută; în locul ei R4-6 (la bit, 3 straturi) + R4-7 (fără refacere, gradientul diferă exact în W-ul lui `proj` al celor 2 straturi) | acoperit în fond, probabil |
| Ordinea față de `u` | refacerea stă înaintea lui `inapoi:proj-dX+gelu`, deci citește `u` înaintea oricărei scrieri a perechii | acoperit, sigur (din descrierea listei) |

- R4-7 arată că o citire veche (`act` al ultimului strat) se vede. Proba cu NaN ar mai prinde doar o refacere care scrie **o parte** din loc. R4-4 dă `n = 9.437.184` = 6 × 512 × 3.072, adică toată zona. Și R4-6 ar fi ieșit diferit. Deci nu o mai cer înaintea plăcii. Ar rămâne utilă la legarea în OS (o singură rulare SIMULARE).
- **Sigur, pe OS:** `--nefinit-unde` nu e orbit de R-4. Locul NaN-ului se caută doar în `g` și `acc` (`gpu_i14.rs` r. 21148 pe `e34476c`), nu în `act`. Iar paza (refacerea pasului la S / 2) reface tot pasul, cu drumul înainte, deci și locul comun.
- R4P-2: 15 × 37.748.992 B = 566.234.880 B = **540,0 MiB**, refăcut: la fel.
- A-1 (opțiunea în semnătura punctului): de acord. E aceeași lecție ca la C-2 de mai jos.

## 2. „Fără `acc`”, lista probei de la §2 a lor
- **Rândul martor** = rândul I16 (`rezultate/2026-12-27-workstation-i16/REZULTAT.md`, fără `--ferestre-pachet`, deci fără refuzul „rețeta are faza pe bucăți” din 24 dec) + `--garda-creste 250`. **Bun ca formă, sigur** (același text, plus un cuvânt văzut pe placă la PF-4).
- **C-2 e necesar.** Fără opțiunea în semnătură, V16 ar găsi punctul martorului. N-am urmărit pe cod ce face atunci un rând fără `--faza-bucati` (reia de la 200 din 200 sau pornește de la 1). Cu C-2 întrebarea nu mai există.
- **Heap-ul:** două rânduri de 200 de pași în aceeași pornire, câte un punct de 1.446 MiB fiecare. Vârful e ~3 × punctul (`PF4-RAPORT.md` R60-1), deci ~5,5–6 GiB din 8. **Merge, probabil.**
- După PF-4, `punct-proba.ck` e la pasul 8.000, cu altă semnătură. M16 îl ia drept „al altui rând” și pornește de la pasul 1 (ca la PF-4 pornirea 1). **Probabil**, același drum ca `PF4-73e5bd8.md` §3.
- Dacă proba de 24 × 768 rulează înainte, `punct-proba.ck` va avea 2.095 MiB. Nu schimbă nimic la M16 (tot „al altui rând”).

## 3. Ce le predau (prin centru)
- Din `PF4-RAPORT.md` R60-1: la 24 × 768 (C-216), **heap-ul procesorului, nu VRAM-ul, poate fi plafonul la punctele de control** dacă două rânduri rulează în aceeași pornire (~8,1 din 8,2 GiB, CALCUL). E cod OS (`punct_control.rs`), nu al bibliotecii. Îl pomenesc pentru tabelul lor de încăpere la 24 × 768: poarta `model_mare` numără doar VRAM-ul.

Nu e o slăbiciune de siguranță.
