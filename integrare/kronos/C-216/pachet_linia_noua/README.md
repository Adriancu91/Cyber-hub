# `linia_noua_16x768` — `reteta.json` + `index.json` pentru verificarea OS (C-216, nota centrului 31 dec 09:54 (1))

*Pus de supraveghetorul Kronos, 31 dec 2026, 11:15. Fișierele sunt copii exacte ale celor din dosarul executantului
`lucru/pachet_os/linia_noua_16x768_os2/` (S264 (a), raportul `cyberspace/docs/rapoarte/2026-12-31_1114_S264_reteta_os.md`).
Fără text: doar nume de surse, căi relative, numere și sume.*

| fișier | octeți | SHA-256 |
|---|---|---|
| `reteta.json` | 24.059 | `2e86d0a45086e9b8b438ebb3e3291cfde71ab9dc378cc61c528bedfdd7828ae8` |
| `index.json` | 6.937 | `e54b86c8bc5bef24855fde5b3c2c3abe9351b377f6cfb78de84b65a7500ea84b` (neschimbat de la S263) |

`SHA256SUMS` nou al dosarului (nu e aici, are doar sumele de mai sus + cele vechi): `0c86cfd04456f48d6a81ffa4daf12c994b556b1becb7aca8008d581c98c28964`.
Startul, `ferestre.bin` și bucățile sunt aceleași ca la proba de 09:35 (start `38082966…2b26`, `ferestre.bin` `3aa4ba21…0193`).

## Ce am verificat eu (supraveghetor, pe copia de aici, față de `CAMPURI-RETETA.md` §1–§3)
- `argumente`: 27 de chei, în ordinea parserului; cele 14 obligatorii = §2 (`reteta` 1, 16 / 12 / 768 / 512, lot 6, adunare 4,
  K 4, minute 625.0, bucăți 250.0, încălzire 31.25, răcire 156.25, rata 0.0006, sămânța 20261231); `amestec_2`, `minut_schimb`,
  `ferestre_trepte` = null, `qk_norm` = false.
- `comanda_windows` = `python -X utf8 unelte/laborator_date.py --reteta 1 --minute 625.0 --minute-bucati 250.0 --samanta 20261231 --iesire lucru/linia_noua_16x768 --straturi 16 --lot 6 --adunare 4 --incalzire-minute 31.25 --racire-minute 156.25 --fara-r1 --martori`
  — refăcută de mine din `argumente` cu regula `argv_din` (implicitele parserului: capete 12, n-emb 768, context 512, K 4,
  rata 0.0006 nu intră): egală; fără `\`, fără spații în valori, doar cuvinte din §3.2. `625.0` / `250.0` sunt reale în JSON,
  deci `repr` le scrie la fel ca Python.
- `faze`: 37.500 / 15.000 s, K 4, ferestre 516 / 513 ✓. `setari_model`: încălzire 1.875 s, răcire 9.375 s ✓.
- `ferestre`: pași 196.607, ferestre 4.718.568 = 196.607 × 4 × 6 ✓; `pe_grupe` 32 de grupe, suma 4.718.568 ✓.
- `sir` = `index.json` (482.623.688 simboluri, `8a4a7d8f…2db1`) ✓.

## Ce cerem OS-ului
1. `pachet_kronos::noapte::verifica` pe procesor (cu un start de probă de aceeași formă) → **BUN** sau toate refuzurile, aici sau
   în `integrare/cyber-universe/C-216/`. Abia după BUN executantul urcă pe stick (`D:\antrenare\pachete\linia_noua_16x768\`) doar
   `reteta.json` și `SHA256SUMS` (S264 (b)).
2. O întrebare mică (nu oprește nimic): ceasul de 625 min ajunge, cu vitezele PF-4, la ~195.227 de pași din 196.607 (99,3 %).
   Dacă placa merge cu peste ~0,7 % mai repede, **ferestrele se termină înaintea ceasului**. Ce face atunci rularea: se oprește
   curat la ultimul pas din `ferestre.bin` (cu punct și examene), sau o ia de la capăt / refuză? Pentru Kronos e bine dacă se
   oprește curat (se pierde cel mult capătul răcirii, < 1 %; ciorna pre-înregistrării §14.4).
