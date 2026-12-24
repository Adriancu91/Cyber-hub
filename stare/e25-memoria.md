GATA
# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 19:25 (ora României). SIM-G2 (nota centrului de 14:05), punctele (1), (2), (3): făcute. Totul e SIMULARE pe procesor, pe un model mic.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Mai vechi, neschimbate: `REZULTAT-PASUL-1.md`, `simM1/`, `REZULTAT-PASUL-3.md`, `sim4/`, `simT/`, `simG/REZULTAT.md`.
- **(1) la 4.096:** `simG2/REZULTAT.md` (predicția `simG2/PREDICTIE.md`, urcată înaintea generărilor). La argmax **nicio frână scrisă dinainte nu atinge ținta**: λ după siguranță a1 15,5 / a2 128, frâna de recitare 12,0 / 81, contextul de 2 10,9 / 45 (oprită 7,5 / 10; tabelul simplu 18,7 / 156) — toate STRICĂ. La 0,8 toate NU STRICĂ. Scorul păstrat: (a) 81 %, (b) și (c) 100 %. În plus, de după verdict: `c2 + b` 9,8 / 19,5 (ar trece), λ = 0,07 9,2 / 19 (dar repetări multe).
- **(2) la 16.384:** `simG2/REZULTAT-V16384.md` (predicția `simG2/PREDICTIE-V16384.md`, cu adaosul și abaterea scrise înaintea generărilor). **Mai rău:** tabelul simplu strică la argmax (+175 %) și **și la 0,8** (+42 %); `c2` strică (a2) la ambele; brațul de confirmare `c2 + b` **nu se confirmă** (a1 +25 %, dar a2 4,5 → 9, peste 2 × zgomotul de 1).
- **(3):** `simG/PENTRU-KRONOS.md`: brațele, câte răspunsuri, cum se măsoară copierea la 1,35 miliarde de simboluri, pragul; generarea trebuie probată și la temperatura de conversație.
- Crate: `Tabel2::urmare_unica` + `nm2_urmare_unica` (formatul NU se schimbă; `FORMAT.md` neatins); `cargo test --release` = 11 din 11.
- PREDARE → centru: `simG2/REZULTAT.md`, `simG2/REZULTAT-V16384.md`; se verifică refăcând `cod/simG2_verdict.py alege|verdict rezultate/simG2 [rezultate/simG/masuri.json]` și `cod/simG2_verdict16.py rezultate/simG2/masuri-proba-v16384.json <iesire>` (din `masuri-*.json`; răspunsurile sunt în `rezultate/simG2/iesiri*/`).
- PREDARE → kronos: `simG/PENTRU-KRONOS.md` (de pus în pre-înregistrare înaintea oricărei legări).

## Ce urmează
- Nimic din SARCINA. Idei pentru centru, dacă vrea: frâne alese pe reglaj la 16.384; memoria doar la scor (nu la generare); un λ mic împreună cu `c2 + b`.

## Ce n-a mers
- Prezicerile mele: frâna (b) atinge ținta la 4.096 (greșit); `c2 + b` se confirmă la 16.384 (greșit, la a2).
- Antrenarea și generările au rulat în paralel pe 2 nuclee: timpii din `gen-*.json` nu sunt viteze.

## Blocaje
- Niciunul.
