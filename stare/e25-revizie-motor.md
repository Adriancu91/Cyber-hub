# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 15:38 (ora României) · sesiunea 11 (cloud, fără placă; doar citire de cod și de rapoarte)

## Rundele 1–4 gata. Runda a cincea (nota 13:32): (1) și (2) gata; (3) `NOAPTEA-A2.md` 2b gata — **A2 a căzut cu NaN la pasul 90.290.**
1. **`NOAPTEA-A2.md` § 2b** (rapoartele `1526` și `1527`):
   - **Sigur:** faza 2 a mers 13.150 de pași (278,6 ms / pas, ca noaptea 1), rata 6e-4 (nu în răcire), normele obișnuite până la pasul de dinainte; la 90.290 pierderea 2,7154 e număr, norma NaN → oprire. După pre-înregistrare (r. 44) **A2 e nevalidă, fără verdict**.
   - **Sigur:** punctul după pasul 88.000 (`e01eb2b4…`, ceasul 10.332 s) e curat; `ultimul-513` e refuzat de OS (Q-26 nu notează un model greșit). Rândul „oprirea la buget” scrie fals „toti cei 170000 pasi … au rulat”.
   - **Probabil:** cauza = scara fixă S = 16.384 pe bucățile f16 (cap, atenție, norme), fără pas sărit; nu o fugă a antrenării.
   - **Reluarea (sigur, urmărit de două ori):** doar rândul de antrenare identic + `antrenare punct-513`, **fără `antrenare punct-nou`** (altfel pornește de la pasul 1 și scrie peste punct); ~28.400 de pași → total ~116.400 (în bandă), ~2 h 25 min. E și proba: pașii sunt probabil aceiași bit cu bit; NaN din nou la 90.290 (pierderea 2,7153902) = cauză în calcul. Predicția mea (scrisă înainte): revine (~60 %).
2. **`NOAPTEA-B.md` § NaN** (nou): la B gradienții cu scară sunt ~2× mai mari (S / n = 10,7 față de 5,3) → NaN probabil mai des; ce se vede și ce se face.
3. **`CORECTITUDINE.md` K7:** propunerea „S → 2¹⁶” retrasă.

PREDARE → centru: `NOAPTEA-A2.md` § 2b „Reluarea din 88.000” — lista de reluare (fără `punct-nou`), durata, proba de determinism; se verifică pe raportul reluării: rândul „REIAU … dupa pasul 88000”, apoi pasul 90.290.
PREDARE → kronos (prin centru): A2 nevalidă după (c); dacă o reluare din 88.000 se socotește aceeași noapte e hotărârea lui; lotul pasului 90.290 = pozițiile 2.166.936–2.166.959 din `ferestre.bin` S230, de citit în Windows.
PREDARE → cyber-gpu (prin centru): NaN la scara fixă, fără pas sărit (§ 2b „De unde”); B are risc mai mare. Se verifică cu reluarea (același pas, aceeași pierdere).
Rămân valabile: `VERIFICA-NOAPTE.md`, `NOAPTEA-B.md`, `PARITATE-8.md`, `M1-BLOCAT.md`, `B-PORNIRE.md`, `PREDICTIE-MEMORIA.md`.

## Ce urmează
- Citirea reluării lui A2 (dacă centrul o pune): pasul 90.290, apoi foaia 2b până la capăt (rândul 7, oprirea la buget, pașii în bandă).
- `NOAPTEA-B.md` la zi când intră L2 / L5 în OS. Memoria lui 16 × 768 din cifre MĂSURATE după M-1 / M-2.

## Blocaje: niciunul.
