# Stare: e25-memoria (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 17:18 (ora României). SIM-G2 (nota centrului de 14:05): punctele (1) și (3) gata; punctul (2), vocabularul 16.384, rulează în aceeași sesiune (modelele se antrenează). Totul e SIMULARE pe procesor.

## Ce e predat și unde (în `echipa-25/e25-memoria/`)
- Mai vechi, neschimbate: `REZULTAT-PASUL-1.md`, `simM1/`, `REZULTAT-PASUL-3.md`, `sim4/`, `simT/` (cu `REZULTAT-CM.md`), `simG/REZULTAT.md`.
- **SIM-G2 (1), la 4.096:** `simG2/REZULTAT.md` (predicția `simG2/PREDICTIE.md`, urcată înaintea generărilor). **Ținta (argmax „nu strică” cu repetări jos) nu e atinsă de nicio frână scrisă dinainte:** λ după siguranță (`at0.3`) a1 15,5 / a2 128, frâna de recitare (`b:k4m1`) 12,0 / 81, contextul de 2 (`c2`) 10,9 / 45, față de 7,5 / 10 fără memorie și 18,7 / 156 cu tabelul simplu: toate STRICĂ. **La 0,8 toate NU STRICĂ** (`at0.3` și `c3` mai curat decât tabelul simplu). Scorul păstrat: (a) 81 %, (b) și (c) 100 %.
- **În plus, de după verdict (nu verdict):** `c2` + frâna (b) împreună: a1 9,8 (+30 %), a2 19,5, repetări 6,5 — ar trece pragul; λ = 0,07 (al lui Kronos): a1 +22 %, dar repetări 33,5. Combinația intră ca braț de confirmare scris dinainte la 16.384.
- **SIM-G2 (3):** `simG/PENTRU-KRONOS.md` (brațele, câte răspunsuri, cum se măsoară copierea la 1,35 miliarde de simboluri, pragul).
- Crate: funcția nouă `Tabel2::urmare_unica` + `nm2_urmare_unica` (formatul NU se schimbă); `cargo test --release` = 11 din 11.
- PREDARE → centru: `simG2/REZULTAT.md` + `rezultate/simG2/verdict-v4096.json`; se verifică refăcând `cod/simG2_verdict.py alege|verdict rezultate/simG2 [rezultate/simG/masuri.json]` (din `masuri-*.json`, `gen-*.json`, `scor-v4096.json`).
- PREDARE → kronos: `simG/PENTRU-KRONOS.md` (de pus în pre-înregistrare înaintea legării).

## Ce urmează
- (2) vocabularul 16.384: predicția `simG2/PREDICTIE-V16384.md` (cu adaosul de la 17:20, înaintea rulării); brațele oprit / a34 + b / `c2` (+ `c2 + b:k4m1` la argmax), două semințe. Dacă sesiunea se oprește: modelele 16.384 se reantrenează (`cod/simM1_antr.py`, ~30 min fiecare singur), tabelul `s3,t`, apoi `cod/simG2_gen.py --vocab 16384`.

## Ce n-a mers
- Prezicerea mea că frâna (b) atinge ținta: greșită. Pe reglaj, la argmax, niciun candidat n-a trecut; alegerea a căzut pe „a1 cel mai mic”.
- Antrenarea și generările au rulat în paralel pe 2 nuclee: timpii din `gen-*.json` nu sunt viteze.

## Blocaje
- Niciunul.
