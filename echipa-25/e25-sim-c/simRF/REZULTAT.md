# SIM-RF „refac în loc să țin” — REZULTATUL (economia motorului, R-4; nota centrului din 24 dec 2026, 21:26)

**SIMULARE pe procesor** (2 nuclee, mașină în cloud cu viteză schimbătoare), model mic 12 straturi × 256, fereastra 128, lot 8
(N = 1.024 simboluri), vocabular 4.096, Wikipedia RO (CC BY-SA 4.0, `cod/aduce.py`, SHA-256 `3caae45c…653a`). Nimic de aici nu e
măsurat pe placă. Predicția, scrisă înainte: `PREDICTIE.md`. Tabelele de mai jos le reface `python3 cod/analizaRF.py`
doar din `rezultate/simRF/*.json`; cifrele le reface `cod/lantRF.sh` (~30 min).

**Brațele:** (0) toate calculele dinainte ținute; (k) se ține doar intrarea fiecărei bucăți de k straturi, bucata se reface la
drumul înapoi (funcția `Bucata` din `cod/simRF.py`, scrisă de noi). Cerute: k = 2, 3, 4, 6. **k = 1 l-am adăugat noi** (fiecare
strat refăcut singur), fiindcă formula îl arăta cel mai bun.

## Pragul (din notă): trece dacă gradientele sunt aceleași → **TRECE**
| k | gradientele (3 loturi, toți tensorii) | abaterea maximă | 200 de pași: toate pierderile la bit cu (0) | greutățile finale (SHA-256) |
|---|---|---|---|---|
| 1, 2, 3, 4, 6 | **identice la bit** | 0 | da (pasul 200: 7,012041 la toate) | aceeași amprentă `ed3c99cc…` la toate |

## Memoria, măsurată (lotul 1)
| k | ținute după drumul înainte, MiB | vârful peste bază (înainte + înapoi), MiB | vârful față de (0) |
|---|---|---|---|
| 0 | 210,4 | 270,6 | 100 % |
| 1 | 30,0 | 76,9 | 28 % |
| **2** | 24,0 | **70,9** | **26 %** |
| 3 | 22,0 | 77,1 | 28 % |
| 4 | 21,0 | 92,2 | 34 % |
| 6 | 20,0 | 123,3 | 46 % |

Un strat ține **c = 16,03** numere pe simbol și pe lățime (x, ln1, q/k/v, ieșirea atenției, x după atenție, ln2, fc, gelu și
câteva mici; matricea T × T a atenției **nu** se ține). Punctele ținute la k: exact ⌈12/k⌉ × N·d. Vârful măsurat (cu `mallinfo2`
după fiecare operație) cuprinde și ce e trecător la drumul înapoi, de aceea k = 1 iese puțin peste k = 2, deși formula îl dă mai mic.

## Timpul pe pas (înainte + înapoi), intercalat pas cu pas, ordinea rotită (95 de treceri)
| k | 0 | 1 | 2 | 3 | 4 | 6 |
|---|---|---|---|---|---|---|
| față de (0), mediana rapoartelor | 0 | +29,0 % | +29,1 % | +28,6 % | +28,6 % | +28,6 % |

Sferturile rapoartelor: +27 % … +31 % la toate. O a doua rulare (fără k = 1): +28,5 % … +28,8 %. **Costul e o trecere înainte în
plus, la fel la orice k.** Ce n-a mers: rulările pe rând (blocuri de 20 de pași, sau 200 de pași cu AdamW) au dat cifre împrăștiate
de la −27 % la +96 %, pentru că viteza mașinii s-a schimbat de la un minut la altul; de aceea costul se ia doar din măsurarea pas cu pas.

## Socoteala pentru placă (formula, cu c = 16,03 măsurat aici; lot 6 × 512, N = 3.072; calcule pe 32 de biți)
ținute la (0) = L · c · N · d · 4; ținute la (k) = ⌈L/k⌉ · N · d · 4 + k · c · N · d · 4; un strat de 768 ține **144,3 MiB**.
Timpul: +29 % (măsurat pe procesor) × 279 ms (pasul rapid, SOCOTEALA centrului). RAM-ul: ~61,5 ms la fiecare 373 MiB
(măsurat pe placă, dar pe pasul probei de 7,2 s), `rezultate/2026-12-24-workstation-m1/REZULTAT.md`.

