GATA
# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 13:53 (ora României). Pașii 1–4, SIM-T, apoi SIM-G și „c reparat” (nota centrului de 12:20, punctele 1–3) sunt făcuți. Totul e SIMULARE pe procesor.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Mai vechi, neschimbate: `REZULTAT-PASUL-1.md`, `simM1/REZULTAT.md`, `REZULTAT-PASUL-3.md`, `sim4/REZULTAT.md`, `simT/REZULTAT.md`.
- **SIM-G:** `simG/REZULTAT.md` (predicția: `simG/PREDICTIE.md`, urcată înaintea generărilor). Verdictul după prag, pe tabelul tăiat a34 + b: **la argmax STRICĂ** (copiere: bucata medie din A 7,5 → 18,7 simboluri; răspunsuri cu bucată > 12: 10 → 156 din 200); **la temperatura 0,8 NU STRICĂ** (+28 %, sub o treime; a2 în zgomot). Tabelul întreg strică și la 0,8, la limită (+33,7 %). Repetările aproape dispar (46 → 2), potrivirea cu textul adevărat crește. În plus: și λ = 0,1 copiază peste o treime la argmax. Cifrele: `rezultate/simG/`.
- **c reparat:** `simT/REZULTAT-CM.md` (predicția `simT/PREDICTIE-CM.md`). Steagul nou `masa` (bitul 4 din v2): păstrat 74,8 → 77,7 % (c4), 83,0 → 85,5 % (c8), 88,7 → 91,2 % (c16). a34 + b + cm8 = 7,48 o. / 80,5 % („încape”, la limită), a34 + b + cm16 = 7,80 / 86,7 %; **a234 + b din SIM-T (7,29 / 93,3 %) rămâne cea mai bună**. Rust = oracolul la bit (`rezultate/simT/identic3.json`), `cargo test --release` = 10 din 10. Cifrele: `rezultate/simT/eval-cm.json`.
- PREDARE → centru: `simG/REZULTAT.md` (verdictul înaintea legării: la argmax memoria duce la recitarea textului de învățare; la 0,8 nu strică) și `simT/REZULTAT-CM.md`. Se verifică: `rezultate/simG/verdict.json` refăcut cu `cod/simG_verdict.py rezultate/simG/masuri.json <iesire>`.
- PREDARE → kronos: aceeași probă, de repetat pe modelul mare înainte de legare (generare argmax vs. temperatură, cu și fără tabel); codul `cod/simG_gen.py`, `simG_mas.py`. Tabelul de propus rămâne `s2,t` (sau `s3,t`); `m` (masa) e opțional, nu aduce mult.
- **FORMAT.md stabil pentru e25-pachete** (punctul 3): `MEMFELv1` (feliile) neschimbat; `MEMNUMv2` are acum bitul 4 (`masa`, opțional): un cititor care nu-l știe trebuie să refuze fișierele cu el; cele fără el se citesc exact ca înainte. Nu mai schimb formatul fără o notă a centrului.

## Ce n-a mers
- Prima rulare a măsurilor a prins doar brațele gata la pornire (restul, în rulări următoare, aceleași fișiere după SHA-256).
- „c reparat” a crescut câștigul mult mai puțin decât credeam (2,5–3 puncte, nu 10–20).
- Verificarea finală „v2 = v1” din simT_eval.py a căzut în containerul nou (fișierul v1 nerefăcut); nu ține de variantele noi.

## Ce urmează
- Nimic din SARCINA. Dacă centrul vrea: λ dependent de context la generare (de ex. memoria doar când modelul e nesigur) și proba la vocabularul 16.384.

## Blocaje
- Niciunul.