| forma | k | ținute (0) → (k), MiB | se eliberează, MiB | refacerea costă | RAM-ul, pentru aceiași MiB |
|---|---|---|---|---|---|
| 12 × 768 | 1 | 1.731 → 252 | 1.479 | ≈ 81 ms | ≈ 244 ms |
| 12 × 768 | **2** | 1.731 → 343 | **1.389** | ≈ 81 ms | ≈ 229 ms |
| 12 × 768 | 3 | 1.731 → 469 | 1.263 | ≈ 80 ms | ≈ 208 ms |
| 12 × 768 | 4 | 1.731 → 604 | 1.127 | ≈ 80 ms | ≈ 186 ms |
| 12 × 768 | 6 | 1.731 → 884 | 848 | ≈ 80 ms | ≈ 140 ms |
| 16 × 768 | 2 | 2.308 → 361 | 1.948 | ≈ 81 ms | ≈ 321 ms |
| 16 × 768 | 4 | 2.308 → 613 | 1.695 | ≈ 80 ms | ≈ 280 ms |
| 26 × 768 | 2 | 3.751 → 406 | 3.346 | ≈ 81 ms | ≈ 552 ms |
| 26 × 768 | 4 (7 puncte) | 3.751 → 640 | 3.111 | ≈ 80 ms | ≈ 513 ms |

(Toate rândurile, și k = 3, 6 la 16 și 26 de straturi, le dă `analizaRF.py`.)

## Verdictul
- **Pragul: trece** — gradientele, pierderile celor 200 de pași și greutățile finale sunt identice la bit la toate k.
- **Tabelul:** costul în timp e același la orice k (~+29 %), deci **k = 2 e alegerea** (cel mai mic vârf măsurat; în formulă,
  1.389 MiB eliberați la 12 × 768, peste ținta de 1.000 MiB din ECONOMIA-MOTORULUI). La aceeași memorie eliberată, refacerea
  iese în socoteală de **~2,8 ori mai ieftină** decât mutarea în RAM la 12 × 768 și de ~6,8 ori la 26 × 768 (costul refacerii nu
  crește cu MiB-ii, al RAM-ului da). La 26 × 768 îi lipseau 282 MiB: orice k îi dă de peste 10 ori mai mult.
- Deci, **după socoteală, merită probat pe placă** (k = 2), dacă cifrele de mai jos se confirmă acolo. E propunerea mea, nu o probă.
- Predicția: gradientele identice — da; c ≈ 16 — da (16,03); timpul +25…+35 % și același la orice k — da (+28,6…+29,1 %);
  „k = 2 eliberează cel mai mult” — da la vârful măsurat (formula ar fi dat k = 1, pe care nu-l prezisesem).

## Legătura cu fișa cercetașului `fise/M-recalcul-selectiv.md` (citită după rulări; n-a schimbat nimic din cele de mai sus)
- Fișa spune (citit de cercetaș în cod, deci „probabil”) că motorul plăcii are deja refacerea stratului întreg în SIMULARE
  (`Plan::with_recompute`, aceiași biți) și o refacere doar a probabilităților atenției P, și că la noi P e mare (a·T/d = 8).
  Modelul nostru mic **nu** ține P (atenția lui PyTorch pe procesor ține doar ieșirea), deci c = 16 e fără P.
- Dacă motorul ține P (12 capete, T = 512, 32 de biți): c ≈ 24, un strat ține ~216 MiB, iar k = 2 ar elibera ~2.109 MiB la
  12 × 768 și ~5.074 MiB la 26 × 768 (punctul 5 din `analizaRF.py`). Atunci refacerea doar a lui P (fișa: costul DEDUS ~2–6 %)
  ar lua ~72 MiB pe strat (~864 MiB la 12 straturi) mult mai ieftin decât +29 %; cele două se pot pune una lângă alta pe placă.

## Ce nu spune proba
- c = 16 e ce ține PyTorch pentru blocul nostru. Motorul plăcii poate ține altceva (copii pe 16 biți, matricea atenției, zonele
  lanțului de adunare): **Cyber-GPU trebuie să dea c-ul lui din tabelul zonelor (R-3)**; MiB-ii de mai sus se înmulțesc cu c/16.
  Cu calcule pe 16 biți, MiB-ii eliberați se înjumătățesc, costul de timp nu.
- +29 % e raportul de pe procesor, unde drumul înapoi ține cam de două ori cât cel înainte. Pe placă (programe lipite, pasul pe 8 biți)
  raportul poate fi altul; 80 ms presupune că pasul rapid e 279 ms, iar 61,5 ms vin de pe pasul probei, nu de pe pasul rapid.
- Identitatea la bit am văzut-o pe procesor. Pe placă ține doar dacă programele drumului înainte dau aceleași numere la a doua rulare
  (fără adunări în ordine întâmplătoare): **probabil**, nu sigur — se vede din „pierderile celor 200 de pași la bit cu martorul”.
- Formula socotește calculele ținute, nu vârful adevărat; pe modelul mic vârful măsurat a scăzut cu 200 MiB, mai mult decât
  formula (154 + resturi), dar asta nu e o promisiune pentru placă. Nu am măsurat cum se împacă refacerea cu zonele comune (R-1).
